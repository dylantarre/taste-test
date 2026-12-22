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
sys.path.insert(0, str(SKILL))
from compare import JOBS  # noqa: E402
from fetch import STRIP_KEYS, safe_dest  # noqa: E402

errors = []
rules = json.loads((ROOT / "maintain/drops.json").read_text())
if rules["strip_frontmatter_keys"] != STRIP_KEYS:
    errors.append("fetch.py and drops.json disagree on which permission headers to strip")
catalog = json.loads((SKILL / "catalog.json").read_text())
lock = json.loads((SKILL / "skills.lock.json").read_text())
slugs = {s["slug"] for s in catalog["skills"]}
if len(slugs) != len(catalog["skills"]):
    errors.append("duplicate skill slug")
if catalog["jobs"] != JOBS:
    errors.append("catalog and router job tags disagree")
rows = [line.split("|") for line in (ROOT / "maintain/manifest.txt").read_text().splitlines()
        if line.strip() and not line.startswith("#")]
manifest = {row[0] for row in rows}
sources = {(row[0], row[2]) for row in rows}
if {row[2] for row in rows} != set(lock["commits"]):
    errors.append("manifest and lockfile disagree on upstream repositories")
if set(rules["drops"]) - slugs:
    errors.append(f"unknown slugs in drops.json: {sorted(set(rules['drops']) - slugs)}")
for name, other in (("skills.lock.json", set(lock["skills"])), ("manifest.txt", manifest)):
    if slugs != other:
        errors.append(f"catalog.json and {name} disagree: only in catalog {sorted(slugs - other)}, only in {name} {sorted(other - slugs)}")
required = {"slug", "name", "by", "repo", "stars", "tier", "kind", "jobs", "quality", "how", "safety", "license", "entry"}
for s in catalog["skills"]:
    missing = required - set(s)
    if missing:
        errors.append(f"{s.get('slug')}: missing {sorted(missing)}")
    if (s["slug"], s.get("repo")) not in sources:
        errors.append(f"{s['slug']}: missing upstream manifest entry")
    if s.get("commit") and not lock["commits"].get(s.get("repo"), "").startswith(s["commit"]):
        errors.append(f"{s['slug']}: catalog commit differs from the lockfile")
    if not s.get("jobs") or len(s["jobs"]) != len(set(s["jobs"])):
        errors.append(f"{s['slug']}: missing or repeated job tag")
    if not set(s.get("jobs") or []) <= set(catalog["jobs"]):
        errors.append(f"{s['slug']}: unknown jobs {sorted(set(s['jobs']) - set(catalog['jobs']))}")
    if s.get("quality") not in {1, 2, 3, 4, 5}:
        errors.append(f"{s['slug']}: quality must be 1-5")
excerpts = {}
for slug, entry in lock["skills"].items():
    destinations = {f["dest"] for f in entry["files"]}
    if not destinations or len(destinations) != len(entry["files"]):
        errors.append(f"{slug}: empty or duplicate installation paths")
    for f in entry["files"]:
        if (slug, f["repo"]) not in sources:
            errors.append(f"{slug}: unlisted source repository {f['repo']}")
        if "excerpt" in f:
            excerpts[slug + "/" + f["dest"]] = f["excerpt"]
        if f["repo"] not in lock["commits"]:
            errors.append(f"{slug}: {f['repo']} has no pinned commit")
        if not re.fullmatch(r"[0-9a-f]{64}", f["sha256"]) or not safe_dest(f["dest"]):
            errors.append(f"{slug}: bad lock entry {f['dest']}")
if excerpts != rules.get("excerpts", {}):
    errors.append("lockfile and drops.json disagree on reviewed excerpts")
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
