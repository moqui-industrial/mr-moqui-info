const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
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
const out = {};
const shell = await attach((u) => u.startsWith("http://moqui-shell.localhost"));
out.keys = await shell.ev(`Object.keys(window.moquiDesktop || {})`);
const path = await shell.ev(`Object.keys(window.moquiDesktop).find(k => window.moquiDesktop[k] && typeof window.moquiDesktop[k].signIn === "function")`);
out.path = path;
out.signIn = await shell.ev(`window.moquiDesktop.signIn({ server: "https://localhost:8443", username: "john.doe", password: "moqui", deviceMode: "personal" }).then(r => r, e => ({ err: String(e) }))`);
await sleep(6000);
console.log(JSON.stringify(out, null, 2));
console.log((await targets()).map((t) => t.type + " " + t.url).join("\n"));
process.exit(0);
