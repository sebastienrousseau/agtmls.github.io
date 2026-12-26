---
title: "About AgtMLS: Scope, Design Limits & Maintainer"
description: "Learn the design philosophy, strict scope boundaries, and engineering principles behind AgtMLS, maintained by Sebastien Rousseau."
keywords: "about agtmls, sebastien rousseau, scope, design principles, agent skills registry"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "community"
order: 14
permalink: "https://agtmls.com/about/"
url: "https://agtmls.com/about/"
robots: "index, follow"
subtitle: "Data first, simplicity first, surgical changes, and verifiable code."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Community"
headline: "About AgtMLS: Scope, Design Limits & Maintainer"
lead: "Data first, simplicity first, surgical changes, and verifiable code."
crumb_label: "About AgtMLS: Scope, Design Limits & Maintainer"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/about.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20about.md"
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

## Why AgtMLS exists

Coding agents increasingly rely on reusable skill files, system prompts, and subagent manifests. Without content-addressed digests and deterministic static audits, those files become an unverified supply chain inside every repository.

AgtMLS solves that narrow problem cleanly: hash every skill tree, audit it offline against transparent rules, pin exact versions in a lockfile, and export natively to the agent runtimes developers already use.

## Explicit non-goals

- Not an LLM execution runtime, proxy, or workflow orchestrator
- Not a hosted SaaS marketplace requiring accounts or telemetry
- Not a substitute for OS-level sandboxing or human code review

## Maintainer

AgtMLS is created and maintained by [Sebastien Rousseau](https://sebastienrousseau.com/) as part of an open-source portfolio adhering to strict supply-chain, security, and accessibility standards.

Explore the [Architecture](/architecture/) or [Ecosystem](/ecosystem/) to see how all eight repositories fit together.
