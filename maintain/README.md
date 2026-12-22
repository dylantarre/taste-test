# Maintaining the catalog

Everything here runs from the repository root with Python 3.9+ and git. None of it executes code from the skill repositories.

| File | What it does |
|---|---|
| `manifest.txt` | Where each skill lives upstream: repo, paths, extra excludes, and an optional pinned commit. |
| `drops.json` | Files removed after review (telemetry, installers, self-updaters, global-config writers, paid-API callers), plus the SKILL.md header keys to strip. |
| `refresh.py` | Shallow, sparse, text-only checkouts of every repo; stages each skill's files and applies `drops.json`. |
| `scan.py` | Static scan of the staged copies: scripts, vendored code, hidden Unicode, long base64, domains, and risky patterns. |
| `lock.py` | Maps every staged file back to its upstream blob and writes `skills/taste-test/skills.lock.json`. |
| `readme.py` | Rebuilds the skill tables in README.md from `catalog.json`. |
| `stars.py` | Refreshes star counts in `catalog.json`; a weekly workflow runs it. |
| `test_catalog.py` | Offline tests for routing, filters, excerpt verification and permission headers. |
| `check.py` | CI consistency checks across the catalog, lockfile, manifest, and README. |

## Refresh the skills

```sh
S=$(mktemp -d)
python3 -I maintain/refresh.py clone $S      # add --locked to reproduce the current lock
python3 -I maintain/refresh.py stage $S
python3 -I maintain/scan.py $S/stage $S/scan
python3 -I maintain/refresh.py diff $S       # against ~/.taste-test/skills
```

Then read every changed instruction file and every new or changed script, because these files become instructions to subagents. For each skill:

- add newly risky files to `drops.json` and re-run `stage`;
- update its `catalog.json` record: `quality`, `how`, `run_scripts`, `needs`, `jobs`, and `safety`;
- pin it: `python3 -I maintain/lock.py $S`.

For an excerpt, put the full source SHA-256 and the inclusive, 1-based line ranges in `drops.json` under `excerpts`, keyed by `slug/destination`. Review the entire source and its terms before selecting ranges. Staging and fetching verify the full source digest before retaining lines. The lock also pins the final bytes. A changed source requires another review.

Finish with `python3 -I maintain/readme.py`, `python3 -I maintain/test_catalog.py` and `python3 -I maintain/check.py`, and install the result with `python3 -I skills/taste-test/fetch.py --force` to test it.

## Review scores

| Score | Meaning |
|:-:|---|
| 5 | Specific, distinctive rules that visibly change a design, and well made. |
| 4 | Specific and useful, with some generic stretches or narrow scope. |
| 3 | Some real guidance mixed with familiar advice, or thin taste. |
| 2 | Mostly generic advice; kept for completeness and rarely routed. |
