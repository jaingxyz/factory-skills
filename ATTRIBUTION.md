# Attribution and notices for the factory skills

The skills in this directory (`factory-hub`, `factory-ui-web`, `factory-mobile`, `factory-security-build`,
`factory-python`, `factory-rust`, `factory-ops`, `factory-debugging`, `factory-review-core`,
`factory-diff-security`, `factory-ui-review`, `local-factory`) are written by Gaurav Jain and released under the MIT licence of
this repository. They follow the open Agent Skills format (https://agentskills.io/specification).

They were informed by the public work listed below. **No text is copied.** "Ideas" means a practice was
learned from the source and re-expressed in our own words. Each skill names its sources in
`metadata.sources`; the ids below are those names. `scripts/skill_copycheck.py` was run against a pinned
checkout of every source (including the ones marked "not used") and found no shared runs of six or more
consecutive words; the check is repeatable with the commands in `docs/design/skills-hub-and-spoke.md`.

| id | Source | Author | URL | Pinned commit | Licence | Drawn on by | How |
|---|---|---|---|---|---|---|---|
| `karpathy-guidelines` | andrej-karpathy-skills, from Andrej Karpathy's public observations on LLM coding mistakes | forrestchang; Andrej Karpathy (observations) | https://github.com/forrestchang/andrej-karpathy-skills | 2c606141936f1eeef17fa3043a72095b4765b9c2 | MIT (stated in README and skill frontmatter; no LICENSE file) | factory-hub | ideas |
| `superpowers` | superpowers | Jesse Vincent (obra) | https://github.com/obra/superpowers | 22f0b463e7a5e579904dd6211a520321035526f7 | MIT, Copyright (c) 2025 Jesse Vincent | factory-hub, factory-debugging | ideas |
| `agent-skills-addy` | agent-skills (security-and-hardening, frontend-ui-engineering, ci-cd-and-automation) | Addy Osmani | https://github.com/addyosmani/agent-skills | e997ac5b9a74eab332d5e9793bb38a38c8cfdd74 | MIT, Copyright (c) 2025 Addy Osmani | factory-ui-web, factory-security-build, factory-ops, factory-review-core | ideas |
| `web-interface-guidelines` | Web Interface Guidelines, as bundled in vercel-labs/agent-skills web-design-guidelines | Vercel Labs | https://github.com/vercel-labs/web-interface-guidelines (bundled by https://github.com/vercel-labs/agent-skills) | 434b7f91364665f2f733b310ec54809bf8f37937 (rules); 5a37a6329fbad3666c3207392a6a7c0110e92efb (agent-skills) | MIT, Copyright (c) 2025 Vercel Labs (the agent-skills README says MIT but ships no LICENSE file) | factory-ui-web, factory-ui-review | ideas |
| `impeccable` | impeccable | Paul Bakaus | https://github.com/pbakaus/impeccable | b5394650b94dbf5e6d03baa8765070bff6aa8d86 | Apache-2.0 | factory-ui-web, factory-mobile, factory-ui-review | ideas |
| `platform-design-skills` | platform-design-skills (reached through impeccable's NOTICE; not fetched) | ehmo | https://github.com/ehmo/platform-design-skills | not fetched | MIT | factory-mobile | ideas |
| `claude-frontend-design` | claude-plugins-official, plugins/frontend-design | Anthropic | https://github.com/anthropics/claude-plugins-official | 6a2c7ba960b7d37968f4ed4ea58487ce9989b4dc | Apache-2.0 | factory-ui-web | ideas |
| `claude-code-review` | claude-plugins-official, plugins/code-review | Anthropic | https://github.com/anthropics/claude-plugins-official | 6a2c7ba960b7d37968f4ed4ea58487ce9989b4dc | Apache-2.0 | factory-review-core | ideas (report only high-signal, validated findings) |
| `claude-code-simplifier` | claude-plugins-official, plugins/code-simplifier | Anthropic | https://github.com/anthropics/claude-plugins-official | 6a2c7ba960b7d37968f4ed4ea58487ce9989b4dc | Apache-2.0 | factory-review-core | ideas |
| `general-practice` | Public standards and common practice: OWASP guidance, WCAG 2.x, GitHub's Actions security hardening guidance, standard secure-code-review method | various | n/a | n/a | n/a (facts and methods, not text) | factory-security-build, factory-ops, factory-diff-security | facts |
| `factory-lessons` | This factory's own repo history and review findings | Gaurav Jain | n/a (the factory's own project history) | n/a | MIT | factory-python, factory-rust, factory-ops, local-factory | original |

## Read, not used as a source
These were reviewed during design and deliberately **not** drawn on, for licence or fit reasons:

- trailofbits/skills, https://github.com/trailofbits/skills, 149d7b21f4067765b82e67029730b42d228ef4b4, CC BY-SA 4.0. Share-alike material cannot be adapted into an MIT tree, so none of its text or structure is used. `factory-diff-security` is written from standard review practice.
- hashicorp/agent-skills, https://github.com/hashicorp/agent-skills, 5e30fa5c867ba6777c37e4206babfd08049c396f, MPL-2.0 (file-level copyleft). Not used.
- antonbabenko/terraform-skill (f5a195992d84c8fb075b0176d666967cd07d2081, Apache-2.0), pulumi/agent-skills (8ad642eebafe248555a309b98be52d23f5de26ba, Apache-2.0): reserved for a future infrastructure-as-code skill; nothing used yet.
- full-stack-skills/devops-skills (d84e21931c485fe3b310178bbec297947f236743, Apache-2.0): too thin; not used.

Optional full-text copies of upstream packs, if ever fetched for the Claude reviewer, are fetched at install time from the pinned commits above and are not part of this repository.
