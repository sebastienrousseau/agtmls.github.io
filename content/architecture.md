---
title: "AgtMLS Architecture: Five-Layer Design & Data Flow"
description: "Explore the five-layer AgtMLS architecture, deterministic digest pipeline, static analysis core, and eight-repository conformance model."
keywords: "agtmls architecture, five layer architecture, data flow, deterministic digest, supply chain"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "architecture"
order: 5
permalink: "https://agtmls.com/architecture/"
url: "https://agtmls.com/architecture/"
robots: "index, follow"
subtitle: "How specifications, authored skills, verification, and polyglot runtimes connect."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Architecture"
headline: "AgtMLS Architecture: Five-Layer Design & Data Flow"
lead: "How specifications, authored skills, verification, and polyglot runtimes connect."
crumb_label: "AgtMLS Architecture: Five-Layer Design & Data Flow"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/architecture.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20architecture.md"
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

## Five-layer architecture

AgtMLS separates specification, authored skill content, deterministic verification, delivery surfaces, and runtime adapters into five distinct layers so every tool in the ecosystem enforces identical invariants.

<figure>
  <img src="https://cloudcdn.pro/agtmls/v1/images/layered-architecture-v1.svg" alt="AgtMLS Five-Layer Architecture: Specification and Conformance, Authored Registry Content, Verification and Security Core, CLI/MCP/Supply-Chain Surfaces, and Agent Runtimes and Polyglot Family Engines" width="1600" height="1534" loading="lazy" decoding="async" />
  <figcaption>Five-layer AgtMLS architecture from canonical schemas to polyglot runtimes.</figcaption>
</figure>

1. **Specification and conformance (`agtmls-spec`)**: Canonical JSON schemas, `rules.json`, and digest test vectors shared by all implementations.
2. **Authored registry content (`skills/`, `commands/`, `profiles.json`)**: Versioned skills with explicit safety policies, triggers, and behavioral evals.
3. **Verification and security core (`scripts/_lib/`, `agtmls-core`)**: Content-addressed SHA-256 directory hashing, 45+ static rules, lockfile drift checks, and complexity/coverage gates.
4. **Delivery and supply-chain surfaces**: Stdlib CLI, SEP-2640 MCP server, OCI 1.1 export, SPDX/CycloneDX SBOMs, SSH signatures, and Sigstore SLSA attestations.
5. **Agent runtimes and polyglot engines**: Native integration for Claude Code, Codex, Aider, Antigravity, Rust CLI, WASM, LSP, and GitHub Actions.

## Deterministic generation and verification flow

Every generated artifact (`index.json`, `CATALOG.md`, `mcp-resources.json`, `SBOM.spdx.json`, `SBOM.cyclonedx.json`, `provenance.json`) is derived from authored sources and checked for staleness in CI.

<figure>
  <img src="https://cloudcdn.pro/agtmls/v1/images/data-flow-v1.svg" alt="Deterministic Generation, Verification and Distribution Flow" width="1600" height="989" loading="lazy" decoding="async" />
  <figcaption>Deterministic artifact generation, verification gate, and signed distribution flow.</figcaption>
</figure>

## Engineering discipline pipeline

AgtMLS also bundles a curated pipeline of discipline skills covering task decomposition, test-driven implementation, root-cause diagnosis, pre-claim verification, prose hygiene, code review rigor, and session handoff.

<figure>
  <img src="https://cloudcdn.pro/agtmls/v1/images/discipline-pipeline-v1.svg" alt="Engineering Discipline Skills Pipeline" width="1600" height="989" loading="lazy" decoding="async" />
  <figcaption>Engineering discipline skills workflow bundled in the registry.</figcaption>
</figure>

Continue to [Ecosystem](/ecosystem/) or [Security model](/security/).
