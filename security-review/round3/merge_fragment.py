#!/usr/bin/env python3
"""Merge one area's fragment (round3/register/<AREA>.md) into the three register files.

Usage: merge_fragment.py AREA [AREA...]; FILE:AREA merges register/FILE.md into AREA   (run from the repository root)
Refuses an area whose first id is already in the register. COVERAGE is printed, for the lead to place by hand.
"""
import re
import sys
from pathlib import Path

ROOT = Path("plans")
REG, MED, LOW = ROOT / "Security-Review.md", ROOT / "Security-Review-Medium.md", ROOT / "Security-Review-Low.md"
PARTS = ["TABLE", "HIGH", "MEDIUM", "LOW", "FOUND SOUND", "COVERAGE"]


def parts_of(text):
    found, current = {name: [] for name in PARTS}, None
    for line in text.splitlines():
        head = line[3:].strip() if line.startswith("## ") else None
        if head in found:
            current = head
            continue
        if current:
            found[current].append(line)
    return {name: "\n".join(lines).strip("\n") for name, lines in found.items()}


def area_name(register, area):
    match = re.search(r"^\| (.+?) \(`%s`\) \|" % re.escape(area), register, re.M)
    if not match:
        sys.exit(f"{area}: no row in the Counts table")
    return match.group(1)


def section_bounds(lines, heading, level):
    """Index of the heading line and of the next heading of the same or a higher level."""
    start = next((i for i, line in enumerate(lines) if line.strip() == heading), None)
    if start is None:
        sys.exit(f"heading not found: {heading}")
    marks = tuple("#" * n + " " for n in range(1, level + 1))
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith(marks)), len(lines))
    return start, end


def insert_at_section_end(path, heading, level, body):
    lines = path.read_text().split("\n")
    _, end = section_bounds(lines, heading, level)
    while end > 0 and lines[end - 1].strip() == "":
        end -= 1
    lines[end:end] = [""] + body.split("\n") if not body.startswith("- ") else body.split("\n")
    path.write_text("\n".join(lines))


def merge(arg):
    source, _, area = arg.partition(":")
    area = area or source
    fragment = parts_of((ROOT / "security-review/round3/register" / f"{source}.md").read_text())
    register = REG.read_text()
    name = area_name(register, area)
    first = re.search(r"SEC-%s-\d+" % area, fragment["TABLE"])
    if not first:
        sys.exit(f"{area}: the fragment has no table row")
    if first.group(0) in register:
        sys.exit(f"{area}: {first.group(0)} is already in the register")
    # the area's table: rows go after its last row
    lines = register.split("\n")
    start, end = section_bounds(lines, f"### {name}", 3)
    last = max(i for i in range(start, end) if lines[i].startswith("| SEC-"))
    rows = [row for row in fragment["TABLE"].split("\n") if row.startswith("| SEC-")]
    lines[last + 1:last + 1] = rows
    # Found sound: at the end of its list
    if fragment["FOUND SOUND"]:
        start, end = section_bounds(lines, "## Found sound", 2)
        while lines[end - 1].strip() == "":
            end -= 1
        lines[end:end] = fragment["FOUND SOUND"].split("\n")
    text = "\n".join(lines).rstrip("\n")
    if fragment["HIGH"]:
        text += "\n\n" + fragment["HIGH"]
    REG.write_text(text + "\n")
    if fragment["MEDIUM"]:
        insert_at_section_end(MED, f"## {name}", 2, fragment["MEDIUM"])
    if fragment["LOW"]:
        insert_at_section_end(LOW, f"## {name}", 2, fragment["LOW"])
    count = lambda severity: sum(1 for row in rows if f"| {severity} |" in row)
    print(f"{area}: {len(rows)} rows (High {count('High')}, Medium {count('Medium')}, Low {count('Low')}, Info {count('Info')})")
    print(f"  COVERAGE: {fragment['COVERAGE']}")


for code in sys.argv[1:]:
    merge(code)
