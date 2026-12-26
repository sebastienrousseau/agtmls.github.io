---
title: "AgtMLS CLI Reference: Commands, Flags & MCP Tools"
description: "Complete reference for the agtmls CLI subcommands, export targets, lockfile verification, SARIF output, exit codes, and SEP-2640 MCP skill:// tools."
keywords: "agtmls cli, cli reference, sarif, mcp server, skill uri, exit codes, verify, audit"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "docs"
order: 4
permalink: "https://agtmls.com/documentation/"
url: "https://agtmls.com/documentation/"
robots: "index, follow"
subtitle: "Every core subcommand, output format, exit code, and MCP surface."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Docs"
headline: "AgtMLS CLI Reference: Commands, Flags & MCP Tools"
lead: "Every core subcommand, output format, exit code, and MCP surface."
crumb_label: "AgtMLS CLI Reference: Commands, Flags & MCP Tools"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/documentation.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20documentation.md"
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
nav_docs: "true"
nav_reference: "true"
# End of theme chrome.
---

## Core subcommands

| Command | Purpose |
| --- | --- |
| `agtmls list` | List available skills, bundles, tags, and supported agents |
| `agtmls search <query>` | Rank skills by intent match and capability metadata |
| `agtmls show <skill>` | Print metadata, safety policy, and SHA-256 digest of a skill |
| `agtmls stats` | Summarize registry version, skill count, quality score, and eval coverage |
| `agtmls install` | Install skills or profiles and record pinned digests in `.agtmls/manifest.json` |
| `agtmls verify` | Recompute SHA-256 digests and fail on drift, tampering, or missing files |
| `agtmls audit` | Run 45+ static security rules across skills or `--discovered` workspace paths |
| `agtmls doctor` | Run environment, lockfile, policy, and agent-root health diagnostics |
| `agtmls export` | Export skills to Claude Code, Codex, Aider, Antigravity, or OCI 1.1 layouts |
| `agtmls serve-mcp` | Serve verified registry resources and SEP-2640 `skill://` URIs over stdio MCP |

## Machine-readable output and CI integration

- Pass `--json` to `audit`, `verify`, `doctor`, `list`, and `stats` for deterministic JSON output.
- Pass `--format sarif` to `agtmls audit` to upload findings directly to GitHub Code Scanning.
- Use [`agtmls-action`](https://github.com/sebastienrousseau/agtmls-action) in GitHub Actions to gate pull requests automatically.

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Success: all checks, audits, or installations passed with zero errors |
| `1` | Policy or integrity failure: drift detected, rule violation, or verification mismatch |
| `2` | Usage or configuration error: invalid arguments, unreadable path, or invalid schema |

## SEP-2640 `skill://` MCP server

Both `agtmls serve-mcp` (Python) and [`agtmls-mcp`](https://github.com/sebastienrousseau/agtmls-mcp) (Rust) expose verified skills as MCP resources using canonical `skill://<name>` URIs, allowing compatible runtimes to fetch audited instructions without unverified filesystem scraping.

See [Architecture](/architecture/) for the five-layer design and [Security model](/security/) for rule boundaries.
