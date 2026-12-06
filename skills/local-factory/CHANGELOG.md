# local-factory skill changelog

This published copy is packaged baseline v3 (factory-skills 1.1.1).

## Readable board cards — 2026-12-06

Cards on the Hermes kanban board must be human-readable: a plain-language
title, a 1–3 sentence summary of what and why, a plain status line, and the
PR link when there is one. The card id stays in the heading or in
parentheses. `factory-kanban-sync` mirrors that standard onto every factory
board except lineage boards. Packaged version stays v3; pack version 1.1.1.

## v3 — 2026-12-03

Packaged baseline update (reviewed source PR, not an auto-promote). Engine
routing: new cards use `Engine: hermes (fallback: agy).`; failed local rounds
escalate to agy, Claude stays the reviewer and becomes the final fallback coder
(only if agy errors or is unavailable). The Learned section's timeout-split and
empty-round rules follow the same routing.

## Learned update — 2026-12-01

The Learned section records timeout-split rules: save parent uncommitted work
to a WIP branch and start children from it; children use
`Engine: hermes (fallback: agy).`; an empty round queues a capped cloud
fallback; refuse a split that names a missing file path unless it is marked new.
Core rules are unchanged. Packaged version stays v2 until the v3 baseline.

## v2 — 2026-11-30

Packaged baseline update (reviewed source PR, not an auto-promote). Adds
the plan-tracker Core rule: every card ready to merge updates the Current
plan section in `docs/design/factory-design-consolidated.md`, or carries
`Plan update: none — <reason>`. `scripts/status` and `scripts/rollback`
resolve the factory checkout and the factory Python via `FACTORY_ROOT` /
`FACTORY_PYTHON` (with a walk-up from the script and
`$HOME/.venvs/factory/bin/python` as fallbacks) so they work outside the
repo and do not pick up system python3.

Auto-promote still may change only the Learned section; Core stays
protected relative to this baseline. Rollback to v1 is unchanged.

## v1 — 2026-11-30

Initial default skill, installed with the factory-builder profile. Core
rules cover queue inbox keys, engine and $0 caps, review-finding handling,
host safety, model switches, records and status, coding discipline, card
size, and optional planning / model-choice settings. The Learned section
starts empty and is the only section later versions may change.
