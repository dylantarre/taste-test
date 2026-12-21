#!/usr/bin/env python3
"""Refresh GitHub star counts and last-push dates in skills/taste-test/catalog.json.

  python3 -I maintain/stars.py    uses GITHUB_TOKEN from the environment when set (60 requests an hour without it)

Install counts and review scores are left alone: they change only with a review.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

CATALOG = Path(__file__).resolve().parent.parent / "skills/taste-test/catalog.json"


def repo_info(repo, token):
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}", headers={
        "Accept": "application/vnd.github+json", "User-Agent": "taste-test-stars",
        **({"Authorization": f"Bearer {token}"} if token else {})})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def main():
    token = os.environ.get("GITHUB_TOKEN")
    doc = json.loads(CATALOG.read_text())
    seen, changed, failed = {}, 0, []
    for rec in doc["skills"]:
        repo = rec["repo"]
        if repo not in seen:
            try:
                seen[repo] = repo_info(repo, token)
            except (urllib.error.URLError, OSError, ValueError) as error:
                failed.append(f"{repo}: {error}")
                seen[repo] = None
            time.sleep(0.2)
        info = seen[repo]
        if not info:
            continue
        stars, pushed = info.get("stargazers_count"), (info.get("pushed_at") or "")[:10]
        if stars is not None and stars != rec.get("stars"):
            rec["stars"], changed = stars, changed + 1
        if pushed and pushed != rec.get("pushed"):
            rec["pushed"] = pushed
    CATALOG.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    print(f"Checked {len(seen)} repositories; {changed} star counts changed.")
    for line in failed:
        print("  failed " + line)
    if failed and len(failed) == len(seen):
        sys.exit(1)


if __name__ == "__main__":
    main()
