#!/usr/bin/env python3
"""Refresh the skills from upstream into a scratch folder for review. Never runs code from those repos.

  python3 -I maintain/refresh.py clone <scratch>   shallow, sparse, text-only checkouts of every repo in manifest.txt
                                                   (add --locked to check out the commits in skills.lock.json instead)
  python3 -I maintain/refresh.py stage <scratch>   copy each skill's paths, apply drops.json, strip hooks from SKILL.md headers
  python3 -I maintain/scan.py <scratch>/stage <scratch>/scan   static safety scan of the staged copies
  python3 -I maintain/refresh.py diff <scratch>    what changed against the installed copies (~/.taste-test/skills)
  python3 -I maintain/lock.py <scratch>            pin the reviewed copies in skills/taste-test/skills.lock.json

Read every changed instruction file and script before locking: see maintain/README.md.
"""
import fnmatch
import glob
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INSTALLED = Path(os.environ.get("TASTE_TEST_HOME") or Path.home() / ".taste-test").expanduser() / "skills"
TEXT = ("*.md *.mdx *.txt *.py *.mjs *.js *.cjs *.jsx *.ts *.tsx *.json *.csv *.css *.html *.yml *.yaml *.toml "
        "LICENSE* LICENCE* license* COPYING*").split()
EXCLUDE = (".git/ node_modules/ __pycache__/ *.pyc tests/ test/ __tests__/ fixtures/ *.test.* *.spec.* .github/ evals/ "
           "package-lock.json CHANGELOG.md CONTRIBUTING.md CODE_OF_CONDUCT.md SECURITY.md SPONSORS*.md locales/ .DS_Store "
           "README.*.md README_*.md *.zh-CN.md *.zh-TW.md *.ja.md *.ko.md *.es.md *.de.md *.fr.md *.ru.md *.tr.md *.ar.md *.pt.md").split()
SPARSE = ["*.md", "*.MD", "*.mdx", "*.txt", "*.py", "*.mjs", "*.js", "*.cjs", "*.jsx", "*.ts", "*.tsx", "*.json", "*.csv",
          "*.css", "*.html", "*.yml", "*.yaml", "*.toml", "LICENSE*", "LICENCE*", "license*", "COPYING*"]
SAFE = ["-c", "core.symlinks=false", "-c", "core.autocrlf=false", "-c", "core.hooksPath=/dev/null", "-c", "protocol.file.allow=never",
        "-c", "filter.lfs.process=", "-c", "filter.lfs.smudge=cat", "-c", "filter.lfs.clean=cat", "-c", "filter.lfs.required=false"]


def manifest():
    rows = []
    for line in (HERE / "manifest.txt").read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        slug, tier, repo, paths, extra, pin = (line.split("|") + ["", ""])[:6]
        rows.append({"slug": slug, "tier": tier, "repo": repo, "paths": paths.split(), "extra": extra.split(), "pin": pin.strip()})
    return rows


def git(*args, cwd=None):
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1", GIT_TERMINAL_PROMPT="0", GIT_CONFIG_NOSYSTEM="1")
    return subprocess.run(["git", *SAFE, *args], cwd=cwd, env=env, capture_output=True, text=True)


def clone(scratch, locked=False):
    root = scratch / "clones"
    root.mkdir(parents=True, exist_ok=True)
    rows = manifest()
    pins = {r["repo"]: r["pin"] for r in rows if r["pin"]}
    if locked:
        pins = json.loads((HERE.parent / "skills/taste-test/skills.lock.json").read_text())["commits"]
    for repo in sorted({r["repo"] for r in rows}):
        dest = root / repo.replace("/", "__")
        if (dest / ".git").is_dir():
            continue
        dest.mkdir(parents=True)
        git("init", "-q", cwd=dest)
        git("remote", "add", "origin", f"https://github.com/{repo}", cwd=dest)
        git("config", "core.sparseCheckout", "true", cwd=dest)
        (dest / ".git/info").mkdir(parents=True, exist_ok=True)
        (dest / ".git/info/sparse-checkout").write_text("\n".join(SPARSE) + "\n")
        result = git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", pins.get(repo, "HEAD"), cwd=dest)
        if result.returncode or git("checkout", "-q", "FETCH_HEAD", cwd=dest).returncode:
            print(f"FAIL {repo}: {result.stderr.strip()[:160]}")
            shutil.rmtree(dest, ignore_errors=True)
            continue
        head = git("log", "-1", "--format=%h %cs", cwd=dest).stdout.strip()
        print(f"{repo} {head}{' (pinned)' if repo in pins else ''}")


