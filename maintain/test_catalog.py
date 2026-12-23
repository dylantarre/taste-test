"""Offline tests for job routing, excerpts, and the public CLI. Run with python3 -I."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SKILL = Path(__file__).resolve().parent.parent / "skills/taste-test"
sys.path.insert(0, str(SKILL))
import compare  # noqa: E402
from reviewed_text import excerpt, strip_frontmatter  # noqa: E402


class Routing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        catalog = json.loads((SKILL / "catalog.json").read_text())
        cls.skills = {s["slug"]: s for s in catalog["skills"]}
        cls.terminals = {slug for slug, s in cls.skills.items() if "tui" in s["jobs"]}

    def test_new_jobs(self):
        for ask, job in (("line art illustration", "illustration"), ("a WebGL scene", "3d"),
                         ("a LinkedIn carousel", "social"), ("an Open Graph card", "social"),
                         ("IG post", "social"), ("a histogram", "chart"), ("a PDF report", "document"),
                         ("a game sprite", "pixel"), ("newsletter", "email"), ("onboarding email", "email"), ("flow chart", "diagram")):
            with self.subTest(ask=ask):
                cls = compare.classify(ask, None, False)
                self.assertEqual({j for j, w in cls["weights"].items() if w}, {job})
                first = compare.route(self.skills, cls, size=1, seed=1)[0]
                self.assertIn(job, self.skills[first["slug"]]["jobs"])

    def test_terminal_only(self):
        self.assertTrue(self.terminals)
        for ask in ("audit this CLI dashboard", "a TUI", "a command-line log viewer", "terminal app",
                    "Ratatui", "a text-mode REPL", "htop for servers"):
            with self.subTest(ask=ask):
                cls = compare.classify(ask, None, False)
                picks = compare.route(self.skills, cls, seed=41, wild=3)
                self.assertEqual(self.terminals, {p["slug"] for p in picks})
                self.assertFalse(any(p["slot"] == "wild" for p in picks))

    def test_terminal_classifier_and_partial_install(self):
        scores = {"dashboard": .91, "tui": .96, "product": .53}
        with patch.object(compare, "jev_key", return_value="fake"), \
             patch.object(compare, "classify_jev", return_value=(scores, .97, 4)):
            cls = compare.classify("terminal dashboard", None, True)
        self.assertEqual("jev", cls["classifier"])
        web = {"frontend-design": self.skills["frontend-design"]}
        with self.assertRaisesRegex(ValueError, "terminal specialists"):
            compare.route(web, cls)
        some = dict(web, **{"tui-design": self.skills["tui-design"]})
        self.assertEqual(["tui-design"], [p["slug"] for p in compare.route(some, cls)])

    def test_context(self):
        for ask in ("landing page for a CLI", "logo for a terminal app", "airport terminal signage",
                    "payment terminal", "website for bubble tea"):
            self.assertFalse(compare.classify_keywords(ask)[0]["tui"], ask)
        self.assertFalse(compare.classify_keywords("pixel-perfect dashboard")[0]["pixel"])
        self.assertFalse(compare.classify_keywords("poster for a 3D animation")[0]["motion"])

    def test_plain_product_pages(self):
        for ask in ("a team settings page with a members table", "a user management page", "a permissions page",
                    "a list of invoices with filters", "a login page", "an account page", "a data grid"):
            with self.subTest(ask=ask):
                weights = compare.classify_keywords(ask)[0]
                self.assertTrue(weights["product"] or weights["dashboard"])
                self.assertFalse(weights["landing"])
        for ask in ("a poster of the band members", "landing page for a user management startup", "a permission slip PDF"):
            with self.subTest(ask=ask):
                weights = compare.classify_keywords(ask)[0]
                self.assertFalse(weights["product"] or weights["dashboard"])

    def test_size_and_overlap(self):
        for job in compare.JOBS:
            cls = compare.classify("", [job], False)
            for size in (1, 2, 3, 6, 12):
                with self.subTest(job=job, size=size):
                    picks = compare.route(self.skills, cls, size=size, seed=7, models="single", home="gpt")
                    self.assertGreater(len(picks), 0)
                    self.assertLessEqual(len(picks), size)
                    self.assertEqual("fit", picks[0]["slot"])
                    self.assertTrue(all(p["model"] == "gpt" for p in picks))
                    self.assertEqual(len(picks), len({p["slug"] for p in picks}))
                    groups = [self.skills[p["slug"]].get("overlap") for p in picks]
                    unique = set(filter(None, groups))
                    self.assertEqual(len(unique), sum(bool(g) for g in groups))

    def test_plain_list_filter_and_sort(self):
        with tempfile.TemporaryDirectory() as dest:
            rows = subprocess.check_output(
                [sys.executable, "-I", str(SKILL / "compare.py"), "list", "--plain", "--job", "tui", "--sort", "stars"],
                text=True, env=dict(os.environ, TASTE_TEST_HOME=dest))
        slugs = [line.split("\t")[0] for line in rows.splitlines()]
        self.assertEqual(set(slugs), self.terminals)
        self.assertEqual(slugs, sorted(slugs, key=lambda s: -self.skills[s]["stars"]))


class ReviewedText(unittest.TestCase):
    def test_excerpt(self):
        source = b"one\r\ntwo\r\nthree\r\nfour"
        spec = {"source_sha256": hashlib.sha256(source).hexdigest(), "lines": [[1, 1], [3, 4]]}
        self.assertEqual(b"one\r\nthree\r\nfour", excerpt(source, spec))
        with self.assertRaisesRegex(ValueError, "changed"):
            excerpt(source.replace(b"two", b"new"), spec)
        for ranges in ([], [[0, 1]], [[1, 2], [2, 3]], [[3, 2]], [[1, 5]]):
            with self.assertRaises(ValueError):
                excerpt(source, dict(spec, lines=ranges))

    def test_header(self):
        text = "---\nname: demo\nhooks:\n  - command: X\nallowed-tools: X\ndescription: kept\n---\nhooks: kept"
        expected = "---\nname: demo\ndescription: kept\n---\nhooks: kept"
        self.assertEqual(expected, strip_frontmatter(text, ["hooks", "allowed-tools"]))


if __name__ == "__main__":
    unittest.main()
