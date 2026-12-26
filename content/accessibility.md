---
title: "AgtMLS Accessibility Statement: WCAG 2.2 AAA Design"
description: "Accessibility statement for agtmls.com detailing WCAG 2.2 AAA contrast tokens, keyboard navigation, semantic landmarks, and zero-JS fallbacks."
keywords: "agtmls accessibility, wcag 2.2 aaa, keyboard navigation, screen reader, semantic html"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "governance"
order: 18
permalink: "https://agtmls.com/accessibility/"
url: "https://agtmls.com/accessibility/"
robots: "index, follow"
subtitle: "Built for keyboard users, screen readers, and WCAG 2.2 AAA contrast in light and dark modes."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Governance"
headline: "AgtMLS Accessibility Statement: WCAG 2.2 AAA Design"
lead: "Built for keyboard users, screen readers, and WCAG 2.2 AAA contrast in light and dark modes."
crumb_label: "AgtMLS Accessibility Statement: WCAG 2.2 AAA Design"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/accessibility.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20accessibility.md"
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

## Conformance approach

`agtmls.com` uses the [`opensource`](https://themes.static-site-generator.com/themes/opensource/) theme from `ssg-themes.github.io`, designed and audited for WCAG 2.2 accessibility:

- **Contrast**: Light and dark colour tokens are gated at WCAG AAA contrast ratios.
- **Keyboard navigation**: Skip-to-main-content links, visible focus rings, and native `<details>` disclosures work without a pointing device.
- **No-JavaScript resilience**: All content, navigation, code blocks, and diagrams remain fully readable with JavaScript disabled.
- **Semantic structure**: Single `<h1>` per page, ordered heading levels, ARIA landmarks, breadcrumb trails, and explicit image dimensions and `alt` descriptions.
- **Automated CI checks**: Every pull request runs `ssg audit` WCAG checks and `scripts/wcag-static-audit.py`.

## Feedback

If you encounter any accessibility barrier on `agtmls.com`, please report it via [Contact](/contact/) or [GitHub Issues](https://github.com/sebastienrousseau/agtmls.github.io/issues).
