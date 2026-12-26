---
title: "AgtMLS Changelog: Lockstep v0.0.36 Release Notes"
description: "Release history and highlights for AgtMLS v0.0.36, including lockstep polyglot releases, SEP-2640 skill:// MCP support, OCI 1.1 export, and eval results."
keywords: "agtmls changelog, v0.0.36, release notes, semver, mcp, oci"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "product"
order: 12
permalink: "https://agtmls.com/changelog/"
url: "https://agtmls.com/changelog/"
robots: "index, follow"
subtitle: "Strict 0.0.x lockstep release notes across the eight-repository family."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Product"
headline: "AgtMLS Changelog: Lockstep v0.0.36 Release Notes"
lead: "Strict 0.0.x lockstep release notes across the eight-repository family."
crumb_label: "AgtMLS Changelog: Lockstep v0.0.36 Release Notes"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/changelog.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20changelog.md"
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
# End of theme chrome.
---

## v0.0.36 (2026-12-26)

- **Lockstep family release**: Published signed `v0.0.36` across all 8 repositories (`agtmls`, `agtmls-spec`, `agtmls-core`, `agtmls-wasm`, `agtmls-lsp`, `agtmls-mcp`, `agtmls-action`, `agtmls-scorecard`) on PyPI, crates.io, npm, and GitHub Actions.
- **SEP-2640 `skill://` MCP interop**: Added canonical `skill://` resource URIs in both Python `agtmls serve-mcp` and Rust `agtmls-mcp`.
- **OCI 1.1 layout export & private registry verification**: Shipped deterministic `agtmls oci-export` with signature referrer manifests and `agtmls registry-verify` for `file://` and `https://` mirrors.
- **Offline Codex discovery CI**: Added SHA-256-verified offline `openai/codex` skill discovery under `harden-runner` egress blocking.
- **Live trigger evaluation**: Recorded `57/60` (`95.0%`) vs `24/60` (`40.0%`) baseline (`p = 0.0000`) with `30/30` stay-quiet precision.
- **Quality gates**: 82/82 gate checks passing, 100.0% statement and branch coverage across `core`, `unit`, and `all`, and 0 complexity offenders.

## v0.0.35 (2026-12-24)

- Added discovered unmanaged skill auditing (`agtmls audit --discovered`), CycloneDX 1.7 SBOM support, Homebrew formula, and Nix flake packaging.

View the complete commit and tag history on [GitHub Releases](https://github.com/sebastienrousseau/agtmls/releases).
