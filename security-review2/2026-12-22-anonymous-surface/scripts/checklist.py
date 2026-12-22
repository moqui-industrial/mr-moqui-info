# The anonymous entry points, one row each, with the reader of the first and of the second reading.
# Usage: python3 -I checklist.py <dir with tree/ and checklist/>. Writes checklist/checklist.csv and checklist/<reader>.csv
import csv, re, sys, os, collections
root = sys.argv[1]; C = os.path.join(root, 'checklist')
read = lambda n: list(csv.DictReader(open(os.path.join(C, n + '.csv'))))
ANON = ('false', 'anonymous-view', 'anonymous-all')
rows = []
def add(kind, entry, source, first, second): rows.append([kind, entry, source, first, second])
trans = collections.defaultdict(list)
for t in read('transitions'):
    if t['screen-auth'] in ANON: trans[t['screen'], t['url'].rsplit('/', 1)[0] or '/'].append(t['url'].rsplit('/', 1)[1] + ('' if t['read-only'] == 'true' else '*'))
def passes(path):  # a PASS screen: its readers
    a = re.sub(r'.*mr-pass/screen/', '', path).split('/')[0].replace('.xml', '')
    f = {'Shop': 'F5', 'ShopPreview': 'F5', 'Marketing': 'F5', 'Sales': 'F5', 'Forum': 'F6', 'Members': 'F6', 'Smithy': 'F7'}.get(a, 'F8')
    s = {'Forum': 'S7', 'Members': 'S7', 'Smithy': 'S9', 'Sites': 'S8', 'Pass': 'S8', 'assets': 'S8', 'ShopPreview': 'S8'}.get(a, 'S6')
    return f, s
SIGN = ('ChangePassword', 'Login', 'ReAuth', 'SecondFactor', 'sso', 'Device', 'emailOAuth')
for s in read('screens'):
    if s['effective-auth'] not in ANON: continue
    names = ' '.join(trans.get((s['file'], s['url'].rstrip('/') or '/'), []) or trans.get((s['file'], s['url']), []))
    if 'mr-pass' in s['file']: f, g = passes(s['file'])
    else:
        n = (s['url'].split('/') + [''])[1]
        f = 'F4' if n in ('oauth', 'presenter', 'assist') else 'F2' if n in SIGN else 'F3'
        g = 'S3' if n in ('oauth', 'presenter', 'assist') else 'S2' if n in SIGN else 'S1'
    add('screen', s['url'], s['file'] + (' | transitions: ' + names if names else ''), f, g)
for o in read('p1-other-entries'):
    p, k = o['path'], o['kind']
    if k == 'token-route': add(k, p, o['target'] + ' ' + o['controls'], 'F3', 'S2')
    elif k == 'rest' and re.search(r'require-authentication=(false|anonymous)', o['controls']): add(k, p, o['where'], 'F3', 'S1')
    elif k == 'rust route':
        f, g = 'F4', 'S3'
        for pat, a, b in ((r'^/channels', 'F11', 'S4'), (r'^/(health|metrics|notws|termws|v1/)', 'F10', 'S1'), (r'agent-code', 'F10', 'S3'),
                          (r'^/git', 'F7', 'S9'), (r'^/(ci|dav)|well-known/(cal|card)dav', 'F13', 'S1'), (r'^/callws', 'F14', 'S5'), (r'^/llm', 'F9', 'S3')):
            if re.search(pat, p): f, g = a, b; break
        add(k, p, o['where'], f, g)
# the PASS authority's operations a guest can ask: every GET, and the writes a token authorizes
S = os.path.join(root, 'tree/runtime/components/addon/mr-mantle/script/')
src = re.sub(r'//[^\n]*|/\*.*?\*/', '', open(S + 'PassRoutes.js').read(), flags=re.S)
auth = open(S + 'PassAuthority.js').read()
token = set(re.findall(r"^\s+'(\w+)',", re.search(r'const TOKEN_WRITES = \[(.*?)\n\]', auth, re.S)[1], re.M))
n = 0
for m, p, op in re.findall(r"\[\s*'(\w+)',\s*'([^']+)',\s*'(\w+)',?\s*\]", src):
    n += 1
    if m != 'GET' and op not in token: continue
    h = p.split('/')[0]
    f = 'F7' if h == 'smithy' else 'F5' if h in ('shop', 'marketing', 'sales') else 'F8' if h in ('billing', 'supplier', 'support', 'account', 'email-preferences', 'configuration', 'readiness', 'pages', 'site', 'access-grants', 'navigation', 'redirects', 'generation') else 'F6'
    g = 'S6' if f == 'F5' or h in ('billing', 'supplier', 'support', 'account', 'email-preferences') else 'S8' if f == 'F8' else 'S9' if f == 'F7' else 'S7'
    if op in ('getShopThemeRelease', 'getShopThemeFiles', 'getShopThemeAsset', 'getPreviewHost', 'getThemePreviewPage'): f, g = 'F8', 'S8'
    add('pass operation', m + ' ' + p, op + (' (token write)' if op in token else ''), f, g)
