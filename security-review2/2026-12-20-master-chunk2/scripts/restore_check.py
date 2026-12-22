# For each non-test JS ec.artifactExecution.disableAuthz() site: is enableAuthz in a finally within the next 60 lines?
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
bad = []; total = 0
for p in root.rglob('*.js'):
    s = str(p)
    if '/test/' in s or 'node_modules' in s or '.min.js' in s or '/build/' in s: continue
    lines = p.read_text(errors='replace').splitlines()
    for i, l in enumerate(lines):
        if 'artifactExecution.disableAuthz()' not in l: continue
        total += 1
        window = '\n'.join(lines[i:i+60])
        m = re.search(r'finally\s*\{[^}]*enableAuthz\(\)', window, re.S)
        if not m: bad.append(f"{p.relative_to(root)}:{i+1}: {l.strip()[:110]}")
print(f"{total} sites, {len(bad)} with no enableAuthz in a finally within 60 lines")
print('\n'.join(bad))
