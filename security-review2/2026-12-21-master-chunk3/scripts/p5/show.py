import json, sys
d = json.load(open(sys.argv[1])); ids = sys.argv[2].split(','); n = int(sys.argv[3]) if len(sys.argv) > 3 else 40
for i in ids:
    h = d[i]['hits']; print(f'=== {i} ({len(h)}) {d[i]["rule"]["desc"][:90]}')
    for x in sorted(h, key=lambda x: (not x['line_new'], x['path']))[:n]:
        print(f"{'N' if x['line_new'] else ' '} {x['repo']}/{x['path']}:{x['line']}: {x['text'][:170]}")
