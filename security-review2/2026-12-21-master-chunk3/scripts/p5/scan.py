"""Run rg rules (rules.json) over the seven repos, mark new-code and demo presence.
usage: python3 -I scan.py rules.json out.json"""
import json, subprocess, sys, os, re
SRC = '<work>/src'
REPOS = ['mr-moqui','mr-mantle','mr-boss','mr-pass','mr-marble','mr-l10n','mr-gpl-helper']
DEMO = {'mr-moqui':'4db19b6d2','mr-mantle':'d71aecfa','mr-boss':'eb7255a1','mr-pass':'44a3e7f','mr-marble':'2742e791'}
EXCL = re.compile(r'(^|/)(tests?|spec|testdata|fixtures?|archive|plans|docs|node_modules|target|vendor|benches|examples)(/|$)|_tests?\.rs$|\.spec\.js$|\.test\.js$|/tests\.rs$|Test[A-Za-z]*\.xml$|\.md$|/test_[^/]*\.rs$')
def changed(repo):
    out = subprocess.run(['git','-C',f'{SRC}/{repo}','log','--since=2026-11-27','--name-only','--format='],capture_output=True,text=True).stdout
    return set(l for l in out.splitlines() if l)
CH = {r: changed(r) for r in REPOS}
BASE = {r: subprocess.run(['git','-C',f'{SRC}/{r}','rev-list','-1','--before=2026-11-27','HEAD'],capture_output=True,text=True).stdout.strip() for r in REPOS}
_base_cache = {}
def base_text(repo, path):
    k=(repo,path)
    if k not in _base_cache:
        p = subprocess.run(['git','-C',f'{SRC}/{repo}','show',f'{BASE[repo]}:{path}'],capture_output=True,text=True,errors='replace')
        _base_cache[k] = p.stdout if p.returncode == 0 else ''
    return _base_cache[k]
_demo_cache = {}
def demo_text(repo, path):
    k = (repo, path)
    if k not in _demo_cache:
        if repo not in DEMO: _demo_cache[k] = None
        else:
            p = subprocess.run(['git','-C',f'{SRC}/{repo}','show',f'{DEMO[repo]}:{path}'],capture_output=True,text=True,errors='replace')
            _demo_cache[k] = p.stdout if p.returncode == 0 else ''
    return _demo_cache[k]
def run(rule):
    hits = []
    for repo in REPOS:
        cmd = ['rg','-n','--no-heading','-H','--max-columns','400','--max-columns-preview']
        for g in rule.get('globs', []): cmd += ['-g', g]
        if rule.get('multiline'): cmd += ['-U','--multiline-dotall']
        if rule.get('pcre'): cmd += ['-P']
        cmd += ['-e', rule['pattern'], '.']
        p = subprocess.run(cmd, cwd=f'{SRC}/{repo}', capture_output=True, text=True, errors='replace')
        for line in p.stdout.splitlines():
            m = re.match(r'^\./(.*?):(\d+):(.*)$', line)
            if not m: continue
            path, ln, txt = m.group(1), int(m.group(2)), m.group(3)
            if EXCL.search(path): continue
            if rule.get('exclude') and re.search(rule['exclude'], txt): continue
            if rule.get('exclude_path') and re.search(rule['exclude_path'], path): continue
            dt = demo_text(repo, path)
            demo = 'n/a' if dt is None else ('yes' if txt.strip() and txt.strip()[:200] in dt else 'no')
            bt = base_text(repo, path) if path in CH[repo] else None
            line_new = path in CH[repo] and not (txt.strip()[:200] in bt)
            hits.append(dict(repo=repo, path=path, line=ln, text=txt.strip()[:300], new=path in CH[repo], line_new=line_new, demo=demo))
    return hits
rules = json.load(open(sys.argv[1]))
res = {}
for r in rules:
    h = run(r)
    res[r['id']] = dict(rule=r, hits=h)
    print(f"{r['id']:<10} hits={len(h):5} filechg={sum(x['new'] for x in h):5} linenew={sum(x['line_new'] for x in h):5} notdemo={sum(x['demo']=='no' for x in h):4}  {r['desc'][:70]}")
json.dump(res, open(sys.argv[2],'w'), indent=1)
