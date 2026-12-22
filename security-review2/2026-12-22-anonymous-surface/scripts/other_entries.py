# Entry-point table, the rest: token routes, public-site mounts and root-screen hosts in the confs, REST resources
# (*.rest.xml) with their methods and services, allow-remote services, and the Rust routes of moqui-host.
# Usage: python3 -I other_entries.py <mr-moqui dir> <out dir>
import sys, os, re, csv, glob
import xml.etree.ElementTree as ET
root, out = sys.argv[1], sys.argv[2]; rt = os.path.join(root, 'runtime')
def parse(p):
    try: return ET.parse(p).getroot()
    except Exception: return None
def skip(p): return '/test/' in p or '/template/' in p
rows = []
for conf in glob.glob(os.path.join(rt, 'components', '*', '*', 'MoquiConf.xml')) + glob.glob(os.path.join(rt, 'conf', '**', '*.xml'), recursive=True):
    if skip(conf): continue
    r = parse(conf)
    if r is None: continue
    for t in r.iter('token-route'):
        rows.append(['token-route', '/' + (t.get('name') or '') + '/<token>', t.get('screen-location'), ' '.join(f'{k}={v}' for k, v in t.attrib.items() if k not in ('name', 'screen-location')), os.path.relpath(conf, root)])
    for s in r.iter('public-site'):
        for m in s.iter('mount'):
            rows.append(['public-site mount', (s.get('host') or '*') + (m.get('path') or ''), s.get('screen-location'), 'screen=' + (m.get('screen') or '') + ' site=' + (s.get('site-id') or ''), os.path.relpath(conf, root)])
    for s in r.iter('root-screen'):
        rows.append(['root-screen', s.get('host') or '', s.get('location'), ' '.join(f'{k}={v}' for k, v in s.attrib.items() if k not in ('host', 'location')), os.path.relpath(conf, root)])
def rest_walk(el, path, f, auth):
    for c in el:
        if c.tag in ('resource', 'id'):
            name = c.get('name') or ''
            seg = '{' + name + '}' if c.tag == 'id' else name
            a = c.get('require-authentication') or auth
            rest_walk(c, path + '/' + seg, f, a)
        elif c.tag == 'method':
            svc = c.find('service'); ent = c.find('entity')
            target = ('service ' + svc.get('name')) if svc is not None else ('entity ' + ent.get('name') + ' ' + (ent.get('operation') or '')) if ent is not None else ''
            rows.append(['rest', path, target, 'method=' + (c.get('type') or '') + ' require-authentication=' + (c.get('require-authentication') or auth or 'true'), os.path.relpath(f, root)])
for f in glob.glob(os.path.join(rt, 'components', '*', '*', 'service', '**', '*.rest.xml'), recursive=True):
    if skip(f): continue
    r = parse(f)
    if r is None: continue
    rest_walk(r, '/rest/s1/' + (r.get('name') or ''), f, r.get('require-authentication'))
for f in glob.glob(os.path.join(rt, 'components', '*', '*', 'service', '**', '*.xml'), recursive=True):
    if skip(f) or f.endswith('.rest.xml'): continue
    r = parse(f)
    if r is None: continue
    for s in r.iter('service'):
        ar = s.get('allow-remote')
        if ar == 'true' or s.get('authenticate') in ('false', 'anonymous-all', 'anonymous-view'):
            rows.append(['service', (s.get('verb') or '') + '#' + (s.get('noun') or ''), os.path.relpath(f, root), f"allow-remote={ar or ''} authenticate={s.get('authenticate') or ''}", os.path.relpath(f, root)])
pat = re.compile(r'\.(route|nest|nest_service|route_service)\(\s*"([^"]+)"')
for f in glob.glob(os.path.join(root, 'crates', 'moqui-host', 'src', '**', '*.rs'), recursive=True):
    if f.endswith('tests.rs') or '/tests/' in f: continue
    for i, line in enumerate(open(f, errors='replace'), 1):
        for m in pat.finditer(line):
            rows.append(['rust route', m.group(2), m.group(1), '', os.path.relpath(f, root) + ':' + str(i)])
with open(os.path.join(out, 'p1-other-entries.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['kind', 'path', 'target', 'controls', 'where']); w.writerows(rows)
import collections; print(collections.Counter(r[0] for r in rows))
