<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# agtmls.github.io

Public documentation and product website for [AgtMLS](https://agtmls.com/) (`https://agtmls.com/`), compiled with [`ssg`](https://github.com/sebastienrousseau/static-site-generator) (`0.0.77`) using the [`opensource`](https://themes.static-site-generator.com/themes/opensource/) theme from [`ssg-themes.github.io`](https://github.com/sebastienrousseau/ssg-themes.github.io), and deployed via Cloudflare Workers static assets.

## Quick start

```console
mise install
make build
make serve
```

- `make build` syncs theme chrome (`scripts/sync-chrome.py`), compiles Markdown content with `ssg`, runs post-build SEO/JSON-LD/sitemap/llms/pruning passes, and runs `ssg audit`, `scripts/check-seo.py`, `scripts/wcag-static-audit.py`, and `scripts/check-perf-budget.py`.
- `make theme-sync THEME_DIR=../ssg-themes.github.io/themes/opensource` updates `_layouts/` from the pinned upstream theme commit.

## Repository layout

- `_layouts/`: Opensource theme layouts synced from `ssg-themes.github.io` (do not hand-edit; update upstream and run `make theme-sync`).
- `chrome/chrome.toml`: Single source of truth for site-wide brand, navigation, footer, and JSON-LD front matter.
- `content/`: Markdown pages compiled by `ssg`.
- `local-assets/`: `manifest.json`, `security.txt`, and IndexNow verification key.
- `scripts/`: Stdlib-only build, SEO enrichment, sitemap, `llms.txt`, pruning, and verification scripts.
- `worker/notFound.js` & `wrangler.jsonc`: Cloudflare Workers static-assets deployment (`agtmls-site-preview` and production `agtmls.com/*`).
- `docs/WEBSITE-RUNBOOK.md`: Per-site checklist per `WEBSITE-STANDARD.md`.

## License

Dual-licensed under [Apache-2.0](LICENSE-APACHE) OR [MIT](LICENSE-MIT).
