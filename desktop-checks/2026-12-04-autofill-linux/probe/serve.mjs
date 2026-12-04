// Serves the tools walk's site on 8621 and 8622 for probes outside the walk.
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
const SITE = process.env.WALK_SITE; // crates/moqui-desktop/acceptance/site
const serve = (port) => http.createServer((req, res) => {
    const name = path.basename(new URL(req.url, "http://x").pathname) || "login.html";
    if (name === "basic") {
        const auth = req.headers.authorization;
        if (!auth) { res.writeHead(401, { "WWW-Authenticate": 'Basic realm="probe"' }); res.end("need auth"); return; }
        res.writeHead(200, { "Content-Type": "text/plain" }); res.end("authed " + Buffer.from(auth.split(" ")[1], "base64").toString()); return;
    }
    const file = path.join(SITE, name);
    if (!file.startsWith(SITE) || !fs.existsSync(file)) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
    res.end(fs.readFileSync(file));
}).listen(port, "127.0.0.1");
serve(8621); serve(8622);
console.log("serving");
