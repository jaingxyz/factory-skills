"""Tests for the skills in this repo: Agent Skills validity, token ceilings, evals, trigger queries, attribution,
copy check, and no personal data."""
import importlib
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
import skill_validate as sv  # noqa: E402

ROOT = REPO / "skills"
SPOKES = ["factory-ui-web", "factory-mobile", "factory-security-build", "factory-python", "factory-rust",
          "factory-ops", "factory-debugging"]
REVIEWERS = ["factory-review-core", "factory-diff-security", "factory-ui-review"]
OPERATORS = ["local-factory"]
ALL = ["factory-hub"] + SPOKES + REVIEWERS + OPERATORS


def _meta(name):
    meta, _ = sv.split_frontmatter((ROOT / name / "SKILL.md").read_text())
    return meta["metadata"]


# --- Agent Skills spec + repo rules ----------------------------------------------------------------------------

def test_tree_validates():
    assert sv.validate_tree(ROOT) == []


def test_expected_skills_present_and_one_hub():
    assert sorted(p.name for p in ROOT.iterdir() if p.is_dir()) == sorted(ALL)
    kinds = {n: _meta(n)["kind"] for n in ALL}
    assert [n for n, k in kinds.items() if k == "hub"] == ["factory-hub"]
    assert sorted(n for n, k in kinds.items() if k == "spoke") == sorted(SPOKES)
    assert sorted(n for n, k in kinds.items() if k == "reviewer") == sorted(REVIEWERS)
    assert sorted(n for n, k in kinds.items() if k == "operator") == sorted(OPERATORS)


def test_skills_ref_validate_if_installed():
    try:
        ref = importlib.import_module("skills_ref")
    except ImportError:
        pytest.skip("skills-ref not installed (optional cross-check of tools/skill_validate.py)")
    for d in sorted(p for p in ROOT.iterdir() if p.is_dir()):
        assert ref.validate(d) == [], d.name


def _copy_hub(tmp_path, mutate):
    d = tmp_path / "factory-hub"
    (d / "evals").mkdir(parents=True)
    (d / "SKILL.md").write_text(mutate((ROOT / "factory-hub" / "SKILL.md").read_text()))
    (d / "evals" / "evals.json").write_text((ROOT / "factory-hub" / "evals" / "evals.json").read_text())
    return d


@pytest.mark.parametrize("mutate,expect", [
    (lambda t: t.replace("name: factory-hub", "name: Factory-Hub"), "lowercase"),
    (lambda t: t.replace("name: factory-hub", "name: other-name"), "match the directory"),
    (lambda t: t.replace("license: MIT\n", ""), "license is required"),
    (lambda t: re.sub(r'version: "[^"]+"', "version: 1", t), "map of strings"),
    (lambda t: t.replace("author: Gaurav Jain", "author: someone"), "author must be"),
    (lambda t: t.replace("kind: hub", "kind: nope"), "kind must be"),
    (lambda t: t.replace("description:", "descriptionx:"), "description is required"),
    (lambda t: t.replace("description:", "color: red\ndescription:"), "unexpected frontmatter field"),
])
def test_validator_catches_bad_frontmatter(tmp_path, mutate, expect):
    errs = sv.validate_skill(_copy_hub(tmp_path, mutate))
    assert any(expect in e for e in errs), errs


def test_validator_flags_missing_evals_and_oversize(tmp_path):
    d = _copy_hub(tmp_path, lambda t: t + "\n" + ("word " * 700))
    (d / "evals" / "evals.json").unlink()
    errs = sv.validate_skill(d)
    assert any("evals/evals.json is required" in e for e in errs) and any("ceiling 450" in e for e in errs)


def test_validator_flags_over_budget_tree(tmp_path):
    import shutil
    tree = tmp_path / "skills"
    shutil.copytree(ROOT, tree)
    assert sv.validate_tree(tree, {"builder_max_tokens": 500})  # the worst case is over a tiny ceiling
    assert any("worst-case builder" in e for e in sv.validate_tree(tree, {"builder_max_tokens": 500}))



def test_hub_requires_standalone_pr_descriptions():
    text = (ROOT / "factory-hub" / "SKILL.md").read_text(encoding="utf-8")
    _, body = sv.split_frontmatter(text)
    assert "PRs stand alone" in body
    assert "<!-- factory-card:" in body
    assert "home or host paths" in body
    assert "engine/round" in body


def test_worst_case_prompts_fit_the_ceilings():
    hub = sv._sizes(ROOT / "factory-hub", False)
    two = sorted((sv._sizes(ROOT / n, False) for n in SPOKES), reverse=True)[:2]
    assert hub + sum(two) <= sv.LIMITS["builder_max_tokens"]
    assert hub <= sv.LIMITS["hub_max_tokens"] + 20  # header line included
    for n in SPOKES:
        assert (ROOT / n / "references" / "claude.md").is_file(), n
    for n in OPERATORS:
        body = sv._sizes(ROOT / n, False)
        assert body <= sv.LIMITS["operator_max_tokens"]
        assert _meta(n)["kind"] == "operator"


