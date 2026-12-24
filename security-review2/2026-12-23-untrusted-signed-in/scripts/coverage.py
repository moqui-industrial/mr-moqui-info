"""Joins each reader's CSV with the list it was given.
usage: coverage.py <lists dir> <reports dir> [reader ...]"""
import csv, sys, pathlib, collections
lists, out = map(pathlib.Path, sys.argv[1:3])
names = sys.argv[3:] or sorted(p.stem for p in out.glob('*.csv'))
def rows(p):
    with p.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))
for n in names:
    if not (lists / f'{n}.csv').exists() or not (out / f'{n}.csv').exists():
        print(n, 'list or report missing'); continue
    want = {r['id'].strip(): r for r in rows(lists / f'{n}.csv')}
    got = {}
    for r in rows(out / f'{n}.csv'):
        got[(r.get('id') or '').strip()] = (r.get('depth') or '?').strip().lower()
    depth = collections.Counter(got[i] for i in want if i in got)
    missing = [i for i in want if i not in got]
    left = [i for i in want if got.get(i) in ('not reached', 'not-reached', 'none')]
    print(f"{n}: {len(want)} listed, {dict(depth)}, no row {len(missing)}, extra {len(set(got) - set(want))}")
    for i in missing[:8]: print('   no row:', i)
    for i in left[:40]: print('   not reached:', i, want[i].get('lines', ''))
