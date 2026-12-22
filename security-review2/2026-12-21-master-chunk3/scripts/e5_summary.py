import csv, collections, sys
d=sys.argv[1]
r=list(csv.DictReader(open(d+'/e5-unsafe-inventory.csv')))
print('total',len(r)); print(collections.Counter((x['area'],x['test_code']) for x in r))
print(collections.Counter(x['kind'] for x in r))
srv=collections.Counter(x['file'] for x in r if x['area']=='server' and x['test_code']=='no'); print('server nontest files',len(srv), sum(srv.values()))
for k,v in sorted(srv.items()): print(' ',v,k)
print('client', collections.Counter((x['crate'],x['test_code']) for x in r if x['area']=='client'))
print('vend', collections.Counter(x['crate'] for x in r if x['area']=='vendored-patch'))
print('other', collections.Counter((x['area'],x['file']) for x in r if x['area'] in ('dev-component','other','gpl-helper')))
print('nosafety nonvendored', [(x['file'],x['line']) for x in r if x['safety_comment']=='no' and x['area']!='vendored-patch'][:40])
e=list(csv.DictReader(open(d+'/e5-exports.csv'))); print('exports',len(e)); print(collections.Counter((x['area'],x['crate'],x['jni'],x['test_code']) for x in e))