def test_operator_skills_are_excluded_from_builder_and_reviewer_budgets(tmp_path):
    """validate_tree's worst-case totals must ignore operator skills, even large ones."""
    import shutil
    tree = tmp_path / "skills"
    shutil.copytree(ROOT, tree)
    assert sv.validate_tree(tree) == []
    skill = tree / "local-factory" / "SKILL.md"
    pad = "word " * 8000
    skill.write_text(skill.read_text() + "\n" + pad)
    assert sv.tokens(pad) > sv.LIMITS["builder_max_tokens"]
    assert sv.tokens(pad) > sv.LIMITS["reviewer_max_tokens"]
    # Lift only the operator ceiling so a huge operator body is still valid as a
    # skill; the builder and reviewer budgets must stay clean.
    assert sv.validate_tree(tree, {"operator_max_tokens": 100_000}) == []


# --- evals -------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("name", ALL)
def test_every_skill_has_evals_with_assertions(name):
    ev = json.loads((ROOT / name / "evals" / "evals.json").read_text())
    assert ev["skill_name"] == name and len(ev["evals"]) >= 2
    assert all(e["prompt"] and e["expected_output"] and e["assertions"] for e in ev["evals"])


@pytest.mark.parametrize("name", SPOKES)
def test_trigger_queries_match_the_spoke_rules(name):
    meta = _meta(name)
    kw, files = meta["trigger-keywords"], meta["trigger-files"]
    ev = json.loads((ROOT / name / "evals" / "evals.json").read_text())
    tq = ev["trigger_queries"]
    assert len(tq["should_trigger"]) >= 3 and tq["should_not_trigger"], name

    def hit(q):
        paths = re.findall(r"[\w./-]+\.[A-Za-z0-9]{1,6}\b", q)
        return bool(re.search(kw, q, re.I)) or any(re.search(files, p) for p in paths)

    for q in tq["should_trigger"]:
        assert hit(q), (name, q)
    for q in tq["should_not_trigger"]:
        assert not hit(q), (name, q)


# --- attribution and licence ----------------------------------------------------------------------------------------

def test_attribution_covers_every_source_with_pins_and_licences():
    text = (REPO / "ATTRIBUTION.md").read_text()
    rows = {m.group(1): m.group(0) for m in re.finditer(r"^\| `([a-z0-9-]+)` \|.*$", text, re.M)}
    used = {x.strip() for n in ALL for x in _meta(n)["sources"].split(",") if x.strip()}
    assert used <= set(rows), used - set(rows)
    for sid in used - {"general-practice", "factory-lessons", "platform-design-skills"}:
        assert re.search(r"\b[0-9a-f]{40}\b", rows[sid]), sid
    for sid, row in rows.items():
        assert re.search(r"MIT|Apache-2\.0|n/a", row), sid
        assert "CC BY-SA" not in row and "MPL" not in row, sid
    for n in ALL:
        for sid in (x.strip() for x in _meta(n)["sources"].split(",")):
            assert n in rows[sid], (n, sid)
    assert "CC BY-SA 4.0" in text and "MPL-2.0" in text and "Read, not used as a source" in text


def test_licence_is_mit_with_author():
    t = (REPO / "LICENSE").read_text()
    assert t.startswith("MIT License") and "Gaurav Jain" in t


def test_no_vendored_third_party_text():
    assert not (REPO / "vendor").exists() and not (ROOT / "vendor").exists()


def test_copycheck_script_finds_shared_runs(tmp_path):
    script = REPO / "scripts" / "skill_copycheck.py"
    ours, theirs = tmp_path / "ours", tmp_path / "theirs"
    ours.mkdir(); theirs.mkdir()
    (ours / "a.md").write_text("one two three four five six seven eight nine ten")
    (theirs / "b.md").write_text("zero one two three four five six seven eight nine eleven")
    cmd = [sys.executable, str(script), "--ours", str(ours), "--source", f"src={theirs}", "--n", "8"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode == 1 and "src: " in r.stdout
    (theirs / "b.md").write_text("completely different words appear in this particular file only")
    assert subprocess.run(cmd, capture_output=True, text=True).returncode == 0


# --- content hygiene ------------------------------------------------------------------------------------------------

def test_skills_text_has_no_tool_or_network_instructions():
    bad = re.compile(r"curl |wget |npx |pip install|gh pr comment|subagent", re.I)
    for p in ROOT.rglob("*.md"):
        for ln in p.read_text().splitlines():
            if bad.search(ln) and not re.search(r"\bdo not\b|\bnever\b|no subagents|not start subagents|or start subagents|call `gh`", ln, re.I):
                pytest.fail(f"{p.relative_to(REPO)}: {ln}")


def test_nothing_personal_or_private_in_the_repo():
    pat = re.compile(r"/Users/|/home/|\.hermes|:8000|localhost|127\.0\.0\.1|gho_|ghp_|sk-[A-Za-z0-9]{10}|@gmail|password\s*[:=]", re.I)
    for p in REPO.rglob("*"):
        if not p.is_file() or ".git" in p.parts or p.suffix in {".pyc"} or p.name == "test_skills.py":
            continue
        for ln in p.read_text(errors="ignore").splitlines():
            assert not pat.search(ln), f"{p.relative_to(REPO)}: {ln}"


def test_local_factory_defines_readable_board_cards():
    text = (ROOT / "local-factory" / "SKILL.md").read_text()
    assert "### Readable board cards" in text
    assert "Status:" in text and "PR:" in text
    assert "lineage" in text.lower()

