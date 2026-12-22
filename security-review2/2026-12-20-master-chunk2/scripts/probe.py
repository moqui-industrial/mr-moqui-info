# GET each screen URL of p1-screens.csv on a local server, as anonymous or after signing in, and record status,
# redirect target and size. Usage: python3 -I probe.py <base> <screens.csv> <out.jsonl> <anon|user:pass> <per-second>
import sys, csv, json, ssl, time, re, urllib.request, urllib.parse, http.cookiejar
base, src, out, who, rate = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])
ctx = ssl._create_unverified_context()   # the local scratch server's self-signed certificate
jar = http.cookiejar.CookieJar()
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
op = urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx), urllib.request.HTTPCookieProcessor(jar), NoRedirect,
                                 urllib.request.ProxyHandler({}))
def get(path, data=None):
    req = urllib.request.Request(base + path, data=data)
    try:
        r = op.open(req, timeout=60); body = r.read(); return r.status, r.headers.get('Location', ''), body
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get('Location', ''), e.read()
    except Exception as e:
        return 0, repr(e)[:120], b''
if who != 'anon':
    u, p = who.split(':', 1)
    _, _, b = get('/Login')
    tok = re.search(rb'name="moquiSessionToken" value="([0-9a-f]+)"', b).group(1).decode()
    s, loc, _ = get('/Login/login', urllib.parse.urlencode({'username': u, 'password': p, 'moquiSessionToken': tok}).encode())
    print('login', s, loc, file=sys.stderr)
rows = [r for r in csv.DictReader(open(src)) if not r['url'].startswith('[')]
if len(sys.argv) > 7:
    k, n = int(sys.argv[6]), int(sys.argv[7]); done = set()
    import os
    for p in sys.argv[8:]:
        if os.path.exists(p): done |= {json.loads(l)['url'] for l in open(p)}
    rows = [r for i, r in enumerate(rows) if i % n == k and r['url'] not in done]
with open(out, 'w') as f:
    for r in rows:
        t0 = time.time()
        s, loc, body = get(urllib.parse.quote(r['url']))
        title = re.search(rb'<title>([^<]{0,120})', body)
        f.write(json.dumps({'url': r['url'], 'file': r['file'], 'auth': r['effective-auth'], 'status': s, 'location': loc,
                            'bytes': len(body), 'title': title.group(1).decode(errors='replace').strip() if title else '',
                            'ms': int((time.time() - t0) * 1000)}) + '\n'); f.flush()
        time.sleep(max(0, 1.0 / rate - (time.time() - t0)))
