---
title: "AgtMLS Features: Digests, Static Audits & Exports"
description: "Explore AgtMLS capabilities: deterministic SHA-256 skill digests, 45+ static security rules, lockfile pinning, multi-agent exports, and zero dependencies."
keywords: "agtmls features, content addressed skills, static security audit, lockfile, mcp, multi-agent export"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "product"
order: 2
permalink: "https://agtmls.com/features/"
url: "https://agtmls.com/features/"
robots: "index, follow"
subtitle: "Cryptographic integrity and deterministic static analysis for every agent skill."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Product"
headline: "AgtMLS Features: Digests, Static Audits & Exports"
lead: "Cryptographic integrity and deterministic static analysis for every agent skill."
crumb_label: "AgtMLS Features: Digests, Static Audits & Exports"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/features.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20features.md"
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
nav_features: "true"
# End of theme chrome.
---

## Content-addressed skill digests

Every skill directory is hashed deterministically over its sorted relative file paths and UTF-8 bytes to produce a canonical `sha256:` tree digest. The same algorithm is implemented and cross-checked in Python (`agtmls`), Rust (`agtmls-core`), and WebAssembly (`agtmls-wasm`) using shared test vectors from `agtmls-spec`.

- Tampering with a single character in `SKILL.md` or a helper script changes the digest immediately.
- `agtmls verify` checks installed files against `.agtmls/manifest.json` completely offline.
- Lockfile upgrades are atomic with automatic snapshot rollback on failure.

## Deterministic static security analysis

Before any skill is activated, AgtMLS evaluates its instructions and bundled scripts against 45+ static security rules synced from `agtmls-spec`:

- Prompt injection and system-instruction override phrases
- Unsafe shell piping (`curl | sh`, encoded execution, destructive commands)
- Secret and credential exfiltration patterns
- Hidden bidirectional Unicode and zero-width characters
- Unpinned remote downloads and disallowed network access

Run `agtmls audit --discovered .` to detect unmanaged skills already present in a workspace and emit SARIF for GitHub Code Scanning.

## Zero-dependency runtime and polyglot parity

The Python CLI uses the Python standard library exclusively (`dependencies = []` in `pyproject.toml`). Teams that prefer native binaries, IDE diagnostics, or browser evaluation can adopt the matching Rust CLI, LSP server, MCP server, or WebAssembly package in the [AgtMLS ecosystem](/ecosystem/).

## Multi-agent installation and export

Install curated engineering profiles or individual skills into:

- Claude Code (`.claude/skills/`)
- OpenAI Codex (`.codex/skills/`)
- Aider (`.aider.conf.yml` and convention files)
- Google Antigravity and compatible MCP runtimes via SEP-2640 `skill://` URIs

Next: follow the [Getting started guide](/getting-started/) or review the [five-layer architecture](/architecture/).
