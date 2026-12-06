# Changelog

## 1.1.1 — 2026-12-06

- `local-factory`: add the readable board-card standard (plain-language
  title, short summary, plain status, and PR link). The kanban mirror
  applies it on every factory board except lineage boards.

## 1.1.0 — 2026-12-03

- Add `local-factory`, an operator skill for running a local-llm-software-factory
  / Hermes setup: inbox-only queue changes, engine routing, host safety, plan
  updates, versioning and rollback. Pack version 1.1.0 ships packaged baseline v3
  of that skill (its own v1 / v2 / v3 history is in `skills/local-factory/CHANGELOG.md`).
- Validator: allow `kind: operator` with its own token ceiling. Operator skills
  are not part of the builder or reviewer prompt budgets.

## 1.0.3 — 2026-12-02

- Require standalone PR titles and bodies (`factory-hub`).

## 1.0.2 — 2026-12-02

- Reword hub rule 2 in our own words (review finding).

## 1.0.1 — 2026-12-02

- Whole-word trigger keywords (install no longer matches stall, build no
  longer matches ui, author no longer matches auth).

## 1.0.0 — 2026-12-02

- Initial release: hub, seven spokes, three reviewer skills, evals, validator,
  and attribution.
