# Autofill-Tools on Linux, 2026-12-04

The Linux half of the Autofill-Tools spike (AT0) and the web tabs and tools checks of Testing-Needed, run on Ubuntu
26.04.1 with KDE Plasma 6 on Wayland (every output at 125%; the app runs under XWayland, as the runtime forces X11),
CEF 154.0.34 (Chromium 154.0.8037.98), `./moq desktop dev` with `MOQUI_DESKTOP_DEVTOOLS_PORT=9333`. The probes are the
scripts in `probe/`, driven over the DevTools port; the tools walk is `crates/moqui-desktop/acceptance/tools-walk.mjs`.

| Check | Result |
| --- | --- |
| `./moq desktop dev` starts | **Failed, fixed**: Chromium aborted ("The SUID sandbox helper binary was found, but is not configured correctly"): AppArmor restricts unprivileged user namespaces here, and the build's own `chrome-sandbox` beside the binary is not setuid root. The build no longer places it; the dev run points `CHROME_DEVEL_SANDBOX` at an installed browser's setuid helper (Chrome's here) |
| Web tab isolation (§3.2 rules 2, 3) | Pass: `window.ipc`, `__TAURI_INTERNALS__` and `moquiDesktop` undefined in a tab's main world, its isolated world and a cross-site frame; present in the node's page (and `ipc`, the Tauri internals in the chrome); a tab's fetch of `moqui-node.localhost`, `tauri.localhost` and `moqui-shell://` fails (`probe/at0-*.json`) |
| The app's page covered by a tab (D3) | **Failed, fixed**: `hidden`, a 100 ms interval at 20 ticks in 20 s (Chromium takes a covered X11 child window as occluded). With `--disable-backgrounding-occluded-windows` (Linux only): `visible`, 200 ticks in 20 s (`probe/at0-with-switch.json`) |
| The side panel and the chrome's size | **Failed, fixed**: at 125% the runtime took GDK's scale (1) while Chromium used 1.25, so the 1280 px window was 1024 CSS px, the panel 320 and the chrome 62 high. With the runtime's scale taken from GTK's Xft DPI as Chromium does, and each view sized for Chromium's rounding by its screen position: window 1280×860, chrome 76, tab 784, panel 400, the tab beside it 880, unchanged after six panel toggles (`probe/scale.mjs`) |
| The chrome over a tab | Pass: expanded, the chrome covers the window and the tab keeps its bounds |
| Tools walk, node in process | Pass: 90 checks (`walk/in-process.txt`) |
| Tools walk, sidecar (HTTP transport) | Pass: 88 checks, "Add this site" and the keeps over the sidecar's loopback port (`walk/sidecar.txt`, `MOQUI_WALK_NODE`) |
| Client mode | Pass: signed in to a local server over HTTPS (the dev CA), a tab from the shell's link, the article kept in today's note, a screenshot in Files, the recent places; signing out closed the account's tab (`probe/client*.mjs`) |
| Global keys, KDE Wayland | Pass: `Ctrl+Alt+Shift+V` from a virtual keyboard (`/dev/uinput`, `probe/ukey.py`) with Konsole, a Wayland window, in front opened Quick access, on top of it. The X11 grab reaches the app through KWin's XWayland key forwarding for keys with modifiers; GNOME has no such forwarding (a person's check) |
| No sandbox | Pass: the AppImage (`./moq desktop build`) runs Chromium with `--no-sandbox` here and showed its one-time note (`sandbox-warned` written); web tabs are off under the same condition |
| HTTP Basic | As on macOS: a 401 fails the tab at once and never reaches the chrome (CEF 154 does not call the runtime); the tab's message wrongly names the connection or certificate |
| Location | As on macOS: the chrome asks, Block is stored (the permission reads `denied`) but the page's request in flight is never answered; after Forget the permission reads `prompt`, and a new request stays pending with no ask |

Not run here: the global keys' release (push-to-talk) in a live call, GNOME, an installed `.deb` (needs root), and
Windows.
