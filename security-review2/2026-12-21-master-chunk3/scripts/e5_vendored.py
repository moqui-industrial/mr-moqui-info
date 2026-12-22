#!/usr/bin/env python3
"""E5: mark each vendored unsafe site as upstream (unchanged published source) or patch (a line the project added or
changed), by a unified diff against the published crate, and note the platform module it sits in.

usage: python3 -I e5_vendored.py <inventory.csv> <src-root> <upstream-wry-dir> <upstream-trc-dir>
"""
import csv, os, re, subprocess, sys

inv, root, up_wry, up_trc = sys.argv[1:5]
PATCH = {
    "wry": ("mr-moqui/crates/moqui-mobile/patches/wry/", up_wry),
    "tauri-runtime-cef": ("mr-moqui/crates/moqui-desktop/patches/tauri-runtime-cef/", up_trc),
}
changed = {}  # file -> set of new-file line numbers added or changed


def added_lines(old, new):
    if not os.path.exists(old):
        with open(new, encoding="utf-8", errors="replace") as fh:
            return set(range(1, len(fh.read().split("\n")) + 1)), "new-file"
    out = subprocess.run(["diff", "-u", old, new], capture_output=True, text=True, errors="replace").stdout
    lines, n = set(), 0
    for line in out.split("\n"):
        m = re.match(r"@@ -\d+(,\d+)? \+(\d+)(,\d+)? @@", line)
        if m:
            n = int(m.group(2))
            continue
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("+"):
            lines.add(n)
            n += 1
        elif line.startswith("-"):
            pass
        elif n:
            n += 1
    return lines, ("changed" if lines else "unchanged")


def platform(rel):
    for key, name in (("/android/", "android"), ("/webkitgtk/", "linux"), ("/webview2/", "windows"),
                      ("/wkwebview/", "macos+ios"), ("/platform/linux/", "linux"), ("/platform/macos/", "macos"),
                      ("/platform/windows/", "windows"), ("/linux", "linux"), ("/macos", "macos"),
                      ("/windows", "windows")):
        if key in rel:
            return name
    return "all"


rows = list(csv.DictReader(open(inv)))
fields = list(rows[0].keys())
for extra in ("vendored", "platform"):
    if extra not in fields:
        fields.insert(fields.index("untrusted"), extra)
stats = {}
for r in rows:
    r.setdefault("vendored", "")
    r.setdefault("platform", "")
    if r["area"] != "vendored-patch":
        continue
    prefix, up = PATCH[r["crate"]]
    sub = r["file"][len(prefix):]
    key = r["file"]
    if key not in changed:
        changed[key] = added_lines(os.path.join(up, sub), os.path.join(root, r["file"]))
    lines, state = changed[key]
    r["vendored"] = "patch" if int(r["line"]) in lines else "upstream"
    r["platform"] = platform(r["file"])
    k = (r["crate"], r["vendored"], r["platform"])
    stats[k] = stats.get(k, 0) + 1
with open(inv, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)
for k in sorted(stats):
    print(k, stats[k])
