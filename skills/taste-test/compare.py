#!/usr/bin/env python3
"""Taste Test: route a design brief to the design skills that fit it, then build a side-by-side comparison."""
import argparse
import html
import json
import math
import os
import random
import re
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

JOBS = ["landing", "website", "product", "dashboard", "mobile", "component", "slides", "diagram", "logo",
        "icon", "brand", "video", "motion", "poster", "graphic", "email", "review", "fix",
        "illustration", "3d", "social", "chart", "document", "pixel", "tui"]
QUALITY_WEIGHT = {5: 1.0, 4: 0.85, 3: 0.6, 2: 0.3, 1: 0.1}
MODEL_LABEL = {"claude": "Claude", "gpt": "GPT", "gemini": "Gemini"}
SLOT_LABEL = {"fit": "Best fit", "modern": "Modern", "gem": "Gem", "wild": "Wildcard", "added": "Requested"}
MODERN_DAYS = 120
JEV_ENDPOINT = "https://openrouter.ai/api/alpha/decisions"
JEV_MODEL = "typesafe/jev-1.13"
# Wildcards come from neighbouring jobs: unexpected, but still able to make the thing that was asked for.
ADJACENT = {
    "landing": {"motion", "video", "poster", "graphic", "brand", "product", "slides"},
    "website": {"motion", "video", "poster", "graphic", "brand", "landing"},
    "product": {"motion", "landing", "diagram", "brand", "mobile", "dashboard"},
    "dashboard": {"diagram", "motion", "product", "poster", "slides"},
    "mobile": {"motion", "product", "landing", "brand", "icon"},
    "component": {"motion", "product", "brand", "icon"},
    "slides": {"poster", "graphic", "diagram", "landing", "video", "brand"},
    "diagram": {"slides", "poster", "graphic", "landing", "dashboard"},
    "logo": {"poster", "graphic", "brand", "motion", "icon", "landing"},
    "icon": {"logo", "brand", "graphic", "motion", "component"},
    "brand": {"logo", "poster", "graphic", "landing", "slides", "motion"},
    "video": {"motion", "landing", "slides", "poster"},
    "motion": {"video", "landing", "component", "poster"},
    "poster": {"logo", "brand", "graphic", "slides", "landing", "video"},
    "graphic": {"logo", "brand", "poster", "slides", "landing"},
    "email": {"landing", "poster", "brand", "document"},
    "illustration": {"graphic", "poster", "pixel", "3d", "icon"},
    "3d": {"illustration", "motion", "pixel", "video"},
    "social": {"poster", "graphic", "brand", "illustration"},
    "chart": {"diagram", "dashboard", "document"},
    "document": {"slides", "chart", "diagram", "graphic"},
    "pixel": {"illustration", "3d", "icon", "motion"},
    "tui": set(),  # A terminal design must work on a character grid, including wildcard picks.
}
# Supplement jobs with few specialists at a lower weight.
STANDIN = {"email": {"landing": 0.7, "component": 0.6}}

