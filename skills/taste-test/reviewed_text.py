"""Deterministic edits shared by review, lock generation, and installation."""
import hashlib
import re


def excerpt(data, spec):
    """Keep only the reviewed 1-based, inclusive lines from a known source file."""
    if hashlib.sha256(data).hexdigest() != spec["source_sha256"]:
        raise ValueError("upstream text changed, review the excerpt again")
    lines = data.splitlines(keepends=True)
    kept = []
    previous = 0
    for start, end in spec["lines"]:
        if not previous < start <= end <= len(lines):
            raise ValueError("invalid or overlapping excerpt ranges")
        kept.extend(lines[start - 1:end])
        previous = end
    if not kept:
        raise ValueError("empty excerpt")
    return b"".join(kept)


def strip_frontmatter(text, keys):
    """Remove hook and tool-permission keys from a SKILL.md header."""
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
