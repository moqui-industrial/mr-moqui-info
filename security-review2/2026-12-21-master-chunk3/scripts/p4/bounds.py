#!/usr/bin/env python3
"""P4 Limits: inventory bounds (Rust consts, limit calls, conf keys, XSD defaults, JS consts) into a CSV.

Usage: python3 -I bounds.py <src_root> <out_csv>
Heuristic and grep-based: every row is a lead to read, not a verified bound.
"""
import csv
import os
import re
import sys
import xml.etree.ElementTree as ET

SRC = sys.argv[1]
OUT = sys.argv[2]

SKIP_DIRS = {"target", "node_modules", ".git", "patches", "vendor", "tests", "fixtures"}

TOKENS = {
    "MAX": "size", "MAXIMUM": "size", "LIMIT": "size", "LIMITS": "size", "CAP": "size", "CAPACITY": "size",
    "TIMEOUT": "time", "TIMEOUTS": "time", "DEADLINE": "time", "DEPTH": "depth", "BUDGET": "other",
    "QUEUE": "queue", "CONCURRENCY": "concurrency", "CONCURRENT": "concurrency", "BURST": "rate", "RATE": "rate",
    "RETRIES": "retry", "RETRY": "retry", "ATTEMPTS": "retry", "SIZE": "size", "LEN": "size", "LENGTH": "size",
    "BYTES": "size", "TTL": "time", "IDLE": "time", "CEILING": "size", "MOST": "size", "WINDOW": "time",
    "THRESHOLD": "count",
}
COUNT_HINT = re.compile(r"(COUNT|ITEMS|ENTRIES|ROWS|FILES|PARTS|MESSAGES|LINES|CLIENTS|CONNECTIONS|SESSIONS|STREAMS|"
                        r"TRACKED|KEYS|NODES|FIELDS|HEADERS|EVENTS|ARGS|TOKENS|USERS|MEMBERS|PEERS|JOBS|TASKS|"
                        r"CHUNKS|FRAMES|PAGES|RESULTS|HITS|CALLS|STEPS|TURNS|ROUNDS|HOPS|REDIRECTS|ELEMENTS|ATTRS|"
                        r"CHILDREN|LEGS|TRACKS|RECORDS|BANS|SLOTS|DEVICES|WORKERS|THREADS|PER_|_PER)")
TIME_HINT = re.compile(r"(SECS|SECONDS|_MS|MILLIS|MINUTES|HOURS|DAYS|DURATION|INTERVAL|WAIT|GRACE|DELAY|EVERY|AGE)")
MEM_HINT = re.compile(r"(MEMORY|MEM_|RAM|HEAP|CACHE)")
CONC_HINT = re.compile(r"(PARALLEL|INFLIGHT|IN_FLIGHT|PERMITS|SEMAPHORE|WORKERS|THREADS|POOL)")
DEPTH_HINT = re.compile(r"(DEPTH|NEST|RECURS|LEVEL)")

CONST_RE = re.compile(r"^\s*(?:pub(?:\([a-z:\s]+\))?\s+)?(const|static)\s+([A-Za-z0-9_]+)\s*:\s*([^=]+?)\s*=\s*(.*)$")

