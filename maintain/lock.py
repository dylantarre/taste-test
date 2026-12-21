#!/usr/bin/env python3
"""Pin every staged skill file to its upstream repo, commit, and path, then write skills.lock.json.

  python3 -I maintain/lock.py <scratch> [--out <path>]

Run it after refresh.py clone + stage and a review of every change. Each staged file is mapped back to its
upstream path with manifest.txt's path rules, and its git blob hash must equal the blob in the clone's
commit. SKILL*.md files whose header hooks were stripped match after the same strip is applied to the
upstream text. fetch.py later downloads exactly these blobs and checks each one against its SHA-256.
"""
import hashlib
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOCK = HERE.parent / "skills/taste-test/skills.lock.json"
sys.path.insert(0, str(HERE))
from refresh import git, manifest  # noqa: E402

STRIP_KEYS = json.loads((HERE / "drops.json").read_text())["strip_frontmatter_keys"]
NOTE = ("Every file Taste Test installs: upstream repo, pinned commit, path, destination, and SHA-256 of the bytes written. "
        "strip=true means hook and tool-permission keys were removed from a SKILL.md header. Built by maintain/lock.py; read by fetch.py.")


def blob_sha(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def strip_frontmatter(text, keys):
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


def tree(clone):
    """({path: (mode, blob sha)}, {every directory}) for the checked-out commit, read from the clone itself."""
    out = git("ls-tree", "-r", "-z", "HEAD", cwd=clone).stdout
    entries, dirs = {}, set()
    for item in filter(None, out.split("\0")):
        meta, path = item.split("\t", 1)
        mode, kind, sha = meta.split()
        if kind == "blob":
            entries[path] = (mode, sha)
            parts = path.split("/")
            dirs.update("/".join(parts[:i]) for i in range(1, len(parts)))
    return entries, dirs


def candidates(spec, dest, entries, dirs):
    path, _, rename = spec.partition("=>")
    if path == ".":
        return [dest]
    base = path.rstrip("/")
    if base in dirs:
        if path.endswith("/"):
            return [f"{base}/{dest}"]
        name = base.rsplit("/", 1)[-1]
        return [base + dest[len(name):]] if dest.startswith(name + "/") else []
    return [path] if base in entries and dest == (rename or base.rsplit("/", 1)[-1]) else []


def main(scratch, out=LOCK):
    rows = manifest()
    clones, staged = scratch / "clones", scratch / "stage"
    commits, trees = {}, {}
    for repo in sorted({r["repo"] for r in rows}, key=str.lower):
        clone = clones / repo.replace("/", "__")
        commits[repo] = git("rev-parse", "HEAD", cwd=clone).stdout.strip()
        trees[repo] = tree(clone)
    skills, problems = {}, []
    for folder in sorted(d for d in staged.iterdir() if d.is_dir()):
        slug = folder.name
        specs = [(r["repo"], s) for r in rows if r["slug"] == slug for s in r["paths"]]
        if not specs:
            problems.append(f"{slug}: not in manifest.txt")
            continue
        files = []
        for local in sorted(p for p in folder.rglob("*") if p.is_file()):
            dest = local.relative_to(folder).as_posix()
            data = local.read_bytes()
            found = None
            for repo, spec in specs:
                entries, dirs = trees[repo]
                for src in candidates(spec, dest, entries, dirs):
                    mode, sha = entries.get(src, (None, None))
                    if not sha or mode == "120000":
                        continue
                    if sha == blob_sha(data):
                        found = {"repo": repo, "path": src, "dest": dest}
                    elif local.name.startswith("SKILL"):
                        clone = clones / repo.replace("/", "__")
                        upstream = subprocess.run(["git", "cat-file", "blob", sha], cwd=clone, capture_output=True).stdout
                        if strip_frontmatter(upstream.decode("utf-8", "replace"), STRIP_KEYS).encode() == data:
                            found = {"repo": repo, "path": src, "dest": dest, "strip": True}
                    if found:
                        break
                if found:
                    break
            if not found:
                problems.append(f"{slug}: no upstream match for {dest}")
                continue
            found["sha256"] = hashlib.sha256(data).hexdigest()
            found["size"] = len(data)
            files.append(found)
        skills[slug] = files
    used = sorted({f["repo"] for files in skills.values() for f in files}, key=str.lower)
    lines = ["{", ' "version": 1,', f' "generated": "{date.today().isoformat()}",', f' "note": {json.dumps(NOTE)},', ' "commits": {']
    lines += [f'  {json.dumps(r)}: "{commits[r]}"' + ("," if i < len(used) - 1 else "") for i, r in enumerate(used)]
    lines += [" },", ' "skills": {']
    for i, (slug, files) in enumerate(sorted(skills.items())):
        lines.append(f'  {json.dumps(slug)}: {{"files": [')
        lines += ["   " + json.dumps(f, ensure_ascii=False) + ("," if j < len(files) - 1 else "") for j, f in enumerate(files)]
        lines.append("  ]}" + ("," if i < len(skills) - 1 else ""))
    lines += [" }", "}"]
    if problems:
        print(f"{len(problems)} problems; lock not written:")
        for p in problems[:80]:
            print("  " + p)
        sys.exit(1)
    out.write_text("\n".join(lines) + "\n")
    total = sum(len(f) for f in skills.values())
    size = sum(x["size"] for f in skills.values() for x in f)
    print(f"Wrote {out}: {len(skills)} skills, {total} files, {size / 1e6:.1f} MB from {len(used)} repos")


if __name__ == "__main__":
    args = sys.argv[1:]
    out = LOCK
    if "--out" in args:
        i = args.index("--out")
        out = Path(args[i + 1]).resolve()
        del args[i:i + 2]
    if len(args) != 1:
        sys.exit(__doc__)
    main(Path(args[0]).resolve(), out)