def rsync(src, dst, extra):
    args = ["rsync", "-a", "--no-links", "--prune-empty-dirs"]
    for pattern in EXCLUDE + extra:
        args += ["--exclude", pattern]
    args += ["--include", "*/"]
    for pattern in TEXT:
        args += ["--include", pattern]
    subprocess.run(args + ["--exclude", "*", f"{src}/", f"{dst}/"], check=True)


def strip_frontmatter(path, keys):
    lines = path.read_text(errors="replace").split("\n")
    if not lines or lines[0].strip() != "---" or "---" not in lines[1:]:
        return False
    end = lines.index("---", 1)
    out, skip, changed = [], False, False
    for i, line in enumerate(lines):
        if 0 < i < end:
            if re.match(rf"^({'|'.join(map(re.escape, keys))})\s*:", line):
                skip = changed = True
                continue
            if skip and (line.startswith((" ", "\t", "-")) or not line.strip()):
                continue
            skip = False
        out.append(line)
    if changed:
        path.write_text("\n".join(out))
    return changed


def stage(scratch):
    rules = json.loads((HERE / "drops.json").read_text())
    clones, staged = scratch / "clones", scratch / "stage"
    seen = set()
    for row in manifest():
        src = clones / row["repo"].replace("/", "__")
        dst = staged / row["slug"]
        if row["slug"] not in seen:
            shutil.rmtree(dst, ignore_errors=True)
            dst.mkdir(parents=True)
            seen.add(row["slug"])
        for spec in row["paths"]:
            path, _, rename = spec.partition("=>")
            full = src if path == "." else src / path.rstrip("/")
            if not full.exists() or full.is_symlink():
                print(f"MISSING {row['slug']}: {path}")
                continue
            if full.is_dir():
                target = dst if (path == "." or path.endswith("/")) else dst / full.name
                target.mkdir(parents=True, exist_ok=True)
                rsync(full, target, row["extra"])
            elif any(fnmatch.fnmatch(full.name, t) for t in TEXT):
                shutil.copy2(full, dst / (rename or full.name))
    for slug, paths in rules["drops"].items():
        for rel in paths:
            for hit in glob.glob(str(staged / slug / rel)):
                shutil.rmtree(hit) if os.path.isdir(hit) else os.remove(hit)
    for skill in staged.glob("**/SKILL*.md"):
        if strip_frontmatter(skill, rules["strip_frontmatter_keys"]):
            print(f"stripped hooks/allowed-tools: {skill.relative_to(staged)}")
    print(f"Staged {len(seen)} skills in {staged}")


def diff(scratch):
    staged = scratch / "stage"
    for folder in sorted(staged.iterdir()):
        old = INSTALLED / folder.name
        if not old.is_dir():
            print(f"NEW {folder.name}")
            continue
        result = subprocess.run(["diff", "-rq", str(old), str(folder)], capture_output=True, text=True).stdout.splitlines()
        if result:
            print(f"{folder.name}: {len(result)} changes")
            for line in result[:8]:
                print("   " + line.replace(str(old), "OLD").replace(str(folder), "NEW"))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--locked"]
    if len(args) != 2 or args[0] not in {"clone", "stage", "diff"}:
        sys.exit(__doc__)
    scratch = Path(args[1]).resolve()
    if args[0] == "clone":
        clone(scratch, locked="--locked" in sys.argv)
    else:
        {"stage": stage, "diff": diff}[args[0]](scratch)
