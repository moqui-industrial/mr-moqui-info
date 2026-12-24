"""Ids of all lists with the best depth any first reader gave them; the ones not reached or only sampled, with lines."""
import csv,glob,os,sys,collections
rank={'whole':3,'traced':2,'sampled':1,'not reached':0}
best={}; tree=sys.argv[1]
for f in glob.glob('lists/*.csv'):
    for r in csv.reader(open(f,errors='replace')):
        if r and r[0]!='id': best.setdefault(r[0].strip(),-1)
for f in glob.glob('out/first/*.csv'):
    for r in csv.reader(open(f,errors='replace')):
        if len(r)<2 or r[0]=='id': continue
        d=next((x.strip().lower() for x in r[1:4] if x.strip().lower() in rank),None)
        if d is None: continue
        k=r[0].strip(); best[k]=max(best.get(k,-1),rank[d])
out=csv.writer(open(sys.argv[2],'w')); out.writerow(['id','depth','lines'])
tot=collections.Counter(); lines=collections.Counter(); area=collections.defaultdict(lambda:[0,0])
for k,v in sorted(best.items()):
    tot[v]+=1
    if v>1: continue
    p=k.split('#')[0].split(':')[0]; full=os.path.join(tree,p)
    n=sum(1 for _ in open(full,errors='replace')) if os.path.isfile(full) else 0
    out.writerow([k,{-1:'none',0:'not reached',1:'sampled'}[v],n])
    lines[v]+=n
    if v<1:
        a='/'.join(p.split('/')[:7]) if p.startswith('runtime') else '/'.join(p.split('/')[:3]); area[a][0]+=1; area[a][1]+=n
print({k:v for k,v in tot.items()}, dict(lines))
for a,(n,l) in sorted(area.items(),key=lambda x:-x[1][1])[:45]: print(n,l,a)
