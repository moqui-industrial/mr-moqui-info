// CEF 154's limits on Linux (Autofill-Tools §9 item 16): HTTP Basic reaching the chrome; a location refusal reaching
// the page's request in flight, and Forget asking again.
const PORT = 9333, A = "http://127.0.0.1:8621";
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const out = {};
const targets = async () => (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
async function attach(match) {
    for (let i = 0; i < 40; i++) {
        const t = (await targets()).find((t) => t.type === "page" && match(t.url));
        if (t) {
            const ws = new WebSocket(t.webSocketDebuggerUrl);
            await new Promise((r) => (ws.onopen = r));
            let id = 0; const waits = new Map(); const events = [];
            ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && waits.has(d.id)) { waits.get(d.id)(d); waits.delete(d.id); } else if (d.method) events.push(d.method); };
            const ev = (expression) => new Promise((r) => { const n = ++id; waits.set(n, (d) => r(d.result && d.result.result ? d.result.result.value : { error: d.error || d.result }));
                ws.send(JSON.stringify({ id: n, method: "Runtime.evaluate", params: { expression, returnByValue: true, awaitPromise: true } })); });
            const invoke = (cmd, args) => ev(`window.__TAURI_INTERNALS__.invoke(${JSON.stringify(cmd)}, ${JSON.stringify(args || {})}).then(r => ({ ok: r }), e => ({ err: String(e) }))`);
            return { ev, invoke, close: () => ws.close() };
        }
        await sleep(250);
    }
    throw new Error("no target");
}
if (!(await targets()).some((t) => t.url.endsWith("/chrome.html"))) {
    const node = await attach((u) => u.startsWith("http://moqui-node.localhost"));
    await node.ev(`location.href = ${JSON.stringify(A + "/login.html")}; true`);
    await sleep(3000);
}
const chrome = await attach((u) => u.endsWith("/chrome.html"));
const authsLogged = () => null;
out.openBasic = await chrome.invoke("browser_open", { address: A + "/basic", private: false });
await sleep(3000);
const st = (await chrome.invoke("browser_state")).ok;
const front = st.tabs.find((t) => t.id === st.front);
out.basicTab = { url: front && front.url, failed: front && front.failed, loading: front && front.loading, auths: st.auths || st.auth || null };
out.stateKeys = Object.keys(st);
// location: a page asks, the chrome's ask is answered Block
out.openLogin = await chrome.invoke("browser_open", { address: A + "/login.html", private: false });
await sleep(2000);
const tab = await attach((u) => u.startsWith(A + "/login.html"));
tab.ev(`window.__geo = "pending"; navigator.geolocation.getCurrentPosition(() => window.__geo = "allowed", (e) => window.__geo = "error " + e.code); true`);
await sleep(1500);
const s2 = (await chrome.invoke("browser_state")).ok;
out.asksAfterGeo = s2.permissions || s2.asks || s2.prompts || null;
out.stateKeys2 = Object.keys(s2);
console.log(JSON.stringify(out, null, 2));
process.exit(0);
