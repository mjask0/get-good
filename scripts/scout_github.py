#!/usr/bin/env python3
"""Scout GitHub repos for the get-good skill.

Standard library only. Reads GITHUB_TOKEN from the environment if set
(raises the rate limit); the token is never printed.

Usage:
  python3 scout_github.py search "claude skill video editing" [--limit 10] [--json]
  python3 scout_github.py repo owner/name [--json]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

API = "https://api.github.com"
NOW = datetime.now(timezone.utc)


def get(path: str) -> dict | list | None:
    """GET a GitHub API path. Returns None on 404, exits on other errors."""
    req = urllib.request.Request(API + path)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "get-good-scout")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        if err.code in (403, 429):
            sys.exit(
                "GitHub rate limit hit. Wait a minute, or set GITHUB_TOKEN "
                "in the environment for more requests."
            )
        sys.exit(f"GitHub API error {err.code} for {path}")
    except urllib.error.URLError as err:
        sys.exit(f"Network error: {err.reason}")


def days_since(iso: str | None) -> int | None:
    if not iso:
        return None
    then = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return (NOW - then).days


def summarize(r: dict) -> dict:
    pushed = days_since(r.get("pushed_at"))
    age = days_since(r.get("created_at"))
    stars = r.get("stargazers_count", 0)
    lic = (r.get("license") or {}).get("spdx_id") or "none"
    flags = []
    if r.get("archived"):
        flags.append("ARCHIVED")
    if lic in ("none", "NOASSERTION"):
        flags.append("no clear license")
    if pushed is not None and pushed > 540:
        flags.append("no push in 18+ months")
    per_day = round(stars / max(age or 1, 1), 1)
    if per_day > 150:
        flags.append(f"fast star growth ({per_day}/day): check star history and real users")
    if r.get("fork"):
        flags.append("is a fork")
    return {
        "repo": r.get("full_name"),
        "url": r.get("html_url"),
        "description": (r.get("description") or "").strip(),
        "stars": stars,
        "stars_per_day": per_day,
        "repo_size_mb": round(r.get("size", 0) / 1024, 1),
        "forks": r.get("forks_count", 0),
        "open_issues": r.get("open_issues_count", 0),
        "last_push_days": pushed,
        "age_days": age,
        "license": lic,
        "topics": r.get("topics", []),
        "red_flags": flags,
    }


def cmd_search(query: str, limit: int) -> list[dict]:
    q = urllib.parse.quote(query)
    data = get(f"/search/repositories?q={q}&sort=stars&order=desc&per_page={limit}")
    return [summarize(r) for r in (data or {}).get("items", [])]


def cmd_repo(full_name: str) -> dict:
    r = get(f"/repos/{full_name}")
    if r is None:
        sys.exit(f"Repo not found: {full_name}")
    info = summarize(r)
    rel = get(f"/repos/{full_name}/releases/latest")
    info["latest_release"] = (
        {"tag": rel.get("tag_name"), "days_ago": days_since(rel.get("published_at"))}
        if rel
        else None
    )
    # One call lists every file path; find skills, plugin manifests and MCP hints.
    branch = r.get("default_branch", "main")
    tree = get(f"/repos/{full_name}/git/trees/{urllib.parse.quote(branch)}?recursive=1") or {}
    paths = [t["path"] for t in tree.get("tree", []) if isinstance(t, dict)]
    skills = [p for p in paths if p == "SKILL.md" or p.endswith("/SKILL.md")]
    info["skill_files"] = skills[:30] + (["..."] if len(skills) > 30 else [])
    info["has_claude_plugin"] = any(p.startswith(".claude-plugin") for p in paths)
    info["has_mcp_hint"] = any("mcp" in p.lower() for p in paths) or any(
        "mcp" in t for t in info["topics"]
    )
    if tree.get("truncated"):
        info["red_flags"].append("file list truncated (very big repo)")
    return info


def show(item: dict) -> None:
    flags = ", ".join(item["red_flags"]) or "none"
    print(f"{item['repo']}  ({item['url']})")
    print(
        f"  stars {item['stars']} ({item['stars_per_day']}/day), forks {item['forks']}, "
        f"open issues {item['open_issues']}, last push {item['last_push_days']} days ago, "
        f"age {item['age_days']} days, license {item['license']}, "
        f"repo size {item['repo_size_mb']} MB (not install size)"
    )
    if item["description"]:
        print(f"  {item['description'][:160]}")
    for key in ("latest_release", "skill_files", "has_claude_plugin", "has_mcp_hint"):
        if key in item:
            print(f"  {key}: {item[key]}")
    print(f"  red flags: {flags}")


def main() -> None:
    p = argparse.ArgumentParser(description="Scout GitHub repos (stars, activity, license, red flags).")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="search repos, sorted by stars")
    s.add_argument("query")
    s.add_argument("--limit", type=int, default=10)
    s.add_argument("--json", action="store_true")
    r = sub.add_parser("repo", help="details for one repo (owner/name)")
    r.add_argument("full_name")
    r.add_argument("--json", action="store_true")
    a = p.parse_args()

    result = cmd_search(a.query, max(1, min(a.limit, 50))) if a.cmd == "search" else cmd_repo(a.full_name)
    if a.json:
        print(json.dumps(result, indent=2))
        return
    for item in result if isinstance(result, list) else [result]:
        show(item)
        print()


if __name__ == "__main__":
    main()
