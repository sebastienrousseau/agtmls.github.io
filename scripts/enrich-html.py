#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Post-build SEO, JSON-LD, freshness, pager, and provenance enrichment."""

from __future__ import annotations

import hashlib
import html as html_lib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "public"
BASE = "https://agtmls.com"
OG_IMAGE = "https://cloudcdn.pro/agtmls/v1/logos/agtmls.png"
AHREFS_VERIFICATION = "0a998a11411ebabe6b35b8eee67471f9232bdd87b270e18000ed67d3b52befe6"
NOW_UTC = datetime.now(timezone.utc)
MODIFIED_DATE = NOW_UTC.strftime("%Y-%m-%d")
MODIFIED_ISO = NOW_UTC.strftime("%Y-%m-%dT%H:%M:%SZ")

INDEX_HREF = re.compile(r'href="(/(?:[^"]*/)?)index\.html"')
TITLE_RE = re.compile(r"<title>([\s\S]*?)</title>", re.IGNORECASE)
JSONLD_RE = re.compile(
    r'(<script\s+type="application/ld\+json"[^>]*>)([\s\S]*?)(</script>)',
    re.IGNORECASE,
)
FAQ_ITEM_RE = re.compile(
    r'<details\s+class="faq-item"[^>]*>\s*<summary[^>]*>([\s\S]*?)</summary>\s*<div\s+class="faq-answer"[^>]*>([\s\S]*?)</div>\s*</details>',
    re.IGNORECASE,
)
FAQ_H3_RE = re.compile(
    r"<h3[^>]*>([\s\S]*?)</h3>([\s\S]*?)(?=<h[23]\b|</article>|</main>|<footer|$)",
    re.IGNORECASE,
)
TAG_STRIP_RE = re.compile(r"<[^>]+>")


def clean_text(fragment: str) -> str:
    return re.sub(r"\s+", " ", html_lib.unescape(TAG_STRIP_RE.sub(" ", fragment))).strip()


def inject_meta(html: str, key: str, content: str) -> str:
    attr = "property" if key.startswith(("og:", "article:")) else "name"
    pat = re.compile(
        rf'<meta[^>]+(?:property|name)="{re.escape(key)}"[^>]*content="[^"]*"[^>]*/?>',
        re.IGNORECASE,
    )
    tag = f'<meta {attr}="{key}" content="{html_lib.escape(content, quote=True)}"/>'
    if pat.search(html):
        return pat.sub(tag, html, 1)
    return html.replace("</head>", tag + "</head>", 1)


def ensure_meta(html: str, key: str, content: str) -> str:
    if re.search(rf'(?:property|name)="{re.escape(key)}"', html, re.IGNORECASE):
        return html
    attr = "property" if key.startswith(("og:", "article:")) else "name"
    return html.replace(
        "</head>",
        f'<meta {attr}="{key}" content="{html_lib.escape(content, quote=True)}"/></head>',
        1,
    )


def build_organization_node() -> dict[str, object]:
    return {
        "@type": "Organization",
        "@id": f"{BASE}/#organization",
        "name": "AgtMLS",
        "url": f"{BASE}/",
        "logo": {
            "@type": "ImageObject",
            "url": OG_IMAGE,
            "width": 512,
            "height": 512,
        },
        "sameAs": [
            "https://github.com/sebastienrousseau/agtmls",
            "https://sebastienrousseau.com",
        ],
    }


def transform_jsonld(html: str, seg: str, url: str, page_title: str) -> str:
    desc_m = re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', html, re.IGNORECASE)
    page_desc = html_lib.unescape(desc_m.group(1)) if desc_m else ""
    is_home = seg == "."
    is_faq = seg == "faqs"
    is_not_found = seg == "404" or seg.endswith("/404")

    def patch_graph(m: re.Match[str]) -> str:
        try:
            data = json.loads(m.group(2))
        except json.JSONDecodeError:
            return m.group(0)
        if not isinstance(data, dict) or "@graph" not in data:
            return m.group(0)

        graph = data["@graph"]
        if not any(isinstance(n, dict) and n.get("@type") == "Organization" for n in graph):
            graph.append(build_organization_node())

        webpage_id = f"{url}#webpage"
        date_pub = MODIFIED_DATE
        for node in graph:
            if not isinstance(node, dict):
                continue
            ntype = node.get("@type")
            if ntype in ("SoftwareApplication", "SoftwareSourceCode"):
                node["@type"] = "SoftwareSourceCode"
                for drop in (
                    "applicationCategory",
                    "operatingSystem",
                    "offers",
                    "softwareRequirements",
                    "downloadUrl",
                    "softwareHelp",
                ):
                    node.pop(drop, None)
                node["publisher"] = {"@id": f"{BASE}/#organization"}
                node.setdefault("version", "0.0.36")
            elif ntype == "WebSite":
                node["publisher"] = {"@id": f"{BASE}/#organization"}
            elif ntype == "WebPage":
                webpage_id = node.get("@id", webpage_id)
                date_pub = node.get("datePublished", MODIFIED_DATE)
                node["datePublished"] = date_pub
                node["dateModified"] = MODIFIED_ISO
                node["publisher"] = {"@id": f"{BASE}/#organization"}

        has_article = any(isinstance(n, dict) and n.get("@type") == "Article" for n in graph)
        if not is_home and not is_faq and not is_not_found and not has_article:
            graph.append({
                "@type": "Article",
                "@id": f"{url}#article",
                "headline": page_title,
                "description": page_desc,
                "url": url,
                "mainEntityOfPage": {"@id": webpage_id},
                "author": {"@id": f"{BASE}/#author"},
                "publisher": {"@id": f"{BASE}/#organization"},
                "image": {
                    "@type": "ImageObject",
                    "url": OG_IMAGE,
                    "width": 512,
                    "height": 512,
                },
                "datePublished": date_pub,
                "dateModified": MODIFIED_ISO,
                "inLanguage": "en-GB",
            })

        return m.group(1) + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + m.group(3)

    return JSONLD_RE.sub(patch_graph, html, count=1)