# Jev answers each question with a probability (noul) or a score: the index of the matching criterion, 0-4.
JEV_JOBS = {
    "landing": "a marketing landing page, launch page, or single promotional web page",
    "website": "a multi-page website, portfolio, blog, or documentation site",
    "product": "an app or SaaS product screen or flow (settings, editor, onboarding, forms, checkout)",
    "dashboard": "a data dashboard, admin panel, analytics view, or data-heavy table",
    "mobile": "a mobile app screen for iOS or Android",
    "component": "a single UI component or small widget (button, card, modal, picker, navigation)",
    "slides": "a slide deck or presentation",
    "diagram": "a diagram, flowchart, architecture map, or visual explainer of a system",
    "logo": "a logo, wordmark, monogram, or brand mark",
    "icon": "an icon or icon set",
    "brand": "a brand identity system (palette, type, voice, brand guidelines)",
    "video": "a video, animated explainer, product film, or motion-graphics piece",
    "motion": "UI animation, transitions, or micro-interactions as the main subject",
    "poster": "a poster, flyer, album cover, or printed graphic",
    "illustration": "a drawing, illustration, editorial vignette, line art, or spot illustration",
    "3d": "a 3D scene, WebGL render, spatial diorama, or shader artwork",
    "social": "a social media post, carousel, Open Graph link preview, or platform thumbnail",
    "chart": "a data visualization, chart, graph, plot, or series of quantitative figures",
    "document": "a typeset document, PDF, report, white paper, README, or print layout",
    "pixel": "pixel art, a game sprite, tileset, or pixel scene",
    "tui": "a terminal user interface, command-line tool, or interactive text-mode app",
    "email": "an email or newsletter",
}
KEYWORDS = {
    "landing": r"landing|launch page|marketing page|home ?page|hero|waitlist|pricing page|sign-?up page",
    "website": r"website|\bsite\b|portfolio|\bblog\b|docs site|multi-page",
    "product": (r"\bapp\b|saas|settings|editor|onboarding|\bforms?\b|checkout|\bflow\b|screen|\btool\b|workspace|inbox|"
                r"\b(?:user|team|account|member|order|content) management\b|\bpermissions\b|\baccess control\b|"
                r"\b(?:accounts?|profile|billing|members?|users?|roles?|log-?in|sign-?in|search results) pages?\b|"
                r"\blists? of\b.{0,40}\b(?:filters?|sort(?:ing|able)?|search)\b"),
    "dashboard": (r"dashboard|admin|analytics|metrics|\bkpis?\b|\btables?\b|monitor|\bdata[ -]?grids?\b|"
                  r"\b(?:user|team|account|member|order|content) management\b|"
                  r"\blists? of\b.{0,40}\b(?:filters?|sort(?:ing|able)?|bulk)\b"),
    "mobile": r"mobile|\bios\b|android|iphone|phone app|watch ?os",
    "component": r"component|button|\bcard\b|modal|dropdown|nav ?bar|widget|toast|picker|tooltip",
    "slides": r"slides?|\bdeck\b|presentation|keynote|\bppt\b",
    "diagram": r"diagram|flow ?chart|architecture|sequence|\berd\b|org chart|system map|infographic",
    "logo": r"\blogo|wordmark|monogram|brand ?mark|lockup",
    "icon": r"\bicons?\b|glyph|favicon",
    "brand": r"\bbrand|identity|style ?guide|brand ?kit",
    "video": r"video|\bfilm\b|trailer|promo|\breel\b|motion graphics|animated explainer",
    "motion": r"animat|transition|micro-?interaction|\bmotion\b|hover effect|scroll effect",
    "poster": r"poster|flyer|\bcover\b|album art|\bprint\b|banner",
    "illustration": r"\billustrat(?:e|ed|ion|ions|ive)\b|\bdrawings?\b|line[ -]?art|papercraft|\bsketch(?:es)?\b|\bdoodle",
    "3d": r"\b3[ -]?d\b|three[ .-]?js|webgl|\bglsl\b|\bshaders?\b|\bdioramas?\b|three[- ]dimensional",
    "social": (r"\bsocial[ -](?:media|post|graphic|card|preview|image|sharing)|\b(?:instagram|tiktok|xiaohongshu|linkedin|twitter)\b|"
               r"\b(?:x|ig|facebook|bluesky)[ -](?:post|thread|carousel|card|banner|cover)|\b(?:og|open[ -]?graph)[ -]?(?:image|card|preview|cover)|"
               r"\blink preview|\bthumbnails?\b|\bcarousel post"),
    "chart": (r"\bcharts?\b|(?<!open )(?<!open-)\bgraphs?\b|\bplots?\b|\bscatter[ -]?plots?\b|data[ -]?vi[sz]|\bheat[ -]?maps?\b|"
              r"\bhistograms?\b|\bsparklines?\b|\bslopegraphs?\b"),
    "document": (r"\bpdfs?\b|\bdocuments?\b|\breports?\b|\bwhite[ -]?papers?\b|\breadme\b|"
                 r"\btypeset|\bone[ -]?pager\b|\bprint[ -]layout|\bbooklet"),
    "pixel": r"pixel[ -]?(?:art|ated|scene|artist|game|sprite)|\bsprites?\b|\btile[ -]?sets?\b|\b(?:8|16)[ -]?bit\b",
    "tui": r"\b(?:tuis?|clis?|terminals?|ncurses|ratatui|bubbletea|command[ -]?line|text[ -]?mode|shell prompt|repl|lazygit|btop|htop|fzf)\b",
    "email": r"e-?mail|newsletter",
}
EXISTING = r"redesign|polish|\bfix\b|improve|refresh|clean ?up|audit|existing|current|deslop|unslop"
LOUD = r"\bloud\b|\bbold\b|\bwild\b|experimental|playful|brutal|weird|\bedgy\b|unexpected|maximal"
QUIET = r"\bcalm\b|minimal|\bquiet\b|\bclean\b|corporate|enterprise|conservative|sober"


# ---------- collection ----------

