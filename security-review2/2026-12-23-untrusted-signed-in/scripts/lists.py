# The entries each reader of a wave accounts for: the files of its unit, and the entry points a script can name.
# Usage: python3 -I lists.py <tree> <out dir> <wave>. One CSV a reader: id,kind,lines
import csv, fnmatch, os, re, subprocess, sys
tree, out, wave = sys.argv[1:4]
CODE = re.compile(r'\.(rs|js|mjs|xml|qvue|kt|kts|gradle|java|swift|json|sh|toml|service|socket|plist|html|css|py)$|Containerfile|/drop-in/')
SKIP = re.compile(r'_tests?\.rs$|/tests?\.rs$|/tests?/|/testdata/|/benches/|/androidTest/|/src/test/|\.spec\.js$|\.page\.js$|package-lock|/hemp/|/fixtures/|/fake/|fake\.rs$|/icons/|Cargo\.lock')
repos = ['.', 'helpers/mr-gpl-helper'] + ['runtime/components/addon/' + r for r in ('mr-mantle', 'mr-boss', 'mr-marble', 'mr-pass')]
files = []
for r in repos:
    for f in subprocess.run(['git', 'ls-files'], cwd=os.path.join(tree, r), capture_output=True, text=True, check=True).stdout.split('\n'):
        p = os.path.normpath(os.path.join(r, f)) if f else ''
        if p and CODE.search(p) and not SKIP.search('/' + p): files.append(p)
C = 'crates/'; A = C + 'moqui-mobile/gen/android/app/src/main/java/org/moqui/mobile/'; F = 'runtime/components/base/framework/service/org/moqui/'; G = 'helpers/mr-gpl-helper/'
android = lambda *names: [A + n + '.kt' for n in names]
UNITS = {
 '1': {
  'U1': [C + 'moqui-ml/src/weights/*', C + 'moqui-ml/src/tokenizer.rs', C + 'moqui-ml/src/grammar/*', C + 'moqui-ml/src/js/*', C + 'moqui-ml/src/store/*', C + 'moqui-ml/src/audio/*', C + 'moqui-ml/src/wire.rs', C + 'moqui-ml-meta/src/*', C + 'moqui-llm/src/local/*'],
  'U2': [C + 'moqui-helper/*', C + 'moqui-ml-proto/*', C + 'moqui-ml-helper/*', C + 'moqui-ml/src/session/*', C + 'moqui-llm/src/images/*', C + 'moqui-llm/src/video/*', C + 'moqui-llm/src/imagine.rs', C + 'moqui-llm/src/picture.rs', C + 'moqui-llm/src/chat_pictures.rs', C + 'moqui-llm/src/speak.rs', C + 'moqui-llm/src/speech.rs', 'podman/*ml-helper*'],
  'U3': [C + 'moqui-media/*', C + 'moqui-audio/*', C + 'moqui-host/src/media/*', F + 'media/*', F + 'resource/*Image*', C + 'moqui-core/src/service/images.rs', G + 'src/media/*', G + 'src/main.rs', G + 'src/lib.rs', G + 'src/log.rs', G + 'build.rs', G + 'scripts/*', G + 'Cargo.toml'],
  'U4': [C + 'moqui-mesh/*', C + 'moqui-channels/src/mesh/*', C + 'moqui-core/src/service/mesh_admin.rs', C + 'moqui-client/src/mesh/*', C + 'moqui-client/src/store/mesh.rs', C + 'moqui-client-tauri/src/mesh.rs', C + 'moqui-mobile/src/radio.rs', *android('MeshRadio', 'MeshRules'), F + 'chat/Mesh*', 'runtime/components/base/basic-comms/screen/System/Mesh*', G + 'src/meshtastic/*'],
  'U5': [C + 'moqui-host/src/presenter/*', C + 'moqui-host/src/browser_worker/*', C + 'moqui-host/src/chromium/*', C + 'moqui-llm/src/presenter.rs', C + 'moqui-llm/src/browser.rs', C + 'moqui-llm/src/sees.rs', C + 'moqui-llm/src/screen.rs', 'runtime/components/base/webroot/screen/webroot/presenter.xml', 'systemd/*', 'podman/quadlet/*', 'podman/Containerfile', 'podman/chromium-seccomp.json', 'podman/entrypoint.sh'],
  'U6': [C + 'moqui-desktop/src/*', C + 'moqui-desktop/cef-helper/*', C + 'moqui-desktop/shell/*', C + 'moqui-desktop/splash/*', C + 'moqui-desktop/capabilities/*', C + 'moqui-desktop/build.rs', C + 'moqui-desktop/tauri.conf.json', C + 'moqui-desktop/*.plist', C + 'moqui-desktop/linux/*', C + 'moqui-desktop/patches/*', C + 'moqui-vault/src/fill/*', C + 'moqui-vault/src/passkey.rs'],
  'U7': [C + 'tauri-plugin-sim-dialer/*', C + 'tauri-plugin-sim-sms/*', C + 'moqui-mobile/gen/android/app/src/*/AndroidManifest.xml', C + 'moqui-mobile/gen/android/app/src/main/res/xml/*'] + [C + 'moqui-mobile/src/' + n + '.rs' for n in ('calls', 'dial', 'join', 'location', 'media', 'push', 'screen', 'screening', 'share', 'sim')] + android('LocationShare', 'LocationRules', 'LocationQueue', 'ChatNotifications', 'ChatRules', 'CallManager', 'CallService', 'CallAudio', 'CallRules', 'DialAccount', 'MediaPlayback', 'ScreenShare', 'Push', 'PushCheck', 'Avatars'),
 }}
