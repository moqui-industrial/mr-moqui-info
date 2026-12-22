"""Check every `Enforced:` path and symbol of Threat-Model.md exists at the checkout. Usage: enforced_check.py <repo> <out.md>"""
import re, sys, os, subprocess
repo, out = sys.argv[1], sys.argv[2]
tm = open(os.path.join(repo, 'docs/security/Threat-Model.md')).read().splitlines()
rows = []
for n, line in enumerate(tm, 1):
    if 'Enforced:' not in line: continue
    m = re.match(r'\s*-\s*\*{0,2}([IGA]\d+[a-z]?)', line)
    inv = m.group(1) if m else '?'
    part = line.split('Enforced:', 1)[1]
    part = re.split(r'\s\[(?=[^\]]*\.md)', part)[0]
    cur = None
    for tok in re.findall(r'`([^`]+)`', part):
        if '/' in tok or re.search(r'\.(rs|xml|js|sh|toml|qvue|md)$', tok):
            cur = tok.split(':')[0].split('#')[0]
            ok = os.path.exists(os.path.join(repo, cur))
            rows.append((inv, n, cur, '(file)', 'yes' if ok else 'MISSING', ''))
        else:
            sym = re.split(r'::|\.|#|\(', tok.strip())
            sym = [s for s in sym if s][-1] if any(sym) else tok
            sym = sym.strip()
            if cur and os.path.isfile(os.path.join(repo, cur)):
                found = re.search(r'\b' + re.escape(sym) + r'\b', open(os.path.join(repo, cur), errors='replace').read()) is not None
            elif cur and os.path.isdir(os.path.join(repo, cur)):
                found = subprocess.run(['grep', '-rqw', '--', sym, os.path.join(repo, cur)]).returncode == 0
            else:
                found = False
            where = ''
            if not found:
                r = subprocess.run(['git', '-C', repo, 'grep', '-lw', '--', sym, 'HEAD'], capture_output=True, text=True)
                hits = [h.split(':', 1)[1] for h in r.stdout.split()][:3]
                where = ', '.join(hits) if hits else 'nowhere in the tree'
            rows.append((inv, n, cur or '?', tok, 'yes' if found else ('moved' if where and where != 'nowhere in the tree' else 'MISSING'), where))
missing = [r for r in rows if r[4] != 'yes']
with open(out, 'w') as fh:
    fh.write('# Threat model `Enforced:` symbols at rc2 (plan item 13, P6)\n\n')
    fh.write(f'Read `docs/security/Threat-Model.md` at the pinned commit: {len(set((r[0]) for r in rows))} invariants with an Enforced: line, '
             f'{sum(1 for r in rows if r[3]=="(file)")} paths and {sum(1 for r in rows if r[3]!="(file)")} symbols. '
             'A symbol counts as present when it occurs as a whole word in the file named before it (last path segment of `a::b`). '
             'Present is not the same as still enforcing: that stays a reader\'s question.\n\n')
    fh.write(f'**Not found where the document says: {len(missing)}.**\n\n')
    if missing:
        fh.write('| Invariant | Line | File | Symbol | State | Found instead in |\n| --- | ---: | --- | --- | --- | --- |\n')
        for r in missing: fh.write('| ' + ' | '.join(str(x) for x in r) + ' |\n')
    fh.write('\n## All checked\n\n| Invariant | Line | File | Symbol | Present |\n| --- | ---: | --- | --- | --- |\n')
    for r in rows: fh.write('| ' + ' | '.join(str(x) for x in r[:5]) + ' |\n')
print(len(rows), 'checked;', len(missing), 'not found')
for r in missing: print(r)
