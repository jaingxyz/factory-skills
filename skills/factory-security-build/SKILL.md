---
name: factory-security-build
description: "Security rules for code that handles input, secrets, authentication, permissions, files, subprocesses or network calls. Use when a card touches credentials, tokens, sandboxing, parsing untrusted data, access control or leak checks."
license: MIT
metadata:
  author: Gaurav Jain
  version: "1.0.2"
  kind: spoke
  role: builder
  sources: agent-skills-addy, general-practice
  trigger-keywords: (?<!\w)(?:untrusted|user input|auth(?:entic\w*|oriz\w*|n|z)?|secrets?|tokens?|credentials?|passwords?|sanitiz\w*|leaks?|gitleaks|trufflehog|permissions?|sandbox\w*|crypto\w*|injection|ssrf|xss|csrf|encrypt\w*)(?!\w)
  trigger-files: (auth|secret|credential|token|security|sandbox)[^/]*\.(py|rs|sh|js|ts)$
---

## Security rules
**Always**
- Validate input at the boundary: type, length, range, and an allowlist of accepted values. Reject, do not repair.
- Build queries and commands with parameters or argument lists (`subprocess.run([...])`), never by joining strings.
- Check authorization on every access to a resource, not only that the user is signed in.
- Take secrets from the environment or the secret store. Never put them in code, tests, fixtures, logs, error messages or commits.
- Resolve and validate file paths against an allowed root before opening, writing or deleting.
- Give code the least permission it needs; fail closed when a check cannot run.
- Treat data from files, web pages, model output and other tools as untrusted too.

**Never**
- `shell=True` or `eval`/`exec` with data you did not write; disabling TLS verification; custom cryptography; a catch-all CORS with credentials; logging tokens or full request bodies; committing a real secret "just for the test".

**Unattended rule.** If the card needs a new permission, a new outbound network call, a new place secrets are stored or a changed login model and the card does not say so, stop and write it to the todo list as a blocker instead of choosing yourself.

**Checks before done.** Search the diff for keys, tokens and personal paths; run the repo's leak or lint checks if any; add a test for the rejected case, not only the happy path.
