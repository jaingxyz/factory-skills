# factory-skills

Condensed, original [Agent Skills](https://agentskills.io/specification) for an AI software factory: an always-on
hub, seven spokes picked per card, three reviewer skills, and one operator skill for running the factory itself.
The hub and spokes are written to be small enough for a local model's context window (the local builder never
gets more than about 2,100 tokens of skill text per card). The operator skill is not part of that budget.

| Skill | Kind | Used by |
|---|---|---|
| `factory-hub` | hub, always on | every build round |
| `factory-ui-web`, `factory-mobile`, `factory-security-build`, `factory-python`, `factory-rust`, `factory-ops`, `factory-debugging` | spokes, at most two per card | builder |
| `factory-review-core`, `factory-diff-security`, `factory-ui-review` | reviewer | the review model |
| `local-factory` | operator (packaged baseline v3) | the factory runner / Hermes operator |

Each skill is a directory under `skills/` with a `SKILL.md` and `evals/evals.json` (test prompts and
assertions). Spokes also include trigger queries, and may ship a fuller variant in `references/claude.md`
for larger models. `local-factory` ships procedures in `references/`, operator wrappers in `scripts/`, and
trigger queries that should (and should not) activate it.

## Use

The factory pins a tag and commit of this repository and copies `skills/*` (plus `ATTRIBUTION.md` and `LICENSE`)
into its skills directory at install time. It then loads skills by `kind`, so the operator skill is not injected
into builder or reviewer prompts. Any Agent Skills client can also read `skills/` directly.

## Checks

```
pip install -r requirements-dev.txt
python tools/skill_validate.py skills --sizes   # spec, metadata, evals, token ceilings
python -m pytest -q
```

`tools/skill_validate.py` is an equivalent of `skills-ref validate` plus this repo's rules (licence, author,
version, kind and sources metadata, evals, per-skill and worst-case token ceilings). CI runs both on every push.
`scripts/skill_copycheck.py` compares the skills with a checkout of any source for shared runs of words.

## Licence and sources

MIT, see `LICENSE`. The skills are original text; the ideas they condense, their authors, licences and pinned
commits are listed in `ATTRIBUTION.md`.
