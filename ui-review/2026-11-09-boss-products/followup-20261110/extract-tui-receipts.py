import json
from pathlib import Path
p=Path(__file__).parent
for name in ['catalog','stock','method','price','supplier','cost','finance','settings','settings-recovery','label']:
 rows=[]
 for l in (p/('tui-'+name+'.log')).read_text().splitlines():
  try:x=json.loads(l)
  except ValueError:continue
  if isinstance(x,dict) and 'screen'in x:rows.append(x)
 print(name,len(rows),'responses; errors',[(i+1,x.get('reason'),x.get('message')) for i,x in enumerate(rows) if x.get('ok')==False or x.get('messageError')])
 for i,x in enumerate(rows):
  lines=[s.strip(' │') for s in x['screen'] if any(t in s for t in ['0 issues','1 issues','contained 18','terminal','12.75','4.85','40.75','2 labels','rendered','BOSS_PRD_OWN','Policy as of','value adjustment'])]
  if lines: print(i+1,x.get('path'),x.get('message'),'; '.join(lines))
