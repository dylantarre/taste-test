# Security

Taste Test downloads third-party design skills and hands their instructions to AI agents, so it treats every skill as untrusted until reviewed.

## What protects you

- `fetch.py` installs only files listed in `skills/taste-test/skills.lock.json`, from the pinned upstream commit, and checks each one against its SHA-256. A mismatch installs nothing for that skill.
- The installer never executes downloaded code. Git runs with hooks, symlinks, LFS filters, and local-file transport disabled.
- Reviewed risky files (telemetry, installers, self-updaters, global-config writers, paid-API callers) are excluded from the install, and `hooks:` and `allowed-tools:` keys are stripped from SKILL.md headers.
- Reviewed excerpts require both the full upstream source and the selected lines to match their pinned digests.
- Skills are installed to `~/.taste-test`, outside agent skill folders, so none of them registers as a skill or hook on its own.
- Subagents run each skill under fixed rules: no installs, telemetry, sign-ins, paid APIs, credential reads, global config edits, or writes outside the run folder.

## Reporting a problem

If a pinned skill contains something harmful, a review note is wrong, or `fetch.py` or `compare.py` can be abused, please report it privately through [GitHub's private vulnerability reporting](https://github.com/dylantarre/taste-test/security/advisories/new) rather than a public issue. Include the skill slug, the file, and what it does. You'll get a reply within a few days, and a harmful skill is pulled from the lockfile first and investigated second.
