---
title: "Contributing to AgtMLS: Quality Gates & Standards"
description: "Contribute skills, conformance tests, or polyglot improvements to AgtMLS while meeting the 82-check gate, 100% coverage floor, and zero-dependency rules."
keywords: "contribute agtmls, open source, pull requests, testing, coverage, complexity"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "community"
order: 13
permalink: "https://agtmls.com/contribute/"
url: "https://agtmls.com/contribute/"
robots: "index, follow"
subtitle: "How to propose skills, run the 82-check gate, and submit signed pull requests."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Community"
headline: "Contributing to AgtMLS: Quality Gates & Standards"
lead: "How to propose skills, run the 82-check gate, and submit signed pull requests."
crumb_label: "Contributing to AgtMLS: Quality Gates & Standards"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/contribute.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20contribute.md"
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
nav_community: "true"
# End of theme chrome.
---

## Core invariants

Every pull request in `sebastienrousseau/agtmls` and its seven sibling repositories must preserve:

1. **Zero third-party runtime dependencies**: Python runtime code in `src/` and `scripts/` remains stdlib-only.
2. **Strict `0.0.x` SemVer sequencing**: Never hand-edit version strings; releases increment strictly by `0.0.1` via `scripts/bump-version.py`.
3. **Never hand-edit generated artifacts**: Regenerate `index.json`, `CATALOG.md`, `mcp-resources.json`, `SBOM*.json`, `provenance.json`, manpage, and completions with `--write`.
4. **Dual licensing**: Every file declares `SPDX-License-Identifier: Apache-2.0 OR MIT` or is covered by `REUSE.toml`.
5. **Complexity and coverage ceilings**: Every Python function meets cyclomatic `<= 10`, cognitive `<= 15`, Halstead difficulty `<= 30`, and `<= 60` lines (`scripts/check-complexity.py`), with `100.0%` coverage across `core`, `unit`, and `all`.

## Running the local gate

```sh
python3 scripts/run-all-checks.py
python3 scripts/check-complexity.py
python3 scripts/run-coverage.py --scope all
```

## Opening a pull request

Sign and sign off your commits (`git commit -S -s`), use Conventional Commit subjects of 50 characters or fewer, and open a pull request on [GitHub](https://github.com/sebastienrousseau/agtmls/pulls).

Need help? Visit [Contact](/contact/) or check the [FAQ](/faqs/).