CALLS = [
    (re.compile(r"\bDefaultBodyLimit::(max|disable)\(([^)]*)\)"), "size", "DefaultBodyLimit"),
    (re.compile(r"\bRequestBodyLimitLayer::new\(([^)]*)\)"), "size", "RequestBodyLimitLayer"),
    (re.compile(r"\bLimited::new\(([^)]*)\)"), "size", "http_body_util::Limited"),
    (re.compile(r"\bConcurrencyLimit(?:Layer)?::new\(([^)]*)\)"), "concurrency", "ConcurrencyLimit"),
    (re.compile(r"\bSemaphore::new\(([^)]*)\)"), "concurrency", "Semaphore::new"),
    (re.compile(r"\bTimeoutLayer::new\(([^)]*)\)"), "time", "TimeoutLayer"),
    (re.compile(r"\b(?:tokio::time::)?timeout\(\s*([^,]+),"), "time", "tokio::time::timeout"),
    (re.compile(r"\b(?:mpsc|crossbeam_channel|crossbeam::channel|flume|async_channel)::(?:channel|bounded)\(([^)]*)\)"), "queue", "bounded channel"),
    (re.compile(r"\bsync_channel\(([^)]*)\)"), "queue", "std sync_channel"),
    (re.compile(r"\bbroadcast::channel\(([^)]*)\)"), "queue", "broadcast::channel"),
    (re.compile(r"\bmax_frame_size\(([^)]*)\)"), "size", "max_frame_size"),
    (re.compile(r"\bmax_message_size\(([^)]*)\)"), "size", "max_message_size"),
    (re.compile(r"\bmax_(?:de|en)coding_message_size\(([^)]*)\)"), "size", "grpc max_*coding_message_size"),
    (re.compile(r"\bmax_concurrent_streams\(([^)]*)\)"), "concurrency", "http2 max_concurrent_streams"),
    (re.compile(r"\bmax_buf_size\(([^)]*)\)"), "size", "hyper max_buf_size"),
    (re.compile(r"\bmax_headers\(([^)]*)\)"), "count", "hyper max_headers"),
    (re.compile(r"\bmax_header_list_size\(([^)]*)\)"), "size", "http2 max_header_list_size"),
    (re.compile(r"\bheader_read_timeout\(([^)]*)\)"), "time", "hyper header_read_timeout"),
    (re.compile(r"\bmax_body(?:_size)?\s*[:=(]\s*([^,;)]+)"), "size", "max_body"),
    (re.compile(r"\bbody::to_bytes\([^,]+,\s*([^)]+)\)"), "size", "axum::body::to_bytes limit"),
    (re.compile(r"\.take\(\s*([A-Z_][A-Z0-9_]*|[0-9][0-9_]*(?:\s*\*\s*[0-9_]+)*|limit[a-z_]*|max[a-z_]*)\s*(?:as u64)?\s*\)"), "size", ".take(N) on reader/iter"),
    (re.compile(r"\bset_read_timeout\(([^)]*)\)"), "time", "set_read_timeout"),
    (re.compile(r"\bset_write_timeout\(([^)]*)\)"), "time", "set_write_timeout"),
    (re.compile(r"\b\.timeout\((Duration::[^)]*\)|[A-Z_][A-Z0-9_]*)\)"), "time", ".timeout(..) builder"),
    (re.compile(r"\bconnect_timeout\(([^)]*\)?)\)"), "time", "connect_timeout"),
    (re.compile(r"\b(?:depth|level|nesting)\s*(?:>=|>)\s*([A-Z_][A-Z0-9_]*|[0-9]+)"), "depth", "depth check"),
    (re.compile(r"\bmax_connections\(([^)]*)\)"), "concurrency", "max_connections"),
    (re.compile(r"\bpool_max_idle_per_host\(([^)]*)\)"), "concurrency", "pool_max_idle_per_host"),
    (re.compile(r"\bmax_redirects?\(([^)]*)\)|redirect::Policy::limited\(([^)]*)\)"), "count", "redirect limit"),
]

AT_BOUND = [
    (re.compile(r"\b413\b|PAYLOAD_TOO_LARGE|TooLarge|too large|too big"), "reject 413/too-large"),
    (re.compile(r"\b429\b|TOO_MANY_REQUESTS|rate.?limit"), "reject 429"),
    (re.compile(r"\b503\b|SERVICE_UNAVAILABLE|overload"), "reject 503"),
    (re.compile(r"\b431\b|HEADER_FIELDS_TOO_LARGE"), "reject 431"),
    (re.compile(r"\b414\b|URI_TOO_LONG"), "reject 414"),
    (re.compile(r"\b408\b|REQUEST_TIMEOUT|Elapsed|timed out|TimedOut"), "timeout error"),
    (re.compile(r"truncat|\.truncate\(|ellipsis|cut "), "truncate"),
    (re.compile(r"\bdrop|discard|evict|pop_front|retain\(|oldest"), "drop/evict"),
    (re.compile(r"bail!|Err\(|error!|return Err|ErrorKind|anyhow!|refus"), "error"),
    (re.compile(r"\bbreak\b|return None|return Ok\(\(\)\)|\.take\("), "stop/skip"),
]

def rel(path):
    return os.path.relpath(path, SRC)