def skill_home():
    """Where fetch.py installs the skills: ~/.taste-test/skills, or $TASTE_TEST_HOME/skills."""
    return Path(os.environ.get("TASTE_TEST_HOME") or Path.home() / ".taste-test").expanduser() / "skills"


def load(catalog_path, root, installed_only=True):
    """Return {slug: record}. The catalog describes every skill; fetch.py puts their files under root."""
    records = {h["slug"]: h for h in json.loads(catalog_path.read_text())["skills"]}
    present = {d.name for d in root.iterdir() if d.is_dir() and not d.name.startswith(".")} if root.is_dir() else set()
    for slug in present:
        if slug in {"current", "index"} or slug.startswith("independent-"):
            raise ValueError(f"Skill folder collides with a reserved output name: {slug}")
        records.setdefault(slug, {"slug": slug, "name": slug, "by": "", "stars": 0, "installs": None, "tier": "unlisted",
                                  "quality": 3, "jobs": [], "kind": "builds", "model": None, "overlap": None,
                                  "entry": "SKILL.md or README", "how": "Not in catalog.json: inspect its entry point.",
                                  "run_scripts": [], "needs": "unknown", "created": "", "collection": False})
    for slug, rec in records.items():
        rec["installed"] = slug in present
    if not installed_only:
        return records
    entries = {slug: rec for slug, rec in records.items() if rec["installed"]}
    if not entries:
        raise ValueError(f"No skills installed in {root}.\n"
                         f"Run: python3 -I {Path(__file__).resolve().parent / 'fetch.py'}   (about 124 MB, pinned and verified)")
    return entries


def popularity(rec):
    stars = rec.get("stars") or 0
    installs = rec.get("installs") or 0
    effective = max(installs, stars * 0.2) if rec.get("collection") else max(stars, installs * 0.1)
    return math.log10(max(effective, 10))


# ---------- classification ----------

def jev_key():
    return os.environ.get("OPENROUTER_API_KEY")


