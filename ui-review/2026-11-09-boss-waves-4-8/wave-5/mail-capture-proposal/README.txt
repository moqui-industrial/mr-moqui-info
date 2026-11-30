ISOLATED COMPONENT PROPOSAL — not installed or executed. Conditional job registration is now integrated into the tracked Wave 5 fixture feature; no tracked product source changed.

Purpose: export actual sends from the live UI server factory's MailCapture memory. The scheduler uses the same factory (service/jobs.rs run_job clones job.factory), unlike a separate later CLI process.

Coordinator review/install sequence:
1. Stop the isolated review server. Confirm ec.factory.getRuntimePath() is <tmp>/boss-ui-review-data (or its /tmp spelling). The service refuses other runtime paths; adjust this exact allowlist only if the isolated runtime actually has a different path. Its output remains fixed under <tmp>/boss-ui-review-data/ui-review-evidence/.
2. Copy the component/ proposal contents into an untracked component discovered ONLY by that isolated runtime, or register its location in that runtime's component-list. Do not install in the repository runtime/component tree or any shared/production runtime.
3. Run the selected Wave 5 fixture feature against the existing DB with boss_ui_review_mail_capture=true. Its integrated registration requires that flag AND the loaded boss-ui-review-capture component/service; ordinary BOSS acceptance without them skips the helper job. No demo reset and no mail send are needed. The fixture itself no longer requires global mail capture because it only creates a loopback account and imports RFC822 data. The live manual UI server still must use mail_capture_sends=true.
4. Start the UI server with mail_capture_sends=true and boss_ui_review_mail_capture=true. The two-hour job window starts at fixture setup; after that it expires. It runs every 10 seconds, retains only error run history, and has no public screen/transition/remote service endpoint.
5. Send only from Joe's hosted review identity joe.wave5.review@example.invalid. Subjects must start “Wave 5” after stripping Re:/Fw:/Fwd: prefixes; all To/Cc/Bcc/Reply-To addresses must end .invalid. Other sender/subject/recipient captures are ignored. This intentionally excludes demo real-looking addresses; use fictional review.sender@example.invalid or another .invalid recipient.
6. Read actual captured-*.json files and status.json from <tmp>/boss-ui-review-data/ui-review-evidence/wave-5-mail-capture/. Persisted per-message files remain across server restarts; status reports matches in this process's current memory. The job never enables, clears, or resets MailCapture, and never sends mail. It does not read account credentials or unrelated database mail.
7. After evidence is copied, stop the server, pause BOSS_UI_W5_CAPTURE with the supplied cleanup snippet, disable boss_ui_review_mail_capture, and remove the isolated component registration/files. No product code is part of this helper.

Evidence qualification:
MailCapture.getMessages returns actual captured subject/from/recipient lists/body/bodyText/Message-ID/reply references/attachmentNames/extra headers/capturedDate. It does NOT expose wire MIME or attachment bytes. The component therefore writes accurately labelled capture JSON only. EmailClientServices.export#EmailMessage can separately reconstruct RFC822 from persisted mail (including attachment files), but that is rebuilt stored-message MIME, not captured wire bytes; do not label it raw captured MIME. No external IMAP, SMTP, OAuth, or recipient is contacted by this job.

Static source references:
- crates/moqui-core/src/service/mail_capture.rs: MailCaptureTool and captured fields.
- crates/moqui-core/src/service/jobs.rs: run_job uses the server factory and disables artifact authorization.
- runtime/base-component/framework/entity/ServiceEntities.xml: ServiceJob schedule/window fields.
- crates/moqui-core/src/context/resource.rs and script/host/tools.rs: local putText creates parent directories.
- runtime/base-component/framework/service/org/moqui/impl/EmailClientServices.xml: export#EmailMessage explicitly rebuilds MIME.

Verified source contracts: MailCapture capturedDate is Value::I64 epoch milliseconds (mail_capture.rs mail_value), not ISO text. System.getProperty delegates to get_prop_or_env, which reads process properties, environment and dotenv. The existing Number(capturedDate) and explicit environment opt-in are therefore supported. No runtime validation has been performed by this worker.
