---
title: "AgtMLS FAQ: Installation, Security & Polyglot Tools"
description: "Answers to common questions about AgtMLS skill digests, zero-dependency design, supported agents, static security audits, and lockstep releases."
keywords: "agtmls faq, frequently asked questions, agent skills, mcp, claude code, codex, security"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "docs"
order: 11
permalink: "https://agtmls.com/faqs/"
url: "https://agtmls.com/faqs/"
robots: "index, follow"
subtitle: "Direct answers to technical questions about AgtMLS."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Docs"
headline: "AgtMLS FAQ: Installation, Security & Polyglot Tools"
lead: "Direct answers to technical questions about AgtMLS."
crumb_label: "AgtMLS FAQ: Installation, Security & Polyglot Tools"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/faqs.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20faqs.md"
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
nav_faqs: "true"
# End of theme chrome.
---

### 1. What is AgtMLS?

AgtMLS is a content-addressed registry and stdlib-only CLI for verifying, auditing, and installing agent skills, system prompts, commands, and subagents across Claude Code, OpenAI Codex, Aider, Google Antigravity, and compatible MCP runtimes.

### 2. Does AgtMLS send telemetry or require an account?

No. AgtMLS makes zero telemetry calls, requires no login or API key, and runs completely offline once installed.

### 3. Why does AgtMLS stay on the `0.0.x` version line?

AgtMLS follows a strict SemVer sequencing policy where every public release increments by `0.0.1` (`v0.0.35` -> `v0.0.36`) in lockstep across all eight family repositories, managed automatically by `scripts/bump-version.py`.

### 4. How accurate is skill routing and triggering?

In a live paired trigger evaluation against `claude-haiku-4-5-20251001` across 60 prompts, AgtMLS achieved 95.0% accuracy (`57/60`) compared to 40.0% (`24/60`) lexical baseline (`p = 0.0000`) with `30/30` stay-quiet precision.

### 5. Can I use AgtMLS in Rust, TypeScript, or GitHub Actions?

Yes. Install `agtmls-core` / `agtmls-cli` from crates.io, `@sebastienrousseau/agtmls-wasm` from npm, `agtmls-lsp` for IDE diagnostics, `agtmls-mcp` for SEP-2640 MCP resources, or `sebastienrousseau/agtmls-action@v0` in GitHub Actions. See the [Ecosystem overview](/ecosystem/).

### 6. How do I verify that my skills have not drifted?

Run `agtmls verify --strict` locally or in CI. It recomputes the SHA-256 directory digest of every installed skill and compares it against `.agtmls/manifest.json`.
