import re, sys, csv, json
arch = sys.argv[1]; out = sys.argv[2]
main = open(arch+'/Security-Review.md').read()
med = open(arch+'/Security-Review-Medium.md').read()
low = open(arch+'/Security-Review-Low.md').read()
rows = {}
area = None
for line in main.splitlines():
    if line.startswith('### '): area = line[4:].strip()
    m = re.match(r'^\| (SEC-[A-Z]+-\d+) \| (.*?) \| (.*) \| (Critical|High|Medium|Low|Info|Refuted|[A-Za-z ]+?) \| (.*?) \|$', line)
    if m:
        rows[m.group(1)] = dict(id=m.group(1), location=m.group(2), title=m.group(3), severity=m.group(4), status=m.group(5), area=area)
# entries
def entries(text):
    d = {}
    parts = re.split(r'^#### (SEC-[A-Z]+-\d+)\. ', text, flags=re.M)
    for i in range(1, len(parts), 2):
        d[parts[i]] = parts[i+1].split('\n## ')[0]
    return d
ent = entries(main); ent.update({k:v for k,v in entries(med).items()})
lowent = entries(low)
hm = [r for r in rows.values() if r['severity'] in ('High','Medium')]
second = ['SEC-WEB-07','SEC-RTE-07','SEC-ADM-05','SEC-TLS-02','SEC-TLS-11','SEC-MAIL-02','SEC-MAIL-08','SEC-FIL-61','SEC-COM-10','SEC-PSS-28','SEC-PSS-62','SEC-BOS-02','SEC-BAP-08']
for s in second:
    if s not in rows: print('missing', s)
res = []
for r in list(hm) + [rows[s] for s in second if rows.get(s) and rows[s]['severity'] not in ('High','Medium')]:
    e = ent.get(r['id']) or lowent.get(r['id']) or ''
    fix = ''
    m = re.search(r'^- \*\*Fix:\*\*(.*)$', e, re.M)
    if m: fix = m.group(1).strip()
    commits = sorted(set(re.findall(r'\b[0-9a-f]{8,12}\b', fix)))
    # who mentions this as not holding on a second path
    var_of = sorted(set(re.findall(r'\((SEC-[A-Z]+-\d+)\'s fix (?:does not|counts)', r['title'] + ' ' + e)))
    r2 = dict(r); r2['fix'] = fix; r2['commits'] = ' '.join(commits); r2['entry'] = e
    r2['second_path'] = 'Y' if r['id'] in second else ''
    res.append(r2)
json.dump(res, open(out,'w'), indent=1)
print(len(hm), 'H/M;', sum(1 for r in hm if r['severity']=='High'), 'High; total rows', len(rows))
print('with entry', sum(1 for r in res if r['entry']), 'with fix', sum(1 for r in res if r['fix']))
