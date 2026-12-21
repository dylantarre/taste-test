#!/usr/bin/env python3
"""Download the design skills Taste Test routes between: pinned, verified, and never executed.

  python3 -I fetch.py                  install or update every skill (about 85 MB, 5,700 files)
  python3 -I fetch.py impeccable hue   only these skills
  python3 -I fetch.py --check          verify what is installed; download nothing

Every file comes from the exact upstream commit recorded in skills.lock.json and must match its
SHA-256 before it is written. A skill is installed only when all of its files verify. Nothing from the
downloaded repositories is run: git fetches text blobs, and this script copies bytes.

Skills go to ~/.taste-test/skills. Set TASTE_TEST_HOME to put them somewhere else.
"""
import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOCK = HERE / "skills.lock.json"
STRIP_KEYS = ["hooks", "allowed-tools", "allowed_tools"]
GIT = ["git", "-c", "core.symlinks=false", "-c", "core.autocrlf=false", "-c", "core.hooksPath=/dev/null",
       "-c", "protocol.file.allow=never", "-c", "filter.lfs.process=", "-c", "filter.lfs.smudge=cat",
       "-c", "filter.lfs.clean=cat", "-c", "filter.lfs.required=false"]
ENV = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_LFS_SKIP_SMUDGE="1", GIT_CONFIG_NOSYSTEM="1")


def home():
    return Path(os.environ.get("TASTE_TEST_HOME") or Path.home() / ".taste-test").expanduser()


