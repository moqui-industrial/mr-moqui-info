"""Compare each mr-l10n LocalizedMessage with its English original: ${} expressions, markup, URLs, other placeholders.
Usage: python3 -I l10n_scan.py <mr-l10n dir> <out dir>"""
import sys, os, re, csv, collections
import xml.etree.ElementTree as ET

def scan_expr(text, start):
    """Index of the '}' closing an expression body starting at start, honoring nested braces and quotes; None if open."""
    depth, i, q = 0, start, None
    while i < len(text):
        c = text[i]
        if q:
            if c == '\\': i += 2; continue
            if c == q: q = None
        elif c in "'\"": q = c
        elif c == '{': depth += 1
        elif c == '}':
            if depth == 0: return i
            depth -= 1
        i += 1
    return None

def exprs(text):
    out, frm = [], 0
    while True:
        at = text.find('${', frm)
        if at < 0: return out
        escaped = at > 0 and text[at-1] == '\\'
        end = scan_expr(text, at+2)
        if end is None:
            out.append(text[at+2:].strip()); return out
        if not escaped: out.append(text[at+2:end].strip())
        frm = end + 1

TAG = re.compile(r'<\s*(/?)\s*([A-Za-z][\w:-]*)([^<>]*)>')
ATTR = re.compile(r'([A-Za-z_:][\w:.-]*)\s*=')
URL = re.compile(r'(?:https?|ftp|mailto|javascript|data|vbscript):[^\s"\'<>)]*', re.I)
OTHER = re.compile(r'\{\d+\}|%\d*\$?[sdfi]|##\w*|@\{[^}]*\}|\[\[[^\]]*\]\]')

LIT = re.compile(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"")
def norm(e):
    return re.sub(r'\s+', ' ', LIT.sub("''", e)).strip()

def strip_exprs(text):
    # remove ${...} bodies so markup inside expressions is compared with the expression set, not twice
    res, frm = [], 0
    while True:
        at = text.find('${', frm)
        if at < 0: res.append(text[frm:]); return ''.join(res)
        end = scan_expr(text, at+2)
        res.append(text[frm:at]); res.append('${}')
        if end is None: return ''.join(res)
        frm = end + 1

def markup(text):
    t = strip_exprs(text)
    tags = collections.Counter(); attrs = collections.Counter()
    for m in TAG.finditer(t):
        tags[(m.group(1) + m.group(2)).lower()] += 1
        for a in ATTR.findall(m.group(3)): attrs[(m.group(2).lower(), a.lower())] += 1
    return tags, attrs, t

SENSITIVE = {
    'consent': r'\bconsent|\bagree|\bterms\b|\bprivacy|opt[- ]?(in|out)\b|\bGDPR|\bcookie',
    'sign-in': r'\bsign[- ]?(in|out|up)\b|\blog[- ]?(in|out)\b|\bpassword|passkey|\bOTP\b|one-time code|two-factor|\b2FA\b|\bMFA\b|authenticat|verification code|\bsession',
    'permission': r'\bpermission|\bauthori[sz]|\baccess\b|\bgrant|\brole\b|\bshare\b|\bshared with|\bpublic\b|\bvisible to|\bwho can',
    'warning': r'\bwarning|cannot be undone|can\'t be undone|permanently|irreversib|\bdanger|\bcaution|\bdelete|\berase|\bwipe|\brevoke|\bdisable|\bexpos',
}
SENS = {k: re.compile(v, re.I) for k, v in SENSITIVE.items()}

def main(root, outdir):
    rows, flags = [], []
    files = 0; counts = collections.Counter()
    for dp, dn, fn in os.walk(os.path.join(root, 'data')):
        for f in sorted(fn):
            if not f.endswith('.xml'): continue
            path = os.path.join(dp, f); rel = os.path.relpath(path, root); files += 1
            tree = ET.parse(path)
            for el in tree.iter():
                if el.tag != 'moqui.basic.LocalizedMessage': continue
                o = el.get('original', ''); loc = el.get('locale', ''); l = el.get('localized', '')
                counts['messages'] += 1; counts['locale:' + loc] += 1
                reasons = []
                eo, el_ = exprs(o), exprs(l)
                added = [e for e in el_ if e not in eo]
                dropped = [e for e in eo if e not in el_]
                is_key = bool(o) and '${' not in o and not re.search(r'\s', o)
                if added:
                    if is_key: reasons.append(('expr-in-key-template', '; '.join(added)))
                    else:
                        normo = {norm(e) for e in eo}
                        struct = [e for e in added if norm(e) not in normo]
                        if struct: reasons.append(('expr-added', '; '.join(struct)))
                        if len(struct) < len(added): reasons.append(('expr-literals-translated', '; '.join(e for e in added if norm(e) in normo)))
                if dropped and not added: reasons.append(('expr-dropped', '; '.join(dropped)))
                to, ao, so = markup(o); tl, al, sl = markup(l)
                if tl != to:
                    plus = tl - to; minus = to - tl
                    if plus: reasons.append(('markup-added', ' '.join(sorted(plus.elements()))))
                    if minus: reasons.append(('markup-dropped', ' '.join(sorted(minus.elements()))))
                if al - ao: reasons.append(('attr-added', ' '.join(f'{t}@{a}' for t, a in sorted((al - ao).elements()))))
                if re.search(r'\bon\w+\s*=', sl, re.I) and not re.search(r'\bon\w+\s*=', so, re.I):
                    reasons.append(('event-handler-added', ''))
                uo, ul = set(URL.findall(so)), set(URL.findall(sl))
                if ul - uo: reasons.append(('url-added', ' '.join(sorted(ul - uo))))
                po, pl = collections.Counter(OTHER.findall(o)), collections.Counter(OTHER.findall(l))
                if pl - po: reasons.append(('placeholder-added', ' '.join(sorted((pl - po).elements()))))
                if po - pl: reasons.append(('placeholder-dropped', ' '.join(sorted((po - pl).elements()))))
                if l.count('${') != len(el_) + sum(1 for i in range(len(l)) if l.startswith('\\${', i)):
                    pass
                if o.count('<') != l.count('<') and not (tl != to): reasons.append(('angle-bracket-count', f'{o.count("<")} vs {l.count("<")}'))
                sens = [k for k, rx in SENS.items() if rx.search(o)]
                for r, d in reasons:
                    counts['flag:' + r] += 1
                    flags.append({'file': rel, 'locale': loc, 'reason': r, 'detail': d, 'original': o, 'localized': l})
                if sens:
                    for k in sens: counts['sensitive:' + k] += 1
                    rows.append({'file': rel, 'locale': loc, 'categories': ' '.join(sens), 'original': o, 'localized': l})
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, 'e7-l10n-flags.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, ['reason', 'locale', 'file', 'detail', 'original', 'localized']); w.writeheader(); w.writerows(sorted(flags, key=lambda r: (r['reason'], r['locale'], r['file'])))
    with open(os.path.join(outdir, 'e7-l10n-sensitive.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, ['categories', 'locale', 'file', 'original', 'localized']); w.writeheader(); w.writerows(sorted(rows, key=lambda r: (r['categories'], r['locale'], r['file'])))
    print('files', files)
    for k, v in sorted(counts.items()): print(k, v)

main(sys.argv[1], sys.argv[2])
