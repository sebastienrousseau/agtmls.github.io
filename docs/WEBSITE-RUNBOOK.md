<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# AgtMLS Website Runbook

Domain: agtmls.com · Repository: sebastienrousseau/agtmls.github.io · Worker: agtmls
Last verified: 2026-12-26

## 1. Hosting and deploy
- [x] Workers named by product and type
  (2026-12-29: `agtmls` is now `agtmls-site` and `agtmls-preview` is now
  `agtmls-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview (`agtmls-preview`) and `env.production` (`agtmls`), route `agtmls.com/*`
- [x] `not_found_handling: "404-page"`; `html_handling: "auto-trailing-slash"`; `worker/notFound.js` for `/404`
- [x] Deploy workflow: preview on `feat/**`, production from `main`, dry-run on pull requests
- [ ] Deploy token (`CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`) stored as repository secrets
- [x] GitHub Pages off in `sebastienrousseau/agtmls.github.io`; GitHub holds the source only

## 2. Cloudflare zone
- [ ] Replace existing 302 redirect on `agtmls.com` with Workers route `agtmls.com/*`
- [ ] DNSSEC, SPF `-all`, DMARC `p=reject`, null MX, CAA, HSTS preload, Single Redirects, CSP, WAF, Compression, Speed Brain

## 3. Build
- [x] `ssg` 0.0.77 pinned in `mise.toml` and SHA-256-verified in CI
- [x] Post-build scripts idempotent (`make build`); drops unpublished outputs (`news-sitemap.xml`, nested copies, `/404/`)
- [x] No development host (`127.0.0.1`, `localhost`) in built output

## 4. Pages and SEO
- [x] Canonical, `og:url`, sitemap, and internal links use `/x/` (zero `index.html` links)
- [x] Unique titles (`30..60` chars) and unique descriptions (`110..160` chars)
- [x] One `<h1>` per page
- [x] `noindex, follow` on `404.html`; omitted from `sitemap.xml`
- [x] Valid Schema.org JSON-LD (`WebSite`, `Organization`, `SoftwareSourceCode`, `Article`, `BreadcrumbList`, `FAQPage`)
- [x] `llms.txt` and `agents.txt`
- [x] Every indexable page has at least 2 dofollow incoming internal links
- [x] Images carry `alt`, `width`, and `height`; social cards configured via `cloudcdn.pro`

## 5. Search consoles
- [ ] Google Search Console verified; `https://agtmls.com/sitemap.xml` submitted
- [ ] Bing Webmaster Tools verified; IndexNow automated on deploy
- [ ] Ahrefs Webmaster Tools verified; Site Audit run

## 6. Release
- [ ] Initial `main` deploy + Cloudflare secrets + zone cutover verified

## 7. Verification (live domain, after deploy)
- [ ] Every check in `WEBSITE-STANDARD.md` section 7 passes on `https://agtmls.com/`

## Log
- 2026-12-26: Initial repository scaffolded with `ssg` 0.0.77 and `themes/opensource` (`9fdf79d8`).