def component(path):
    parts = rel(path).split(os.sep)
    if parts[0] == "mr-moqui" and len(parts) > 2 and parts[1] == "crates":
        return parts[2]
    if parts[0] == "mr-moqui" and "components" in parts:
        i = parts.index("components")
        return "component:" + "/".join(parts[i + 1:i + 3])
    if parts[0] == "mr-moqui" and len(parts) > 2 and parts[1] == "runtime" and parts[2] == "conf":
        return "runtime/conf"
    if parts[0] == "mr-gpl-helper":
        return "mr-gpl-helper"
    return parts[0]

# reach heuristic, by crate / module path
REMOTE_MODS = re.compile(r"(/http/|/http\.rs|guard|git_http|dav_http|agentws|notws|grpc_listen|monitor/receiver|monitor/grpc|"
                         r"cluster_edge|edge_link|/web/|multipart|upload|/listeners/|xmpp|sip|rtc|/channels/|/mail/|imap|smtp|"
                         r"pop3|/llm/a2a|/llm/mcp|/mcp|/ipp|lsp|webdav|elfinder|public|pass_authority|sso|acme|chat_media|"
                         r"/media/|stream|ws\.rs|websocket|socket|/ssh|ssh_|/term/|/collab/|/git/src/server|mesh|ingest|"
                         r"/report/|/script/|/screen/|/service/rest|rest|json|xml|parse)")
LOCAL_CRATES = {"moqui-devkit", "moqui-release", "moqui-tui", "moqui-desktop", "moqui-mobile", "moqui-client",
                "moqui-client-tauri", "moqui-browser", "tauri-plugin-sim-dialer", "tauri-plugin-sim-sms",
                "moqui-embedded", "moqui-embedded-data", "moqui-ml-meta", "moqui-ml", "moqui-ml-helper", "moqui-ml-proto",
                "moqui-helper", "moqui-maps"}
REMOTE_CRATES = {"moqui-xmpp", "moqui-sip", "moqui-rtc", "moqui-channels", "moqui-dav", "moqui-git", "moqui-mail",
                 "moqui-collab", "moqui-code", "moqui-ml-api", "moqui-mesh"}

def untrusted_guess(path, name, applies):
    c = component(path)
    p = rel(path)
    text = (p + " " + name + " " + applies).lower()
    if c in LOCAL_CRATES:
        if c == "moqui-client" or c == "moqui-ml-api":
            return "unknown"
        return "internal"
    if re.search(r"(test_cmd|test_client|load_runner|devtools|ci_run|install|release|_cmd\.rs|/command/|models_cmd|conf_cmd)", p):
        return "internal"
    if c in REMOTE_CRATES:
        return "yes"
    if c in ("moqui-host",) and REMOTE_MODS.search(p.replace("crates/moqui-host/src", "")):
        return "yes"
    if c in ("moqui-core",) and re.search(r"/web/|multipart|/screen/|/service/rest|/user/|login|/rest", p):
        return "yes"
    if c.startswith("component:") or c == "runtime/conf":
        return "unknown"
    if c in ("moqui-llm",):
        return "signed-in"
    if c in ("moqui-lib",) and re.search(r"(http|net|json|xml|zip|tar|mime|mail|url|dns|tls|ws)", p):
        return "unknown"
    return "unknown"

def kind_of(name, default):
    up = name.upper()
    toks = re.split(r"[_\W]+", up)
    if DEPTH_HINT.search(up):
        return "depth"
    if "RETR" in up or "ATTEMPT" in up:
        return "retry"
    if "QUEUE" in up or "BACKLOG" in up or "CHANNEL" in up:
        return "queue"
    if "CONCURREN" in up or CONC_HINT.search(up):
        return "concurrency"
    if "RATE" in up or "BURST" in up or "PER_SEC" in up or "PER_MIN" in up:
        return "rate"
    if MEM_HINT.search(up):
        return "memory"
    if any(t in ("TIMEOUT", "TIMEOUTS", "DEADLINE", "TTL", "IDLE", "WINDOW") for t in toks) or TIME_HINT.search(up):
        return "time"
    if any(t in ("BYTES", "SIZE", "LEN", "LENGTH", "KIB", "MIB", "KB", "MB", "GB", "CHARS") for t in toks):
        return "size"
    if COUNT_HINT.search(up):
        return "count"
    return default

def matched_token(name):
    toks = re.split(r"[_\W]+", name.upper())
    for t in toks:
        if t in TOKENS:
            return t
    # glued forms such as MAXBYTES, BODYLIMIT
    up = name.upper()
    for t in ("TIMEOUT", "LIMIT", "DEADLINE", "CONCURREN", "RETRIES", "BUDGET", "QUEUE", "BURST", "DEPTH"):
        if t in up:
            return t
    return None