def classify_jev(ask, key, timeout=8):
    noul = lambda what: {"type": "noul", "instructions": f"Is the main thing to design {what}?",
                         "criteria": {"true": "Yes, that is what the request asks to design",
                                      "false": "No, or only as a minor part of it"}}
    questions = {f"job_{job}": noul(what) for job, what in JEV_JOBS.items()}
    questions["existing"] = {"type": "noul", "instructions": "Is this a redesign, polish, audit, or fix of something that already exists, rather than something new?",
                             "criteria": {"true": "It changes an existing design", "false": "It is a new design"}}
    questions["expressive"] = {"type": "score", "instructions": "How bold or experimental should the visual style be?",
                               "criteria": ["Quiet, utilitarian, conventional", "Mostly conventional with some character",
                                            "Balanced", "Distinctive and art-directed", "Bold, experimental, unexpected"]}
    body = json.dumps({"model": JEV_MODEL, "state": {"design_request": ask}, "questions": questions}).encode()
    req = urllib.request.Request(JEV_ENDPOINT, data=body, headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    answers = json.load(urllib.request.urlopen(req, timeout=timeout)).get("answers", {})
    value = lambda k: (answers.get(k) or {}).get("noul" if k != "expressive" else "score")
    weights = {job: float(value(f"job_{job}") or 0) for job in JEV_JOBS}
    weights["graphic"] = weights["poster"]
    bold = value("expressive")
    return weights, float(value("existing") or 0), (float(bold) + 1) if bold is not None else 3.0


def classify_keywords(ask):
    text = ask.lower()
    weights = {job: (0.9 if re.search(pattern, text) else 0.0) for job, pattern in KEYWORDS.items()}
    # "Terminal" is also a place or a payment device. "Bubble tea" on its own is a drink.
    if re.search(r"\b(?:airport|payment|card|bus|ferry|train|rail|pos|point.of.sale) terminals?\b", text):
        weights["tui"] = 0.9 if re.search(KEYWORDS["tui"], re.sub(r"\bterminals?\b", "", text)) else 0.0
    if re.search(r"\b(?:flow|org|organization|organisational|organizational)[ -]?charts?\b", text):
        weights["diagram"], weights["chart"], weights["product"] = 0.9, 0.0, 0.0
    # The surface wins over words that describe its content ("CLI dashboard", "social card").
    surface = re.search(r"\b(landing page|website|home ?page|logo|poster|pitch deck|blog post) (?:for|about|showcasing)\b", text)
    if surface:
        # Only use the deliverable before "for": a poster for an animation is still a poster.
        text = text[:surface.end(1)]
        weights = {job: (0.9 if re.search(pattern, text) else 0.0) for job, pattern in KEYWORDS.items()}
    if weights["tui"]:
        weights = {job: w if job == "tui" else 0.0 for job, w in weights.items()}
    elif weights["social"]:
        weights["component"] = weights["poster"] = weights["product"] = 0.0
    elif weights["email"] and not (weights["landing"] or weights["website"]):
        weights["product"] = weights["component"] = 0.0
    elif weights["document"]:
        weights["dashboard"] = weights["poster"] = 0.0
    elif weights["pixel"] or weights["3d"]:
        weights["product"] = 0.0
    if weights["chart"] and not re.search(r"dashboard|admin", text):
        weights["dashboard"] = 0.0
    weights["graphic"] = weights["poster"]
    if not any(weights.values()):
        weights.update(landing=0.5, product=0.5)
    existing = 0.8 if re.search(EXISTING, text) else 0.1
    expressive = 4.5 if re.search(LOUD, text) else 2.0 if re.search(QUIET, text) else 3.0
    return weights, existing, expressive


def classify(ask, jobs, use_jev):
    if jobs:
        weights = {job: (1.0 if job in jobs else 0.0) for job in JOBS}
        existing = 0.9 if {"fix", "review"} & set(jobs) else 0.1
        return {"classifier": "manual", "weights": weights, "existing": existing, "expressive": 3.0, "note": ""}
    note = ""
    if use_jev:
        key = jev_key()
        if key:
            try:
                started = time.time()
                weights, existing, expressive = classify_jev(ask, key)
                return {"classifier": "jev", "weights": weights, "existing": existing, "expressive": expressive,
                        "note": f"Jev {JEV_MODEL} in {round((time.time() - started) * 1000)} ms"}
            except (urllib.error.URLError, OSError, ValueError, KeyError) as error:
                note = f"Jev unavailable ({error}); used keywords"
        else:
            note = "No OPENROUTER_API_KEY; used keywords"
    weights, existing, expressive = classify_keywords(ask)
    return {"classifier": "keywords", "weights": weights, "existing": existing, "expressive": expressive, "note": note}


# ---------- routing ----------

def fit(rec, weights):
    """How well a skill's job tags match the weighted jobs; earlier tags are its stronger ones."""
    best = 0.0
    for i, job in enumerate(rec.get("jobs") or []):
        position = (1.0, 0.95, 0.9)[i] if i < 3 else 0.85
        best = max(best, weights.get(job, 0.0) * position)
    return best


def route(entries, cls, size=12, wild=None, seed=None, models="mixed", swaps=None, add=(), exclude=(), today=None, home="claude"):
    today = today or date.today()
    rng = random.Random(seed)
    base = {job: float(w or 0) for job, w in cls["weights"].items()}
    peak = max(base.values(), default=0)
    if peak <= 0:  # the classifier found no job: fall back to general UI
        base.update(landing=0.5, product=0.5)
    elif peak < 0.3:  # an unsure classifier keeps its ranking but still reaches the fit floor
        base = {job: w * 0.6 / peak for job, w in base.items()}
    # Strong terminal requests must stay in a character grid, even for an audit.
    terminal = base.get("tui", 0) >= max(0.5, max(base.values()) * 0.85)
    weights = {"tui": base["tui"]} if terminal else dict(base)
    if cls["existing"] >= 0.5 and not terminal:
        weights["fix"] = max(weights.get("fix", 0), cls["existing"] * 0.9)
        weights["review"] = max(weights.get("review", 0), cls["existing"] * 0.8)
    peak, borrowed = max(base.values()), {}
    for job, lend in STANDIN.items():
        if not terminal and base.get(job, 0) >= 0.5 * peak:
            for other, share in lend.items():
                if weights.get(other, 0) < base[job] * share:
                    weights[other], borrowed[other] = base[job] * share, job
    top = max(weights.values()) or 1.0
    pops = {slug: popularity(rec) for slug, rec in entries.items()}
    pmax, pmin = max(pops.values()), min(pops.values())
    pnorm = {slug: (p - pmin) / ((pmax - pmin) or 1) for slug, p in pops.items()}
    scored = {}
    for slug, rec in entries.items():
        if slug in exclude:
            continue
        f = fit(rec, weights)
        if cls["existing"] < 0.5 and rec.get("kind") == "reviews":
            f *= 0.8
        scored[slug] = {"fit": f, "rel": f / top, "q": QUALITY_WEIGHT.get(rec.get("quality", 3), 0.5), "pop": pnorm[slug]}
    eligible = [s for s, v in scored.items() if v["rel"] >= 0.5 and v["fit"] >= 0.3]
    if sum(entries[s].get("quality", 3) >= 3 for s in eligible) >= 5:  # thin skills only fill niche jobs
        eligible = [s for s in eligible if entries[s].get("quality", 3) >= 3]
    expressive = round(min(max(cls["expressive"], 1), 5))
    wild_n = wild if wild is not None else {1: 1, 2: 1, 3: 2, 4: 2, 5: 3}[expressive]
    if size < 1 or wild_n < 0 or len(set(add)) > size:
        raise ValueError("Use a positive size, enough slots for --add, and a nonnegative wildcard count.")
    wild_n = 0 if terminal else min(wild_n, size // 3)
    gem_n = modern_n = max(1, round(size / 6))
    picks, groups = [], set()

    def take(slug, slot, why):
        rec = entries[slug]
        if any(p["slug"] == slug for p in picks) or (rec.get("overlap") and rec["overlap"] in groups):
            return False
        picks.append({"slug": slug, "slot": slot, "why": why})
        if rec.get("overlap"):
            groups.add(rec["overlap"])
        return True

    def jobs_hit(slug):
        hits = [j for j in entries[slug].get("jobs", []) if weights.get(j, 0) >= 0.5 * top]
        return ", ".join(f"{j} (for {borrowed[j]})" if j in borrowed else j for j in hits[:3]) or "general"

    if terminal and not eligible and not add:
        raise ValueError("No terminal specialists available. Install a skill tagged tui, such as tui-design.")
    for slug in add:
        if slug not in entries:
            raise ValueError(f"Unknown or uninstalled skill: {slug}")
        take(slug, "added", "requested")

    def rank(s):
        # Direct matches outrank borrowed options, even in niche categories.
        direct = any(base.get(job, 0) >= peak * 0.5 for job in entries[s].get("jobs", []))
        return (not direct, -scored[s]["fit"] * scored[s]["q"] * (0.5 + 0.5 * scored[s]["pop"]))

    core = sorted(eligible, key=rank)
    modern = sorted((s for s in eligible if (entries[s].get("created") or "") and
                     (today - date.fromisoformat(entries[s]["created"])).days <= MODERN_DAYS),
                    key=lambda s: -(scored[s]["fit"] * scored[s]["q"]))
    gems = sorted((s for s in eligible if entries[s].get("tier") == "gem"), key=lambda s: -(scored[s]["fit"] * scored[s]["q"]))
    # Keep a best-fit slot in small comparisons and never exceed --size.
    core_n = min(max(1, size - wild_n - gem_n - modern_n - len(picks)), size - len(picks))
    for slug in core:
        if sum(p["slot"] == "fit" for p in picks) >= core_n:
            break
        take(slug, "fit", f"fits {jobs_hit(slug)}; scored {entries[slug].get('quality')}/5")
    for slug in modern:
        if len(picks) >= size - wild_n or sum(p["slot"] == "modern" for p in picks) >= modern_n:
            break
        take(slug, "modern", f"new since {entries[slug]['created']}; fits {jobs_hit(slug)}")
    for slug in gems:
        if len(picks) >= size - wild_n or sum(p["slot"] == "gem" for p in picks) >= gem_n:
            break
        take(slug, "gem", f"{entries[slug].get('stars', 0):,} stars, scored {entries[slug].get('quality')}/5; fits {jobs_hit(slug)}")
    for slug in core:  # backfill empty modern or gem slots with the next best fits
        if len(picks) >= size - wild_n:
            break
        take(slug, "fit", f"fits {jobs_hit(slug)}; scored {entries[slug].get('quality')}/5")
    # Wildcards: strong skills made for a neighbouring job (a film skill on a landing page), else any strong unpicked one.
    asked = [j for j, w in base.items() if w >= 0.5 * top and j not in {"review", "fix"}]
    near = set().union(*(ADJACENT.get(j, set()) for j in asked)) - set(asked) if asked else set()
    chosen = {p["slug"] for p in picks}
    pool = [s for s in scored if s not in chosen and entries[s].get("quality", 0) >= 4
            and entries[s].get("kind") in {"builds", "motion", "specialty", "fixes"}]
    neighbours = [s for s in pool if scored[s]["rel"] < 0.5 and near & set(entries[s].get("jobs") or [])]
    used = set()  # one wildcard per neighbouring job, so two film skills don't take both slots
    for _ in range(wild_n):
        source = neighbours if neighbours else pool
        reach = {s: set(entries[s].get("jobs") or []) & near for s in source}
        source = [s for s in source if not reach[s] or reach[s] - used] or source
        if not source or len(picks) >= size:
            break
        w = [scored[s]["q"] * (0.5 + scored[s]["pop"] / 2) for s in source]
        slug = rng.choices(source, weights=w)[0]
        used |= set(entries[slug].get("jobs") or []) & near
        for group in (neighbours, pool):
            if slug in group:
                group.remove(slug)
        own = entries[slug].get("jobs") or []
        made = "/".join([j for j in own if j in near][:2] or own[:2]) or "other"
        take(slug, "wild", f"unexpected: a {made} skill on this job" if scored[slug]["rel"] < 0.5 else "unexpected pick")
    # models: the family a skill was written for, else the agent's own (home) family; a swap or two for surprise
    others = [m for m in ("claude", "gpt", "gemini") if m != home]
    for p in picks:
        native = entries[p["slug"]].get("model")
        p["model"] = native if (models == "mixed" and native) else home
        if models == "mixed" and native and native != home:
            p["why"] += f"; written for {MODEL_LABEL[native]}"
    swaps = (1 if size >= 6 else 0) if swaps is None else swaps
    if models == "mixed":
        swappable = [p for p in picks if p["model"] == home and p["slot"] in {"fit", "gem"}]
        rng.shuffle(swappable)
        for i, p in enumerate(swappable[:swaps]):
            p["model"] = others[(i + rng.randrange(2)) % 2]
            p["why"] += f"; model swap: trying {MODEL_LABEL[p['model']]} for a different result"
    return picks


# ---------- gallery ----------

NOTE = re.compile(r"<!--\s*NOTE:?\s*(.*?)-->", re.S | re.I)


def page_note(page, limit=900):
    """The designer's note: the <!-- NOTE: ... --> comment each design page starts with."""
    found = NOTE.search(page.read_text(errors="replace")[:20000])
    text = " ".join(found[1].split()) if found else ""
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + "…"


def render(out, template, entries, selected, originals, baseline, title, states, picks=None, everything=False, blind=False):
    if picks:
        chosen = [p["slug"] for p in picks]
    elif selected:
        chosen = list(dict.fromkeys(selected))
    elif everything:
        chosen = [slug for slug, rec in entries.items() if rec.get("installed", True)]
    else:
        raise ValueError("Pass --selection <selection.json> from `route`, --only <slug> for a named run, or --all.")
    if not set(chosen).issubset(entries):
        raise ValueError("Unknown skill: " + ", ".join(sorted(set(chosen) - set(entries))))
    full = bool(picks) or everything
    if originals is None:
        originals = 1 if full else 0
    if full and originals < 1:
        raise ValueError("Full comparisons include one to three independent designs.")
    bylines = {p["slug"]: f"{SLOT_LABEL.get(p['slot'], p['slot'])} · {MODEL_LABEL.get(p.get('model'), 'Claude')}" for p in picks or []}
    variants = []
    if baseline:
        variants.append({"slug": "current", "name": "Current design", "byline": "Existing UI"})
    for slug in chosen:
        rec = entries[slug]
        variants.append({"slug": slug, "name": rec["name"], "byline": bylines.get(slug, "Skill design"),
                         "by": rec.get("by", ""), "repo": rec.get("repo", "")})
    variants.extend({"slug": f"independent-{i}", "name": f"Independent design {i}", "byline": "No skill · the agent's own taste"}
                    for i in range(1, originals + 1))
    for v in variants:
        page = out / f"{v['slug']}.html"
        if not page.is_file() or page.stat().st_size == 0:
            raise ValueError(f"Missing or empty design page: {page}")
        v["note"] = page_note(page)
        for device in ("desktop", "phone"):
            for ext in ("webp", "png", "jpg"):
                if (out / "thumbs" / f"{v['slug']}-{device}.{ext}").is_file():
                    v.setdefault("thumbs", {})[device] = f"thumbs/{v['slug']}-{device}.{ext}"
                    break
    # Escaping '<' keeps a name or note from closing the script element.
    data = json.dumps(variants, ensure_ascii=True).replace("<", r"\u003c")
    substitutions = {"__VARIANTS__": data, "__TITLE__": html.escape(title), "__STATES__": html.escape(states),
                     "__BLIND__": "1" if blind else "0"}
    content = re.sub(r"__VARIANTS__|__TITLE__|__STATES__|__BLIND__", lambda m: substitutions[m[0]], template.read_text())
    (out / "index.html").write_text(content)
    return len(variants)


# ---------- output helpers ----------

def show(rec, root):
    folder = root / rec["slug"]
    lines = [f"{rec['name']} ({rec['slug']}) by {rec.get('by') or '?'} · https://github.com/{rec.get('repo', '')}",
             f"Folder: {folder}" + ("" if rec.get("installed") else "  (not installed: run fetch.py " + rec["slug"] + ")"),
             f"Entry: {rec.get('entry')}",
             f"How: {rec.get('how')}",
             f"Needs: {rec.get('needs')}"]
    scripts = [s.replace("<dir>", str(folder)) for s in rec.get("run_scripts") or []]
    lines.append("Allowed scripts: " + ("none; apply its guidance by hand" if not scripts else ""))
    lines += [f"  {s}" for s in scripts]
    if rec.get("model"):
        lines.append(f"Written for: {MODEL_LABEL.get(rec['model'], rec['model'])} (use the newest model in that family)")
    lines.append(f"License: {rec.get('license') or 'none stated'}")
    lines.append(f"Safety: {rec.get('safety', '')}")
    return "\n".join(lines)


def ranked(entries, job=None, sort="popular"):
    rows = [r for r in entries.values() if not job or job in (r.get("jobs") or [])]
    key = {"popular": lambda r: -popularity(r), "stars": lambda r: -(r.get("stars") or 0), "installs": lambda r: -(r.get("installs") or 0),
           "quality": lambda r: (-(r.get("quality") or 0), -(r.get("stars") or 0)),
           "new": lambda r: r.get("created") or ""}[sort]
    return sorted(rows, key=key, reverse=(sort == "new"))


def table(entries, job=None, sort="popular"):
    rows = ranked(entries, job, sort)
    if not rows:
        return f"No skill is tagged for {job}. `route --job {job}` borrows skills from the nearest jobs."
    out = [f"{'#':>3}    {'slug':22} {'stars':>8} {'installs':>9}  tier     q  kind        jobs"]
    for i, r in enumerate(rows, 1):
        mark = "†" if r.get("collection") else " "
        here = "✓" if r.get("installed") else " "
        inst = f"{r['installs']:,}" if r.get("installs") else "—"
        out.append(f"{i:>3} {here}  {r['slug']:22} {r.get('stars') or 0:>7,}{mark} {inst:>9}  {r.get('tier', ''):7}  {r.get('quality', '?')}  "
                   f"{r.get('kind', ''):10}  {', '.join(r.get('jobs') or [])}")
    out.append("✓ installed · † stars count a whole collection, not only this skill · q = review score out of 5")
    return "\n".join(out)


def main():
    base = Path(__file__).resolve().parent
    catalog = base / "catalog.json"
    root = skill_home()
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    ls = sub.add_parser("list", help="Show every skill in the catalog, most popular first")
    ls.add_argument("--job", choices=JOBS, help="Only skills tagged for this job")
    ls.add_argument("--sort", choices=["popular", "stars", "installs", "quality", "new"], default="popular",
                    help="popular (default) ranks by stars, or by installs for skills inside collections")
    ls.add_argument("--installed", action="store_true", help="Only skills fetch.py has installed")
    ls.add_argument("--plain", action="store_true", help="Print slug<TAB>name only")
    sh = sub.add_parser("show", help="Print a skill's entry files, run instructions, allowed scripts, and safety notes")
    sh.add_argument("slugs", nargs="+")
    rt = sub.add_parser("route", help="Pick skills (and models) for a design brief")
    rt.add_argument("--ask", help="One sentence on what is being designed. Leave out client names and private details: "
                                  "with OPENROUTER_API_KEY set, it goes to the Jev classifier.")
    rt.add_argument("--job", action="append", choices=JOBS, help="Skip classification and use this job; repeat for several")
    rt.add_argument("--size", type=int, default=12, help="Number of skills (default 12)")
    rt.add_argument("--wild", type=int, help="Wildcard picks (default 1-3 from how bold the brief is)")
    rt.add_argument("--swaps", type=int, help="Picks to run on a different model family than usual (default 1)")
    rt.add_argument("--models", choices=["mixed", "single", "claude"], default="mixed",
                    help="mixed: Claude, GPT, and Gemini where available; single: only the --home family (claude = single on Claude)")
    rt.add_argument("--home", choices=["claude", "gpt", "gemini"], default="claude",
                    help="The family of the agent running the comparison (default claude; use gpt in Codex)")
    rt.add_argument("--add", action="append", default=[], metavar="SLUG", help="Always include this skill")
    rt.add_argument("--exclude", action="append", default=[], metavar="SLUG", help="Never include this skill")
    rt.add_argument("--seed", type=int, help="Repeat an earlier routing")
    rt.add_argument("--no-jev", action="store_true", help="Classify with keywords only, even with OPENROUTER_API_KEY set")
    rt.add_argument("--save", type=Path, help="Write selection.json here")
    build = sub.add_parser("build", help="Check the design pages and write the comparison gallery (index.html)")
    build.add_argument("out", type=Path)
    build.add_argument("--title", required=True)
    build.add_argument("--states", required=True, help="One line on what to look at, shown under the title")
    build.add_argument("--selection", type=Path, help="selection.json written by `route --save`")
    build.add_argument("--only", action="append", metavar="SLUG", help="Compare only the named slug; repeat to select several")
    build.add_argument("--all", action="store_true", help="Every installed skill")
    build.add_argument("--originals", type=int, choices=range(4), help="Number of independent designs produced")
    build.add_argument("--baseline", action="store_true", help="Include the existing design as current.html")
    build.add_argument("--blind", action="store_true", help="Open the gallery in blind mode: names hidden until you pick")
    args = parser.parse_args()
    try:
        if args.command == "list":
            entries = load(catalog, root, installed_only=args.installed)
            if args.plain:
                for rec in ranked(entries, args.job, args.sort):
                    print(f"{rec['slug']}\t{rec['name']}")
            else:
                print(table(entries, args.job, args.sort))
                have = sum(r["installed"] for r in entries.values())
                if have < len(entries):
                    print(f"{have} of {len(entries)} installed. Fetch the rest: python3 -I {base / 'fetch.py'}")
        elif args.command == "show":
            entries = load(catalog, root, installed_only=False)
            for slug in args.slugs:
                if slug not in entries:
                    raise ValueError(f"Unknown skill: {slug}. Run `python3 {base / 'compare.py'} list`.")
                print(show(entries[slug], root) + "\n")
        elif args.command == "route":
            if not args.ask and not args.job:
                raise ValueError("Pass --ask \"<what is being designed>\" or --job <job>.")
            entries = load(catalog, root)
            models, home = ("single", "claude") if args.models == "claude" else (args.models, args.home)
            cls = classify(args.ask or "", args.job, not args.no_jev)
            seed = args.seed if args.seed is not None else random.randrange(1, 10**6)
            picks = route(entries, cls, args.size, args.wild, seed, models, args.swaps, args.add, args.exclude, home=home)
            job_scores = sorted(((j, w) for j, w in cls["weights"].items() if w >= 0.3), key=lambda x: -x[1])
            print(f"Job: {', '.join(f'{j} {w:.2f}' for j, w in job_scores[:4]) or 'unclear'} · existing {cls['existing']:.2f} · "
                  f"boldness {cls['expressive']:.1f}/5 · {cls['classifier']}{' (' + cls['note'] + ')' if cls['note'] else ''} · seed {seed}")
            for i, p in enumerate(picks, 1):
                rec = entries[p["slug"]]
                print(f"{i:>2}. {p['slug']:22} {SLOT_LABEL[p['slot']]:9} {MODEL_LABEL[p['model']]:7} {rec['name']} — {p['why']}")
            families = sorted({MODEL_LABEL[p["model"]] for p in picks})
            print(f"{len(picks)} skills plus 1-3 independent designs, about {len(picks) * 0.09:.1f}-{len(picks) * 0.15:.1f}M tokens; "
                  f"models: {', '.join(families)}. Run each on the newest model in its family unless the skill names one.")
            total = len(load(catalog, root, installed_only=False))
            if len(entries) < total:
                print(f"Routed among the {len(entries)} installed skills of {total}. Fetch the rest: python3 -I {base / 'fetch.py'}")
            if args.save:
                args.save.parent.mkdir(parents=True, exist_ok=True)
                args.save.write_text(json.dumps({"ask": args.ask, "jobs": args.job, "seed": seed, "home": home,
                                                 "classification": cls, "picks": picks}, indent=1))
                print(f"Saved {args.save}")
        else:
            entries = load(catalog, root, installed_only=False)
            picks = json.loads(args.selection.read_text())["picks"] if args.selection else None
            n = render(args.out, base / "templates/gallery.html", entries, args.only, args.originals,
                       args.baseline, args.title, args.states, picks, args.all, args.blind)
            print(f"Prepared {n} designs in {args.out / 'index.html'}. Serve the folder (python3 -m http.server) and open it; "
                  f"press B for blind mode.")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
