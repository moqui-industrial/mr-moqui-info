// Linux AT0 probe: web tab isolation (IPC), the side panel column and its visibility, the chrome stacked over a tab.
// Run with the app from `MOQUI_DESKTOP_DEVTOOLS_PORT=9333 MOQUI_DESKTOP_NODE=in-process ./moq desktop dev` and
// the tools walk's site served (node serve.mjs).
const PORT = 9333;
const A = "http://127.0.0.1:8621";
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const out = {};
const targets = async () => (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
async function attach(match, type) {
    for (let i = 0; i < 40; i++) {
        const target = (await targets()).find((t) => t.type === (type || "page") && match(t.url));
        if (target) {
            const ws = new WebSocket(target.webSocketDebuggerUrl);
            await new Promise((r, e) => { ws.onopen = r; ws.onerror = e; });
            let id = 0;
            const waits = new Map();
            ws.onmessage = (m) => { const d = JSON.parse(m.data); if (waits.has(d.id)) { waits.get(d.id)(d); waits.delete(d.id); } };
            const send = (method, params) => new Promise((r) => { const n = ++id; waits.set(n, r); ws.send(JSON.stringify({ id: n, method, params })); });
            const ev = async (expression, contextId) => {
                const d = await send("Runtime.evaluate", { expression, returnByValue: true, awaitPromise: true, contextId });
                return d.result && d.result.result ? d.result.result.value : { error: d.error || d.result };
            };
            const invoke = (cmd, args) => ev(`window.__TAURI_INTERNALS__.invoke(${JSON.stringify(cmd)}, ${JSON.stringify(args || {})})
                .then(r => ({ ok: r }), e => ({ err: String(e) }))`);
            return { ws, send, ev, invoke, close: () => ws.close() };
        }
        await sleep(250);
    }
    throw new Error("no target " + match);
}
const probe = `({ ipc: typeof window.ipc, tauri: typeof window.__TAURI_INTERNALS__, desktop: typeof window.moquiDesktop })`;

const node = await attach((u) => u.startsWith("http://moqui-node.localhost"));
out.nodePage = await node.ev(probe);
let chrome = await attach((u) => u.endsWith("/chrome.html")).catch(() => null);
if (!chrome) {
    await node.ev(`location.href = ${JSON.stringify(A + "/login.html")}; true`);
    await sleep(2500);
    chrome = await attach((u) => u.endsWith("/chrome.html"));
} else {
    out.open = await chrome.invoke("browser_open", { address: A + "/login.html", private: false });
    await sleep(2500);
}
out.chrome = await chrome.ev(probe);
const tab = await attach((u) => u.startsWith(A + "/login.html"));
out.tabMain = await tab.ev(probe);
const tree = await tab.send("Page.getFrameTree", {});
const frameId = tree.result.frameTree.frame.id;
const world = await tab.send("Page.createIsolatedWorld", { frameId, worldName: "probe" });
out.tabIsolated = await tab.ev(probe, world.result.executionContextId);
const frame = await attach((u) => u.startsWith("http://localhost:8622/frame.html"), "iframe").catch((e) => null);
out.crossSiteFrame = frame ? await frame.ev(probe) : "no frame target";
out.tabFetchApp = await tab.ev(`Promise.all(["http://moqui-node.localhost/", "http://tauri.localhost/", "moqui-shell://localhost/"].map(u =>
    fetch(u).then(r => u + " " + r.status, e => u + " failed")))`);

// the side panel: the app's webview as a 400 px column, visible, timers at full rate while covered
const nodeNow = await attach((u) => u.startsWith("http://moqui-node.localhost"));
const rate = async (label, ms) => {
    await nodeNow.ev(`window.__probeTicks = 0; clearInterval(window.__probeTimer); window.__probeTimer = setInterval(() => window.__probeTicks++, 100); true`);
    await sleep(ms);
    out[label] = await nodeNow.ev(`({ width: innerWidth, height: innerHeight, visibility: document.visibilityState, ticks: window.__probeTicks })`);
};
await rate("appCoveredByTab", 20000);
out.panelOn = await chrome.invoke("browser_panel", { on: true, tab: null });
await sleep(1500);
await rate("appAsPanel", 10000);
out.chromeStripHeight = await chrome.ev(`innerHeight`);
out.expandOn = await chrome.invoke("browser_expand", { on: true });
await sleep(1000);
out.chromeExpandedHeight = await chrome.ev(`innerHeight`);
out.tabWhileExpanded = await tab.ev(`({ width: innerWidth, height: innerHeight })`);
await chrome.invoke("browser_expand", { on: false });
await sleep(800);
out.chromeBackHeight = await chrome.ev(`innerHeight`);
out.panelOff = await chrome.invoke("browser_panel", { on: false, tab: null });
await sleep(1000);
out.appAfterPanel = await nodeNow.ev(`({ width: innerWidth, visibility: document.visibilityState })`);
console.log(JSON.stringify(out, null, 2));
process.exit(0);
