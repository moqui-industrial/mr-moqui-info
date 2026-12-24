"""Files changed since round 1 that no reader's list names, and what the incoming commits of 2026-12-23 changed. usage: unread.py <tree>"""
import csv,glob,os,re,subprocess,sys,collections
tree=sys.argv[1]
CODE=re.compile(r'\.(rs|js|mjs|xml|qvue|kt|kts|gradle|java|swift|json|sh|toml|service|socket|plist|html|css|py)$|Containerfile|/drop-in/')
SKIP=re.compile(r'_tests?\.rs$|/tests?\.rs$|/tests?/|/testdata/|/benches/|/androidTest/|/src/test/|\.spec\.js$|\.page\.js$|package-lock|/hemp/|/fixtures/|/fake/|fake\.rs$|/icons/|Cargo\.lock|_tests/|/testkit/')
repos={'.':'mr-moqui','helpers/mr-gpl-helper':'mr-gpl-helper'}
repos.update({'runtime/components/addon/'+r:r for r in ('mr-mantle','mr-boss','mr-marble','mr-pass','mr-l10n')})
def git(d,*a): return subprocess.run(['git',*a],cwd=d,capture_output=True,text=True,check=True).stdout
listed=set()
for f in glob.glob('lists/*.csv')+glob.glob('out/first/*.csv')+glob.glob('out/second/*.csv'):
    for r in csv.reader(open(f,errors='replace')):
        if r: listed.add(r[0].split('#')[0].split(':')[0].strip())
traced=set()
for f in glob.glob('../2026-12-2[23]/checklist/*.csv'):
    for r in csv.reader(open(f,errors='replace')):
        if len(r)>3:
            for p in re.findall(r'[\w./-]+\.(?:rs|js|xml|qvue|kt|sh)',r[3]):
                traced.add(p); traced.add('crates/'+p)
w5={l.split()[0]:l.split()[1] for l in open('commits-w5.txt')}
w=csv.writer(open('work6/unread.csv','w')); w.writerow(['path','added','lines','anon'])
w2=csv.writer(open('work6/incoming.csv','w')); w2.writerow(['path','added','lines','listed'])
area=collections.defaultdict(lambda:[0,0,0]); a2=collections.defaultdict(lambda:[0,0])
for d,n in repos.items():
    full=os.path.join(tree,d)
    base=git(full,'rev-list','-1','--before=2026-11-27T23:59','HEAD').strip() or git(full,'hash-object','-t','tree','/dev/null').strip()
    for l in git(full,'diff','--numstat','--no-renames',base,'HEAD').splitlines():
        a,_,f=l.split('\t'); q=os.path.normpath(os.path.join(d,f))
        if a in('-','0') or not CODE.search(q) or SKIP.search('/'+q) or q in listed: continue
        ln=sum(1 for _ in open(os.path.join(full,f),errors='replace'))
        w.writerow([q,a,ln,'anon' if q in traced else ''])
        k='/'.join(q.split('/')[:7]) if q.startswith('runtime') else '/'.join(q.split('/')[:4]); area[k][0]+=1; area[k][1]+=int(a); area[k][2]+=ln
    for l in git(full,'diff','--numstat','--no-renames',w5[n],'HEAD').splitlines():
        a,_,f=l.split('\t'); q=os.path.normpath(os.path.join(d,f))
        if a in('-','0') or not CODE.search(q) or SKIP.search('/'+q): continue
        ln=sum(1 for _ in open(os.path.join(full,f),errors='replace')); w2.writerow([q,a,ln,'yes' if q in listed else '']); a2[n][0]+=1; a2[n][1]+=int(a)
print('unread',sum(v[0] for v in area.values()),sum(v[1] for v in area.values()),sum(v[2] for v in area.values())); print('incoming',dict(a2))
for k,v in sorted(area.items(),key=lambda x:-x[1][1])[:95]: print(*v,k)
