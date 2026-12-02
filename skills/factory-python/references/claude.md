# Python: full notes (for Claude builders)

## Style and structure
- Follow the surrounding module: naming, error types, logging style. If the repo has a formatter or linter config, run it on changed files.
- Prefer small pure functions with the I/O at the edges; pass dependencies (clock, paths, runner) as arguments so tests can fake them.
- Use dataclasses or typed dicts for structured data; avoid passing bare dicts across modules without a documented shape.
- Use `pathlib.Path`, `with` blocks, `enumerate`, `zip(strict=True)` where lengths must match; avoid global mutable state.
- Errors: raise a specific exception with a message that names the value and what was expected; catch narrowly; re-raise with `raise ... from e` when wrapping.

## Subprocess and files
- Argument lists, `check=True`, `timeout=`, `capture_output=True, text=True`; never build shell strings from variables.
- Write files atomically (temp file in the same directory, then `os.replace`); never leave half-written state files.
- Read untrusted JSON/YAML with the safe loaders only.

## Tests
- Arrange-act-assert; one reason to fail per test; assert on behavior and outputs, not on private calls.
- Isolate: `tmp_path`, `monkeypatch.setenv("HOME", ...)`, fake runners instead of real `git`, `launchctl` or network calls. A default test must not need the model server, a VM or the real Hermes home.
- Parametrize edge cases (empty, one, many, invalid, unicode). Add a regression test first for every bug.
- Scripts under `ops/` are tested by running them with a temp `HOME` and fake binaries on `PATH`.

## Repo habits
- New third-party imports must be pinned; a test fails otherwise.
- Update the design docs and the current-plan section named in the card's design-impact rule in the same branch.
- Run the focused tests, then the full suite once, and put the real counts in the final note.
