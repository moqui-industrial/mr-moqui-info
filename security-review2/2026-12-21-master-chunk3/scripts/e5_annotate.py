#!/usr/bin/env python3
"""E5: fill the untrusted and note columns of the project's own non-test sites and the patch-added vendored sites, by
file (all sites in a file share the judgment unless a line is given). The judgments are the inventory's reading of the
callers, not proofs. Other rows get untrusted=n/a (upstream vendored code) or test (test code).

usage: python3 -I e5_annotate.py <inventory.csv>
"""
import csv, sys

inv = sys.argv[1]
P = "mr-moqui/crates/"
J = {
    # server
    "moqui-core/src/seal/memory.rs": ("no", "mlock of the sealed key's own pages; no input"),
    "moqui-drivers/src/embedded.rs": ("no", "ManuallyDrop of the embedded Postgres handle at drop"),
    "moqui-drivers/src/mysql.rs": ("indirect", "lifetime extension of a MySQL result stream (transmute to 'static) and a leaked Conn; rows come from the DB server; soundness rests on ensure_idle on every path, read it"),
    "moqui-host/src/detach.rs": ("no", "fork/setsid for --detach, and a test's kill; operator's own start"),
    "moqui-host/src/operator/socket.rs": ("no", "from_raw_fd of the socket systemd passes; fd from the environment"),
    "moqui-host/src/systemd_notify.rs": ("no", "clock_gettime"),
    "moqui-host/src/test_cmd/interrupt.rs": ("no", "geteuid, test command"),
    "moqui-ml-meta/src/store/checked.rs": ("no", "statfs-style calls on the store's own path"),
    "moqui-ml/src/weights/gguf.rs": ("yes-file", "mmap of a model file; the GGUF parser then reads tensors from the map. Model files come from a download or the admin's disk: the parser's bounds (not the unsafe) are what a hostile file meets; SIGBUS if a file is truncated in place"),
    "moqui-vault/src/wasm.rs": ("yes-wasm", "the vault's wasm exports: the page's JS hands request bytes by ptr/len; inside the wasm sandbox, so a bug stays in the vault's own memory (which holds the secrets)"),
    # clients
    "moqui-browser/src/exports.rs": ("yes-wasm", "the browser build's wasm exports: request JSON from the page's JS and WebSocket frames from the server by ptr/len; lossy UTF-8, panics caught; the unsafe fn declarations carry # Safety docs (the scanner looks for SAFETY: comments only)"),
    "moqui-browser/src/fetch.rs": ("yes-wasm", "fetch import into the JS host and the reply buffer taken back"),
    "moqui-client/src/packages/mod.rs": ("no", "free space of a local path (statvfs / GetDiskFreeSpaceEx)"),
    "moqui-desktop/cef-helper/src/main.rs": ("no", "loads the CEF library from the app's own path; no SAFETY comment"),
    "moqui-desktop/src/capture.rs": ("os", "reads window and display names from the OS for the screen picker; another app's window title is outside text but read by the OS API"),
    "moqui-desktop/src/client/screen_lock.rs": ("os", "OS screen-lock notifications (Cocoa, Win32 window procedure); no SAFETY comment on the extern fn"),
    "moqui-desktop/src/node/sidecar.rs": ("no", "kill(pid, SIGTERM) of the app's own child"),
    "moqui-desktop/src/os/handlers.rs": ("no", "registers the app as a URL scheme handler (macOS)"),
    "moqui-mobile/src/android.rs": ("no", "JavaVM and Context from the Android runtime's pointers"),
    "tauri-plugin-sim-dialer/src/android.rs": ("no", "JavaVM and Context from the Android runtime's pointers"),
    "tauri-plugin-sim-sms/src/android.rs": ("no", "JavaVM and Context from the Android runtime's pointers; the JNI exports in this file take SMS/MMS PDUs from the network, but into safe code"),
    # patch-added vendored sites
    "moqui-desktop/patches/tauri-runtime-cef/src/cef_impl/client/media_access.rs": ("no", "patch: AVFoundation authorization calls (macOS)"),
    "moqui-desktop/patches/tauri-runtime-cef/src/cef_impl/client/permission.rs": ("no", "patch: Send for a CEF callback moved to the UI thread"),
    "moqui-desktop/patches/tauri-runtime-cef/src/external_message_pump/linux.rs": ("no", "patch: GLib source ids and removal; reads GSource structs; no SAFETY comments (upstream style)"),
    "moqui-desktop/patches/tauri-runtime-cef/src/platform/linux/webview.rs": ("no", "patch: XQueryTree / XTranslateCoordinates; no SAFETY comments (upstream style)"),
    "moqui-desktop/patches/tauri-runtime-cef/src/platform/linux/window.rs": ("no", "patch: focus from GTK's proxy to the browser view"),
}
rows = list(csv.DictReader(open(inv)))
fields = list(rows[0].keys())
for r in rows:
    key = r["file"][len(P):] if r["file"].startswith(P) else r["file"]
    if r["test_code"] == "yes":
        r["untrusted"], r["note"] = "test", ""
    elif r["area"] == "vendored-patch" and r["vendored"] == "upstream":
        r["untrusted"], r["note"] = "n/a", "upstream published source, unchanged"
    elif key in J:
        r["untrusted"], r["note"] = J[key]
    else:
        r["untrusted"], r["note"] = "unread", ""
with open(inv, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)
print({k: sum(1 for r in rows if r["untrusted"] == k) for k in sorted({r["untrusted"] for r in rows})})
