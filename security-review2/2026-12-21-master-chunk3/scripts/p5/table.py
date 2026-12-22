import json, sys, collections
sys.path.insert(0, '<work>/scripts/p5')
from shapes import S
scan = json.load(open('<work>/out/p5/scan2.json'))
s15 = json.load(open('<work>/out/p5/s15.json'))
by = collections.defaultdict(list)
for rid, v in scan.items(): by[v['rule']['shape']].append((rid, v))
rows = []
for k, ids in S.items():
    code = k.split(' ', 1)[0]
    rules = sorted(by.get(code, []))
    hits = sum(len(v['hits']) for _, v in rules); new = sum(sum(h['line_new'] for h in v['hits']) for _, v in rules)
    if code == 'S15': hits = len(s15); new = 'n/a'
    rows.append((code, k.split(' ', 1)[1], ' '.join('SEC-' + i for i in ids.split()), ', '.join(r for r, _ in rules) or ('s15.py' if code == 'S15' else '-'), hits, new))
for r in rows: print('|'.join(map(str, r)))
json.dump(rows, open('<work>/out/p5/shape_table.json', 'w'))
