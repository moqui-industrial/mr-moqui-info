"""Give each unread file to one reader N..; writes lists/N*.csv. Order of the rules matters: first match wins."""
import csv,re,collections,glob,os
rows=list(csv.DictReader(open('work6/unread.csv')))
inc={r['path']:int(r['added']) for r in csv.DictReader(open('work6/incoming.csv'))}
C='crates/'; F='runtime/components/base/framework/'; A='runtime/components/addon/'
SKIPS=r'^plans/|^scripts/(android|data-model|desktop.*walk)|^scripts/android_walk|/acceptance/|baseline|^A?gents|^\.agents|mr-l10n/data|results\.json$'
U=[
('N1',r'^crates/moqui-core/src/user/(session|screen|visit)|^crates/moqui-core/src/web/'),
('N2',r'^crates/moqui-core/src/user/|service/(login|account|factor|password|sso|passkey|webauthn|oidc|saml|oauth|device|identity)[^/]*(\.rs|/)|^crates/moqui-host/src/(sso|oauth|saml|webauthn|passkey)'),
('N3a',r'^crates/moqui-core/src/service/(chat|call|speech|sms|mesh|web_push|push|bucket|images|model_image|pim|contact|mail|email|notif)'),
('N3b',r'^crates/moqui-core/src/service/'),
('N4',r'^crates/moqui-core/src/(screen|context|document)/'),
('N5',r'^crates/moqui-core/src/(script|listeners)/'),
('N6',r'^crates/moqui-core/|^crates/moqui-report/'),
('N7',r'^crates/(moqui-entity|moqui-db|moqui-drivers)/'),
('N8',r'^crates/moqui-host/src/(rtc|sip|chat_media|call|media|voice|smtp|imap)|^crates/moqui-(sip|rtc|audio)/'),
('N9',r'^crates/moqui-host/src/(test_cmd|test_client|devtools_cmd|models_cmd|bench|check_cmd|typegen|lint|new_cmd|docs_cmd)|^crates/moqui-devkit/'),
('N10',r'^crates/moqui-host/src/xmpp|^crates/moqui-xmpp/'),
('N11a',r'^crates/moqui-host/src/(listeners|edge_link|http|tls|acme|cluster_edge|link|guard|shed|grpc|held|port_check|lan)'),
('N11b',r'^crates/moqui-host/'),
('N12',r'^crates/moqui-channels/|^crates/moqui-mesh/'),
('N13',r'^crates/moqui-git/'),
('N14',r'^crates/(moqui-lib|moqui-mail|moqui-dav)/'),
('N15',r'^crates/(moqui-client|moqui-desktop|moqui-mobile|moqui-browser|moqui-client-tauri|moqui-embedded|moqui-embedded-data|tauri|wry)'),
('N16a',r'^crates/moqui-ml/'),
('N16b',r'^crates/moqui-ml|^runtime/components/base/framework/ml/|^crates/moqui-llm/'),
('N17',r'^runtime/conf/|^scripts/|^podman/|^demo-server/|^systemd/|^helpers/|^crates/moqui-release/|^\.github|/build/|^[^/]+\.(toml|xml|sh|json)$|^docker|^moq'),
('N18a',r'^runtime/components/base/framework/(entity|data|conf)/|^runtime/components/base/[^/]+/(entity|data)/|^runtime/components/dev/[^/]+/(entity|data)/'),
('N18b',r'^runtime/components/(base|dev|public)[^/]*/.*'),
('N19',r'/mr-mantle/(entity|report|skill)/'),
('N20',r'/mr-mantle/'),
('N21',r'/mr-boss/(data)/'),
('N22',r'/mr-(boss|marble|pass|l10n)/'),
('N17',r''),
]
def cap(n): return 9500
b=collections.OrderedDict((u,[]) for u,_ in U); skipped=[]
unit=lambda p: next(u for u,x in U if re.search(x,p))
for r in rows:
    p=r['path']
    if re.search(SKIPS,p): skipped.append(r); continue
    b[unit(p)].append((p,'new file' if r['added']==r['lines'] else 'changed file' if int(r['added'])>=10 else 'small change',r['added'],r['lines']))
for r in csv.DictReader(open('work6/incoming.csv')):
    if r['listed'] and int(r['added'])>=15 and not re.search(SKIPS,r['path']): b[unit(r['path'])].append((r['path'],'changed today',r['added'],r['lines']))
for u,rs in b.items():
    rs.sort(key=lambda r:(r[1]=='small change',-int(r[2])))
    w=csv.writer(open(f'lists/{u}.csv','w')); w.writerow(['id','kind','added','lines']); w.writerows(rs)
    print(u,len(rs),'files',sum(int(r[2]) for r in rs),'added',sum(int(r[3]) for r in rs),'lines',sum(r[1]=='small change' for r in rs),'small',sum(r[1]=='changed today' for r in rs),'today')
print('skipped',len(skipped),sum(int(r['added']) for r in skipped))
w=csv.writer(open('work6/skipped.csv','w')); w.writerows((r['path'],r['added']) for r in skipped)
