---
name: factory-ops
description: "Rules for shell scripts, launchd agents, Ansible, Kubernetes manifests, Dockerfiles and GitHub Actions workflows: idempotent, validated offline, least privilege, no live changes. Use when a card touches .sh, plist, ansible, k8s/helm, Docker or .github/workflows files."
license: MIT
metadata:
  author: Gaurav Jain
  version: "1.1.0"
  kind: spoke
  role: builder
  sources: agent-skills-addy, general-practice, factory-lessons
  trigger-keywords: (?<!\w)(?:ansible|launchd|launchagents?|plist|shell script|bash|kubernetes|k8s|helm|kubectl|docker|dockerfile|github actions?|cron|systemd)(?!\w)
  trigger-files: \.sh$|\.plist$|\.github/workflows/|(^|/)ansible/|Dockerfile|(^|/)(k8s|deploy|helm)/
---

## Ops rules
- Never touch live systems from a card unless it says so: no restarting services or the model server, no VM changes, no `kubectl apply`, no `launchctl` against the real user domain in tests. Validate offline.
- **Shell:** `set -euo pipefail`; quote every variable; `mktemp` plus `trap` cleanup; no `rm -rf` on a variable that could be empty; run `shellcheck` if present. Scripts must be safe to run twice.
- **launchd:** labels come from the configured prefix, never a personal name; paths use `$HOME`, not a user's absolute path; run `plutil -lint` on every plist; tests render files into a temp dir and do not bootstrap them.
- **Ansible:** use modules, not `shell`; every task idempotent (use `creates`, `changed_when`); run `ansible-lint` and `--check --diff` when available; secrets through vault or env, never in the repo.
- **Kubernetes (designed, not running):** validate with `kubeconform` or `kubectl --dry-run=client`; set resource requests and limits, probes, a non-root `securityContext`, pinned image tags (never `latest`); no secrets in manifests.
- **Docker:** pinned base image, non-root user, multi-stage when it removes build tools, a `.dockerignore`, no secrets in layers.
- **GitHub Actions:** set `permissions:` to the least needed (usually `contents: read`); reference third-party actions by full commit SHA, not by tag; never put `${{ github.event.* }}` text straight into `run:` (pass it through `env:`); no `pull_request_target` that checks out PR code; no secrets for forked PRs; set `timeout-minutes`.
- Evidence: say which validators ran and which were unavailable.
