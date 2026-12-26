#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Emit canonical sitemap.xml and robots.txt for https://agtmls.com."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "public"
BASE = "https://agtmls.com"


def main() -> None:
    lastmod = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    urls: list[str] = []
    for p in ROOT.rglob("index.html"):
        seg = p.relative_to(ROOT).parent.as_posix()
        if "_csp" in seg or seg == "404" or seg.endswith("/404"):
            continue
        urls.append(f"{BASE}/" if seg == "." else f"{BASE}/{seg}/")
    urls = sorted(set(urls))

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for url in urls:
        lines.append("  <url>")
        lines.append(f"    <loc>{url}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")

    sitemap = ROOT / "sitemap.xml"
    sitemap.write_text("\n".join(lines) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n",
        encoding="utf-8",
    )
    print(f"    sitemap:  {len(urls)} URLs, {sitemap.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
