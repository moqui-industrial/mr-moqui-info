#!/usr/bin/env python3
"""Build plans/Security-Review.md from the reviewers' reports (slice-N.md, list C) and the writers' re-checks
(findings-<Area>.md). Run from the repository root: python3 plans/security-review-evidence/build_review.py

The head of the document (status, method, coverage, the lead's own checks, what was found sound, next steps) is
HEAD.md in this directory; this script only appends the generated tables and finding sections to it.
"""
import glob
import os
import re
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'Security-Review.md')
AREAS = collections.OrderedDict([
    (1, ('WEB', 'Web authentication and controls', 'Attack-Surface-Web.md')),
    (2, ('RTE', 'Routes, screens and REST', 'Attack-Surface-Routes.md')),
    (3, ('ADM', 'Administration, identity and sign-in', 'Attack-Surface-Admin.md')),
    (4, ('TLS', 'Tools, System, Monitor and Dashboards', 'Attack-Surface-Tools.md')),
    (5, ('AI', 'LLM, A2A, MCP and Assist', 'Attack-Surface-AI.md')),
    (6, ('GIT', 'Git hosting and pipelines', 'Attack-Surface-Git.md')),
    (7, ('MAIL', 'Mail', 'Attack-Surface-Mail.md')),
    (8, ('FIL', 'Files, DAV, SSH and the terminal', 'Attack-Surface-Files.md')),
    (9, ('COM', 'Calls, chat and messaging', 'Attack-Surface-Comms.md')),
    (10, ('CLU', 'Cluster and edge node', 'Attack-Surface-Cluster-Edge.md')),
    (12, ('DAT', 'Data layer and stored secrets', 'Attack-Surface-Data.md')),
    (14, ('PSF', 'PASS frontend (mr-pass)', 'Attack-Surface-Apps-PASS.md')),
    (15, ('PSA', 'PASS authority and public accounts', 'Attack-Surface-Apps-PASS.md')),
    (16, ('PSS', 'PASS application services (Mantle)', 'Attack-Surface-Apps-PASS-Commerce.md')),
    (17, ('PFS', 'Forum and Smithy', 'Attack-Surface-Apps-PASS-Forum-Smithy.md')),
    (18, ('BOS', 'BOSS access model; Admin, Commons, People, Accounting', 'Attack-Surface-Apps-BOSS.md')),
    (19, ('BAP', 'BOSS business apps and the Mantle REST root', 'Attack-Surface-Apps-BOSS.md')),
    (11, ('CLI', 'Clients', 'Attack-Surface-Clients.md')),
    (13, ('SCR', 'Script engine, templates and parsers', 'Attack-Surface-Scripts.md')),
    (21, ('OUT', 'Outbound requests, processes and packaging', 'Attack-Surface-Outbound.md')),
    (22, ('DEV', 'Development tools', 'Attack-Surface-Dev.md')),
])
SEV = ['Critical', 'High', 'Medium', 'Low', 'Info']
FIELDS = ['Where', 'Reached by', 'What happens', 'Evidence', 'Not confirmed', 'Suggested fix']

