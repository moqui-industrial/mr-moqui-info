# Owner decisions on the Low round's open questions (2026-11-16)

Sign-in and sessions
- WEB-05: rename the session cookie to `__Host-moqui.session` over https (current name over plain http); users sign in once again at upgrade.
- WEB-06 race: only an interactive sign-in clears hasLoggedOut; key and app-password requests never undo a logout.
- WEB-06 keys: no change to logout; account Security page gets "sign out everywhere and end my keys and app passwords".
- RTE-17: test-login section only in dev/test or when `demo_test_login=true` (set by the demo component); cache the moqui-password check one minute.
Admin and dev
- ADM-10: call#OwnerService non-inheritable step; the five mr-mantle owner services keep their own permission checks and get ALL_USERS ALLOW grants (as DataTransferServices targets); find#MessageJobRunItems joins AdminOperationServices.
- WEB-10: dev conf allows only http(s)://localhost and 127.0.0.1 origins (any port); `*` never sent with credentials anywhere.
- OUT-13: ProtectSystem=strict + ReadWritePaths for runtime/ AND runtime/components (writable); binary and conf read-only.
- CLI-03/04/05: wait for the desktop work (CEF build machine).
Git and mail
- GIT-18: limits as proposed (20 webhooks, 10 mirrors per repo, 5-min queue passes, find#MergeRequests page 100 / walk 500), conf settings; repository not required.
- GIT-19: untrusted runs go to a registered pool only when the claiming runner reports --step-user; else wait for a managed sandbox runner.
- MAIL-06: delivered notices only when the sender passes SPF or DMARC alignment.
- MAIL-07: per sending address 1000 messages and 1 GiB an hour; per mail account 10 GiB stored (EmailAccount field with conf default); over quota 452.
Chat, cluster, PASS
- COM-20: 20 MiB PEP, 1000 blocked JIDs, 50 push registrations (refuse past cap, resource-constraint), unattached uploads expire after 24 h; each a conf setting.
- CLU-02: <edge replica-max-rows> default 1M and received content counted against the pairing's queue cap; at a cap the pairing pauses with an admin alert, nothing dropped.
- CLU-04: peer proves the cluster key by signing a challenge inside the moqui-cluster SSH channel; host key unchanged.
- PSF-04: precompile the PASS islands' templates on the server and drop 'unsafe-eval'.
- PSS-05: guest cart cap a ProductStore setting (default 1000/h); a guest cart holds no Party until checkout.
- PSS-23: guest order link reads; cancel/return/case need a one-time code mailed to the order's email.
- PSS-26: at most 5 open (not approved/rejected) supplier bills per PO.
- PSS-27: the return key reads only its payment attempt's state.
- PSS-28: a form-filed case shows "sender not verified" until a reply from that address or a sign-in.
- PSS-44: list link tokens expire after 1 year by default (list setting); a link only unsubscribes and can undo within a day.
- DAT-11: MANTLE_PRIVATE_CONTACT allowMissingAlias="N"; add aliases to Party views that need them.
