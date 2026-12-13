#!/usr/bin/env python3
"""Search the places beyond GitHub for the get-good skill.

Standard library only, no logins needed. Every source gives a usage number
you can use as proof (installs, downloads, points).

  skills   skills.sh directory: agent skills, sorted by installs
  mcp      official MCP registry: MCP servers
  npm      npm: JavaScript packages and CLIs, with monthly downloads
  pypi     PyPI: monthly downloads for one Python package name
  flathub  Flathub: Linux desktop apps, with total installs
  hn       Hacker News: stories with points and comments (reviews, warnings)
  all      skills, mcp, npm, flathub and hn in one go

Usage:
  python3 scout_sources.py all "video editing"
  python3 scout_sources.py skills "design" --limit 10
  python3 scout_sources.py pypi scenedetect
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

UA = "get-good-scout"


def fetch(url: str, body: dict | None = None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method="POST" if data else "GET")
    req.add_header("User-Agent", UA)
    req.add_header("Accept", "application/json")
    if data:
        req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def q(text: str) -> str:
    return urllib.parse.quote(text)


def skills(query: str, limit: int) -> list[str]:
    d = fetch(f"https://skills.sh/api/search?q={q(query)}")
    rows = sorted(d.get("skills", []), key=lambda s: s.get("installs", 0), reverse=True)
    return [
        f"{s.get('name')}  ·  {s.get('installs', 0):,} installs  ·  "
        f"npx skills add {s.get('source')} --skill {s.get('skillId')}"
        for s in rows[:limit]
    ]


def mcp(query: str, limit: int) -> list[str]:
    d = fetch(f"https://registry.modelcontextprotocol.io/v0/servers?search={q(query)}&limit={limit}")
    out = []
    for item in d.get("servers", [])[:limit]:
        s = item.get("server", {})
        repo = (s.get("repository") or {}).get("url") or s.get("websiteUrl") or ""
        out.append(f"{s.get('name')} v{s.get('version')}  ·  {(s.get('description') or '')[:90]}  ·  {repo}")
    return out


def npm(query: str, limit: int) -> list[str]:
    d = fetch(f"https://registry.npmjs.org/-/v1/search?text={q(query)}&size={limit}")
    out = []
    for o in d.get("objects", [])[:limit]:
        p = o.get("package", {})
        try:
            dl = fetch(f"https://api.npmjs.org/downloads/point/last-month/{q(p.get('name', ''))}")
            downloads = f"{dl.get('downloads', 0):,}/month"
        except (urllib.error.URLError, ValueError):
            downloads = "downloads unknown"
        out.append(f"{p.get('name')} {p.get('version')}  ·  {downloads}  ·  {(p.get('description') or '')[:80]}")
    return out


def pypi(name: str, limit: int) -> list[str]:
    d = fetch(f"https://pypistats.org/api/packages/{q(name.lower())}/recent")
    data = d.get("data", {})
    return [f"{name}  ·  {data.get('last_month', 0):,} downloads last month  ·  pip/uv install {name}"]


def flathub(query: str, limit: int) -> list[str]:
    d = fetch("https://flathub.org/api/v2/search", {"query": query})
    out = []
    for h in d.get("hits", [])[:limit]:
        app_id = h.get("app_id") or h.get("id") or ""
        try:
            stats = fetch(f"https://flathub.org/api/v2/stats/{q(app_id)}")
            installs = f"{stats.get('installs_total', 0):,} installs"
        except (urllib.error.URLError, ValueError):
            installs = "installs unknown"
        out.append(f"{h.get('name')}  ·  {installs}  ·  {(h.get('summary') or '')[:70]}  ·  "
                   f"flatpak install --user flathub {app_id}")
    return out


def hn(query: str, limit: int) -> list[str]:
    d = fetch(f"https://hn.algolia.com/api/v1/search?query={q(query)}&tags=story&hitsPerPage={limit}")
    return [
        f"{h.get('title')}  ·  {h.get('points', 0)} points, {h.get('num_comments', 0)} comments  ·  "
        f"{(h.get('created_at') or '')[:10]}  ·  https://news.ycombinator.com/item?id={h.get('objectID')}"
        for h in d.get("hits", [])[:limit]
    ]


SOURCES = {
    "skills": ("skills.sh (agent skills)", skills),
    "mcp": ("MCP registry (MCP servers)", mcp),
    "npm": ("npm (JS packages and CLIs)", npm),
    "pypi": ("PyPI (Python package)", pypi),
    "flathub": ("Flathub (Linux apps)", flathub),
    "hn": ("Hacker News (reviews and warnings)", hn),
}


def run(key: str, query: str, limit: int) -> None:
    label, fn = SOURCES[key]
    print(f"\n===== {label}: {query}")
    try:
        rows = fn(query, limit)
    except (urllib.error.URLError, ValueError, TimeoutError) as err:
        print(f"   (source failed: {err}; use a web search for this one)")
        return
    print("\n".join("   " + r for r in rows) if rows else "   (nothing found)")


def main() -> None:
    p = argparse.ArgumentParser(description="Search skills.sh, the MCP registry, npm, PyPI, Flathub and Hacker News.")
    p.add_argument("source", choices=[*SOURCES, "all"])
    p.add_argument("query")
    p.add_argument("--limit", type=int, default=6)
    a = p.parse_args()
    limit = max(1, min(a.limit, 25))
    keys = ["skills", "mcp", "npm", "flathub", "hn"] if a.source == "all" else [a.source]
    for key in keys:
        run(key, a.query, limit)


if __name__ == "__main__":
    main()
