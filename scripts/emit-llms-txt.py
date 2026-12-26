#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Emit canonical llms.txt and agents.txt for https://agtmls.com."""

from __future__ import annotations

import html as html_lib
import re
import sys
from pathlib import Path

BASE = "https://agtmls.com"
TITLE_RE = re.compile(r"<title>([^<]+)</title>", re.IGNORECASE)
DESC_RE = re.compile(r'<meta[^>]+name="description"[^>]+content="([^"]*)"', re.IGNORECASE)


def main(argv: list[str]) -> None:
    out = Path(argv[1] if len(argv) > 1 else "public")
    entries: list[tuple[str, str, str]] = []
    for page in sorted(out.rglob("index.html")):
        seg = page.relative_to(out).parent.as_posix()
        if "_csp" in seg or seg == "404" or seg.endswith("/404"):
            continue
        text = page.read_text(encoding="utf-8", errors="ignore")
        tm = TITLE_RE.search(text)
        dm = DESC_RE.search(text)
        url = f"{BASE}/" if seg == "." else f"{BASE}/{seg}/"
        title = html_lib.unescape(tm.group(1)).strip() if tm else url
        desc = html_lib.unescape(dm.group(1)).strip() if dm else ""
        entries.append((url, title, desc))

    llms_lines = [
        "# AgtMLS",
        "",
        "> Zero-dependency, content-addressed registry and stdlib-only CLI for verifying, auditing, and installing agent skills across Claude Code, OpenAI Codex, Aider, and Google Antigravity.",
        "",
        "## Pages",
        "",
        *[f"- [{title}]({url}): {desc}" for url, title, desc in entries],
        "",
    ]
    llms = out / "llms.txt"
    llms.write_text("\n".join(llms_lines), encoding="utf-8")

    agents = out / "agents.txt"
    agents.write_text(
        f"name: AgtMLS\nurl: {BASE}/\nsitemap: {BASE}/sitemap.xml\nllms: {BASE}/llms.txt\n"
        "repository: https://github.com/sebastienrousseau/agtmls\nlicense: Apache-2.0 OR MIT\n",
        encoding="utf-8",
    )
    print(f"    llms.txt: {len(entries)} pages ({llms.stat().st_size:,} bytes) + agents.txt")


if __name__ == "__main__":
    main(sys.argv)
