---
title: "Getting Started with AgtMLS in Five Commands"
description: "Install AgtMLS v0.0.36 via uvx, mise, pip, Homebrew, or Nix, audit your workspace, and pin verified agent skills into your lockfile in minutes."
keywords: "agtmls install, getting started, uvx agtmls, mise, lockfile, agent skills setup"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "docs"
order: 3
permalink: "https://agtmls.com/getting-started/"
url: "https://agtmls.com/getting-started/"
robots: "index, follow"
subtitle: "From zero installed to a digest-verified agent workspace in five commands."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Docs"
headline: "Getting Started with AgtMLS in Five Commands"
lead: "From zero installed to a digest-verified agent workspace in five commands."
crumb_label: "Getting Started with AgtMLS in Five Commands"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/getting-started.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20getting-started.md"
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
# End of theme chrome.
---

## 1. Install AgtMLS

Choose the method that matches your environment (see [Packaging and distribution](/packaging/) for offline mirrors and OCI layouts):

```sh
# Instant zero-dependency run via uvx
uvx agtmls --version

# Persistent tool install via mise
mise use -g pipx:agtmls@0.0.36

# Standard Python install
python3 -m pip install agtmls==0.0.36
```

## 2. Inspect the registry

View bundled skills, quality scores, safety policies, and routing coverage:

```sh
agtmls stats
agtmls list
```

## 3. Audit unmanaged skills in your repository

Before installing anything new, scan existing agent instructions in your repository for hidden or risky skills:

```sh
agtmls audit --discovered .
```

## 4. Install a verified profile

Pin a curated set of skills into `.agtmls/manifest.json` and install them for your target agent runtime:

```sh
agtmls install --profile engineering --agent claude
```

## 5. Verify integrity offline and in CI

Verify that every installed file still matches its pinned SHA-256 digest:

```sh
agtmls verify --strict
agtmls doctor
```

Continue to the [CLI & MCP reference](/documentation/) or read the [Migration guide](/migration/) if you are adopting AgtMLS in an existing repository.
