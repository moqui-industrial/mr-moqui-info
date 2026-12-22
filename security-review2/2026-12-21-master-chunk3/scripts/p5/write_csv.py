import json, csv, sys
sys.path.insert(0, '<work>/scripts/p5')
from shapes import M
d = json.load(open('<work>/out/p5/rows.json'))
pairs = {'SEC-WEB-07':'SEC-WEB-81','SEC-RTE-07':'SEC-RTE-82','SEC-ADM-05':'SEC-ADM-81','SEC-TLS-02':'SEC-TLS-85','SEC-TLS-11':'SEC-TLS-85','SEC-MAIL-02':'SEC-MAIL-94','SEC-MAIL-08':'SEC-MAIL-87','SEC-FIL-61':'SEC-FIL-84','SEC-COM-10':'SEC-COM-88','SEC-PSS-28':'SEC-PSS-87 SEC-BOS-103 SEC-BAP-84','SEC-PSS-62':'SEC-PSF-83','SEC-BOS-02':'SEC-BOS-94 SEC-BOS-105 SEC-BOS-140 SEC-BAP-86','SEC-BAP-08':'SEC-BOS-81'}
with open('<work>/out/p5/p5-round1-fixes.csv','w',newline='') as f:
    w = csv.writer(f)
    w.writerow(['id','severity','status','title','area','files_named','fix_commits','fix_date_or_summary','shape','second_path_item','second_path_found_by'])
    for r in d:
        fx = r['fix'][:300].replace('\n',' ')
        w.writerow([r['id'], r['severity'], r['status'], r['title'], r['area'], r['location'], r['commits'], fx, M[r['id']].split(' ',1)[0], r['second_path'], pairs.get(r['id'],'')])
print(len(d))
