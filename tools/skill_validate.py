#!/usr/bin/env python3
"""Validate a directory of Agent Skills (https://agentskills.io/specification).

Equivalent to ``skills-ref validate`` with only PyYAML as a dependency, plus this repo's own rules:
required metadata, a licence, evals per skill, and token ceilings (per skill and for the worst case a
builder or reviewer prompt can reach). Operator skills have their own ceiling and are not part of those prompt budgets. Exits non-zero and lists every problem.

    python tools/skill_validate.py skills
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import yaml

NAME_MAX, DESC_MAX, COMPAT_MAX, BODY_MAX_LINES = 64, 1024, 500, 500
ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
REQUIRED_META = ("author", "version", "kind", "sources")
KINDS = ("hub", "spoke", "reviewer", "operator")
LIMITS: Dict[str, int] = {
    "hub_max_tokens": 450,             # always-on hub body
    "spoke_max_tokens": 900,           # one spoke body
    "reviewer_skill_max_tokens": 2000,  # one reviewer skill body
    "operator_max_tokens": 3000,       # operator skill body (not in builder/reviewer prompts)
    "claude_ref_max_tokens": 2500,     # one references/claude.md
    "builder_max_tokens": 2100,        # worst case for a local builder: hub + the two largest spokes
    "claude_builder_max_tokens": 6000,  # worst case for a Claude builder: hub + two largest spokes, with references
    "reviewer_max_tokens": 6000,       # all reviewer skills together
    "max_spokes": 2,
}


def tokens(text: str) -> int:
    """Conservative estimate (about 3.6 characters per token; real tokenizers give 4+)."""
    return int(len(text) / 3.6) + 1


def split_frontmatter(text: str) -> Tuple[Dict[str, Any], str]:
    if not text.startswith("---"):
        return {}, text.strip()
    end = text.find("\n---", 3)
    if end < 0:
        return {}, text.strip()
    meta = yaml.safe_load(text[3:end]) or {}
    return (meta if isinstance(meta, dict) else {}), text[end + 4:].strip()


def validate_skill(d: Path, limits: Optional[Dict[str, int]] = None) -> List[str]:
    lim = {**LIMITS, **(limits or {})}
    errs: List[str] = []
    md = d / "SKILL.md"
    if not md.is_file():
        return [f"{d.name}: missing SKILL.md"]
    text = md.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return [f"{d.name}: SKILL.md has no YAML frontmatter"]
    try:
        meta, body = split_frontmatter(text)
    except yaml.YAMLError as e:
        return [f"{d.name}: frontmatter is not valid YAML ({e})"]
    for k in meta:
        if k not in ALLOWED:
            errs.append(f"{d.name}: unexpected frontmatter field '{k}'")
    name = meta.get("name")
    if not isinstance(name, str) or not name:
        errs.append(f"{d.name}: name is required")
    else:
        n = unicodedata.normalize("NFKC", name)
        if len(n) > NAME_MAX:
            errs.append(f"{d.name}: name longer than {NAME_MAX}")
        if n != n.lower() or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", n):
            errs.append(f"{d.name}: name must be lowercase letters, digits and single hyphens, not starting or ending with a hyphen")
        if n != d.name:
            errs.append(f"{d.name}: name '{name}' must match the directory name")
    desc = meta.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errs.append(f"{d.name}: description is required")
    elif len(desc) > DESC_MAX:
        errs.append(f"{d.name}: description longer than {DESC_MAX}")
    elif not re.search(r"\b[Uu]se (when|for|on)\b|\bwhen\b", desc):
        errs.append(f"{d.name}: description should say when to use the skill")
    if not isinstance(meta.get("license"), str) or not meta.get("license"):
        errs.append(f"{d.name}: license is required (repo rule)")
    comp = meta.get("compatibility")
    if comp is not None and (not isinstance(comp, str) or not 1 <= len(comp) <= COMPAT_MAX):
        errs.append(f"{d.name}: compatibility must be 1-{COMPAT_MAX} characters")
    m = meta.get("metadata")
    if not isinstance(m, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in m.items()):
        errs.append(f"{d.name}: metadata must be a map of strings to strings")
        m = {}
    for k in REQUIRED_META:
        if not m.get(k):
            errs.append(f"{d.name}: metadata.{k} is required (repo rule)")
    if m.get("author") and m["author"] != "Gaurav Jain":
        errs.append(f"{d.name}: metadata.author must be 'Gaurav Jain'")
    kind = m.get("kind", "")
    if kind and kind not in KINDS:
        errs.append(f"{d.name}: metadata.kind must be one of {KINDS}")
    if len(body.splitlines()) > BODY_MAX_LINES:
        errs.append(f"{d.name}: SKILL.md body over {BODY_MAX_LINES} lines")
    cap = {"hub": lim["hub_max_tokens"], "spoke": lim["spoke_max_tokens"], "reviewer": lim["reviewer_skill_max_tokens"], "operator": lim["operator_max_tokens"]}.get(kind)
    if cap and tokens(body) > cap:
        errs.append(f"{d.name}: SKILL.md body is {tokens(body)} tokens, ceiling {cap}")
    ref = d / "references" / "claude.md"
    if ref.is_file() and tokens(ref.read_text(encoding="utf-8")) > lim["claude_ref_max_tokens"]:
        errs.append(f"{d.name}: references/claude.md over {lim['claude_ref_max_tokens']} tokens")
    for link in re.findall(r"\]\((?!https?:)([^)#]+)\)", body):
        if not (d / link).exists():
            errs.append(f"{d.name}: broken relative link {link}")
    ev = d / "evals" / "evals.json"
    if not ev.is_file():
        errs.append(f"{d.name}: evals/evals.json is required (repo rule)")
    else:
        try:
            data = json.loads(ev.read_text(encoding="utf-8"))
        except ValueError:
            errs.append(f"{d.name}: evals/evals.json is not valid JSON")
        else:
            if data.get("skill_name") != d.name or len(data.get("evals") or []) < 2:
                errs.append(f"{d.name}: evals.json needs skill_name and at least two evals")
            for e in data.get("evals") or []:
                if not e.get("prompt") or not e.get("expected_output") or not e.get("assertions"):
                    errs.append(f"{d.name}: every eval needs a prompt, expected_output and assertions")
            if kind == "spoke" and not (data.get("trigger_queries") or {}).get("should_trigger"):
                errs.append(f"{d.name}: a spoke needs trigger_queries.should_trigger in evals.json")
    return errs


def _sizes(d: Path, with_ref: bool) -> int:
    _, body = split_frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))
    n = tokens(f"### {d.name}\n\n{body}\n")
    ref = d / "references" / "claude.md"
    if with_ref and ref.is_file():
        n += tokens(ref.read_text(encoding="utf-8"))
    return n


def validate_tree(root: Path, limits: Optional[Dict[str, int]] = None) -> List[str]:
    lim = {**LIMITS, **(limits or {})}
    root = Path(root)
    dirs = sorted(p for p in root.iterdir() if p.is_dir()) if root.is_dir() else []
    if not dirs:
        return [f"{root}: no skills found"]
    errs: List[str] = []
    kinds: Dict[str, str] = {}
    for d in dirs:
        errs += validate_skill(d, lim)
        if (d / "SKILL.md").is_file():
            try:
                kinds[d.name] = ((split_frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))[0].get("metadata") or {}).get("kind", ""))
            except yaml.YAMLError:
                # Already reported by validate_skill(d, lim) above.
                pass
    hubs = [n for n, k in kinds.items() if k == "hub"]
    if len(hubs) != 1:
        errs.append(f"{root}: expected exactly one hub skill, found {hubs}")
        return errs
    spokes = [root / n for n, k in kinds.items() if k == "spoke"]
    revs = [root / n for n, k in kinds.items() if k == "reviewer"]
    for with_ref, key in ((False, "builder_max_tokens"), (True, "claude_builder_max_tokens")):
        worst = _sizes(root / hubs[0], with_ref) + sum(sorted((_sizes(s, with_ref) for s in spokes), reverse=True)[: lim["max_spokes"]])
        if worst > lim[key]:
            errs.append(f"{root}: worst-case builder prompt is {worst} tokens, ceiling {lim[key]} ({key})")
    total_rev = sum(_sizes(r, True) for r in revs)
    if total_rev > lim["reviewer_max_tokens"]:
        errs.append(f"{root}: reviewer skills total {total_rev} tokens, ceiling {lim['reviewer_max_tokens']}")
    return errs


def report(root: Path) -> Dict[str, Any]:
    """Sizes for humans (used by --sizes)."""
    out: Dict[str, Any] = {}
    for d in sorted(p for p in Path(root).iterdir() if p.is_dir()):
        out[d.name] = {"local": _sizes(d, False), "claude": _sizes(d, True)}
    return out


def main(argv: Optional[Sequence[str]] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    sizes = "--sizes" in argv
    args = [a for a in argv if not a.startswith("--")]
    root = Path(args[0] if args else "skills")
    errs = validate_tree(root)
    for e in errs:
        print("ERROR:", e)
    if sizes:
        for n, v in report(root).items():
            print(f"{n:28} local {v['local']:5}  with claude reference {v['claude']:5}")
    print(f"{root}: {'OK' if not errs else str(len(errs)) + ' problem(s)'}")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
