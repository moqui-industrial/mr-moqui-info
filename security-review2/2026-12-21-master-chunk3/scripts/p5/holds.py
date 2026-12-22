"""Check that the guard named by each second-path fix (and its follow-up) is still in today's tree, and was at the demo commit."""
import subprocess, json, sys
SRC = '<work>/src'
DEMO = {'mr-moqui':'4db19b6d2','mr-mantle':'d71aecfa','mr-boss':'eb7255a1','mr-pass':'44a3e7f','mr-marble':'2742e791'}
# item: [(repo, regex, glob or '', what)]
M = {
 'SEC-WEB-07 / WEB-81': [('mr-moqui', r'fn screen_path\b', '*guard*.rs', 'guard matches the screen path'),
                        ('mr-moqui', r'fn check_reached\b', '*.rs', 'Guard::check_reached'),
                        ('mr-moqui', r'fn refused_transition_path\b', '*.rs', 'render::refused_transition_path (/fop, extra path)'),
                        ('mr-moqui', r'ReAuth/password', 'MoquiDefaultConf.xml', '/ReAuth/password in login limit'),
                        ('mr-moqui', r'a_limit_and_a_rule_apply_to_the_path_a_request_reached', '*.rs', 'integration test')],
 'SEC-RTE-07 / RTE-82': [('mr-moqui', r'fn upload_has_user\b', '*.rs', 'upload_has_user'),
                        ('mr-moqui', r'fn credential_user\b', '*.rs', 'credential_user'),
                        ('mr-moqui', r'fields_total', 'multipart.rs', 'Spool::fields_total'),
                        ('mr-moqui', r'memory_total', 'multipart.rs', 'Spool::memory_total'),
                        ('mr-moqui', r'a_request_holds_bounded_memory_however_its_parts_are_shaped', '*.rs', 'test')],
 'SEC-ADM-05 / ADM-81': [('mr-moqui', r'heldBeyond', 'Identity.js', 'Identity.js heldBeyond'),
                        ('mr-moqui', r'signInChanged', 'UserServices.xml', 'update#UserAccount signInChanged'),
                        ('mr-moqui', r'USER_ACCOUNT_IDENTITY_FIELDS', 'sensitive.rs', 'identity fields list'),
                        ('mr-moqui', r'externalAuthFlowId', 'sensitive.rs', 'externalAuthFlowId named'),
                        ('mr-moqui', r'require#RecentAuth', '*.xml', 'require#RecentAuth')],
 'SEC-TLS-02 / TLS-11 / TLS-85': [('mr-moqui', r'INSTANCE_ADMIN', 'InstanceServices.xml', 'INSTANCE_ADMIN asked'),
                        ('mr-moqui', r'fn is_host_config_entity\b', 'sensitive.rs', 'is_host_config_entity'),
                        ('mr-moqui', r'SERVICE_WRITTEN_ENTITY_KEYS', 'sensitive.rs', 'service-written list'),
                        ('mr-moqui', r'RecoveryAction', 'sensitive.rs', 'RecoveryAction is service-written'),
                        ('mr-moqui', r'fn refused_by_decision\b', '*.rs', 'recovery refused_by_decision'),
                        ('mr-moqui', r'fn generic_entity_refusal\b', '*.rs', 'generic_entity_refusal'),
                        ('mr-moqui', r'fn account_write_refusal\b', '*.rs', 'account_write_refusal'),
                        ('mr-moqui', r'generic_entity_refusal\(', 'call.rs', 'called from service/call.rs')],
 'SEC-MAIL-02 / MAIL-94': [('mr-moqui', r'fn connect_tcp\b', '*.rs', 'inbound::connect_tcp'),
                        ('mr-moqui', r'fn test_failure_kind\b', '*.rs', 'test_failure_kind'),
                        ('mr-moqui', r'fn shown_failure\b', '*.rs', 'shown_failure (sync)'),
                        ('mr-moqui', r'fn response_code\b', '*.rs', 'response_code list')],
 'SEC-MAIL-08 / MAIL-87': [('mr-moqui', r'fn same_message\b', '*.rs', 'delivery::same_message'),
                        ('mr-moqui', r'fn inbound_item_trusting\b', '*.rs', 'inbound_item_trusting key')],
 'SEC-FIL-61 / FIL-84': [('mr-moqui', r'struct Held\b|Held\b', 'sftp_fs.rs', 'Held per user'),
                        ('mr-moqui', r'MAX_SESSION_CHANNELS', '*.rs', 'MAX_SESSION_CHANNELS'),
                        ('mr-moqui', r'READ_WINDOW', 'sftp_fs.rs', 'READ_WINDOW'),
                        ('mr-moqui', r'fn read_window\b', 'sftp_fs.rs', 'read_window')],
 'SEC-COM-10 / COM-88': [('mr-moqui', r'fn https_only\b', 'http.rs', 'RestClient::https_only'),
                        ('mr-moqui', r'https_only\(', '*.rs', 'https_only used by SMS adapter (moqui-channels)')],
 'SEC-PSS-28 / PSS-87 / BOS-103 / BAP-84': [('mr-mantle', r'senderVerified', 'RequestServices.xml', 'senderVerified set by intake'),
                        ('mr-mantle', r'senderVerified', 'SupportPortal.js', 'portal checks senderVerified'),
                        ('mr-mantle', r'senderVerified', 'Channels.js', 'Channels.js mark'),
                        ('mr-boss', r'senderUnverified|senderVerified', '*.xml', 'boss shows unverified')],
 'SEC-PSS-62 / PSF-83': [('mr-moqui', r'META_NAMES', 'markup.rs', 'META_NAMES'),
                        ('mr-moqui', r'fn meta_allowed\b', 'markup.rs', 'meta_allowed'),
                        ('mr-moqui', r'referrerpolicy', 'markup.rs', 'referrerpolicy denied'),
                        ('mr-moqui', r'a_theme_link_cannot_set_its_referrer_policy', '*.rs', 'test')],
 'SEC-BOS-02 / BOS-94 / BOS-140 / BAP-86': [('mr-mantle', r'ACCOUNTING_ALL_ORGANIZATIONS', 'AccountingPolicy.js', 'every-org permission'),
                        ('mr-mantle', r'chartAccountRefusal', 'AccountingPolicy.js', 'chartAccountRefusal'),
                        ('mr-mantle', r'requireAssignableAccount', '*.js', 'requireAssignableAccount'),
                        ('mr-mantle', r'everyOrganizationAdmin', '*.js', 'everyOrganizationAdmin'),
                        ('mr-mantle', r'ACCOUNTING_ALL_ORGANIZATIONS', '*', 'posting guard / others')],
 'SEC-BAP-08 / BOS-81': [('mr-mantle', r'import#NachaReturn', '*.xml', 'import#NachaReturn exists'),
                        ('mr-mantle', r'check#BankAccess', '*', 'check#BankAccess callers'),
                        ('mr-mantle', r'paymentIdList', '*', 'paymentIdList restriction')],
}
def rg(repo, pat, glob, rev=None):
    if rev:
        args = ['git','-C',f'{SRC}/{repo}','grep','-n','-P',pat,rev,'--']
        if glob != '*': args.append(f'*{glob}' if not glob.startswith('*') else glob)
        p = subprocess.run(args, capture_output=True, text=True)
    else:
        args = ['rg','-n','-P',pat]
        if glob != '*': args += ['-g', glob]
        args += ['.']
        p = subprocess.run(args, cwd=f'{SRC}/{repo}', capture_output=True, text=True)
    lines = [l for l in p.stdout.splitlines() if not any(x in l for x in ('/plans/','/docs/','.md:'))]
    return lines
out = {}
for item, checks in M.items():
    rows = []
    for repo, pat, glob, what in checks:
        now = rg(repo, pat, glob)
        nontest = [l for l in now if not any(x in l for x in ('_tests.rs','/tests/','/test/','.spec.js','tests.rs'))]
        demo = rg(repo, pat, glob, DEMO.get(repo))
        rows.append(dict(what=what, repo=repo, pattern=pat, now=len(now), now_nontest=len(nontest), demo=len(demo), sample=(nontest or now)[:2]))
        print(f"{item:<42} {what:<50} now={len(now):3} nontest={len(nontest):3} demo={len(demo):3}  {(nontest or now or [''])[0][:110]}")
    out[item] = rows
json.dump(out, open('<work>/out/p5/holds.json','w'), indent=1)