print(n, 'PASS routes read')
H = 'crates/moqui-host/src/'
for e, src_, f, g in (
    ('HTTP and HTTPS accept: TLS, PROXY header, HTTP/1 and /2 framing, admission, body limits', H + 'http.rs, http/, tls.rs, proxy_header.rs, stall.rs', 'F1', 'S1'),
    ('Request guard: host, client address, rate limits, bans, shedding', H + 'guard*.rs, shed.rs; moqui-core/src/web/address.rs', 'F1', 'S1'),
    ('Servlets and filters of the conf, the proxies /search and /dashboard', 'moqui-core/src/web/servlet.rs, webroot/script/ProxyServlet.js, AuthFilter.js', 'F1', 'S1'),
    ('Static files and screens by extension or render mode', 'moqui-core/src/screen/static_files.rs, web/reserved.rs', 'F1', 'S1'),
    ('ACME HTTP-01 and TLS-ALPN-01 answers', H + 'acme/', 'F1', 'S5'),
    ('CORS, origin and session token checks', 'moqui-core/src/web/origin.rs', 'F1', 'S1'),
    ('/rest/login, /rest/logout and sign-in by header, key or parameter', 'moqui-core/src/user/', 'F2', 'S2'),
    ('SSO: OIDC callback, JWS verifier, key fetch, app sign-in', H + 'sso.rs; framework service sso', 'F2', 'S2'),
    ('First administrator setup', 'moqui-core/src/user/setup.rs', 'F2', 'S2'),
    ('Shared device registration and its session', 'moqui-core/src/user/device.rs', 'F2', 'S2'),
    ('/agentws handshake', H + 'agentws.rs', 'F10', 'S3'),
    ('/xmpp-websocket before sign-in', H + 'xmpp/ws.rs', 'F12', 'S4'),
    ('OTLP over gRPC (HTTPS and 4317)', H + 'monitor/grpc.rs, grpc_listen.rs', 'F10', 'S1'),
    ('PASS authority over gRPC', H + 'pass_authority/', 'F8', 'S8'),
    ('LAN discovery (mDNS)', H + 'lan/', 'F10', 'S5'),
    ('Local model server, its own port', 'crates/moqui-ml-helper/src/serve.rs, api/; crates/moqui-ml-api', 'F9', 'S3'),
    ('SMTP inbound', H + 'smtp*.rs, listeners/smtp.rs', 'F13', 'S4'),
    ('Mail read from mailboxes: parsing, routing to lists, requests and cases', 'crates/moqui-mail/src', 'F13', 'S4'),
    ('SSH before sign-in, and its sign-in dialog', H + 'ssh/server.rs, intake.rs', 'F13', 'S5'),
    ('SIP over UDP, TCP and TLS', H + 'sip/, listeners/sip.rs; crates/moqui-sip', 'F14', 'S5'),
    ('Call media, ICE and data channels', H + 'rtc/, listeners/media.rs; crates/moqui-rtc', 'F14', 'S5'),
    ('TURN and STUN', H + 'rtc/turn.rs, listeners/turn.rs', 'F14', 'S5'),
    ('A call guest: link, session and what it reaches', 'basic-comms CallGuest; framework service org/moqui/call', 'F14', 'S2'),
    ('XMPP client port before sign-in', 'crates/moqui-xmpp; ' + H + 'xmpp/', 'F12', 'S4'),
    ('XMPP server-to-server: dialback, certificates, stanzas', 'crates/moqui-xmpp/src/s2s; ' + H + 'xmpp/s2s.rs, edge_s2s.rs', 'F12', 'S4'),
    ('Remote chat members and A2A push callbacks', 'crates/moqui-llm/src/remote_member.rs, a2a/push.rs', 'F11', 'S4'),
    ('Chat and text bridges: polled and pushed messages', 'crates/moqui-channels/src', 'F11', 'S4'),
    ('Cluster listener (8444) and /cluster', H + 'listeners/cluster.rs, cluster_edge/', 'F15', 'S5'),
    ('Edge link: acceptance, pairing, member key', H + 'edge_link/accept.rs, pair.rs, member_key.rs, offer.rs', 'F15', 'S5'),
    ('Edge front and tunnel: what an edge node passes on', H + 'edge_link/front.rs, web.rs, tunnel.rs, hosts.rs; listeners/edge.rs', 'F15', 'S5'),
    ('Management link: acceptance, unseal shares', H + 'manage_link/', 'F15', 'S5'),
    ('Vault server and managed instance entry points', 'crates/moqui-vault-server, moqui-instance', 'F15', 'S2'),
): add('protocol', e, src_, f, g)
rows.sort(key=lambda r: (r[3], r[0], r[1])); rows = [[f'E{i:03}'] + r for i, r in enumerate(rows, 1)]
head = ['id', 'kind', 'entry', 'source', 'first', 'second']
def write(name, rs, cut):
    with open(os.path.join(C, name + '.csv'), 'w', newline='') as f: w = csv.writer(f); w.writerow(head[:cut]); w.writerows(r[:cut] for r in rs)
write('checklist', rows, 6)
for i in (4, 5):
    for who in sorted({r[i] for r in rows}): write(who, [r for r in rows if r[i] == who], 4)
print(len(rows), dict(collections.Counter(r[1] for r in rows)))
for i in (4, 5): print(sorted(collections.Counter(r[i] for r in rows).items(), key=lambda x: (x[0][0], int(x[0][1:]))))
