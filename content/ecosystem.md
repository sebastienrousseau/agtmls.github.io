---
title: "AgtMLS Ecosystem: Eight Lockstep Family Repositories"
description: "Overview of all eight lockstep v0.0.36 AgtMLS repositories across Python, Rust, WebAssembly, LSP, MCP, GitHub Actions, spec schemas, and scorecards."
keywords: "agtmls ecosystem, agtmls-core, agtmls-spec, agtmls-wasm, agtmls-mcp, agtmls-lsp, agtmls-action"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "ecosystem"
order: 6
permalink: "https://agtmls.com/ecosystem/"
url: "https://agtmls.com/ecosystem/"
robots: "index, follow"
subtitle: "Eight repositories shipping in lockstep at v0.0.36 against shared conformance vectors."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Ecosystem"
headline: "AgtMLS Ecosystem: Eight Lockstep Family Repositories"
lead: "Eight repositories shipping in lockstep at v0.0.36 against shared conformance vectors."
crumb_label: "AgtMLS Ecosystem: Eight Lockstep Family Repositories"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/ecosystem.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20ecosystem.md"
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
nav_extra_current: "true"
# End of theme chrome.
---

## Polyglot family architecture

All eight repositories in the AgtMLS family release together on the strict `0.0.x` SemVer line (`v0.0.36`), dual-licensed under Apache-2.0 OR MIT, with signed tags and `harden-runner` egress blocking in CI.

<figure>
  <img src="https://cloudcdn.pro/agtmls/v1/images/ecosystem-architecture-v1.svg" alt="AgtMLS Eight-Repository Lockstep Ecosystem" width="1600" height="989" loading="lazy" decoding="async" />
  <figcaption>The eight lockstep repositories sharing agtmls-spec schemas and rules.</figcaption>
</figure>

## Family repositories

| Repository | Language / Package | Role |
| --- | --- | --- |
| [`agtmls`](https://github.com/sebastienrousseau/agtmls) | Python (`agtmls` on PyPI) | Canonical skill registry, stdlib-only CLI, behavioral/trigger evals, and 82-check gate |
| [`agtmls-spec`](https://github.com/sebastienrousseau/agtmls-spec) | JSON Schema / Test Vectors | Authoritative rules (`rules.json`), digest specification, and cross-language conformance vectors |
| [`agtmls-core`](https://github.com/sebastienrousseau/agtmls-core) | Rust (`agtmls-core`, `agtmls-cli`) | High-speed Rust verification library and native CLI binary |
| [`agtmls-wasm`](https://github.com/sebastienrousseau/agtmls-wasm) | Rust / WASM (`@sebastienrousseau/agtmls-wasm`) | WebAssembly audit and digest engine for Node.js, Deno, and browsers |
| [`agtmls-lsp`](https://github.com/sebastienrousseau/agtmls-lsp) | Rust (`agtmls-lsp`) | Language Server Protocol diagnostics for `SKILL.md` in VS Code, Neovim, and Zed |
| [`agtmls-mcp`](https://github.com/sebastienrousseau/agtmls-mcp) | Rust (`agtmls-mcp`) | Native MCP server exposing verified skills via SEP-2640 `skill://` URIs |
| [`agtmls-action`](https://github.com/sebastienrousseau/agtmls-action) | GitHub Action (`v0.0.36` / `v0`) | Drop-in CI workflow action for auditing and verifying skills with SARIF upload |
| [`agtmls-scorecard`](https://github.com/sebastienrousseau/agtmls-scorecard) | Python (`agtmls-scorecard`) | Automated quality and compliance scorer for agent skill registries |

Compare AgtMLS against alternatives in [Comparison](/comparison/) or see [Packaging](/packaging/) for installation options.