# Items the lead read in the code (status "confirmed (lead)"), keyed by (slice, C number), with what was read.
LEAD = {}
lead_path = os.path.join(HERE, 'lead-checks.tsv')
if os.path.exists(lead_path):
    for line in open(lead_path, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line or line.startswith('#'):
            continue
        slice_no, c_no, verdict, note = line.split('\t')
        LEAD[(int(slice_no), int(c_no))] = (verdict, note)


# A report may hold parts from helper readers, with their own id prefix; they are numbered after the main list.
PART_OFFSET = {'': 0, 'BSS': 20, 'SITES': 40}
PART_NOTE = {'BSS': 'a helper reader\'s item, not checked by the slice\'s reviewer',
             'SITES': 'a helper reader\'s item, not checked by the slice\'s reviewer'}


def parse_slice(path, slice_no):
    text = open(path, encoding='utf-8').read()
    items = []
    for block in re.split(r'^### ', text, flags=re.M)[1:]:
        block = re.split(r'^## ', block, flags=re.M)[0]
        head, _, tail = block.partition('\n')
        m = re.match(r'(?:([A-Z]+)-)?C(\d+)\.\s*(.*?)\s+severity:\s*([A-Za-z]+)\s*(?:confidence:\s*(.*))?$', head.strip())
        if not m:
            continue
        part = m.group(1) or ''
        if part not in PART_OFFSET:
            continue
        item = {'slice': slice_no, 'n': PART_OFFSET[part] + int(m.group(2)), 'title': m.group(3).strip().rstrip('.'),
                'severity': m.group(4).capitalize(), 'confidence': (m.group(5) or '').strip(), 'fields': {}}
        if part in PART_NOTE:
            item['confidence'] = (item['confidence'].split('(')[0].strip() + '; ' + PART_NOTE[part]).lstrip('; ')
        current = None
        for line in tail.split('\n'):
            fm = re.match(r'(%s):\s*(.*)$' % '|'.join(FIELDS), line)
            if fm:
                current = fm.group(1)
                item['fields'].setdefault(current, []).append(fm.group(2).strip())
            elif current and line.strip():
                item['fields'][current][-1] += ' ' + line.strip()
        if item['severity'] not in SEV:
            item['severity'] = 'Info'
        items.append(item)
    return items


def parse_rechecks():
    """findings-<Area>.md entries: Source: slice-N Ck, Severity, Verdict, Re-check."""
    out = {}
    for path in glob.glob(os.path.join(HERE, 'findings-*.md')):
        text = open(path, encoding='utf-8').read()
        for block in re.split(r'^### ', text, flags=re.M)[1:]:
            src = re.search(r'^- Source:\s*slice-(\d+)\w*\s+C(\d+)', block, re.M)
            if not src:
                continue
            sev = re.search(r'^- Severity:\s*([A-Za-z]+)', block, re.M)
            verdict = re.search(r'^- Verdict:\s*([a-z ]+)', block, re.M)
            recheck = re.search(r'^- Re-check:\s*(.*?)(?=^- |\Z)', block, re.M | re.S)
            out[(int(src.group(1)), int(src.group(2)))] = (
                sev.group(1).capitalize() if sev else None,
                verdict.group(1).strip() if verdict else '',
                ' '.join(recheck.group(1).split()) if recheck else '')
    return out


def cell(text):
    return text.replace('|', '\\|').replace('\n', ' ')


items = []
for slice_no in AREAS:
    for suffix in ('', 'b'):
        path = os.path.join(HERE, 'slice-%d%s.md' % (slice_no, suffix))
        if os.path.exists(path):
            items.extend(parse_slice(path, slice_no))
rechecks = parse_rechecks()
for item in items:
    key = (item['slice'], item['n'])
    item['id'] = 'SEC-%s-%02d' % (AREAS[item['slice']][0], item['n'])
    item['status'] = 'reported' + (' (%s)' % (item['confidence'] if 'helper' in item['confidence'] else item['confidence'].split('(')[0].strip()) if item['confidence'] else '')
    item['recheck'] = ''
    if key in rechecks:
        sev, verdict, note = rechecks[key]
        if sev in SEV:
            item['severity'] = sev
        item['status'] = '%s (second check)' % (verdict or 'checked')
        item['recheck'] = note
    if key in LEAD:
        verdict, note = LEAD[key]
        item['status'] = '%s (lead)' % verdict
        item['recheck'] = (note + ' ' + item['recheck']).strip()

head = open(os.path.join(HERE, 'HEAD.md'), encoding='utf-8').read().rstrip('\n')
head = head.replace('@COVERAGE@', open(os.path.join(HERE, 'coverage.md'), encoding='utf-8').read().rstrip('\n'))
out = [head, '']

out += ['## Counts', '', '| Area | ' + ' | '.join(SEV) + ' | Refuted | Total |', '| --- |' + ' ---: |' * (len(SEV) + 2)]
totals = collections.Counter()
for slice_no, (code, name, _) in AREAS.items():
    mine = [i for i in items if i['slice'] == slice_no]
    if not mine:
        continue
    refuted = [i for i in mine if i['status'].startswith('refuted')]
    live = [i for i in mine if not i['status'].startswith('refuted')]
    counts = collections.Counter(i['severity'] for i in live)
    totals.update(counts)
    totals['Refuted'] += len(refuted)
    out.append('| %s (`%s`) | %s | %d | %d |' % (name, code, ' | '.join(str(counts.get(s, 0)) for s in SEV),
                                               len(refuted), len(mine)))
out.append('| **All** | %s | %d | %d |' % (' | '.join(str(totals.get(s, 0)) for s in SEV), totals['Refuted'], len(items)))
out.append('')

out += ['## Findings by area', '']
for slice_no, (code, name, map_file) in AREAS.items():
    mine = [i for i in items if i['slice'] == slice_no]
    if not mine:
        continue
    mine.sort(key=lambda i: (SEV.index(i['severity']), i['n']))
    out += ['### %s' % name, '',
            'Map file: [%s](../docs/security/%s). Reviewer report: `security-review-evidence/slice-%d.md` (and `slice-%db.md` where the slice was continued).' % (
                map_file, map_file, slice_no, slice_no), '',
            '| ID | Location | Finding | Severity | Status |', '| --- | --- | --- | --- | --- |']
    for i in mine:
        where = (i['fields'].get('Where') or [''])[0]
        where = where.split(';')[0].strip()
        out.append('| %s | %s | %s | %s | %s |' % (i['id'], cell(where), cell(i['title']), i['severity'], cell(i['status'])))
    out.append('')

def detail(i):
    lines = ['#### %s. %s' % (i['id'], i['title']), '', '%s; %s.' % (i['severity'], i['status']), '']
    for field in FIELDS:
        for value in i['fields'].get(field, []):
            lines.append('- **%s:** %s' % (field, value))
    if i['recheck']:
        lines.append('- **Re-check:** %s' % i['recheck'])
    lines.append('')
    return lines


def by_area(sevs):
    order = sorted(items, key=lambda i: (list(AREAS).index(i['slice']), SEV.index(i['severity']), i['n']))
    return [i for i in order if i['severity'] in sevs and not i['status'].startswith('refuted')]


NOTE = ('Each as its reviewer wrote it. "Not confirmed" is what the reviewer did not trace; "Re-check" is the second '
        'reading, where there was one.')
out += ['## Critical and High findings', '', NOTE, '']
for i in by_area(('Critical', 'High')):
    out += detail(i)

medium = ['# Security review: Medium findings', '',
          'The Medium findings of the [security review](Security-Review.md), by area. The register, its method, the '
          'status values and the coverage are there. ' + NOTE, '']
last = None
for i in by_area(('Medium',)):
    if i['slice'] != last:
        medium += ['## %s' % AREAS[i['slice']][1], '']
        last = i['slice']
    medium += detail(i)

low = ['# Security review: Low and Info findings', '',
       'The Low and Info findings of the [security review](Security-Review.md), by area, in short form: what happens, '
       'where, and the suggested fix. The evidence each reviewer quoted is in the reports '
       '(`plans/security-review-evidence/slice-N.md`).', '']
last = None
for i in by_area(('Low', 'Info')):
    if i['slice'] != last:
        low += ['', '## %s' % AREAS[i['slice']][1], '']
        last = i['slice']
    what = ' '.join(i['fields'].get('What happens', []))
    fix = ' '.join(i['fields'].get('Suggested fix', []))
    where = (i['fields'].get('Where') or [''])[0]
    line = '- **%s (%s; %s). %s.** %s' % (i['id'], i['severity'], i['status'], i['title'], what)
    if where:
        line += ' Where: %s.' % where.rstrip('.')
    if fix:
        line += ' Fix: %s' % fix
    low.append(line)
low.append('')

refuted = [i for i in items if i['status'].startswith('refuted')]
if refuted:
    out += ['## Reported and refuted on the second check', '']
    for i in refuted:
        out.append('- **%s. %s.** %s' % (i['id'], i['title'], i['recheck']))
    out.append('')

for name, lines in (('Security-Review-Medium.md', medium), ('Security-Review-Low.md', low)):
    open(os.path.join(HERE, '..', name), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(name, os.path.getsize(os.path.join(HERE, '..', name)))
open(OUT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('items', len(items), 'by severity', dict(collections.Counter(i['severity'] for i in items)),
      'bytes', os.path.getsize(OUT))
