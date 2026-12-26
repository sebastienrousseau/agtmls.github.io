---
title: "AgtMLS Migration Guide: Adopting Verified Skills"
description: "Step-by-step migration guide for moving existing Claude Code, Codex, Aider, or Antigravity skills into digest-pinned AgtMLS lockfiles."
keywords: "agtmls migration, adopt agtmls, lockfile migration, claude code skills, codex skills"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "docs"
order: 9
permalink: "https://agtmls.com/migration/"
url: "https://agtmls.com/migration/"
robots: "index, follow"
subtitle: "Move existing agent skills and prompts under lockfile verification without disruption."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Docs"
headline: "AgtMLS Migration Guide: Adopting Verified Skills"
lead: "Move existing agent skills and prompts under lockfile verification without disruption."
crumb_label: "AgtMLS Migration Guide: Adopting Verified Skills"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/migration.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20migration.md"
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

## 1. Inventory unmanaged skills first

Start by discovering every skill directory already sitting in `.claude/skills/`, `.codex/skills/`, or custom folders:

```sh
agtmls audit --discovered . --format json
```

Resolve any HIGH or CRITICAL static findings before pinning.

## 2. Create a reproducible lockfile

Install your approved baseline profile or selected skills into `.agtmls/manifest.json`:

```sh
agtmls install --profile engineering --agent claude --agent codex
```

Commit `.agtmls/manifest.json` alongside your repository code so every developer and CI runner resolves the exact same SHA-256 tree digests.

## 3. Enforce verification in CI

Add `agtmls verify --strict` and `agtmls audit --discovered .` (or [`agtmls-action@v0`](https://github.com/sebastienrousseau/agtmls-action)) as a required pull request check. Any unreviewed edit to a skill file fails CI immediately.

## 4. Upgrade safely with atomic snapshots

When bumping to a new registry release, `agtmls upgrade` snapshots the current workspace before writing files and rolls back cleanly if any digest or policy check fails.

Review the [CLI reference](/documentation/) or [Security model](/security/) for strict policy configuration.
