# Ops: full notes (for Claude builders)

## Principle
Everything here is validated offline. Rendering and linting are in scope; applying to a live system is not, unless the card says so and names the target.

## Shell
- Header: `#!/usr/bin/env bash` and `set -euo pipefail`; use `[[ ]]`, quote expansions, `"${var:?}"` before destructive use, `mktemp -d` with `trap 'rm -rf "$tmp"' EXIT`.
- Parse flags explicitly, print usage on error, return meaningful exit codes; log to stderr.
- Idempotent: check state before acting; a second run changes nothing. Support `--dry-run` for anything destructive.
- Test with fake binaries on `PATH` and a temp `HOME`.

## launchd and cron
- Plists linted with `plutil -lint`; labels from the configured prefix; `RunAtLoad`/`KeepAlive` chosen deliberately; logs to files under the user's log directory.
- Keep schedules in one place and document how to disable them; a new scheduled job ships disabled unless the card says otherwise.

## Ansible
- Modules over `command`/`shell`; if you must, set `changed_when` and `creates`. Variables in `defaults/`, secrets via vault. Handlers for restarts. Tags for partial runs.
- `ansible-playbook --syntax-check`, `ansible-lint`, and `--check --diff` against a local or fake inventory.

## Kubernetes (designed, not running)
- Validate with `kubeconform -strict` or `kubectl apply --dry-run=client`; never against a real context.
- Each workload: resource requests and limits, readiness and liveness probes, `runAsNonRoot`, `readOnlyRootFilesystem` where possible, dropped capabilities, pinned image digest or tag, `NetworkPolicy` where the cluster supports it, secrets from a secret store.

## Docker
- Pinned base image; multi-stage builds; non-root `USER`; `COPY` only what is needed; `.dockerignore`; no secrets in `ARG` or layers; one process per container; a healthcheck.

## GitHub Actions
- Top-level `permissions: contents: read`, widen per job only when needed; third-party actions referenced by full commit SHA (version noted in a comment); `timeout-minutes`; `concurrency` to cancel superseded runs.
- Untrusted text (PR title, branch name, issue body) goes through `env:` and is quoted in the script, never expanded inline in `run:`.
- Avoid `pull_request_target` with a checkout of PR code; do not pass secrets to workflows triggered from forks; cache keys must not include untrusted input.
- Public-repo workflows should run the non-live test suite only.

## Done
List each validator you ran and its result, and each you could not run.
