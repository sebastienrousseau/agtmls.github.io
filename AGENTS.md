<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# AGENTS.md

This repository builds and deploys `https://agtmls.com/` using `ssg` (`0.0.77`) and the `opensource` theme from `sebastienrousseau/ssg-themes.github.io`.

## Rules

- Comply with `~/Code/AGENTS.md` and `~/Code/WEBSITE-STANDARD.md`.
- Do not hand-edit `_layouts/`: change `sebastienrousseau/ssg-themes.github.io` (`themes/opensource`), run `make theme-sync`, and bump `THEME_SHA` in `.github/workflows/quality-gate.yml`.
- Edit site-wide chrome in `chrome/chrome.toml` and run `python3 scripts/sync-chrome.py`.
- Add no third-party dependencies; all scripts in `scripts/` stay Python stdlib-only.
- Before claiming done, run `make build` and verify 0 errors from `ssg audit`, `check-seo.py`, `wcag-static-audit.py`, and `check-perf-budget.py`.
- Preserve dual licensing (`Apache-2.0 OR MIT`) and avoid em dashes (`U+2014`).
