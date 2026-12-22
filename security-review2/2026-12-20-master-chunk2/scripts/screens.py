# Entry-point table, screens part: walk the screen tree from webroot.xml by the conf mounts, <subscreens-item> and the
# directory convention, and list each screen's URL with its stated controls and its transitions.
# Usage: python3 -I screens.py <runtime dir> <out csv> <out transitions csv>
import sys, os, csv, re, glob
import xml.etree.ElementTree as ET
rt = sys.argv[1]
comp_dir = {}
for d in glob.glob(os.path.join(rt, 'components', '*', '*')):
    if os.path.isdir(d): comp_dir.setdefault(os.path.basename(d), d)
def resolve(loc):
    m = re.match(r'component://([^/]+)/(.*)', loc or '')
    if not m or m.group(1) not in comp_dir: return None
    return os.path.join(comp_dir[m.group(1)], m.group(2))
def parse(path):
    try: return ET.parse(path).getroot()
    except Exception: return None
mounts = {}
for conf in glob.glob(os.path.join(rt, 'components', '*', '*', 'MoquiConf.xml')):
    if '/template/' in conf: continue
    r = parse(conf)
    if r is None: continue
    for scr in r.iter('screen'):
        tgt = resolve(scr.get('location'))
        if not tgt: continue
        for it in scr.iter('subscreens-item'):
            mounts.setdefault(os.path.realpath(tgt), []).append((it.get('name'), it.get('location'), conf))
rows, trows, seen = [], [], set()
def walk(path, url, depth, inherited_auth, via):
    real = os.path.realpath(path)
    if depth > 14 or (real, url) in seen or not os.path.isfile(real): return
    seen.add((real, url))
    r = parse(real)
    if r is None or r.tag != 'screen': return
    ra = r.get('require-authentication')
    own = ra if ra is not None else 'true'
    eff = 'true' if (own == 'true' or inherited_auth == 'true') else own
    trans = r.findall('transition') + r.findall('transition-include')
    rows.append({'url': url or '/', 'file': os.path.relpath(real, rt), 'require-authentication': ra or '',
                 'effective-auth': eff, 'authz-action': r.get('authz-action') or '', 'transitions': len(trans),
                 'read-only-transitions': sum(1 for t in trans if t.get('read-only') == 'true'),
                 'anonymous-transitions': sum(1 for t in trans if t.get('require-session-token') == 'false'), 'via': via})
    for t in trans:
        sc = t.find('service-call')
        trows.append({'url': (url or '') + '/' + (t.get('name') or ''), 'screen': os.path.relpath(real, rt),
                      'method': t.get('method') or 'any', 'read-only': t.get('read-only') or '',
                      'require-session-token': t.get('require-session-token') or '', 'begin-transaction': t.get('begin-transaction') or '',
                      'service': sc.get('name') if sc is not None else '', 'screen-auth': eff})
    kids = {}
    d = real[:-4]
    if os.path.isdir(d):
        for f in sorted(glob.glob(os.path.join(d, '*.xml'))): kids[os.path.basename(f)[:-4]] = (f, 'dir')
    ss = r.find('subscreens')
    if ss is not None:
        for it in ss.findall('subscreens-item'):
            p = resolve(it.get('location')) if it.get('location') else os.path.join(d, it.get('name') + '.xml')
            if p: kids[it.get('name')] = (p, 'item')
    for name, loc, conf in mounts.get(real, []):
        p = resolve(loc)
        if p: kids[name] = (p, 'conf:' + os.path.relpath(conf, rt))
    for name, (p, how) in kids.items():
        walk(p, (url or '') + '/' + name, depth + 1, eff, how)
walk(os.path.join(comp_dir['webroot'], 'screen', 'webroot.xml'), '', 0, 'false', 'root')
if 'mr-pass' in comp_dir:
    walk(os.path.join(comp_dir['mr-pass'], 'screen', 'Pass.xml'), '[public-site]', 0, 'false', 'public-site root')
reached = {os.path.realpath(os.path.join(rt, x['file'])) for x in rows}
orph = []
for f in glob.glob(os.path.join(rt, 'components', '*', '*', 'screen', '**', '*.xml'), recursive=True):
    if os.path.realpath(f) in reached: continue
    r = parse(f)
    if r is not None and r.tag == 'screen' and r.get('require-authentication') in ('false', 'anonymous-all', 'anonymous-view'):
        orph.append(os.path.relpath(f, rt) + ' ' + r.get('require-authentication'))
open(sys.argv[2].replace('.csv', '-unreached-anonymous.txt'), 'w').write('\n'.join(sorted(orph)) + '\n')
print(len(orph), 'anonymous screens not reached from the two roots')
with open(sys.argv[2], 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
with open(sys.argv[3], 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(trows[0].keys())); w.writeheader(); w.writerows(trows)
print(len(rows), 'screen urls,', len(trows), 'transitions')
