"""Self-recursive Rust functions with no depth/limit word in signature or body. usage: s15.py <src> <out.json>"""
import os, re, sys, json, subprocess
src, out = sys.argv[1], sys.argv[2]
EXCL = re.compile(r'(/tests?/|_tests?\.rs$|/tests\.rs$|/benches/|/examples/|/target/|moqui-(devkit|tui|desktop|release|mobile|client)\b|/build\.rs$|gpl-helper)')
FN = re.compile(r'\bfn\s+([a-z_][a-z0-9_]*)\s*(<[^>{]*>)?\s*\(')
GUARD = re.compile(r'depth|level|nesting|nested_limit|max_nest|remaining|budget|stack_limit|MAX_DEPTH|recursion', re.I)
res = []
for root, ds, fs in os.walk(src):
    ds[:] = [d for d in ds if d not in ('target', '.git', 'node_modules')]
    for f in fs:
        if not f.endswith('.rs'): continue
        p = os.path.join(root, f); rel = os.path.relpath(p, src)
        if EXCL.search('/' + rel): continue
        t = open(p, errors='replace').read()
        # cut cfg(test) module tail
        m = re.search(r'#\[cfg\(test\)\]\s*mod\s+\w+\s*\{', t)
        if m: t = t[:m.start()]
        for fm in FN.finditer(t):
            name = fm.group(1)
            i = t.find('{', fm.end())
            semi = t.find(';', fm.end())
            if i < 0 or (0 <= semi < i): continue
            sig = t[fm.start():i]
            depth = 0; j = i
            while j < len(t):
                c = t[j]
                if c == '{': depth += 1
                elif c == '}':
                    depth -= 1
                    if depth == 0: break
                j += 1
            body = t[i:j]
            if len(body) > 20000: continue
            if re.search(r'(?:(?<![\w.:])|self\.|Self::)' + re.escape(name) + r'\s*\(', body) and not re.search(r'\bfn\s+' + re.escape(name) + r'\b', body):
                if GUARD.search(sig) or GUARD.search(body): continue
                line = t[:fm.start()].count('\n') + 1
                res.append(dict(path=rel, line=line, fn=name, sig=' '.join(sig.split())[:160]))
json.dump(res, open(out, 'w'), indent=1)
print(len(res))
