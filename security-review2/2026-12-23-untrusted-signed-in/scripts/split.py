"""Splits a large unit's list by path, so each part is read whole. Every row goes to exactly one part.
usage: split.py <lists dir>  (after lists.py; splits the units that are there, and removes the joined list)"""
import csv, re, sys, pathlib
d = pathlib.Path(sys.argv[1])
DA = r'runtime/components/dev/dev-aide/'
FW = r'runtime/components/base/framework/service/org/moqui/'
# unit: [(part, pattern)], the first that matches; the last takes the rest
SPLIT = {
    'K2': [('K2a', r'crates/moqui-instance/|crates/moqui-host/src/manage_link|' + FW + 'dev/'), ('K2b', r'')],
    'G2': [('G2a', DA + r'src/(agent|container_run|hosting)/'), ('G2b', DA + r'src/'), ('G2c', r'')],
    'G4': [('G4a', FW), ('G4b', r'')],
    'G5': [('G5a', r'crates/moqui-maps/|' + FW + 'maps/|runtime/components/base/tools/screen/Maps'), ('G5b', r'')],
    'G6': [('G6a', r'runtime/components/base/webroot/'), ('G6b', r'')],
    'G7': [('G7a', r'crates/moqui-tools/'), ('G7b', r'')],
}
for unit, parts in SPLIT.items():
    p = d / f'{unit}.csv'
    if not p.exists(): continue
    with p.open(newline='', encoding='utf-8') as h: rows = list(csv.DictReader(h))
    got = {name: [] for name, _ in parts}
    for r in rows: got[next(name for name, pat in parts if re.match(pat, r['id']))].append(r)
    assert sum(map(len, got.values())) == len(rows)
    for name, rs in got.items():
        with (d / f'{name}.csv').open('w', newline='', encoding='utf-8') as h:
            w = csv.DictWriter(h, ['id', 'kind', 'lines']); w.writeheader(); w.writerows(rs)
        print(name, len(rs), 'entries', sum(int(r['lines'] or 0) for r in rs), 'lines')
    p.unlink()
