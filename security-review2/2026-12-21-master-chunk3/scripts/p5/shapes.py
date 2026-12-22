# id -> shape (my grouping)
S = {
'S01 record or request text expanded as script/template': 'TLS-01 SCR-01 SCR-05 SCR-81 BAP-81 BAP-83 BAP-87 MAIL-61 SCR-02 SCR-06 AI-82 TLS-91',
'S02 host process or SQL from a stored field (runTokenCommand, Command::new, raw SQL)': 'TLS-02 TLS-03 SCR-04 OUT-08 TLS-86 TLS-88 DAT-04',
'S03 state change on GET / no session token': 'WEB-04 RTE-04 RTE-05 TLS-04 MAIL-03 MAIL-62 FIL-01 BOS-03 RTE-01 PSF-01',
'S04 caller-chosen file location / content root / traversal / symlink': 'TLS-06 PFS-82 BAP-82 SCR-84 PSS-01 PSS-82 BAP-138 RTE-83 FIL-08 GIT-01 GIT-81 TLS-83 CLI-84 PSS-21',
'S05 outbound request to a user-chosen host without the address guard (SSRF / credential to repointed host)': 'MAIL-02 TLS-12 TLS-13 OUT-02 OUT-03 BAP-01 BOS-90 COM-81 COM-10 MAIL-84 ADM-82 ADM-83 OUT-82',
'S06 generic entity tools / entity REST reach restricted entities': 'TLS-05 TLS-11 TLS-81 TLS-82 TLS-84 TLS-85 TLS-87 RTE-03 RTE-06 OUT-81 TLS-92',
'S07 secret or encrypted field returned in clear (REST, export, index, ETL, property)': 'DAT-01 DAT-02 DAT-03 MAIL-04 TLS-89 DEV-01 BAP-02 SCR-03 BAP-140',
'S08 credential check with no lockout / rate limit, or limit bypassed by another path': 'WEB-02 WEB-03 WEB-87 ADM-02 PSA-01 COM-12 WEB-07 ADM-03',
'S09 account disabled flag rewritten / first caller admin': 'WEB-01 ADM-01 WEB-08',
'S10 service acts on a caller-supplied id (userId, record id, _isMulti) without owner check': 'ADM-04 ADM-81 ADM-89 RTE-81 MAIL-64 BOS-86 BOS-87 BOS-100 PSS-81 MAIL-63 RTE-02 BOS-85 BOS-96 BAP-95',
'S11 permission/grant escalation (sealed permissions, bundles, group add)': 'ADM-05 ADM-06 ADM-91 BOS-84 DEV-06',
'S12 organization scope missing or too wide on a find/service': 'BOS-01 BOS-02 BOS-81 BOS-82 BOS-94 BOS-95 BOS-97 BOS-101 BAP-86 BAP-88 BAP-89 BAP-92 PSS-83 BAP-08 BAP-85 BOS-89 BOS-92 BOS-93 PSS-42 PFS-84 TLS-94 TLS-90',
'S13 search/lookup/directory answers what the caller may not read': 'DAT-81 DAT-82 DAT-98 COM-01 BOS-98 BOS-99 BOS-88 PSS-41 PSS-61 BAP-94 AI-83 PFS-83',
'S14 unbounded memory/time before a check (body, stream, window, loop)': 'RTE-07 RTE-82 RTE-91 GIT-03 GIT-04 GIT-05 GIT-06 GIT-83 MAIL-83 MAIL-85 FIL-04 FIL-61 FIL-81 FIL-84 FIL-85 FIL-86 FIL-99 FIL-100 COM-13 COM-82 TLS-93 TLS-117 BOS-83 CLI-83 FIL-83 COM-14',
'S15 recursion depth unbounded (stack overflow)': 'TLS-95 TLS-118 FIL-82 SCR-82',
'S16 sender identity taken from a forgeable header or typed field': 'PFS-81 BAP-84 PSS-28 MAIL-81 MAIL-82 MAIL-01 PFS-85 MAIL-08 BAP-96 COM-25',
'S17 active content or remote resource in the app origin (inline HTML/SVG, external image, meta, shared origin)': 'FIL-03 AI-81 CLI-82 COM-02 PSS-62 CLI-81 CLI-131 CLI-129 CLI-01',
'S18 CI runner trust (token to step, shared tmp)': 'GIT-02 GIT-98',
'S19 git reachability / caller-trusting git services': 'GIT-82 GIT-07',
'S20 secret over cleartext / weak default transport': 'OUT-01 OUT-07',
'S21 alternate sign-in path skips ipAllowed / second factor / scope': 'COM-11 FIL-02 PFS-61',
'S22 approval or workflow step bypassed or run as another user': 'AI-01 AI-02 BOS-91 BAP-90 BAP-91 BAP-93',
'S23 process-wide flag toggled by one request (thread state)': 'DAT-83 SCR-83 DEV-05',
'S24 patched dependency not used by a build': 'CLI-126',
}
M = {}
for k, v in S.items():
    for i in v.split():
        M.setdefault('SEC-'+i, k)
