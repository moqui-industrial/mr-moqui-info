import json,sys
from pathlib import Path
p=Path(__file__).with_name('tui-'+sys.argv[1]+'.log')
rows=[]
for line in p.read_text().splitlines():
    try:
        x=json.loads(line)
        if isinstance(x,dict) and 'screen' in x: rows.append(x)
    except ValueError: pass
if not rows: raise SystemExit('No complete terminal response yet')
x=rows[-1]
print(json.dumps({k:x.get(k) for k in ['ok','reason','path','focus','overlay','message']}))
print('answer',len(rows))
if len(sys.argv)>2 and sys.argv[2]=='screen':
    print('\n'.join(t for t in x['screen'] if t.replace('│','').strip()))
else:
    for e in x.get('elements',[]):print(json.dumps(e,ensure_ascii=False))
