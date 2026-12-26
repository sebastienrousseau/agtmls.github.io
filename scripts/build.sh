#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
# agtmls.com build pipeline. Produces a ready-to-serve public/ tree.
set -euo pipefail

DOCS_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$DOCS_ROOT"

echo "==> Cleaning public/"
rm -rf public

echo "==> Checking theme chrome front matter is current"
python3 scripts/sync-chrome.py --check

echo "==> Running ssg build"
BUILD_LOG="${BUILD_LOG:-/tmp/agtmls-site-build.log}"
ssg build -f ssg.toml > "$BUILD_LOG" 2>&1
grep -E "Site built|failed" "$BUILD_LOG" | tail -3 || true

echo "==> Stripping data-ssg-livereload injections"
find public -name "*.html" -exec perl -i -0pe 's|<script data-ssg-livereload>.*?</script>||gs' {} \;

echo "==> Installing manifest and IndexNow key"
cp local-assets/manifest.json public/manifest.json
cp local-assets/a9f3c1e7b4d2805f6e2a1c9d7b4e8f30.txt public/a9f3c1e7b4d2805f6e2a1c9d7b4e8f30.txt

echo "==> Enriching HTML: JSON-LD (Organization, Article, FAQPage), freshness, pagers"
python3 scripts/enrich-html.py

echo "==> Emitting sitemap.xml and robots.txt"
python3 scripts/emit-sitemap.py

echo "==> Emitting llms.txt and agents.txt"
python3 scripts/emit-llms-txt.py public

echo "==> Pruning unpublished outputs; 404.html; security.txt"
python3 scripts/prune-output.py public

echo "==> Build complete"
find public -name "index.html" | wc -l | xargs -I{} echo "  pages: {}"
du -sh public | awk '{print "  size:  "$1}'
