"""For hits of a rule, report those whose +/-N lines lack any guard word. usage: ctx.py scan.json RULE N 'regex'"""
import json, sys, re
d = json.load(open(sys.argv[1])); rule = sys.argv[2]; N = int(sys.argv[3]); g = re.compile(sys.argv[4], re.I)
SRC = '<work>/src'
cache = {}
out = []
for x in d[rule]['hits']:
    p = f"{SRC}/{x['repo']}/{x['path']}"
    if p not in cache: cache[p] = open(p, errors='replace').read().splitlines()
    L = cache[p]; a = max(0, x['line']-1-N); b = min(len(L), x['line']+N)
    if not g.search('\n'.join(L[a:b])):
        out.append(x)
        print(f"{'N' if x['line_new'] else ' '} {x['repo']}/{x['path']}:{x['line']}: {x['text'][:160]}")
print(f'# {len(out)} of {len(d[rule]["hits"])} without guard words', file=sys.stderr)
