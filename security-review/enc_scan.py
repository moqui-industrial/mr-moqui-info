import re,sys,os
root='runtime/components'
res=[]
for dp,dn,fn in os.walk(root):
    if '/test' in dp or '/target' in dp or '/node_modules' in dp: 
        if re.search(r'/(test|target|node_modules)(/|$)',dp): continue
    for f in fn:
        if not f.endswith('.xml'): continue
        p=os.path.join(dp,f)
        try: s=open(p,encoding='utf-8',errors='replace').read()
        except Exception as e: continue
        if 'encrypt="true"' not in s: continue
        # blank comments preserving newlines
        def blank(m): return re.sub(r'[^\n]',' ',m.group(0))
        t=re.sub(r'<!--.*?-->',blank,s,flags=re.S)
        commented = s.count('encrypt="true"')-t.count('encrypt="true"')
        # walk entities
        ent=None
        for m in re.finditer(r'<(entity|extend-entity|view-entity)\b([^>]*)>|<field\b([^>]*)>',t):
            if m.group(1):
                a=m.group(2)
                n=re.search(r'entity-name="([^"]+)"',a); pk=re.search(r'package="([^"]+)"',a)
                ent=(m.group(1),(pk.group(1)+'.' if pk else '')+(n.group(1) if n else '?'))
            else:
                a=m.group(3)
                if 'encrypt="true"' in a:
                    n=re.search(r'\bname="([^"]+)"',a)
                    line=t.count('\n',0,m.start())+1
                    res.append((p,line,ent[0],ent[1],n.group(1),'enable-audit-log' in a, a))
        if commented: print('COMMENTED',p,commented)
for r in res: print(r[0].replace('runtime/components/',''),r[1],r[2],r[3],r[4],'AUDIT' if r[5] else '')
print(len(res))
from collections import Counter
c=Counter(r[0].split('/')[2]+'/'+r[0].split('/')[3] for r in res); print(c)
print(len(set((r[3],r[4]) for r in res)))
