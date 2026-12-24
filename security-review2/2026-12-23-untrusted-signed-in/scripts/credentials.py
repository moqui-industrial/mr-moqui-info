# entity fields that hold or name a credential, and entities that expire: lists/P3.csv. python3 -I scripts/credentials.py <tree>
import sys,glob,csv,re,xml.etree.ElementTree as E
T=sys.argv[1]; rows=[]
name=re.compile(r'(token|secret|password|passwd|otp|digest|signature|credential|apikey|accesskey|privatekey|loginkey|devicekey|keyhash|codehash|hash$|ticket|nonce|recovery|passphrase|challenge|pin$|entrycode|accesscode|invitecode|publickey|refresh)',re.I)
skip=re.compile(r'(contentDigest|fileDigest|imageDigest|tokenCount|TokenCount|Tokens$|maxTokens|promptToken|completionToken)')
for p in sorted(glob.glob(T+'/runtime/components/**/entity/**/*.xml',recursive=True)):
    if p.endswith('eecas.xml'): continue
    try: r=E.parse(p).getroot()
    except Exception as e: continue
    for e in r.iter():
        if e.tag not in('entity','extend-entity'): continue
        n=(e.get('package') or e.get('package-name') or '')+'.'+(e.get('entity-name') or '')
        fs=[f for f in e.findall('field')]
        hit=[f.get('name')+('*' if f.get('encrypt')=='true' else '') for f in fs if (f.get('encrypt')=='true' or name.search(f.get('name') or '')) and not skip.search(f.get('name') or '')]
        ends=[f.get('name') for f in fs if re.search(r'(thruDate|expire|expiration|revoked|disabled|lastUsed)',f.get('name') or '',re.I)]
        if hit: rows.append((n,' '.join(hit),' '.join(ends),p.replace(T+'/','')))
w=csv.writer(open('lists/P3.csv','w')); w.writerow(['id','fields','ends','file']); w.writerows(rows)
print(len(rows)); 