u8 = [f for f in files if (f.startswith(C + 'moqui-mobile/') or f.startswith(C + 'moqui-client-tauri/') or fnmatch.fnmatch(f, C + 'moqui-client/src/vault*')) and not any(fnmatch.fnmatch(f, p) for u in ('U4', 'U7') for p in UNITS['1'][u]) and not re.search(r'/res/(values|layout|drawable|mipmap)', f)]
def rows(patterns): return sorted({f for f in files for p in patterns if fnmatch.fnmatch(f, p)})
def write(reader, fs, extra=()):
    with open(os.path.join(out, reader + '.csv'), 'w', newline='') as h:
        w = csv.writer(h); w.writerow(['id', 'kind', 'lines'])
        total = 0
        for f in fs:
            n = sum(1 for _ in open(os.path.join(tree, f), errors='replace')); total += n; w.writerow([f, 'file', n])
        for k, e in extra: w.writerow([e, k, ''])
    print(reader, len(fs), 'files', total, 'lines', len(extra), 'entries')
def manifest(path):
    import xml.etree.ElementTree as ET
    a = '{http://schemas.android.com/apk/res/android}'; r = []
    for e in ET.parse(os.path.join(tree, path)).getroot().iter():
        if e.tag in ('activity', 'activity-alias', 'service', 'receiver', 'provider'):
            r.append(('android ' + e.tag, '%s (%s exported=%s permission=%s)' % (e.get(a + 'name'), path.split('/')[1], e.get(a + 'exported'), e.get(a + 'permission') or 'none')))
    return r
if wave == '1':
    for u, p in UNITS['1'].items():
        extra = []
        if u == 'U7':
            for m in rows([C + '*/AndroidManifest.xml']): extra += manifest(m)
        write(u, rows(p), extra)
    extra = []
    for f in rows([C + 'moqui-mobile/src/*']) + rows([C + 'moqui-client-tauri/src/*']):
        s = open(os.path.join(tree, f)).read()
        extra += [('jni export', f + ' ' + n) for n in re.findall(r'fn (Java_\w+)', s)]
        extra += [('ipc command', f + ' ' + n) for n in re.findall(r'#\[(?:tauri::)?command[^\]]*\]\s*(?:#\[[^\]]*\]\s*)*pub(?:\([a-z]+\))? (?:async )?fn (\w+)', s)]
    write('U8', u8, extra)

