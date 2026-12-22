import re, subprocess, sys, collections
root = '~/mr-moqui'
repos = {'mr-moqui': root, 'mr-mantle': root+'/runtime/components/addon/mr-mantle', 'mr-boss': root+'/runtime/components/addon/mr-boss',
         'mr-marble': root+'/runtime/components/addon/mr-marble', 'mr-pass': root+'/runtime/components/addon/mr-pass'}
plan = open(root+'/plans/Security-Review2.md').read()
sec = plan.split('### State after the fix pass of December 16', 1)[1].split('## Round 1', 1)[0]
out = collections.defaultdict(set); commits = []
for line in sec.splitlines():
    if not line.startswith('|'): continue
    cells = [c.strip() for c in line.strip('|').split('|')]
    where = cells[-1]
    row = cells[0]
    for m in re.finditer(r'(mr-[a-z]+)\s+([0-9a-f ,]+)', where):
        for c in re.findall(r'[0-9a-f]{7,}', m.group(2)):
            commits.append((row, m.group(1), c))
for row, repo, c in commits:
    r = subprocess.run(['git', '-C', repos[repo], 'show', '--name-status', '--format=', c], capture_output=True, text=True)
    if r.returncode: print('MISSING', repo, c, row); continue
    anc = subprocess.run(['git', '-C', repos[repo], 'merge-base', '--is-ancestor', c, 'v0.1.0-rc2']).returncode == 0
    if not anc: print('NOT IN RC2', repo, c, row)
    for l in r.stdout.splitlines():
        st, path = l.split('\t')[0], l.split('\t')[-1]
        if st.startswith('D'): continue
        if re.search(r'\.spec\.js$', path) and '/acceptance/' not in path:
            out[(repo, path)].add(row[:40])
print(len(commits), 'commits')
for (repo, path), rows in sorted(out.items()): print(repo, path, '|', '; '.join(sorted(rows)))
