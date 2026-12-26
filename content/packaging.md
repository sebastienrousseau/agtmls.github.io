---
title: "AgtMLS Packaging: PyPI, mise, Homebrew, Nix & OCI"
description: "Install AgtMLS v0.0.36 across PyPI, uvx, mise, Homebrew, Nix flakes, OCI 1.1 container layouts, and private air-gapped registry mirrors."
keywords: "agtmls packaging, pypi, uvx, mise, homebrew, nix flake, oci layout, air-gapped"
author: "Sebastien Rousseau"
date: "2026-12-26"
layout: "page"
language: "en-GB"
schema: "page"
category: "docs"
order: 8
permalink: "https://agtmls.com/packaging/"
url: "https://agtmls.com/packaging/"
robots: "index, follow"
subtitle: "Every supported package manager, native binary, and offline distribution format."

# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there.
eyebrow: "Docs"
headline: "AgtMLS Packaging: PyPI, mise, Homebrew, Nix & OCI"
lead: "Every supported package manager, native binary, and offline distribution format."
crumb_label: "AgtMLS Packaging: PyPI, mise, Homebrew, Nix & OCI"
edit_url: "https://github.com/sebastienrousseau/agtmls.github.io/edit/main/content/packaging.md"
issue_url: "https://github.com/sebastienrousseau/agtmls.github.io/issues/new?title=Docs%3A%20packaging.md"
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

## Python CLI (zero dependencies)

```sh
# Ephemeral execution with uvx
uvx agtmls stats

# Version-pinned global install with mise
mise use -g pipx:agtmls@0.0.36

# Standard pip install
python3 -m pip install agtmls==0.0.36
```

## Homebrew and Nix

AgtMLS ships a Homebrew formula (`pkg/homebrew/agtmls.rb`) and a Nix flake (`pkg/nix/flake.nix`) directly in the canonical repository:

```sh
# Run directly with Nix flakes
nix run github:sebastienrousseau/agtmls -- --version
```

## Rust CLI, WASM, LSP, and MCP

```sh
# Native Rust CLI
cargo install agtmls-cli --version 0.0.36

# Rust LSP and MCP servers
cargo install agtmls-lsp --version 0.0.36
cargo install agtmls-mcp --version 0.0.36

# WebAssembly module for Node.js / Deno / browsers
npm install @sebastienrousseau/agtmls-wasm@0.0.36
```

## Offline mirrors and OCI 1.1 layouts

Export a deterministic OCI 1.1 layout (including signature referrer manifests) for internal container registries and verify local `file://` or private `https://` mirrors:

```sh
agtmls oci-export --out-dir dist/oci
agtmls oci-export --out-dir dist/oci --verify
agtmls registry-verify --registry file:///opt/agtmls-mirror
```

See [Security model](/security/) to verify SHA256SUMS, SSH signatures, and Sigstore SLSA attestations.