ADD = 'runtime/components/addon/'
# Files changed since round 1's fixes (the last commit before 2026-11-28), with the lines added since
def changed(repo, patterns, but=()):
    d = os.path.join(tree, repo)
    git = lambda *a: subprocess.run(['git', *a], cwd=d, capture_output=True, text=True, check=True).stdout
    base = git('rev-list', '-1', '--before=2026-11-27T23:59', 'HEAD').strip(); r = []
    for l in git('diff', '--numstat', '--no-renames', base, 'HEAD').split('\n'):
        if not l: continue
        a, _, f = l.split('\t'); q = os.path.normpath(os.path.join(repo, f))
        if a not in ('-', '0') and q in FILES and any(fnmatch.fnmatch(f, x) for x in patterns) and not any(fnmatch.fnmatch(f, x) for x in but): r.append((q, int(a)))
    return sorted(r)
FILES = set(files)
def write_rows(reader, rs):
    with open(os.path.join(out, reader + '.csv'), 'w', newline='') as h:
        w = csv.writer(h); w.writerow(['id', 'kind', 'lines']); w.writerows(rs)
    k = {}
    for i, kind, n in rs: c = k.setdefault(kind.split(' ')[0], [0, 0]); c[0] += 1; c[1] += n if isinstance(n, int) else 0
    print(reader, k)
ch = lambda repo, pats, but=(): [(f, 'changed file', n) for f, n in changed(repo, pats, but)]
whole = lambda *p: [(f, 'file', sum(1 for _ in open(os.path.join(tree, f), errors='replace'))) for f in rows(p)]
if wave == '2':
    work = os.path.join(os.path.dirname(os.path.abspath(out)), 'work')
    subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'screens.py'), os.path.join(tree, 'runtime'), work + '/screens.csv', work + '/transitions.csv'], check=True, capture_output=True)
    subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'other_entries.py'), tree, work], check=True, capture_output=True)
    def marble(path):
        a = path.split('mr-marble/')[1].split('/'); n = a[2].replace('.xml', '') if a[0] == 'screen' and a[1] == 'SimpleScreens' and len(a) > 2 else ''
        if n in ('Accounting', 'Gateway', 'Reports', 'SimpleReport'): return 'M1'
        if n in ('Order', 'Return', 'Shipment', 'Shipping', 'Catalog', 'ProductStore'): return 'M2'
        if n in ('Party', 'HumanRes', 'Customer', 'Supplier', 'Project', 'Task', 'Request', 'Wiki', 'Survey'): return 'M3'
        return 'M4'
    T = {}
    for t in csv.DictReader(open(work + '/transitions.csv')):
        if 'mr-marble/' in t['screen']:
            f = t['screen'][t['screen'].index('components/'):]; k = 'runtime/' + f + ' #' + t['url'].rsplit('/', 1)[1]
            T.setdefault(k, (marble(f), t))
    for m in ('M1', 'M2', 'M3', 'M4'):
        fs = [r for r in whole(ADD + 'mr-marble/*') if marble(r[0]) == m and '/template/' not in r[0]]
        ts = [(k, 'transition' + (' read-only' if t['read-only'] == 'true' else '') + (' method=' + t['method'] if t['method'] != 'any' else ''), '') for k, (o, t) in sorted(T.items()) if o == m]
        write_rows(m, fs + ts)
    tm = whole(ADD + 'mr-marble/template/*')
    print('marble templates', len(tm), sum(r[2] for r in tm))
    AUTH = re.compile(r'disable-authz="true"|disableAuthz\(|authzDisabled\(|runAsSystem\(|getStack\(')
    CHECK = re.compile(r'isPermitted|\bhas\(|hasPermission|check#|require[A-Z]\w*\(|filterOrg|activeOrg|organizationsOf|managesMoney|Access\.')
    r2 = []
    for f in rows([ADD + r + '/' + d + '/*' for r in ('mr-mantle', 'mr-boss', 'mr-marble') for d in ('service', 'screen', 'template')]):
        s = open(os.path.join(tree, f), errors='replace').read(); n = len(AUTH.findall(s))
        if n: r2.append((f, 'authorization turned off, places; %d words of a check in the file' % len(CHECK.findall(s)), n))
    write_rows('R2', sorted(r2, key=lambda r: -r[2]))
    write_rows('R3', [(o['path'] + ' ' + re.search(r'method=(\w*)', o['controls']).group(1), 'rest ' + o['target'], '') for o in csv.DictReader(open(work + '/p1-other-entries.csv')) if o['kind'] == 'rest' and 'mr-mantle' in o['where']] + whole(ADD + 'mr-mantle/data/15-seed-initial/Access.xml'))
    ORG = re.compile(r'PROJECT_CLIENT|managesMoney|check#Money|FINANCE_|ACCOUNTING_|get#OrganizationRowFilter|activeOrgIds|filterOrgIds|ORGANIZATION_DENIED|FinancialAccountAccess|COST_VIEW|PRICE_|PAYROLL_')
    r1 = []
    for f in rows([ADD + r + '/' + d + '/*' for r in ('mr-mantle', 'mr-boss', 'mr-marble') for d in ('service', 'screen', 'template')]):
        n = len(ORG.findall(open(os.path.join(tree, f), errors='replace').read()))
        if n: r1.append((f, 'words of a money or organization rule', n))
    write_rows('R1', sorted(r1, key=lambda r: -r[2]))
    write_rows('G3', whole(C + 'moqui-calc/*', C + 'moqui-collab/*', C + 'moqui-core/src/service/*calc*', C + 'moqui-core/src/service/*collab*', C + 'moqui-host/src/*collab*', F + 'calc/*', F + 'resource/*Calc*', F + 'resource/*Collab*', F + 'resource/*CoEdit*', 'runtime/components/base/tools/screen/*Calc*', 'runtime/components/base/webroot/screen/webroot/js/*coedit*', 'runtime/components/base/webroot/screen/webroot/js/*Calc*', F + 'resource/WikiBoard*'))