def guess_at_bound(lines, idx, name):
    window = "\n".join(lines[max(0, idx - 2): idx + 6])
    for rx, label in AT_BOUND:
        if rx.search(window):
            return label
    return "unknown"

def usage_at_bound(text_lines, name, def_idx):
    # look at first few usages of the const in the same file
    for i, line in enumerate(text_lines):
        if i == def_idx or name not in line:
            continue
        if re.search(r"\b" + re.escape(name) + r"\b", line):
            label = guess_at_bound(text_lines, i, name)
            if label != "unknown":
                return label
    return "unknown"

def doc_above(lines, idx):
    docs = []
    j = idx - 1
    while j >= 0 and lines[j].strip().startswith(("///", "//", "#[")):
        s = lines[j].strip()
        if s.startswith("///") or s.startswith("//"):
            docs.insert(0, s.lstrip("/").strip())
        j -= 1
    d = " ".join(docs)
    return re.sub(r"\s+", " ", d)[:140]

rows = []

def add(kind, name, value, path, lineno, applies, source, at_bound, untrusted=None):
    if untrusted is None:
        untrusted = untrusted_guess(path, name, applies)
    rows.append({
        "kind": kind, "name": name, "value": re.sub(r"\s+", " ", value.strip())[:120],
        "file:line": f"{rel(path)}:{lineno}", "crate_or_component": component(path),
        "applies_to": applies, "source": source, "at_bound": at_bound, "untrusted": untrusted,
    })

def is_test_path(path):
    p = rel(path)
    b = os.path.basename(p)
    return ("/tests/" in p or b.endswith("_tests.rs") or b == "tests.rs" or b.endswith("_test.rs")
            or "/benches/" in p or "/examples/" in p)

def walk(root, exts):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
        for f in files:
            if f.endswith(exts):
                yield os.path.join(d, f)

def strip_cfg_test(text_lines):
    """Return the index where a trailing #[cfg(test)] mod starts (inline test module), else len."""
    for i, line in enumerate(text_lines):
        if line.strip() == "#[cfg(test)]" and i + 1 < len(text_lines) and re.match(r"\s*(pub(\(crate\))?\s+)?mod\s+\w+\s*\{", text_lines[i + 1]):
            return i
    return len(text_lines)

test_only_consts = []

