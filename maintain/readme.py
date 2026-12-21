#!/usr/bin/env python3
"""Rewrite the skill tables in README.md from skills/taste-test/catalog.json.

  python3 -I maintain/readme.py           rewrite the block between <!-- skills:start --> and <!-- skills:end -->
  python3 -I maintain/readme.py --check   exit 1 if README.md is out of date
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "skills/taste-test/catalog.json"
README = ROOT / "README.md"
START, END = "<!-- skills:start -->", "<!-- skills:end -->"
GROUPS = [
    ("Page and product builders", "Landing pages, websites, app screens, dashboards, and components."),
    ("Specialists", "Slides, diagrams, logos, icons, posters, and brand systems."),
    ("Motion and video", "UI animation, product films, and motion graphics."),
    ("Rules, references, reviews, and fixes", "Checklists and critics that sharpen a design, and references that feed one."),
]
SPECIAL = {"slides", "diagram", "logo", "icon", "brand", "poster", "graphic"}


def group(rec):
    first = (rec.get("jobs") or [""])[0]
    if rec.get("kind") == "motion" or first in {"video", "motion"}:
        return 2
    if rec.get("kind") == "specialty" or first in SPECIAL:
        return 1
    if rec.get("kind") in {"rules", "reference", "reviews", "fixes"}:
        return 3
    return 0


def popularity(rec):
    stars, installs = rec.get("stars") or 0, rec.get("installs") or 0
    effective = max(installs, stars * 0.2) if rec.get("collection") else max(stars, installs * 0.1)
    return math.log10(max(effective, 10))


def short(n):
    if not n:
        return "—"
    return f"{n / 1000:.1f}K".replace(".0K", "K") if n >= 1000 else str(n)


def link(rec):
    first = (rec.get("paths") or "").split()[:1]
    path = first[0].partition("=>")[0] if first else "."
    if path != "." and path.endswith("/"):
        return f"https://github.com/{rec['repo']}/tree/HEAD/{path.rstrip('/')}"
    return f"https://github.com/{rec['repo']}"


def look(rec):
    text = rec.get("look") or ""
    return text[:1].upper() + text[1:]


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def tables(skills):
    out = []
    for i, (title, blurb) in enumerate(GROUPS):
        rows = sorted((s for s in skills if group(s) == i), key=lambda s: -popularity(s))
        out.append(f"<details{' open' if i == 0 else ''}>")
        out.append(f"<summary><b>{title}</b> ({len(rows)}): {blurb}</summary>\n")
        out.append("| | Skill | By | Stars | Score | Made for | Look |")
        out.append("|--:|---|---|--:|:-:|---|---|")
        for n, s in enumerate(rows, 1):
            stars = short(s.get("stars")) + ("†" if s.get("collection") else "")
            gem = " 💎" if s.get("tier") == "gem" else ""
            jobs = ", ".join((s.get("jobs") or [])[:3])
            out.append(f"| {n} | [{cell(s['name'])}]({link(s)}){gem} | {cell(s.get('by', ''))} | {stars} | {s.get('quality', '?')}/5 | "
                       f"{cell(jobs)} | {cell(look(s))} |")
        out.append("\n</details>\n")
    out.append("💎 gem: under 1,000 stars, rated 4 or 5 out of 5 in review. † stars count the whole repository the skill lives in. "
               "Score: a review of the skill's own files, from 2 (generic advice) to 5 (specific, distinctive, and well made). "
               f"Stars refresh weekly; last catalog review {json.loads(CATALOG.read_text()).get('updated')}.")
    return "\n".join(out)


def main():
    skills = json.loads(CATALOG.read_text())["skills"]
    text = README.read_text()
    head, _, rest = text.partition(START)
    _, _, tail = rest.partition(END)
    if not rest or END not in rest:
        sys.exit(f"README.md needs {START} and {END} markers")
    new = f"{head}{START}\n{tables(skills)}\n{END}{tail}"
    if "--check" in sys.argv:
        if new != text:
            sys.exit("README.md skill tables are out of date: run python3 -I maintain/readme.py")
        print("README.md is up to date")
        return
    if new != text:
        README.write_text(new)
        print("Updated README.md")
    else:
        print("README.md already up to date")


if __name__ == "__main__":
    main()