if wave == '3':
    M, B = ADD + 'mr-mantle', ADD + 'mr-boss'; sv = lambda *n: ['service/mantle/' + x + '/*' for x in n] + ['service/ext/' + x + '/*' for x in n]
    write_rows('K2', whole(C + 'moqui-vault-server/*', C + 'moqui-instance/*', C + 'moqui-host/src/manage_link/*', C + 'moqui-core/src/service/*vault*', C + 'moqui-core/src/vault_hooks.rs', C + 'moqui-core/src/web/vault_policy.rs', C + 'moqui-host/src/vault_cmd*', F + 'security/Vault*', 'runtime/components/base/framework/service/vault.rest.xml', F + 'dev/Instance*'))
    write_rows('T1', ch(M, ['service/*'], sum((sv(x) for x in ('order', 'product', 'shipment', 'facility', 'work', 'request', 'humanres', 'party', 'approval', 'marketing', 'sales', 'record', 'search', 'forum', 'smithy', 'public')), [])))
    write_rows('T2', ch(M, sv('order', 'product', 'shipment', 'facility')))
    write_rows('T3', ch(M, sv('work', 'request', 'humanres')))
    write_rows('T4', ch(M, sv('party', 'approval', 'marketing', 'sales', 'record', 'search')))
    write_rows('T5', ch(M, sv('forum', 'smithy', 'public') + ['script/*']) + ch(ADD + 'mr-pass', ['screen/*', 'service/*', 'script/*']))
    b1 = ('Accounting', 'People', 'Projects', 'Purchasing', 'Insights', 'Admin'); s1 = ('accounting', 'people', 'projects', 'purchasing', 'insights', 'admin')
    P1 = ['screen/%s*' % x for x in b1] + ['service/ironstone/%s/*' % x for x in s1] + ['template/%s*' % x for x in b1 + ('WorkRequirement',)]
    write_rows('B1', ch(B, P1)); write_rows('B2', ch(B, ['screen/*', 'service/*', 'template/*'], P1))

