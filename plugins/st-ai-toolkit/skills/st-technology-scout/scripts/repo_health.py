#!/usr/bin/env python3
"""st-technology-scout: score the health of open-source projects on GitHub before you depend on them.

For each owner/repo: stars, forks, open issues, licence, archived?, last push, latest release and its age,
commits in the last 90 days (approx.), contributors (top page), and a health verdict
(active / slowing / stale / archived) with reasons.

Uses the public GitHub REST API (60 requests/hour without a token). Set GITHUB_TOKEN for higher limits.
Standard library only.

Usage:
  python repo_health.py mrdoob/three.js pmndrs/react-three-fiber
  python repo_health.py --file candidates.txt --json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"


def get(path: str):
    req = urllib.request.Request(API + path, headers={"Accept": "application/vnd.github+json", "User-Agent": "st-technology-scout"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read().decode()), dict(r.headers)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            raise SystemExit("GitHub rate limit reached: set GITHUB_TOKEN or wait an hour.")
        if e.code == 404:
            return None, {}
        raise


def days_since(iso: str | None, now: dt.datetime) -> int | None:
    if not iso:
        return None
    t = dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return (now - t).days


def verdict(info: dict) -> tuple[str, list[str]]:
    reasons = []
    if info.get("archived"):
        return "archived", ["Repository is archived (read-only)."]
    push = info.get("days_since_push")
    rel = info.get("days_since_release")
    commits = info.get("commits_90d")
    if push is not None and push > 365:
        reasons.append(f"No pushes for {push} days.")
    if rel is not None and rel > 540:
        reasons.append(f"Last release {rel} days ago.")
    if commits is not None and commits < 5:
        reasons.append(f"Only {commits} commits in 90 days.")
    if not info.get("license"):
        reasons.append("No licence detected: legally risky to use.")
    if (push is not None and push > 365) or (commits == 0 and (rel or 0) > 365):
        return "stale", reasons
    if reasons:
        return "slowing", reasons
    return "active", ["Recent commits and releases."]


def inspect(repo: str, now: dt.datetime | None = None) -> dict:
    now = now or dt.datetime.now(dt.timezone.utc)
    data, _ = get(f"/repos/{repo}")
    if not data:
        return {"repo": repo, "error": "not found"}
    rel, _ = get(f"/repos/{repo}/releases/latest")
    since = (now - dt.timedelta(days=90)).strftime("%Y-%m-%dT%H:%M:%SZ")
    commits, _ = get(f"/repos/{repo}/commits?since={since}&per_page=100")
    contrib, _ = get(f"/repos/{repo}/contributors?per_page=100&anon=0")
    info = {
        "repo": repo, "description": data.get("description"), "stars": data.get("stargazers_count"),
        "forks": data.get("forks_count"), "open_issues": data.get("open_issues_count"),
        "license": (data.get("license") or {}).get("spdx_id"), "archived": data.get("archived"),
        "default_branch": data.get("default_branch"), "homepage": data.get("homepage"),
        "days_since_push": days_since(data.get("pushed_at"), now),
        "latest_release": (rel or {}).get("tag_name"), "days_since_release": days_since((rel or {}).get("published_at"), now),
        "commits_90d": len(commits) if isinstance(commits, list) else None,
        "contributors_top_page": len(contrib) if isinstance(contrib, list) else None,
        "url": data.get("html_url"),
    }
    info["health"], info["reasons"] = verdict(info)
    return info


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repos", nargs="*", help="owner/repo")
    ap.add_argument("--file", help="Text file with one owner/repo per line")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    repos = list(a.repos)
    if a.file:
        with open(a.file, encoding="utf-8") as fh:
            repos += [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]
    if not repos:
        ap.error("give owner/repo names or --file")
    results = [inspect(r.replace("https://github.com/", "").strip("/")) for r in repos]
    if a.json:
        print(json.dumps(results, indent=2)); return 0
    print(f"{'Repository':40} {'Stars':>8} {'Licence':>10} {'Push(d)':>8} {'Release':>12} {'90d commits':>12}  Health")
    for r in results:
        if r.get("error"):
            print(f"{r['repo']:40} {r['error']}"); continue
        print(f"{r['repo'][:40]:40} {r['stars'] or 0:>8} {str(r['license']):>10} {str(r['days_since_push']):>8} "
              f"{str(r['latest_release'])[:12]:>12} {str(r['commits_90d']):>12}  {r['health'].upper()}")
        for why in r["reasons"]:
            print(f"{'':42}- {why}")
    print("Stars show popularity, not quality: also read the issues, docs and security advisories.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
