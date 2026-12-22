# The ADMIN group's artifact authz and permissions given by each component's data, and the groups EX_JOHN_DOE joins.
# Usage: python3 -I admin_grants.py <runtime dir>
import sys, os, glob, re, collections
import xml.etree.ElementTree as ET
rt = sys.argv[1]
grants = collections.defaultdict(list); john = []
for f in glob.glob(os.path.join(rt, 'components', '*', '*', 'data', '**', '*.xml'), recursive=True):
    if '/test/' in f: continue
    try: r = ET.parse(f).getroot()
    except Exception: continue
    typ = r.get('type') or ''
    comp = f.split('/components/')[1].split('/')[1]
    def walk(n, parent):
        tag = n.tag.split('.')[-1] if n.tag.startswith('moqui.') else n.tag
        g = n.get('userGroupId') or (parent.get('userGroupId') if parent is not None else None)
        if tag in ('ArtifactAuthz', 'authz') and g == 'ADMIN':
            grants[comp].append(('authz', n.get('artifactAuthzId') or '', n.get('artifactGroupId') or (parent.get('artifactGroupId') if parent is not None else ''), n.get('authzActionEnumId') or '', n.get('authzTypeEnumId') or '', typ))
        if tag in ('UserGroupPermission', 'userGroupPermissions') and g == 'ADMIN':
            pid = n.get('userPermissionId') or (parent.get('userPermissionId') if parent is not None else '')
            grants[comp].append(('perm', pid, '', '', n.get('thruDate') or '', typ))
        if tag in ('UserGroupMember', 'userGroupMembers', 'memberships') and (n.get('userId') or (parent.get('userId') if parent is not None else '')) == 'EX_JOHN_DOE':
            john.append((comp, n.get('userGroupId') or (parent.get('userGroupId') if parent is not None else ''), n.get('thruDate') or '', typ))
        for c in n: walk(c, n)
    for c in r: walk(c, None)
for comp, rows in sorted(grants.items()):
    a = [x for x in rows if x[0] == 'authz']; p = [x for x in rows if x[0] == 'perm']
    print(f"{comp}: {len(a)} ADMIN authz, {len(p)} ADMIN permissions")
    if comp not in ('framework', 'tools', 'webroot', 'basic-comms'):
        for x in rows: print('   ', x)
print('EX_JOHN_DOE memberships:'); [print('   ', j) for j in john]
