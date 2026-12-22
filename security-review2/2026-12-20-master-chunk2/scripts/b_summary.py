# Summarise the screen probes: John Doe's and a stranger's status per screen, by app; the stubs; anything a stranger got.
import json, glob, collections, sys, csv
d = sys.argv[1]
john = {}
for f in glob.glob(d + '/demo-johndoe*.jsonl'):
    for l in open(f): x = json.loads(l); john[x['url']] = x
anon = {json.loads(l)['url']: json.loads(l) for l in open(d + '/demo-anon.jsonl')}
def app(u): p = u.split('/'); return '/'.join(p[:3]) if len(p) > 2 else u
by = collections.defaultdict(collections.Counter)
for u, x in john.items():
    k = 'stub' if 'Disabled' in x['title'] else str(x['status']) + ('->login' if x['location'].endswith('/Login') else '')
    by[app(u)][k] += 1
with open(d + '/demo-reach.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['url', 'file', 'john_status', 'john_title', 'john_location', 'anon_status', 'anon_location'])
    for u in sorted(set(john) | set(anon)):
        j, a = john.get(u, {}), anon.get(u, {})
        w.writerow([u, (j or a).get('file'), j.get('status'), j.get('title'), j.get('location'), a.get('status'), a.get('location')])
print('John Doe:', len(john), dict(collections.Counter(x['status'] for x in john.values())))
print('stranger:', len(anon), dict(collections.Counter(x['status'] for x in anon.values())))
print('stranger 200 on a screen that needs a sign-in:', [u for u, x in anon.items() if x['status'] == 200 and x['auth'] == 'true'])
print('stubs:', sorted(u for u, x in john.items() if 'Disabled' in x['title']))
for k, c in sorted(by.items()): print(f'{k}: {dict(c)}')
