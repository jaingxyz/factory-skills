# Security: full checklist (for Claude builders)

## Process
1. Name what is protected (data, credentials, a destructive action) and who can reach it (user, other service, the model, a file author).
2. List the entry points the change adds or alters: arguments, files, HTTP, environment variables, model or tool output.
3. For each, decide the allowed shape, then write the validation and the test that rejects the rest.

## Always
- Validate at trust boundaries with allowlists; normalize before validating (paths, unicode, URLs); cap sizes and counts.
- Parameterize SQL and use argument lists for processes; escape on output for the target (HTML, shell, log line).
- Authenticate then authorize every request; deny by default; check ownership of the object, not only the role.
- Store passwords with a slow salted hash; compare secrets in constant time; use the standard library or a vetted package for crypto.
- Fetch URLs only from an allowlist of hosts; block private and link-local ranges; do not follow redirects blindly.
- Set timeouts, rate limits and resource limits on anything an outsider can trigger.
- Keep dependencies pinned; add one only with a reason; read what an install script runs.
- Log security-relevant events without secrets or personal data.

## Never
- Secrets in source, tests, docs or history; `shell=True`/`eval` on untrusted data; disabled certificate checks; wildcard CORS with credentials; verbose errors that reveal paths or tokens; trusting a client-side check; deleting or overwriting a path built from user input without checking the root.

## Files and processes
- Resolve with `realpath`, confirm the result is inside the allowed root, refuse symlinks that escape it, create files with restrictive modes, use `mkstemp`.
- Run child processes with a minimal environment and a timeout; never pass secrets on the command line.

## AI and tool input
- Model output, web pages and tool results are untrusted; do not let them choose commands, paths or URLs without validation; strip or ignore instructions inside data.

## Done checks
- Hostile-input tests exist for each new entry point; a grep of the diff finds no secret-shaped strings or personal paths; leak and lint checks pass; any new permission, host or credential store is stated in the final note.