if wave == '4':
    BC, WR, TL = 'runtime/components/base/basic-comms/', 'runtime/components/base/webroot/', 'runtime/components/base/tools/'
    fw = lambda *n: ['runtime/components/base/framework/service/org/moqui/' + x + '/*' for x in n]
    L = C + 'moqui-llm/src/'
    write_rows('G1', whole(C + 'moqui-code/*', C + 'moqui-host/src/agentws*', C + 'moqui-host/src/*agent_code*', 'runtime/components/base/agent-code/*', C + 'moqui-core/src/service/*agent_code*'))
    write_rows('G2', whole('runtime/components/dev/dev-aide/src/agent/*', 'runtime/components/dev/dev-aide/src/container_run/*', 'runtime/components/dev/dev-aide/src/*.rs', 'runtime/components/dev/dev-aide/service/*', 'runtime/components/dev/dev-aide/MoquiConf.xml') + ch('.', ['runtime/components/dev/dev-aide/screen/*', 'runtime/components/dev/dev-aide/src/*/*'], ['runtime/components/dev/dev-aide/src/agent/*', 'runtime/components/dev/dev-aide/src/container_run/*']))
    write_rows('G4', whole(*fw('admin'), C + 'moqui-release/*', C + 'moqui-devkit/src/deploy/*', C + 'moqui-core/src/context/conf*', C + 'moqui-core/src/context/component*', C + 'moqui-host/src/operator/*', 'runtime/components/base/framework/service/org/moqui/impl/*'))
    write_rows('G5', whole(C + 'moqui-maps/*', *fw('maps'), C + 'moqui-host/src/termws*', *fw('terminal')) + ch('.', [C + 'moqui-tui/src/*', C + 'moqui-host/src/term*', TL + 'screen/Maps/*']))
    write_rows('G6', ch('.', fw('chat', 'call', 'media', 'mail') + [BC + '*', WR + 'screen/webroot/js/*', WR + 'screen/*'], fw() + [F + 'chat/Mesh*', BC + 'screen/System/Mesh*']))
    done = fw('chat', 'call', 'media', 'mail', 'admin', 'maps', 'terminal', 'calc', 'agent')
    write_rows('G7', ch('.', ['runtime/components/base/framework/service/*', TL + 'screen/*', TL + 'service/*', TL + 'template/*'], done + [F + 'security/Vault*', F + 'dev/Instance*', TL + 'screen/Maps/*']) + ch('.', fw('agent')) + ch('.', [C + 'moqui-tools/src/*']))
    a = [L + x for x in ('run/*', 'approval/*', 'tools/*', 'provider/*', 'gateway/*', 'services.rs', 'trigger.rs', 'turns.rs', 'window.rs', 'prompt.rs', 'json_mode.rs', 'script.rs', 'ai_task.rs', 'usage.rs')]
    write_rows('G8', ch('.', a)); mine = a + [L + x for x in ('local/*', 'images/*', 'video/*', 'imagine.rs', 'picture.rs', 'chat_pictures.rs', 'speak.rs', 'speech.rs', 'testkit/*', 'presenter.rs', 'browser.rs', 'sees.rs', 'screen.rs')]
    write_rows('G9', ch('.', [L + '*'], mine))
if wave == '5':
    write_rows('K1', whole(C + 'moqui-core/src/seal/*', C + 'moqui-core/src/secret_log.rs', C + 'moqui-host/src/parent_seal.rs', C + 'moqui-host/src/import_snapshot/*', C + 'moqui-host/src/operator/*', C + 'moqui-vault/src/*', C + 'moqui-entity/src/entity/crypto*', C + 'moqui-entity/src/entity/field_rw*', C + 'moqui-lib/src/private_fs*', C + 'moqui-lib/src/env.rs', C + 'moqui-core/src/user/*crypt*', F + 'security/*'))
