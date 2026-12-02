---
name: factory-python
description: "Python coding and testing rules for this factory's code: pytest habits, safe subprocess and file use, typing, imports pinned in requirements, tests that do not depend on the clock, home directory or network. Use when a card touches Python files."
license: MIT
metadata:
  author: Gaurav Jain
  version: "1.0.3"
  kind: spoke
  role: builder
  sources: factory-lessons
  trigger-keywords: (?<!\w)(?:python|pytest)(?!\w)
  trigger-files: \.py$
---

## Python rules
- Match the file you are editing: its naming, imports and error style. Add type hints to new public functions; use `pathlib`, f-strings, context managers.
- Raise or catch specific exceptions; no bare `except`; no silent `pass` on errors you can act on. No mutable default arguments.
- `subprocess.run([...], check=True, timeout=...)` with an argument list; never `shell=True` with variable input. Pass `encoding`/`text` explicitly.
- Do not add a third-party import unless it is pinned in `requirements.txt` or `requirements-dev.txt`; a test checks this. Prefer the standard library.
- Tests: one behavior per test, named for the behavior; use `tmp_path`, `monkeypatch` and fakes. Never touch the real home directory, the network or the model server in a default test; set `HOME` to a temp dir when a script reads it.
- Make time injectable (pass a clock or `now`) so tests do not depend on today's date or the time of day.
- Run the affected tests first (`python -m pytest -q -p no:cacheprovider tests/test_<area>.py`), then the whole suite once before you say done.
- Keep functions short and flat; return early; no new abstraction for one caller. Print only in scripts and CLIs; use `logging` elsewhere.
- Changed behavior needs the matching doc line (design docs under `docs/design/`), as the card's design-impact rule says.
