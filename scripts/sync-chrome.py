#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Sync chrome/chrome.toml keys into every page's YAML front matter."""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
import tomllib
from pathlib import Path
from urllib.parse import quote

BEGIN = "# Theme chrome: written by scripts/sync-chrome.py from chrome/chrome.toml; edit there."
END = "# End of theme chrome."
LAYOUT = re.compile(r'^layout:\s*"?([^"\n]+)"?\s*$', re.MULTILINE)
FM_FIELD = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")


def load_config(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def parse_own_frontmatter(text: str) -> dict[str, str]:
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}
    close = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    fields: dict[str, str] = {}
    inside = False
    for line in lines[1:close]:
        if line == BEGIN:
            inside = True
            continue
        if line == END:
            inside = False
            continue
        if inside:
            continue
        m = FM_FIELD.match(line)
        if not m:
            continue
        k, raw = m.group(1), m.group(2).strip()
        if len(raw) >= 2 and raw[0] == '"' and raw[-1] == '"':
            try:
                val = json.loads(raw)
            except json.JSONDecodeError:
                val = raw[1:-1]
        elif len(raw) >= 2 and raw[0] == "'" and raw[-1] == "'":
            val = raw[1:-1]
        else:
            val = raw
        fields[k] = str(val)
    return fields


def derived_keys(rel: Path, layout: str, own: dict[str, str], config: dict) -> dict[str, str]:
    out: dict[str, str] = {}
    title = own.get("title", "").strip()
    subtitle = own.get("subtitle", "").strip()
    description = own.get("description", "").strip()
    category = own.get("category", "").strip()
    rel_posix = rel.as_posix()

    if layout != "index":
        out["eyebrow"] = category.replace("-", " ").title() if category else "Documentation"
        out["headline"] = own.get("headline", "").strip() or title or "AgtMLS"
        out["lead"] = own.get("lead", "").strip() or subtitle or description
        if layout == "page" and title:
            out["crumb_label"] = title
        docs_repo = config.get("all", {}).get("docs_repo_url", "")
        if docs_repo and layout == "page":
            out["edit_url"] = f"{docs_repo}/edit/main/content/{rel_posix}"
            out["issue_url"] = f"{docs_repo}/issues/new?title={quote('Docs: ' + rel_posix)}"
    return out


def keys_for(rel: Path, layout: str, own: dict[str, str], config: dict) -> dict[str, str]:
    below = rel.with_suffix("").as_posix()
    merged: dict[str, str] = {}
    merged.update(derived_keys(rel, layout, own, config))
    merged.update(config.get("all", {}))
    for entry in config.get("paths", []):
        if any(fnmatch.fnmatch(below, pattern) for pattern in entry["match"]):
            merged.update(entry.get("keys", {}))
    return merged


def render_block(keys: dict[str, str]) -> list[str]:
    return [BEGIN, *[f"{k}: {json.dumps(str(v), ensure_ascii=False)}" for k, v in keys.items()], END]


def _strip_block(head: list[str], managed: set[str]) -> list[str]:
    out: list[str] = []
    inside = False
    for line in head:
        if line == BEGIN:
            inside = True
        elif line == END:
            inside = False
        elif not inside and line.partition(":")[0] not in managed:
            out.append(line)
    return out


def rewrite(text: str, keys: dict[str, str]) -> str:
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        raise ValueError("no front matter")
    close = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    head = _strip_block(lines[1:close], set(keys))
    while head and not head[-1].strip():
        head.pop()
    return "\n".join([lines[0], *head, "", *render_block(keys), *lines[close:]])


def sync(content: Path, config: dict, check: bool) -> list[Path]:
    stale: list[Path] = []
    for page in sorted(content.rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        match = LAYOUT.search(text)
        layout = match.group(1).strip() if match else "page"
        own = parse_own_frontmatter(text)
        new = rewrite(text, keys_for(page.relative_to(content), layout, own, config))
        if new != text:
            stale.append(page)
            if not check:
                page.write_text(new, encoding="utf-8")
    return stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--config", default="chrome/chrome.toml", type=Path)
    parser.add_argument("--content", default="content", type=Path)
    args = parser.parse_args()
    stale = sync(args.content, load_config(args.config), args.check)
    if args.check and stale:
        for page in stale:
            print(f"sync-chrome: {page} is out of date with {args.config}")
        print("sync-chrome: run `python3 scripts/sync-chrome.py` and commit the result")
        return 1
    verb = "would update" if args.check else "updated"
    print(f"sync-chrome: {verb} {len(stale)} page(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
