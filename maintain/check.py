#!/usr/bin/env python3
"""Consistency checks for CI: the catalog, lockfile, manifest, and README agree.

  python3 -I maintain/check.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/taste-test"
errors = []
catalog = json.loads((SKILL / "catalog.json").read_text())
lock = json.loads((SKILL / "skills.lock.json").read_text())
slugs = {s["slug"] for s in catalog["skills"]}
manifest = {line.split("|")[0] for line in (ROOT / "maintain/manifest.txt").read_text().splitlines()
            if line.strip() and not line.startswith("#")}
for name, other in (("skills.lock.json", set(lock["skills"])), ("manifest.txt", manifest)):
    if slugs != other:
        errors.append(f"catalog.json and {name} disagree: only in catalog {sorted(slugs - other)}, only in {name} {sorted(other - slugs)}")
required = {"slug", "name", "by", "repo", "stars", "tier", "kind", "jobs", "quality", "how", "safety", "license", "entry"}
for s in catalog["skills"]:
    missing = required - set(s)
    if missing:
        errors.append(f"{s.get('slug')}: missing {sorted(missing)}")
    if not set(s.get("jobs") or []) <= set(catalog["jobs"]):
        errors.append(f"{s['slug']}: unknown jobs {sorted(set(s['jobs']) - set(catalog['jobs']))}")
    if s.get("quality") not in {1, 2, 3, 4, 5}:
        errors.append(f"{s['slug']}: quality must be 1-5")
for slug, entry in lock["skills"].items():
    for f in entry["files"]:
        if f["repo"] not in lock["commits"]:
            errors.append(f"{slug}: {f['repo']} has no pinned commit")
        if not re.fullmatch(r"[0-9a-f]{64}", f["sha256"]) or f["dest"].startswith(("/", "../")) or "/../" in f["dest"]:
            errors.append(f"{slug}: bad lock entry {f['dest']}")
for repo, sha in lock["commits"].items():
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        errors.append(f"{repo}: commit must be a full SHA")
readme = (ROOT / "README.md").read_text()
count = len(slugs)
if f"{count} " not in readme:
    errors.append(f"README.md never mentions the skill count ({count})")
for e in errors:
    print("ERROR " + e)
print(f"{len(slugs)} skills, {sum(len(e['files']) for e in lock['skills'].values())} pinned files, {len(lock['commits'])} repositories: "
      + ("ok" if not errors else f"{len(errors)} errors"))
sys.exit(1 if errors else 0)
