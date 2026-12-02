---
name: factory-diff-security
description: "A security-focused pass over a code diff for the Claude reviewer: triage risky hunks, compare with what protected the code before, estimate blast radius, check test coverage of the changed path, and report findings with an attack scenario. Use on every factory review; weight it up when the diff touches auth, secrets, subprocesses, file paths, sandboxing, network calls or CI workflows."
license: MIT
metadata:
  author: Gaurav Jain
  version: "1.0.3"
  kind: reviewer
  role: reviewer
  sources: general-practice
---

## Differential security review (read-only)
Start from the list of changed files (git diff against the base), then read the hunks. Classify by risk, not by size: a two-line change to a check can matter more than a large refactor.

1. **Triage.** HIGH: authentication or authorization, secrets or tokens, subprocess or shell use, file paths and deletes, deserialization or parsing of untrusted data, network calls and redirects, sandbox or permission settings, CI workflow files, dependency changes. MEDIUM: business logic, new public interfaces, state changes. LOW: docs, comments, tests, logging text.
2. **For each HIGH hunk ask:** what did this code protect against before (read the removed lines and `git log -p` or `git blame` on the area)? Was a validation, permission check, timeout, escape or limit removed or loosened? Does the new code trust a value that used to be checked?
3. **Regressions.** Search history for a past fix on the same lines (`git log -S` or the commit messages). Report any re-introduced problem as BLOCKING.
4. **Blast radius.** Count callers of each changed function with `grep`; a widely used helper with a weaker check is worse than a leaf function.
5. **New inputs and outputs.** New environment variables, files read or written, outbound hosts, ports, commands run. Is each one validated, bounded and documented?
6. **Secrets and personal data.** Scan the whole diff, including tests, fixtures, docs and examples, for keys, tokens, passwords, private URLs, emails and absolute home paths.
7. **CI and automation.** In workflow files: broad `permissions`, unpinned third-party actions, untrusted event text interpolated into `run:`, `pull_request_target` with PR code, secrets exposed to forks.
8. **Tests.** Does a test exercise the rejected or hostile case on the changed path? Missing coverage on a HIGH hunk is MAJOR.

**Report** each finding as `SEVERITY file:line - what is wrong - how it could be abused (one sentence) - fix`. End with a confidence line: what you read, what you could not check (for example code outside the diff), and whether anything HIGH was left unreviewed. Keep to real, demonstrable issues; do not list generic hardening advice.
