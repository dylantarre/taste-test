# Contributing to Taste Test

Thanks for helping. The most useful contributions are skill suggestions, routing fixes, and reports of a skill misbehaving.

## Suggest a design skill

[Open a skill suggestion](https://github.com/dylantarre/taste-test/issues/new?template=suggest-a-skill.yml) with the repository link and what it designs well. A skill gets in when it:

- has its own point of view: specific rules about type, color, layout, or motion, not general advice an agent already knows;
- works from text files an agent can read, without an account, a paid API, or a hosted canvas;
- has a public repository and a license, or at least clear terms, that allow linking to it.

Stars help a skill get noticed, but they don't decide. Skills under 1,000 stars come in as gems when review rates them 4 or 5 out of 5.

## Add or update a skill yourself

The whole pipeline is in [`maintain/`](maintain/README.md): clone upstream, stage the files, scan them, read every instruction file and script, then pin the result in `skills.lock.json`. A pull request that adds a skill needs:

1. a line in `maintain/manifest.txt`, plus any risky files in `maintain/drops.json`;
2. a record in `skills/taste-test/catalog.json` with honest `quality`, `how`, `run_scripts`, `safety`, and `jobs`;
3. a regenerated lock (`python3 -I maintain/lock.py <scratch>`) and README (`python3 -I maintain/readme.py`);
4. a passing `python3 -I maintain/check.py`.

Write catalog text in plain, neutral language about the skill, not its author.

## Change the router or the gallery

`compare.py` and `templates/gallery.html` use only the Python standard library and plain JavaScript. Keep it that way: Taste Test should run anywhere Python 3.9 and git do. Show `route` output before and after any routing change.

## Code of conduct

Be kind, assume good faith, and keep feedback about the work. Skill authors are guests here: describe their skills fairly.