def strip_frontmatter(text, keys):
    """Remove hook and tool-permission keys from a SKILL.md header, the only change made to upstream files."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---" or "---" not in lines[1:]:
        return text
    end = lines.index("---", 1)
    out, skip = [], False
    for i, line in enumerate(lines):
        if 0 < i < end:
            if re.match(rf"^({'|'.join(map(re.escape, keys))})\s*:", line):
                skip = True
                continue
            if skip and (line.startswith((" ", "\t", "-")) or not line.strip()):
                continue
            skip = False
        out.append(line)
    return "\n".join(out)


def safe_dest(dest):
    parts = Path(dest).parts
    return bool(parts) and not Path(dest).is_absolute() and ".." not in parts


def pattern(path):
    """An anchored, escaped sparse-checkout pattern that matches exactly one file."""
    return "/" + re.sub(r"([\\*?\[\]!# ])", r"\\\1", path)


def git(args, cwd, timeout=600):
    result = subprocess.run(GIT + args, cwd=cwd, env=ENV, capture_output=True, timeout=timeout)
    if result.returncode:
        raise RuntimeError(result.stderr.decode(errors="replace").strip().splitlines()[-1:] or ["git failed"])
    return result.stdout


def pull_repo(repo, commit, wanted, scratch):
    """Fetch one repository at one commit and return {path: raw bytes} for the wanted paths."""
    work = Path(tempfile.mkdtemp(prefix=repo.replace("/", "__") + "-", dir=scratch))
    try:
        git(["init", "-q"], work)
        git(["remote", "add", "origin", f"https://github.com/{repo}.git"], work)
        git(["config", "core.sparseCheckout", "true"], work)
        (work / ".git/info/sparse-checkout").write_text("".join(pattern(p) + "\n" for p in sorted(wanted)))
        git(["fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", commit], work)
        git(["checkout", "-q", "FETCH_HEAD"], work)  # fetches exactly the sparse blobs in one batch
        batch = "".join(f"{commit}:{p}\n" for p in sorted(wanted)).encode()
        raw = subprocess.run(GIT + ["cat-file", "--batch"], cwd=work, env=ENV, input=batch, capture_output=True, timeout=600).stdout
        blobs, pos = {}, 0
        for path in sorted(wanted):
            header_end = raw.index(b"\n", pos)
            header = raw[pos:header_end].split()
            if len(header) < 3 or header[-1] == b"missing":
                pos = header_end + 1
                continue
            size = int(header[2])
            blobs[path] = raw[header_end + 1:header_end + 1 + size]
            pos = header_end + 1 + size + 1
        return blobs
    finally:
        shutil.rmtree(work, ignore_errors=True)


def installed_ok(folder, files):
    if not folder.is_dir():
        return False
    expected = {f["dest"]: f["sha256"] for f in files}
    present = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
    if not set(expected) <= present:
        return False
    return all(hashlib.sha256((folder / d).read_bytes()).hexdigest() == h for d, h in expected.items())


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("slugs", nargs="*", help="Only these skills (default: all)")
    parser.add_argument("--check", action="store_true", help="Verify installed skills against the lock; download nothing")
    parser.add_argument("--force", action="store_true", help="Download even when the installed copy already verifies")
    parser.add_argument("--jobs", type=int, default=6, help="Repositories to fetch at once (default 6)")
    args = parser.parse_args()

    if shutil.which("git") is None:
        sys.exit("fetch.py needs git on your PATH (any version from the last five years).")
    lock = json.loads(LOCK.read_text())
    skills = lock["skills"]
    unknown = [s for s in args.slugs if s not in skills]
    if unknown:
        sys.exit(f"Unknown skill: {', '.join(unknown)}. Run `python3 compare.py list` to see the collection.")
    chosen = args.slugs or sorted(skills)
    target = home() / "skills"

    if args.check:
        # Named skills must be installed; without names, check whatever is installed.
        checked = chosen if args.slugs else [s for s in chosen if (target / s).is_dir()]
        bad = [s for s in checked if not installed_ok(target / s, skills[s]["files"])]
        print(f"{len(checked) - len(bad)} of {len(checked)} installed skills in {target} match the lock"
              + ("" if args.slugs else f" ({len(skills) - len(checked)} not installed)") + ".")
        if bad:
            print("Missing or changed: " + ", ".join(bad) + "\nRun `python3 -I fetch.py " + " ".join(bad) + "` to repair them.")
        sys.exit(1 if bad else 0)

    status = {slug: installed_ok(target / slug, skills[slug]["files"]) for slug in chosen}

    todo = [s for s in chosen if args.force or not status[s]]
    if not todo:
        print(f"All {len(chosen)} skills are installed and verified in {target}.")
        return
    for slug in todo:
        if not all(safe_dest(f["dest"]) for f in skills[slug]["files"]):
            sys.exit(f"Refusing {slug}: the lock names a path outside its folder.")

    by_repo = {}
    for slug in todo:
        for f in skills[slug]["files"]:
            by_repo.setdefault(f["repo"], set()).add(f["path"])
    total = sum(len(skills[s]["files"]) for s in todo)
    print(f"Fetching {len(todo)} skill{'' if len(todo) == 1 else 's'} ({total:,} files) from {len(by_repo)} repositories into {target}")

    scratch_root = home() / ".tmp"
    scratch_root.mkdir(parents=True, exist_ok=True)
    scratch = Path(tempfile.mkdtemp(prefix="fetch-", dir=scratch_root))
    blobs, failed_repos = {}, {}
    try:
        with cf.ThreadPoolExecutor(max(1, args.jobs)) as pool:
            jobs = {pool.submit(pull_repo, repo, lock["commits"][repo], paths, scratch): repo for repo, paths in by_repo.items()}
            for job in cf.as_completed(jobs):
                repo = jobs[job]
                try:
                    blobs[repo] = job.result()
                except Exception as error:  # network, missing commit, or git error: report and keep going
                    failed_repos[repo] = str(error)
                    print(f"  ✗ {repo}: {error}")

        installed, failed = [], {}
        for slug in todo:
            stage = scratch / "stage" / slug
            problems = []
            for f in skills[slug]["files"]:
                data = blobs.get(f["repo"], {}).get(f["path"])
                if data is None:
                    problems.append(f"{f['path']} not downloaded")
                    continue
                if f.get("strip"):
                    data = strip_frontmatter(data.decode("utf-8", "replace"), STRIP_KEYS).encode()
                if hashlib.sha256(data).hexdigest() != f["sha256"]:
                    problems.append(f"{f['dest']} does not match its SHA-256")
                    continue
                out = stage / f["dest"]
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(data)
            if problems:
                failed[slug] = problems
                continue
            target.mkdir(parents=True, exist_ok=True)
            old = target / slug
            trash = scratch / "old" / slug
            if old.exists():
                trash.parent.mkdir(parents=True, exist_ok=True)
                old.rename(trash)
            stage.rename(old)
            installed.append(slug)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)

    size = sum(f["size"] for s in installed for f in skills[s]["files"])
    print(f"Installed {len(installed)} skill{'' if len(installed) == 1 else 's'} ({size / 1e6:.1f} MB). Every file matched its pinned SHA-256.")
    if failed:
        print(f"Not installed ({len(failed)}): " + ", ".join(sorted(failed)))
        for slug, problems in sorted(failed.items()):
            print(f"  {slug}: {problems[0]}" + (f" (+{len(problems) - 1} more)" if len(problems) > 1 else ""))
        print("Run fetch.py again to retry. If a skill keeps failing, its upstream commit may be gone: please open an issue.")
        sys.exit(1)


if __name__ == "__main__":
    main()
