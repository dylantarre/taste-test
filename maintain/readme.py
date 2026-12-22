#!/usr/bin/env python3
"""Rewrite the skill tables in README.md from skills/taste-test/catalog.json.

  python3 -I maintain/readme.py           rewrite the block between <!-- skills:start --> and <!-- skills:end -->
  python3 -I maintain/readme.py --check   exit 1 if README.md is out of date
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "skills/taste-test/catalog.json"
README = ROOT / "README.md"
START, END = "<!-- skills:start -->", "<!-- skills:end -->"
sys.path.insert(0, str(CATALOG.parent))
from compare import popularity  # noqa: E402

GROUPS = [
    ("Page and product builders", "Landing pages, websites, app screens, dashboards and components."),
    ("Terminal apps", "Command lines, keyboard controls and layouts on a character grid."),
    ("Charts, documents and presentations", "Data visualization, diagrams, reports and slide decks."),
    ("Illustration, 3D and pixel art", "Drawings, scenes, shaders, sprites and tilesets."),
    ("Graphics and identity", "Posters, social posts, email, logos, icons and brand systems."),
    ("Motion and video", "UI animation, product films and motion graphics."),
    ("Rules, references, reviews and fixes", "Checklists, critiques and reference collections."),
]


def group(rec):
    first = rec["jobs"][0]
    if first == "tui":
        return 1
    if first in {"chart", "document", "slides", "diagram"}:
        return 2
    if first in {"illustration", "3d", "pixel"}:
        return 3
    if first in {"logo", "icon", "brand", "poster", "graphic", "social", "email"}:
        return 4
    if rec["kind"] == "motion" or first in {"motion", "video"}:
        return 5
    if rec["kind"] in {"rules", "reference", "reviews", "fixes"}:
        return 6
    return 0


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
        out.append(f"<summary><b>{title}</b> ({len(rows)}) · {blurb}</summary>\n")
        out.append("| | Skill | By | Stars | Score | Made for | Look |")
        out.append("|--:|---|---|--:|:-:|---|---|")
        for n, s in enumerate(rows, 1):
            stars = short(s.get("stars")) + ("†" if s.get("collection") else "")
            gem = " 💎" if s.get("tier") == "gem" else ""
            jobs = ", ".join((s.get("jobs") or [])[:3])
            out.append(f"| {n} | [{cell(s['name'])}]({link(s)}){gem} | {cell(s.get('by', ''))} | {stars} | {s.get('quality', '?')}/5 | "
                       f"{cell(jobs)} | {cell(look(s))} |")
        out.append("\n</details>\n")
    out.append("💎 marks smaller projects selected at review, usually rated 4 or 5 out of 5. "
               "† marks stars shared by an entire collection. Scores range from 2 (generic advice) to 5 (distinctive, well-executed guidance). "
               f"Stars refresh weekly. Last catalog review {json.loads(CATALOG.read_text()).get('updated')}.")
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