def inject_faq_jsonld(html: str, seg: str) -> str:
    if '"FAQPage"' in html:
        return html
    entities: list[dict[str, object]] = []
    if 'class="faq-item"' in html:
        for q_raw, a_raw in FAQ_ITEM_RE.findall(html):
            q, a = clean_text(q_raw), clean_text(a_raw)
            if q and a:
                entities.append({
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                })
    elif seg == "faqs":
        for q_raw, a_raw in FAQ_H3_RE.findall(html):
            q = re.sub(r"^\d+\.\s*", "", clean_text(q_raw))
            a = clean_text(a_raw)[:900]
            if q and a and "?" in q:
                entities.append({
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                })
    if not entities:
        return html
    payload = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": entities}
    script = f'<script type="application/ld+json">{json.dumps(payload, ensure_ascii=False, separators=(",", ":"))}</script>'
    return html.replace("</head>", script + "</head>", 1)


def short_label(title: str) -> str:
    for sep in (":", " | ", " - "):
        if sep in title:
            return title.split(sep, 1)[0].strip()
    return title


def inject_pagers(records: list[tuple[Path, str, str]]) -> int:
    if len(records) < 3:
        return 0
    records.sort(key=lambda r: r[1])
    injected = 0
    n = len(records)
    for idx, (html_file, _seg, _title) in enumerate(records):
        text = html_file.read_text(encoding="utf-8", errors="ignore")
        if 'class="pager"' in text or "</article>" not in text:
            continue
        prev_seg, prev_title = records[(idx - 1) % n][1], short_label(records[(idx - 1) % n][2])
        next_seg, next_title = records[(idx + 1) % n][1], short_label(records[(idx + 1) % n][2])
        nav = (
            '<nav class="pager" aria-label="Previous and next pages">'
            f'<a class="pager-link" href="/{prev_seg}/" rel="prev">'
            f'<span class="pager-dir">Previous</span> '
            f'<span class="pager-title">{html_lib.escape(prev_title)}</span></a>'
            f'<a class="pager-link pager-next" href="/{next_seg}/" rel="next">'
            f'<span class="pager-dir">Next</span> '
            f'<span class="pager-title">{html_lib.escape(next_title)}</span></a>'
            "</nav>"
        )
        html_file.write_text(text.replace("</article>", nav + "</article>", 1), encoding="utf-8")
        injected += 1
    return injected


def main() -> None:
    provenance: dict[str, str] = {}
    pager_candidates: list[tuple[Path, str, str]] = []
    all_pages: list[tuple[Path, str]] = []
    faq_ld = 0

    for html_file in sorted(ROOT.rglob("index.html")):
        rel = html_file.relative_to(ROOT).parent
        seg = str(rel).replace("\\", "/")
        if "_csp" in seg:
            continue
        text = html_file.read_text(encoding="utf-8", errors="ignore")
        url = f"{BASE}/" if seg == "." else f"{BASE}/{seg}/"
        m_title = TITLE_RE.search(text)
        page_title = clean_text(m_title.group(1)) if m_title else "AgtMLS"

        text = inject_meta(text, "og:url", url)
        if seg == ".":
            text = inject_meta(text, "ahrefs-site-verification", AHREFS_VERIFICATION)
        text = ensure_meta(text, "og:image", OG_IMAGE)
        text = ensure_meta(text, "og:image:width", "512")
        text = ensure_meta(text, "og:image:height", "512")
        text = ensure_meta(text, "twitter:card", "summary")
        text = ensure_meta(text, "twitter:image", OG_IMAGE)
        text = inject_meta(text, "article:modified_time", MODIFIED_ISO)
        text = inject_meta(text, "og:updated_time", MODIFIED_ISO)
        text = transform_jsonld(text, seg, url, page_title)

        before_faq = text
        text = inject_faq_jsonld(text, seg)
        if text != before_faq:
            faq_ld += 1

        text = INDEX_HREF.sub(r'href="\1"', text)
        html_file.write_text(text, encoding="utf-8")

        if seg != "." and seg != "404" and not seg.endswith("/404"):
            pager_candidates.append((html_file, seg, page_title))
        all_pages.append((html_file, seg))

    pagers = inject_pagers(pager_candidates)
    for html_file, seg in all_pages:
        rel_url = "/" if seg == "." else f"/{seg}/"
        provenance[rel_url] = hashlib.sha256(html_file.read_bytes()).hexdigest()

    prov_path = ROOT / "provenance.json"
    prov_path.write_text(
        json.dumps({"version": 1, "algorithm": "sha256", "pages": provenance}, separators=(",", ":")),
        encoding="utf-8",
    )
    print(f"    enrich:   {len(all_pages)} pages ({faq_ld} FAQPage JSON-LD, {pagers} pagers)")
    print(f"    prov:     {len(provenance)} pages signed, {prov_path.stat().st_size:,} bytes manifest")


if __name__ == "__main__":
    main()
