---
title: "AgtMLS Security Model: Threat Boundaries & Audits"
description: "Security policy, threat boundaries, 45+ static security heuristics, Sigstore SLSA attestations, SSH signatures, and private disclosure commitments."
keywords: "agtmls security, prompt injection, static analysis, sigstore, slsa, sbom, vulnerability disclosure"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "security"
order: 10
permalink: "https://agtmls.com/security/"
url: "https://agtmls.com/security/"
robots: "index, follow"
subtitle: "Treat agent-facing instructions as executable influence."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Security"
headline: "AgtMLS Security Model: Threat Boundaries & Audits"
lead: "Treat agent-facing instructions as executable influence."
crumb_label: "AgtMLS Security Model: Threat Boundaries & Audits"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/security.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20security.md"
site_path: "/"
site_url: "https://agtmls.com/"
locale_path: "/"
brand_name: "AgtMLS"
docs_repo_url: "https://github.com/sebastienrousseau/agtmls.github.io"
og_image: "https://cloudcdn.pro/agtmls/v1/logos/agtmls.png"
og_image_width: "512"
og_image_height: "512"
favicon_url: "https://cloudcdn.pro/agtmls/v1/logos/agtmls.svg"
touch_icon_url: "https://cloudcdn.pro/agtmls/v1/logos/agtmls.png"
form_origin: "https://agtmls.com"
app_id: "agtmls"
app_name: "AgtMLS"
app_alternate_name: "agtmls"
app_description: "Zero-dependency, content-addressed registry and CLI for verifying, auditing, and installing agent skills across Claude Code, Codex, Aider, and Antigravity."
app_os: "Linux, macOS, Windows"
app_language: "Python"
app_license: "[\"https://opensource.org/licenses/Apache-2.0\",\"https://opensource.org/licenses/MIT\"]"
repo_url: "https://github.com/sebastienrousseau/agtmls"
repo_label: "GitHub"
package_url: "https://pypi.org/project/agtmls/"
package_label: "PyPI (v0.0.36)"
api_url: "https://agtmls.com/documentation/"
author_name: "Sebastien Rousseau"
author_url: "https://sebastienrousseau.com"
author_same_as: "https://github.com/sebastienrousseau"
copyright_year: "2026"
copyright_url: "https://sebastienrousseau.com/"
copyright_holder: "Sebastien Rousseau"
licence_note: "Dual-licensed under Apache-2.0 OR MIT."
footer_tagline: "Content-addressed registry and stdlib-only CLI for verifying, auditing, and installing agent skills across Claude Code, Codex, Aider, and Antigravity."
nav_install_label: "Install v0.0.36"
nav_install_href: "getting-started/"
nav_repo_label: "AgtMLS source code on GitHub"
nav_extra_label: "Ecosystem"
nav_extra_url: "/ecosystem/"
slug_features: "features/"
slug_getting_started: "getting-started/"
slug_documentation: "documentation/"
slug_migration: "migration/"
slug_contribute: "contribute/"
slug_faqs: "faqs/"
slug_changelog: "changelog/"
slug_about: "about/"
slug_contact: "contact/"
slug_security: "security/"
slug_privacy: "privacy/"
slug_accessibility: "accessibility/"
slug_made_with: "made-with-static-site-generator/"
licence_href: "terms/"
migration_label: "Migration guide"
docs_nav: "true"
date_label: "26 December 2026"
label_features: "Features"
label_docs: "Docs"
label_community: "Community"
label_faq: "FAQ"
label_verifying: "Security model"
label_command_reference: "CLI reference"
label_api_reference: "CLI & MCP docs"
label_colophon: "Colophon"
label_accessibility: "Accessibility"
nav_security: "true"
# End of theme chrome.
---

## Threat model and boundaries

Agent skills and system prompts can steer coding agents into unsafe shell commands, secret exfiltration, or misleading claims even when the skill ships no executable code. AgtMLS defends three boundaries:

1. **Integrity**: Deterministic SHA-256 directory-tree digests catch silent modification, supply-chain tampering, and drift between `.agtmls/manifest.json` and disk.
2. **Static analysis**: 45+ deterministic rules from `agtmls-spec` flag prompt-injection overrides, piped remote execution, credential harvesting, and hidden bidirectional Unicode.
3. **Provenance**: Releases ship SHA256SUMS, SSH signatures (`ALLOWED_SIGNERS`), Sigstore SLSA build attestations, SPDX 2.3 and CycloneDX 1.7 SBOMs, and `harden-runner` egress blocking in CI.

## What `verify` and `audit` do not cover

Static analysis cannot prove runtime safety of arbitrary third-party tools, LLM model weights, or OS sandbox boundaries. Combine AgtMLS with least-privilege runtime sandboxing and code review.

## Verifying a release

```sh
gh attestation verify dist/agtmls-0.0.36-py3-none-any.whl --repo sebastienrousseau/agtmls
```

## Reporting a vulnerability

Report security issues privately through [GitHub Security Advisories](https://github.com/sebastienrousseau/agtmls/security/advisories). Do not open public issues for undisclosed vulnerabilities.

| Stage | Target window |
| --- | --- |
| Acknowledgement | Within 5 business days |
| Initial assessment and severity | Within 10 business days |
| Fix or mitigation for HIGH / CRITICAL | Within 30 days of assessment |
| Public advisory | With the release carrying the fix |

See [Privacy policy](/privacy/) and [Terms and licensing](/terms/) for governance details.