def scan_rust():
    roots = [os.path.join(SRC, "mr-moqui", "crates"), os.path.join(SRC, "mr-gpl-helper")]
    for root in roots:
        for path in walk(root, (".rs",)):
            try:
                text = open(path, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            lines = text.split("\n")
            if is_test_path(path):
                # note bounds that only tests set (const items in test files), only a count
                for i, line in enumerate(lines):
                    m = CONST_RE.match(line)
                    if m and matched_token(m.group(2)):
                        test_only_consts.append((rel(path), i + 1, m.group(2)))
                continue
            end = strip_cfg_test(lines)
            for i, line in enumerate(lines[:end]):
                s = line.strip()
                if s.startswith("//"):
                    continue
                m = CONST_RE.match(line)
                if m:
                    name, ty, val = m.group(2), m.group(3), m.group(4)
                    tok = matched_token(name)
                    if tok and re.search(r"(FONT|_LAT|LAT_|_LON|LON_|ZOOM|COLOR|MARGIN|PADDING|STROKE_W|ICON)", name.upper()):
                        tok = None
                    if tok and not re.search(r"(&str|&\[|&'static str|HeaderName|Regex|LazyLock|OnceLock|Mutex|Atomic)", ty):
                        if val.rstrip().endswith(";") is False:
                            # multi-line value: join a couple of lines
                            more = " ".join(l.strip() for l in lines[i + 1:i + 4])
                            val = (val + " " + more).split(";")[0]
                        val = val.rstrip(";").strip()
                        k = kind_of(name, TOKENS.get(tok, "other"))
                        applies = doc_above(lines, i) or name
                        ab = usage_at_bound(lines[:end], name, i)
                        add(k, name, f"{val} ({ty.strip()})", path, i + 1, applies, "rust-const", ab)
                    continue
                for rx, k, label in CALLS:
                    for cm in rx.finditer(line):
                        arg = next((g for g in cm.groups() if g), "")
                        if label == ".take(N) on reader/iter":
                            # only readers / bodies / streams, not iterator takes of small lists
                            if not re.search(r"(read|body|stream|reader|file|stdin|socket|conn|take\(\s*[A-Z_]*(BYTES|SIZE|LEN|MAX|LIMIT))", line, re.I):
                                continue
                        if label in ("bounded channel", "std sync_channel", "broadcast::channel") and not arg.strip():
                            continue
                        if label == "tokio::time::timeout" and "timeout(" not in line:
                            continue
                        if label == "max_body" and not re.search(r"max_body", line):
                            continue
                        if label == "depth check" and not re.search(r"(MAX|LIMIT|[0-9])", arg):
                            continue
                        applies = doc_above(lines, i) or s[:100]
                        ab = guess_at_bound(lines, i, label)
                        add(kind_of(arg, k) if k == "size" else k, label, arg or s[:80], path, i + 1, applies[:140],
                            "rust-literal", ab)

CONF_ATTR = re.compile(r"(^max$|^seconds$|^cpu-trip$|^retry-after$|^max-|^min-.*(rate|length)|-limit$|^limit$|-timeout$|^timeout$|-size$|-count$|^rate|-rate$|"
                       r"-max$|max-|-seconds$|-ttl$|-depth$|^burst$|^requests$|-retries$|^retries$|-queue|queue-|"
                       r"concurren|-threads$|^threads|-per-client$|-per-|-bytes$|-workers$|pool-|-minutes$|-hours$|"
                       r"^threshold$|-window|window-|expire|-cap$|-budget)")

def conf_kind(attr):
    a = attr.lower()
    if "timeout" in a or a == "seconds" or a.endswith(("-seconds", "-minutes", "-hours", "-ttl")) or "expire" in a or "window" in a:
        return "time"
    if "retr" in a:
        return "retry"
    if "queue" in a:
        return "queue"
    if "spool" in a:
        return "size"
    if a in ("max-uploads", "max-uploads-per-client", "max") or "concurren" in a or "thread" in a or "worker" in a or "pool" in a or "connections" in a or "streams" in a:
        return "concurrency"
    if "rate" in a or a in ("burst", "requests"):
        return "rate"
    if "depth" in a:
        return "depth"
    if "memory" in a or "mem" in a:
        return "memory"
    if any(x in a for x in ("size", "bytes", "body", "upload", "length", "spool", "header-bytes")):
        return "size"
    if "count" in a or a.startswith("max-") or a.startswith("min-") or "per-" in a or "threshold" in a:
        return "count"
    return "other"

KNOWN_AT = {
    "requests@max-uri-length": "reject 414", "requests@max-header-bytes": "reject 431", "requests@max-headers": "reject 431",
    "requests@max-body": "reject 413", "requests@max-upload": "reject 413", "requests@max-spool": "reject 503",
    "requests@body-timeout": "reject 408", "requests@upload-idle-timeout": "reject 408 / cut", "requests@upload-min-rate": "reject 408",
    "requests@max-uploads": "reject 503", "requests@max-uploads-per-client": "reject 503 (per client)",
    "requests@request-timeout": "reject 504 (exempt: sockets, uploads, /git/ /ci/runner/ /dav/ /xmpp-upload/ /llm/v1)", "connections@max": "stop accepting until one closes (global)",
    "connections@max-per-client": "close connection (per client, web protection on)", "connections@header-timeout": "close connection",
    "connections@write-timeout": "close connection", "connections@http2-max-streams": "http2 stream refused",
    "overload@queue-timeout": "reject 503 + Retry-After", "load-shedding@max-tracked": "fail open (untracked actors pass)",
    "web-protection@max-tracked-clients": "evict idle, else refuse new client",
}
REMOTE_ELEMENTS = {"web-protection", "connections", "requests", "overload", "load-shedding", "rate-limit", "ban",
                   "xmpp-server", "sip", "smtp-server", "imap-server", "ssh-server", "git-server", "dav", "public-site",
                   "receiver", "chat", "share", "location", "turn", "rtc", "push", "channels"}

def element_path(stack):
    return "/".join(stack[-3:])

def scan_xml_conf(path, source="conf-key"):
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return
    # line-oriented attribute scan, tracking current element names roughly
    lines = text.split("\n")
    stack = []
    in_comment = False
    for i, line in enumerate(lines):
        s = line
        if in_comment:
            if "-->" in s:
                in_comment = False
                s = s.split("-->", 1)[1]
            else:
                continue
        while "<!--" in s:
            pre, rest = s.split("<!--", 1)
            if "-->" in rest:
                s = pre + rest.split("-->", 1)[1]
            else:
                s = pre
                in_comment = True
        for m in re.finditer(r"<([A-Za-z][\w:.-]*)", s):
            stack.append(m.group(1))
            if len(stack) > 50:
                stack = stack[-50:]
        for m in re.finditer(r"\b([A-Za-z][\w.-]*)=\"([^\"]*)\"", s):
            attr, val = m.group(1), m.group(2)
            if attr in ("name", "location", "type", "xmlns:xsi", "xsi:noNamespaceSchemaLocation", "class", "id"):
                continue
            if not CONF_ATTR.search(attr):
                continue
            if val == "" and source == "conf-key":
                continue
            # look for an explicit element name on this line
            el = re.findall(r"<([A-Za-z][\w:.-]*)", s)
            elname = el[-1] if el else (stack[-1] if stack else "?")
            applies = f"<{elname}> @{attr}"
            if attr == "max" and elname not in ("connections",) and not re.search(r"(pool|connection|thread|worker)", elname):
                continue
            if attr in ("requests", "burst", "seconds", "threshold") and "rate-limit" not in s and "ban" not in s and "rate-limit" not in elname:
                if not re.search(r"<(rate-limit|ban)\b", "\n".join(lines[max(0, i - 2):i + 1])):
                    continue
            if attr == "requests" and not re.match(r"^[0-9.]+$", val):
                continue
            nm = re.search(r'\bname="([^"]*)"', s)
            if nm and elname in ("rate-limit", "ban", "webapp", "server-stats", "telemetry"):
                applies += f" (name={nm.group(1)})"
            k = conf_kind(attr)
            ab = KNOWN_AT.get(f"{elname}@{attr}", "unknown")
            ctx = "\n".join(lines[max(0, i - 40):i + 1])
            unt = "unknown"
            if elname in REMOTE_ELEMENTS or re.search(r"<web-protection\b", ctx) and not re.search(r"</web-protection>", ctx.split("<web-protection")[-1]):
                unt = "yes"
            if elname in ("rate-limit",):
                ab = "reject 429"
            elif elname == "ban":
                ab = "ban (403/close)"
            add(k, f"{elname}@{attr}", val, path, i + 1, applies, source, ab, unt)
        for m in re.finditer(r"</([A-Za-z][\w:.-]*)>|/>", s):
            if stack:
                stack.pop()

def scan_xsd(path):
    # attributes with a default in the conf XSD whose names look like bounds
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return
    lines = text.split("\n")
    elem = []
    for i, line in enumerate(lines):
        me = re.search(r'<xs:element\s+name="([^"]+)"', line)
        if me:
            elem.append(me.group(1))
        ma = re.search(r'<xs:attribute\s+name="([^"]+)"([^>]*)', line)
        if ma and CONF_ATTR.search(ma.group(1)):
            attr = ma.group(1)
            dm = re.search(r'default="([^"]*)"', ma.group(2) + " " + (lines[i + 1] if i + 1 < len(lines) else ""))
            val = dm.group(1) if dm else "(no xsd default)"
            el = elem[-1] if elem else "?"
            add(conf_kind(attr), f"{el}@{attr}", val, path, i + 1, f"XSD <{el}> @{attr}", "conf-key", "unknown")

def scan_conf():
    moqui = os.path.join(SRC, "mr-moqui")
    seen = set()
    targets = []
    for d in (os.path.join(moqui, "runtime", "conf"),):
        for p in walk(d, (".xml",)):
            targets.append(p)
    for repo in ("mr-moqui/runtime/components", "mr-mantle", "mr-boss", "mr-pass", "mr-marble", "mr-l10n"):
        root = os.path.join(SRC, repo)
        for p in walk(root, (".xml",)):
            b = os.path.basename(p)
            if b == "MoquiConf.xml" or b.endswith("DefaultConf.xml") or b.endswith("Conf.xml"):
                targets.append(p)
    for p in targets:
        if p in seen:
            continue
        seen.add(p)
        scan_xml_conf(p)
    xsd = os.path.join(moqui, "runtime", "components", "base", "framework", "xsd", "mr-moqui-conf.xsd")
    scan_xsd(xsd)

JS_CONST = re.compile(r"^\s*(?:export\s+)?(?:const|let|var)\s+([A-Z][A-Z0-9_]+)\s*=\s*([^;]+);?")

def scan_js():
    for repo in ("mr-moqui/runtime/components", "mr-mantle", "mr-boss", "mr-pass", "mr-marble"):
        root = os.path.join(SRC, repo)
        for p in walk(root, (".js", ".mjs", ".ts")):
            b = os.path.basename(p)
            rp = rel(p)
            if ".min." in b or "/lib/" in rp or "/libs/" in rp or "/dist/" in rp or "/vendor" in rp:
                continue
            try:
                size = os.path.getsize(p)
                if size > 600_000:
                    continue
                lines = open(p, encoding="utf-8", errors="replace").read().split("\n")
            except OSError:
                continue
            if lines and max((len(l) for l in lines[:20]), default=0) > 2000:
                continue  # minified
            for i, line in enumerate(lines):
                m = JS_CONST.match(line)
                if m and matched_token(m.group(1)):
                    val = m.group(2).strip()
                    if len(val) > 80 or val.startswith(("'", '"', "`", "{", "[", "new ", "function", "(")):
                        if not re.match(r"^[0-9(]", val):
                            continue
                    side = ("server-side service/script JS constant" if "/service/" in rp or "/script" in rp
                            else "browser JS constant (bounds the client, not the server)")
                    unt = "unknown" if "/service/" in rp else "internal"
                    add(kind_of(m.group(1), TOKENS.get(matched_token(m.group(1)), "other")), m.group(1), val, p, i + 1,
                        side, "js", usage_at_bound(lines, m.group(1), i), unt)

def scan_script_xml():
    """Bounds inside service/screen XML and groovy-like scripts of the components: maxResults / limit attributes."""
    rx = re.compile(r"\b(limit|max-results|maxResults|page-size|pageSize|max-rows|max-depth|timeout)=\"([0-9][0-9_]*)\"")
    for repo in ("mr-moqui/runtime/components/base", "mr-mantle", "mr-boss", "mr-pass", "mr-marble", "mr-l10n"):
        root = os.path.join(SRC, repo)
        for p in walk(root, (".xml",)):
            b = os.path.basename(p)
            if b.endswith("Conf.xml") or "/data/" in rel(p) or b.endswith("Data.xml"):
                continue
            try:
                lines = open(p, encoding="utf-8", errors="replace").read().split("\n")
            except OSError:
                continue
            for i, line in enumerate(lines):
                for m in rx.finditer(line):
                    el = re.findall(r"<([A-Za-z][\w:.-]*)", line)
                    eln = el[-1] if el else "?"
                    attr = m.group(1)
                    if attr in ("limit", "max-results", "maxResults") and m.group(2) in ("0", "1"):
                        continue
                    k = "time" if "timeout" in attr else ("depth" if "depth" in attr else "count")
                    add(k, f"{eln}@{attr}", m.group(2), p, i + 1, f"<{eln}> in service/screen XML", "xml-attr", "truncate" if k == "count" else "unknown")

scan_rust()
scan_conf()
scan_js()
scan_script_xml()

# de-duplicate identical rows
uniq = []
seen = set()
for r in rows:
    key = (r["file:line"], r["name"], r["value"])
    if key in seen:
        continue
    seen.add(key)
    uniq.append(r)

order = {"yes": 0, "signed-in": 1, "unknown": 2, "internal": 3}
uniq.sort(key=lambda r: (r["crate_or_component"], r["file:line"].rsplit(":", 1)[0], int(r["file:line"].rsplit(":", 1)[1])))
cols = ["kind", "name", "value", "file:line", "crate_or_component", "applies_to", "source", "at_bound", "untrusted"]
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    for r in uniq:
        w.writerow(r)

from collections import Counter
print("rows", len(uniq))
print("by source", Counter(r["source"] for r in uniq))
print("by kind", Counter(r["kind"] for r in uniq))
print("by untrusted", Counter(r["untrusted"] for r in uniq))
print("test-only const bounds (not in CSV):", len(test_only_consts))
tc = Counter(t[0].split("/src/")[0] if "/src/" in t[0] else t[0].split("/tests/")[0] for t in test_only_consts)
print("test-only const bounds by crate:", tc.most_common(15))
