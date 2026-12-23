# Changelog

## Unreleased

- A second live blind test at `/motion/`: 12 logo animations from one brief, with a link for sharing your pick. Blind picks are counted as totals only, with the counter in `votes/`.
- The README shows designs side by side for seven kinds of work: a website, a logo animation, a dashboard, a data table, a settings screen, a pitch slide, and a poster. The animation, dashboard, table, settings, and slide briefs are in `examples/`.
- Keyword routing recognizes plain product pages, such as user management, permissions, and filtered lists.
- 165 curated design skills across 160 repositories, up from 90. The 75 additions include seven terminal specialists and the first email specialist.
- Seven new job tags cover terminal apps, social posts, illustrations, 3D scenes, charts, documents and pixel art. Terminal briefs stay with terminal specialists.
- Plain lists respect the selected job and sort order. Small comparisons respect the requested size.
- Selected text excerpts verify both the full source and the installed bytes.

- A Codex plugin manifest (`.codex-plugin/plugin.json`) and icons, so Codex plugin directories can list Taste Test.
- GitHub Actions are pinned to commit SHAs.

## 1.0.0 (2026-12-21)

First public release.

- 90 reviewed design skills from 86 repositories: 74 popular skills and 16 gems, covering pages, products, dashboards, slides, diagrams, logos, icons, posters, motion, and video.
- `fetch.py` installs them from pinned upstream commits and verifies every file's SHA-256.
- `compare.py route` picks about 12 skills per brief (best fits, modern skills, gems, and wildcards) and assigns each the model family it was written for, with an optional Jev classifier on OpenRouter.
- `compare.py build` writes a gallery with designer notes, desktop and phone previews, picks, and a blind mode.
- A live demo: 13 designs of one coffee-subscription landing page.
