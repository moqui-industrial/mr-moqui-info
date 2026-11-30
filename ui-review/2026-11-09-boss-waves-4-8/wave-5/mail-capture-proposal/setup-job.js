// Reference for the CONDITIONAL setup now integrated into the Wave 5 local mail review fixtures feature.
// No standalone execution is required. The coordinator installs the isolated component and runs that selected feature.
// Registration requires BOTH boss_ui_review_mail_capture=true and the loaded boss-ui-review-capture component/service.
// It is skipped in ordinary BOSS acceptance without the helper/flag. The manifest reports captureJobName or null.
// Cleanup in a later selected setup on the stopped review runtime (authorization disabled):
// store("moqui.service.job.ServiceJob", {jobName: "BOSS_UI_W5_CAPTURE", paused: "Y", thruDate: new Date()})
