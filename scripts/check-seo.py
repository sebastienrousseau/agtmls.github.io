#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Validate SEO, JSON-LD, internal link graph, sitemap, and 404 invariants."""

from __future__ import annotations

import html as html_lib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

CANONICAL = re.compile(r'<link rel="canonical" href="([^"]*)"')
OG_URL = re.compile(r'<meta property="og:url" content="([^"]*)"')
OG_IMAGE = re.compile(r'<meta property="og:image" content="([^"]+)"')
TITLE_RE = re.compile(r"<title>([^<]+)</title>", re.I)
DESC_RE = re.compile(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', re.I)
INDEX_LINK = re.compile(r'href="(?:/|https://agtmls\.com/)[^"]*index\.html"')
LOC = re.compile(r"<loc>([^<]+)</loc>")
JSONLD = re.compile(r'<script[^>]+type="application/ld\+json"[^>]*>([\s\S]*?)</script>', re.I)
ANCHOR_HREF = re.compile(r'<a\b[^>]*href="([^"]+)"', re.I)
BAD_SOURCE_CODE_PROPS = (
    "downloadUrl",
    "softwareHelp",
    "applicationCategory",
    "operatingSystem",
    "offers",
    "softwareRequirements",
)


def page_url(base: str, out: Path, page: Path) -> str:
    rel = page.parent.relative_to(out).as_posix()
    return f"{base}/" if rel == "." else f"{base}/{rel}/"


def built(base: str, out: Path, url: str) -> bool:
    if not url.startswith(base + "/"):
        return False
    return (out / url[len(base) + 1 :] / "index.html").is_file()


def _jsonld_errors(text: str, seg: str) -> list[str]:
    errors: list[str] = []
    found_types: set[str] = set()
    for raw in JSONLD.findall(text):
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"invalid JSON-LD: {exc}")
            continue
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
        for node in nodes:
            if not isinstance(node, dict):
                continue
            ntype = str(node.get("@type", ""))
            found_types.add(ntype)
            if ntype == "SoftwareSourceCode":
                for prop in BAD_SOURCE_CODE_PROPS:
                    if prop in node:
                        errors.append(f"SoftwareSourceCode has invalid property {prop!r}")
    if "Organization" not in found_types:
        errors.append("missing Organization JSON-LD")
    if seg not in (".", "faqs") and "Article" not in found_types:
        errors.append("missing Article JSON-LD")
    return errors


def page_errors(
    base: str, out: Path, page: Path, seen_titles: set[str], seen_descs: set[str]
) -> list[str]:
    text = page.read_text(encoding="utf-8", errors="ignore")
    seg = page.parent.relative_to(out).as_posix()
    want = page_url(base, out, page)
    errors = _jsonld_errors(text, seg)
    tm = TITLE_RE.search(text)
    if not tm:
        errors.append("missing <title>")
    else:
        t = html_lib.unescape(tm.group(1)).strip()
        if not (30 <= len(t) <= 60):
            errors.append(f"title length {len(t)} outside 30..60 ({t!r})")
        if t in seen_titles:
            errors.append(f"duplicate title {t!r}")
        seen_titles.add(t)
    dm = DESC_RE.search(text)
    if not dm:
        errors.append("missing meta description")
    else:
        d = html_lib.unescape(dm.group(1)).strip()
        if not (110 <= len(d) <= 160):
            errors.append(f"meta description length {len(d)} outside 110..160")
        if d in seen_descs:
            errors.append("duplicate meta description")
        seen_descs.add(d)
    canon = CANONICAL.search(text)
    if not canon or canon.group(1) != want:
        errors.append(f"canonical {canon.group(1) if canon else None!r}, want {want!r}")
    og = OG_URL.search(text)
    if not og or og.group(1) != want:
        errors.append(f"og:url {og.group(1) if og else None!r}, want {want!r}")
    if not OG_IMAGE.search(text):
        errors.append("missing og:image")
    if INDEX_LINK.search(text):
        errors.append("internal link to index.html")
    return errors


def _inlink_errors(base: str, out: Path) -> list[str]:
    pages: dict[str, tuple[str, bool]] = {}
    for page in sorted(out.rglob("index.html")):
        if page.parent.name == "_csp":
            continue
        rel = page.parent.relative_to(out).as_posix()
        path = "/" if rel == "." else f"/{rel}/"
        text = page.read_text(encoding="utf-8", errors="ignore")
        pages[path] = (text, "noindex" in text[:4000].lower())
    inlinks: dict[str, set[str]] = defaultdict(set)
    for src, (text, is_noindex) in pages.items():
        if is_noindex:
            continue
        for href in ANCHOR_HREF.findall(text):
            target = href.removeprefix(base).split("#", 1)[0].split("?", 1)[0]
            if target in pages and target != src:
                inlinks[target].add(src)
    return [
        f"{path}: only {len(inlinks[path])} indexable incoming internal link(s)"
        for path, (_, is_noindex) in sorted(pages.items())
        if not is_noindex and len(inlinks[path]) < 2
    ]


def site_errors(base: str, out: Path) -> list[str]:
    errors: list[str] = []
    seen_titles: set[str] = set()
    seen_descs: set[str] = set()
    for page in sorted(out.rglob("index.html")):
        if page.parent.name == "_csp":
            continue
        rel = page.relative_to(out).as_posix()
        errors += [f"{rel}: {e}" for e in page_errors(base, out, page, seen_titles, seen_descs)]
    errors += _inlink_errors(base, out)
    sitemap = (out / "sitemap.xml").read_text(encoding="utf-8")
    errors += [f"sitemap.xml: {u} is not a built page" for u in LOC.findall(sitemap) if not built(base, out, u)]
    if 'content="noindex' not in (out / "404.html").read_text(encoding="utf-8"):
        errors.append("404.html: not noindex")
    return errors


def main(argv: list[str]) -> int:
    out = Path(argv[1] if len(argv) > 1 else "public")
    base = (argv[2] if len(argv) > 2 else "https://agtmls.com").rstrip("/")
    errors = site_errors(base, out)
    for e in errors:
        print(e, file=sys.stderr)
    pages = sum(1 for _ in out.rglob("index.html"))
    print(f"check-seo: {pages} pages, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
