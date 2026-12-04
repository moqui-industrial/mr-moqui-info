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
const out = {};
const shell = await attach((u) => u.startsWith("http://moqui-shell.localhost"));
if (!(await targets()).some((t) => t.url.endsWith("/chrome.html"))) {
    // a link of the app's page to another site opens a tab
    await shell.ev(`(() => { const a = document.createElement("a"); a.href = ${JSON.stringify(A + "/article.html")}; document.body.appendChild(a); a.click(); return true; })()`);
    await sleep(3000);
}
const chrome = await attach((u) => u.endsWith("/chrome.html"));
const st = (await chrome.invoke("browser_state")).ok;
out.tabs = st.tabs.map((t) => t.url);
if (!out.tabs.some((u) => u.endsWith("/article.html"))) { out.open = await chrome.invoke("browser_open", { address: A + "/article.html", private: false }); await sleep(2500); }
out.kept = await chrome.invoke("browser_keep", { what: "article", to: "" });
out.shot = await chrome.invoke("browser_keep_file", { kind: "screenshot" });
out.places = await chrome.invoke("browser_keep_places", { text: "" });
console.log(JSON.stringify(out, null, 2));
process.exit(0);
