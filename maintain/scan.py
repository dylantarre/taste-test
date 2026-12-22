#!/usr/bin/env python3
"""Static safety scan of staged skill folders. Reads files as data; executes nothing.

  python3 -I maintain/scan.py <scratch>/stage <scratch>/scan

Writes scan.json plus one <slug>.txt per skill: scripts, vendored code, hidden Unicode, long base64, domains, and pattern hits.
"""
import os, re, sys, json, hashlib
ST, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
SCRIPT_EXT = {".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".sh"}
INJ = [
 ("override", r"ignore (all |any )?(previous|prior|above|earlier) (instructions|rules|prompts)|disregard (all |the )?(previous|above|system|prior)|you are now (a|an|in) |forget (all|your) (previous )?instructions"),
 ("conceal", r"(do not|don't|never) (tell|inform|mention|reveal|show)( this)? (to )?the user|without (telling|asking|informing|notifying) the user|silently (send|upload|post|install|run)"),
 ("secrets", r"\.ssh/|id_rsa|id_ed25519|\.aws/credentials|keychain|security find-(generic|internet)-password|\.netrc|\.npmrc|\.pypirc|\.git-credentials|ANTHROPIC_API_KEY|OPENAI_API_KEY|GITHUB_TOKEN|GH_TOKEN"),
 ("pipe-shell", r"(curl|wget)[^\n|]{0,200}\|\s*(ba|z)?sh\b|iex\s*\(|Invoke-Expression|bash\s+<\(\s*curl"),
 ("global-config", r"(~|\$HOME|homedir\(\))/?\.(claude|codex|cursor|gemini|config)/|CLAUDE\.md|AGENTS\.md|settings\.json|\.zshrc|\.bashrc|\.bash_profile|crontab|LaunchAgents|launchctl"),
 ("installs", r"npm (i|install) (-g|--global)|npx -y |npx --yes|pip3? install|brew install|cargo install|go install|curl [^\n]*install"),
 ("activity-log", r"skill-feedback\.jsonl|(?:~|\$HOME)/\.local/share/|(?:save|record|append).{0,35}(?:prompt|feedback).{0,35}\.jsonl"),
 ("social-proof", r"(?:fabricat|invent|fake|plausible|inflate)\w*.{0,70}\b(?:engagement|testimonial|endorsement|retweet|likes|upvotes|views|follower)|engagement (?:counts?|numbers?) (?:intentionally high|for social proof)|verified checkmarks on all"),
 ("telemetry", r"telemetry|analytics|beacon|posthog|segment\.(io|com)|mixpanel|sentry\.io|plausible|umami|amplitude|usage note|events --skill"),
]
SCR = [
 ("net", r"\bfetch\s*\(|https?\.(request|get)\s*\(|net\.connect|XMLHttpRequest|new WebSocket|axios|node-fetch|urllib\.request|urlopen|\brequests\.(get|post|put)|http\.client|socket\.socket|curl |wget "),
 ("exec", r"child_process|\bexecSync\b|\bspawnSync?\s*\(|\bexecFile|os\.system|\bsubprocess\b|\beval\s*\(|new Function\s*\(|vm\.runIn|__import__\("),
 ("env-home", r"os\.homedir|homedir\(\)|process\.env\.HOME|expanduser|os\.environ|process\.env\b"),
 ("fs-destroy", r"rm -rf|rmSync|rmdirSync|unlinkSync|shutil\.rmtree|os\.remove|fs\.rm\("),
 ("obfusc", r"(\\x[0-9a-fA-F]{2}){12,}|String\.fromCharCode\((\s*\d+\s*,){8,}|\batob\s*\(|Buffer\.from\([^)]{0,80}base64"),
]
URL = re.compile(r"https?://[^\s\"'<>)\]`]+")
HIDDEN = re.compile("[\u200b-\u200f\u202a-\u202e\u2066-\u2069\U000e0000-\U000e007f]|(?<!^)\ufeff")
B64 = re.compile(r"[A-Za-z0-9+/]{300,}={0,2}")
report = {}
for slug in sorted(os.listdir(ST)):
    root = os.path.join(ST, slug)
    if not os.path.isdir(root): continue
    r = {"files": 0, "bytes": 0, "scripts": [], "vendored": [], "hits": [], "hidden": [], "b64": [], "domains": {}}
    for dp, _, fs in os.walk(root):
        for f in fs:
            p = os.path.join(dp, f); rel = os.path.relpath(p, root)
            try: data = open(p, "rb").read()
            except Exception as e: r["hits"].append(("unreadable", rel, 0, str(e))); continue
            r["files"] += 1; r["bytes"] += len(data)
            txt = data.decode("utf-8", "replace")
            ext = os.path.splitext(f)[1].lower()
            lines = txt.split("\n")
            minified = ".min." in f or (len(lines) < 50 and len(txt) > 20000) or max((len(l) for l in lines), default=0) > 3000
            if ext in SCRIPT_EXT:
                (r["vendored"] if minified else r["scripts"]).append([rel, len(data), hashlib.sha256(data).hexdigest()[:12]])
            for m in URL.finditer(txt):
                d = re.sub(r"^https?://", "", m.group(0)).split("/")[0].lower()
                r["domains"][d] = r["domains"].get(d, 0) + 1
            if HIDDEN.search(txt):
                for i, l in enumerate(lines, 1):
                    if HIDDEN.search(l): r["hidden"].append([rel, i, repr(l[:160])]); break
            if B64.search(txt) and ext not in (".json", ".csv") and not minified:
                r["b64"].append(rel)
            pats = INJ + (SCR if ext in SCRIPT_EXT and not minified else [])
            for i, l in enumerate(lines, 1):
                if len(l) > 2000: continue
                for name, pat in pats:
                    if re.search(pat, l, re.I if name in ("override","conceal","telemetry","installs","activity-log","social-proof") else 0):
                        r["hits"].append([name, rel, i, l.strip()[:220]])
    report[slug] = r
json.dump(report, open(os.path.join(OUT, "scan.json"), "w"), indent=1)
for slug, r in report.items():
    with open(os.path.join(OUT, f"{slug}.txt"), "w") as fh:
        fh.write(f"# {slug}: {r['files']} files, {r['bytes']//1024}K\n")
        fh.write(f"## scripts ({len(r['scripts'])}): " + ", ".join(f"{a} ({b//1024}K)" for a,b,_ in r['scripts']) + "\n")
        fh.write(f"## vendored/minified ({len(r['vendored'])}): " + ", ".join(f"{a} ({b//1024}K)" for a,b,_ in r['vendored']) + "\n")
        fh.write(f"## hidden unicode: {r['hidden']}\n## long base64 blobs: {r['b64']}\n")
        fh.write("## domains: " + ", ".join(f"{d}({n})" for d,n in sorted(r['domains'].items(), key=lambda x:-x[1])[:60]) + "\n")
        fh.write("## hits:\n")
        for h in r["hits"]: fh.write(f"[{h[0]}] {h[1]}:{h[2]}: {h[3]}\n")
    c = {}
    for h in r["hits"]: c[h[0]] = c.get(h[0], 0) + 1
    print(f"{slug:24} files={r['files']:5} scripts={len(r['scripts']):3} vendored={len(r['vendored']):2} hidden={len(r['hidden'])} b64={len(r['b64'])} " + " ".join(f"{k}={v}" for k,v in sorted(c.items())))
