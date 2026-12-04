const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const A = "http://127.0.0.1:8621";
const targets = async () => (await fetch("http://127.0.0.1:9333/json/list")).json();
async function attach(match) {
    for (let i = 0; i < 60; i++) {
        const t = (await targets()).find((t) => t.type === "page" && match(t.url));
        if (t) {
            const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r));
            let id = 0; const waits = new Map();
            ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && waits.has(d.id)) { waits.get(d.id)(d); waits.delete(d.id); } };
            const ev = (expression) => new Promise((r) => { const n = ++id; waits.set(n, (d) => r(d.result && d.result.result ? d.result.result.value : { error: d.error || d.result }));
                ws.send(JSON.stringify({ id: n, method: "Runtime.evaluate", params: { expression, returnByValue: true, awaitPromise: true } })); });
            const invoke = (cmd, args) => ev(`window.__TAURI_INTERNALS__.invoke(${JSON.stringify(cmd)}, ${JSON.stringify(args || {})}).then(r => ({ ok: r }), e => ({ err: String(e) }))`);
            return { ev, invoke };
        }
        await sleep(500);
    }
    throw new Error("no target");
}
const dims = `({ dpr: devicePixelRatio, w: innerWidth, h: innerHeight })`;
const out = {};
const shell = await attach((u) => u.startsWith("http://moqui-shell.localhost"));
out.shellAlone = await shell.ev(dims);
await shell.ev(`(() => { const a = document.createElement("a"); a.href = ${JSON.stringify(A + "/login.html")}; document.body.appendChild(a); a.click(); return true; })()`);
await sleep(3000);
const chrome = await attach((u) => u.endsWith("/chrome.html"));
const tab = await attach((u) => u.startsWith(A + "/login.html"));
out.chrome = await chrome.ev(dims);
out.tab = await tab.ev(dims);
out.panel = await chrome.invoke("browser_panel", { on: true, tab: null });
await sleep(1500);
out.shellAsPanel = await shell.ev(dims);
out.tabBesidePanel = await tab.ev(dims);
for (let i = 0; i < 6; i++) { await chrome.invoke("browser_panel", { on: i % 2 === 0 ? false : true, tab: null }); await sleep(600); }
out.shellAfterToggles = await shell.ev(dims);
out.tabAfterToggles = await tab.ev(dims);
await chrome.invoke("browser_panel", { on: false, tab: null });
await sleep(800);
out.tabAfterOff = await tab.ev(dims);
out.chromeAfter = await chrome.ev(dims);
console.log(JSON.stringify(out, null, 1));
process.exit(0);
