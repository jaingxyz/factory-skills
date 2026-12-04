# Security Policy

## Reporting a vulnerability

Please do **not** open a public issue for security vulnerabilities.

Use GitHub's [private vulnerability reporting](https://github.com/jaingxyz/factory-skills/security/advisories/new) on this repository instead. That channel notifies the maintainer privately and creates a draft advisory.

You can expect an initial response within about 7 days. Fix timelines depend on severity and reachability; this is a personal project, not a service.

## Scope

In scope: the skill text, validator, tests and CI workflows in this repository.

Out of scope: vulnerabilities in third-party dependencies (report those upstream; Dependabot tracks them here), and issues that need an attacker to already control your machine or your credentials.

## Handling secrets

This repository should never contain credentials. If you find a token, key or password anywhere in this repository or its history, report it privately as above so it can be revoked.
