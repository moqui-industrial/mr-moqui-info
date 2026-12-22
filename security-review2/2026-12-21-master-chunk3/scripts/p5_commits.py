#!/usr/bin/env python3
"""P5: commits since 2026-11-27 whose message names a security matter, in each repository, by a narrow and a wide
keyword list matched on the subject line (the plan names the two lists but does not spell them out; these are this script's).

usage: python3 -I p5_commits.py <src-root> <out.md>
"""
import re, subprocess, sys

root, out = sys.argv[1], sys.argv[2]
REPOS = ["mr-moqui", "mr-mantle", "mr-boss", "mr-pass", "mr-marble", "mr-l10n", "mr-gpl-helper"]
DEMO = {"mr-moqui": "4db19b6d2", "mr-mantle": "d71aecfa", "mr-boss": "eb7255a1", "mr-pass": "44a3e7f",
        "mr-marble": "2742e791", "mr-l10n": "588ce52", "mr-gpl-helper": "211424d"}
SINCE = "2026-11-27"
NARROW = [r"secur\w*", r"vulnerab\w*", r"exploit\w*", r"\bCVE", r"\bSEC-[A-Z]+-\d+", r"attack\w*", r"injection",
          r"\bXSS\b", r"\bCSRF\b", r"\bSSRF\b", r"forg(e|ery)", r"travers\w*", r"bypass\w*", r"privilege\w*",
          r"escalat\w*", r"unauthori[sz]ed", r"\bauthz\b", r"leak\w*", r"sanitiz\w*", r"brute", r"\bDoS\b",
          r"denial of service", r"timing attack", r"constant[- ]time", r"spoof\w*", r"hijack\w*", r"phish\w*",
          r"smuggl\w*", r"clickjack\w*", r"open redirect", r"\bXXE\b"]
IDS = re.compile(r"\bSEC-[A-Z]+-\d+")
WIDE = NARROW + [r"authori[sz]ation", r"rate limit", r"escap(e|ed|ing)\b", r"permission\w*", r"\baccess\b", r"refus\w*", r"\bdeni\w*", r"\bden(y|ies)\b", r"sign[- ]in",
                 r"login", r"password\w*", r"passkey\w*", r"token\w*", r"secret\w*", r"credential\w*", r"\bseal\w*",
                 r"encrypt\w*", r"signature\w*", r"\bsigned\b", r"certificat\w*", r"\bTLS\b", r"session\w*",
                 r"cookie\w*", r"origin\w*", r"\bCSP\b", r"sandbox\w*", r"guard\w*", r"\blimit\w*", r"\bbound\w*",
                 r"untrusted", r"anonymous", r"visitor\w*", r"\bowner\w*", r"organi[sz]ation", r"\bscope\w*",
                 r"private", r"privacy", r"protect\w*", r"\bblock\w*", r"\bban\w*", r"\bkill\w*", r"verif\w*",
                 r"\baudit\w*", r"redirect\w*", r"upload\w*", r"\bpath\b", r"\bunsafe\b", r"\bHost\b", r"proxy"]
nrx = re.compile("|".join(NARROW), re.I)
wrx = re.compile("|".join(WIDE), re.I)

rows = []
for repo in REPOS:
    git = ["git", "-C", f"{root}/{repo}"]
    log = subprocess.run(git + ["log", f"--since={SINCE}", "--format=%H%x1f%h%x1f%cI%x1f%B%x1e"],
                         capture_output=True, text=True).stdout
    demo_set = set(subprocess.run(git + ["rev-list", f"--since={SINCE}", DEMO[repo]],
                                  capture_output=True, text=True).stdout.split())
    total = 0
    for rec in log.split("\x1e"):
        rec = rec.strip()
        if not rec:
            continue
        total += 1
        full, short, date, body = rec.split("\x1f", 3)
        subject = body.split("\n")[0]
        n = sorted({m.group(0).lower() for m in nrx.finditer(subject)} | {m.group(0) for m in IDS.finditer(body)})
        w = sorted({m.group(0).lower() for m in wrx.finditer(subject)})
        if not (n or w):
            continue
        stat = subprocess.run(git + ["show", "--shortstat", "--format=", full], capture_output=True,
                              text=True).stdout.strip()
        rows.append((repo, short, date[:16], body.split("\n")[0].strip(), "narrow" if n else "wide",
                     ", ".join(n or w)[:80], stat.replace(" changed", "").replace("insertions(+)", "+")
                     .replace("deletions(-)", "-"), "yes" if full in demo_set else "no"))
    rows.append((repo, "", "", f"__total__ {total}", "", "", "", ""))

with open(out, "w") as fh:
    fh.write("# P5: commits since 2026-11-27 whose message names a security matter\n\n")
    fh.write("Made by `scripts/p5_commits.py` from each repository's master. The plan names a narrow and a wide "
             "keyword list without spelling them out; the lists used are in the script. Narrow: words that name a "
             "weakness or a review id (security, bypass, injection, SEC-xxx-nn, authorization...). Wide adds words "
             "that often go with a security change (permission, refuse, token, session, guard, limit, origin, "
             "upload...). The message is matched, not the diff, so a fix whose message names none of them is missed; "
             "and a wide hit is often not a security change. `In demo` says whether the commit is in what "
             "demo.moqui.org runs (rc2 plus commits to about 2026-12-20 13:37 -0600). Diffs: "
             "`git -C <repo> show <commit>`. These are leads to read, not findings.\n\n")
    counts = {}
    for r in rows:
        if r[3].startswith("__total__"):
            continue
        counts.setdefault(r[0], [0, 0])
        counts[r[0]][0 if r[4] == "narrow" else 1] += 1
    fh.write("| Repository | Commits since 2026-11-27 | Narrow | Wide only |\n| --- | ---: | ---: | ---: |\n")
    for r in rows:
        if r[3].startswith("__total__"):
            c = counts.get(r[0], [0, 0])
            fh.write(f"| {r[0]} | {r[3].split()[1]} | {c[0]} | {c[1]} |\n")
    for kind in ("narrow", "wide"):
        fh.write(f"\n## {'Narrow' if kind == 'narrow' else 'Wide only'} matches\n\n")
        fh.write("| Repo | Commit | Date | Subject | Words | Size | In demo |\n| --- | --- | --- | --- | --- | --- | --- |\n")
        for r in rows:
            if r[4] == kind:
                subj = r[3].replace("|", "\\|")
                fh.write(f"| {r[0]} | `{r[1]}` | {r[2]} | {subj} | {r[5]} | {r[6]} | {r[7]} |\n")
print({k: v for k, v in counts.items()})
