# Wave 6 checkpoint draft

Ignored local evidence; no tracked-plan edits. Independent review of retained coordinator browser PNG/DOM, source and focused logs. Child workers still cannot bind the coordinator's IAB; no native fallback. Full suites remain deferred to end Wave8.

## Verified activities

- DC-18, partial: chat-tray-continuity.png/.txt show the same Joe→Bob disposable direct chat in full Chat and tray, exact handoff text, thumbs-up count1, one thread reply and poll Ready1/Needsreview0 with one vote. The image is direct evidence of paired presentation, not a complete offline/encryption test. Mention, attachment/forward, linked task/request/event, disconnected duplicate-free send, removed member/record-room boundaries, device/encryption recovery and remaining modes still need actual outcomes.
- DC-19, partial: ringing/connecting screen names Bob; participant popover lists Joe host and Bob In the call while main status still says Connecting. The persistent mini-window appears over the selected Commons task with Today tray open (call-mini-today-1920.png/.txt). Other-org direct call is not found. Queue UIReview Wave6 local support shows Paused, waiting0, agents0of1 and Resume/Log out. These are call signaling/participant/navigation/queue states, not media packet proof.
- Guest admitted PNG/DOM show the disposable meeting, Joe and fictional guest, with Mute/Camera/Raisehand/Leave controls. guest-revoked.txt shows Link not available. Do not retain or print a live guest token. A black participant tile does not establish decoded video or working microphone.
- DC-02 live-call repeat, partial: actual mini-window and Today coexist beside task/app navigation. Successful Assist provider run/stop/approval/canvas remains unavailable; no retained image here establishes all Assist/call/drawer combinations.

## Findings

| ID | Observed issue and correction | Independent disposition |
| --- | --- | --- |
| DC-UI-029 | BOSS Comms Settings Calls card said camera/microphone/ringtone were coming with calls despite the existing Calls controls. Copy now describes browser device choices/test/ringtone/start settings accurately. | Source diff scoped to card text; DC-UI-029-after.png/.txt exposes corrected text. Closed for the reproduced misleading copy. |
| DC-UI-030 | Microphone/camera test gave no visible state while browser access remained pending. Calls.qvue now immediately shows waiting status/spinner/Cancel; null/rejected media gives generic permission/device feedback; successful streams alone enable running state. A generation invalidates stale results; late streams after Cancel/unmount stop; timers/meter/tracks clear. | Source independently clear. DC-UI-030-after-pending.png/.txt shows waiting and Cancel; after-cancel.txt returns enabled Test and removes pending status. Focused BasicCommsCalls9/9,serial0.8s/8s. Close the reproduced silent-pending issue. Actual permission grant/audio/video, browser-denial error UI and successful meter remain unverified live; null/rejection/stale/cleanup paths are focused-method coverage. |

030 preserves getMedia(true), its existing audio fallback, device/permission APIs and browser-local settings scope. Cancel invalidates the app request; getUserMedia's native permission prompt itself is not abortable here. The actual-method regression uses controlled thenables/timers, checks immediate pending, null/rejection/retry, stale failure, late Cancel/unmount streams, noAudioContext timeout, replacement timeout guard and timer cleanup. It does not fake real browser permission or live media. Meter construction-failure cleanup is source-reviewed but not exercised by that new regression.

## Remaining obligations

Actual received media needs the appropriate local fixture/permission path and direct media evidence; a loopback listener, participant status or black tile is insufficient. Complete practical call end/history, recording/voicemail/playback, follow-up, guest refusal/recovery and queue/handling/phone settings. No real PSTN calls. Chat device/encryption and inaccessible record/member recovery remain explicit. Cover narrow/dark/keyboard/Standard/TUI supported actions without building absent features; actual200% zoom remains unsupported by IAB API. Recheck linked task/panels across apps during Wave8. Coordinator owns runtime, focused checks, final suites and commits; no tests/build/runtime commands by this worker.
