#!/usr/bin/env python3
"""P4 Limits: grep readers and decoders with no visible bound, with a quick context judgment.

Usage: python3 -I leads.py <src_root> <out_tsv>
Writes one TSV row per hit (for the reviewer to rank and annotate); the md is written by hand from it.
"""
import os
import re
import subprocess
import sys

SRC = sys.argv[1]
OUT = sys.argv[2]
MOQUI = os.path.join(SRC, "mr-moqui")

SKIP_DIRS = {"target", "node_modules", ".git", "patches", "vendor", "tests", "fixtures", "benches", "examples"}

PATTERNS = [
    ("read_to_end", re.compile(r"\.read_to_end\(")),
    ("read_to_string(reader)", re.compile(r"\.read_to_string\(&mut")),
    ("to_bytes usize::MAX", re.compile(r"to_bytes\([^;]*usize::MAX")),
    ("hyper::body::to_bytes", re.compile(r"hyper::body::to_bytes\(")),
    ("body collect().await", re.compile(r"\.collect\(\)\s*\.await")),
    ("serde_json::from_reader", re.compile(r"serde_json::from_reader\(")),
    ("read_line", re.compile(r"\.read_line\(&mut")),
    ("lines() on reader", re.compile(r"\.lines\(\)")),
    ("read_until", re.compile(r"\.read_until\(")),
    ("unbounded channel", re.compile(r"unbounded_channel\(|crossbeam(?:_channel)?::unbounded\(|channel::unbounded\(|flume::unbounded\(|async_channel::unbounded\(")),
    ("std mpsc::channel()", re.compile(r"\bmpsc::channel\(\)")),
    ("axum Bytes/String/Json extractor", re.compile(r"(?:\b(?:body|bytes|payload|text)\s*:\s*(?:axum::body::)?(?:Bytes|String)\s*[,)])|\bJson\((?:\w+|mut \w+)\)\s*:\s*Json<")),
    ("zip archive", re.compile(r"ZipArchive::new\(|zip::read::")),
    ("tar archive", re.compile(r"tar::Archive::new\(|Archive::new\(")),
    ("decompress", re.compile(r"\b(?:GzDecoder|MultiGzDecoder|ZlibDecoder|DeflateDecoder|BrotliDecoder|brotli::Decompressor|zstd::(?:stream::)?(?:Decoder|decode_all)|ZstdDecoder|XzDecoder|Bz?2?Decoder|lz4_flex::decompress|snap::raw::Decoder)\b")),
    ("image decode", re.compile(r"image::load_from_memory|ImageReader::|image::open\(|png::Decoder::new|jpeg_decoder::Decoder|\.decode\(\)\?|resvg|usvg::Tree::from|gif::Decoder")),
    ("pdf parse", re.compile(r"lopdf::Document::load|pdf_extract|Document::load_mem")),
    ("regex from input", re.compile(r"Regex::new\((?!\s*r?#?\")|RegexBuilder::new\((?!\s*r?#?\")")),
    ("Vec::with_capacity from input", re.compile(r"Vec::with_capacity\(\s*(?:len|count|n|size|length|header\.|frame\.|u32|usize::from|[a-z_]+ as usize)")),
    ("vec![..; n] from input", re.compile(r"vec!\[[^\]]+;\s*(?:len|count|n|size|length)\s*(?:as usize)?\]")),
]

LIMIT_NEAR = re.compile(r"(\.take\(|Limited::new|max_len|MAX_|_MAX\b|LIMIT|limit|max_size|max_bytes|cap\b|too large|TooLarge|413|"
                        r"len\(\)\s*>=?|\.len\(\)\s*>|bounded|size_limit|dfa_size_limit|with_limits|Limits::|set_limits|depth)")

SOCKET_HINT = re.compile(r"(TcpStream|tcp|socket|stream|conn|upgrade|tls|Tls|accept|incoming|remote|peer|client|request|body|"
                         r"websocket|ws|resp|response|http|stdout|child|stdin)", re.I)
FILE_HINT = re.compile(r"(File::open|fs::File|std::fs|open\(|path|Path|tempfile|NamedTempFile|include_bytes|zip_file|archive)")

def rel(path):
    return os.path.relpath(path, SRC)

def crate_of(path):
    parts = rel(path).split(os.sep)
    if parts[0] == "mr-moqui" and parts[1] == "crates":
        return parts[2]
    return parts[0]

def is_test(path):
    b = os.path.basename(path)
    return b.endswith("_tests.rs") or b == "tests.rs" or b.endswith("_test.rs") or "/tests/" in path

def walk(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
        for f in files:
            if f.endswith(".rs"):
                p = os.path.join(d, f)
                if not is_test(p):
                    yield p

def test_mod_start(lines):
    for i, line in enumerate(lines):
        if line.strip() == "#[cfg(test)]" and i + 1 < len(lines) and re.match(r"\s*(pub(\(crate\))?\s+)?mod\s+\w+\s*\{", lines[i + 1]):
            return i
    return len(lines)

def enclosing_fn(lines, i):
    for j in range(i, max(-1, i - 300), -1):
        m = re.match(r"\s*(?:pub(?:\([^)]*\))?\s+)?(?:async\s+)?(?:unsafe\s+)?fn\s+(\w+)", lines[j])
        if m:
            return m.group(1), j
    return "?", i

def reach_guess(path, fn, ctx):
    p = rel(path)
    c = crate_of(path)
    local_crates = {"moqui-devkit", "moqui-release", "moqui-tui", "moqui-desktop", "moqui-mobile", "moqui-client",
                    "moqui-client-tauri", "moqui-browser", "tauri-plugin-sim-dialer", "tauri-plugin-sim-sms",
                    "moqui-embedded", "moqui-embedded-data", "moqui-ml-meta", "moqui-ml", "moqui-ml-helper",
                    "moqui-ml-proto", "moqui-helper", "mr-gpl-helper"}
    if re.search(r"(test_cmd|test_client|load_runner|devtools|ci_run|/install|release|_cmd\.rs|/command/|models_cmd|"
                 r"conf_cmd|/bin/|build\.rs|typegen|/dev_|devkit)", p):
        return "internal/local"
    if c in local_crates:
        return "internal/local"
    if re.search(r"(http|guard|serve|upload|multipart|/web/|git_http|dav|agentws|notws|grpc|receiver|edge|cluster_edge|"
                 r"xmpp|sip|rtc|smtp|imap|pop3|/mail/|channels|webhook|mcp|a2a|ipp|lsp|ssh|acme|public|pass_authority|sso|"
                 r"/term/|collab|socket|ws\b|mesh|ingest|chat_media|media|rest)", p, re.I):
        return "remote?"
    return "unknown"

def git_lines(args):
    try:
        return subprocess.run(["git", "-C", MOQUI] + args, capture_output=True, text=True, check=False).stdout.split("\n")
    except OSError:
        return []

changed_after = {l.strip() for l in git_lines(["diff", "--name-only", "4db19b6d2..HEAD"]) if l.strip()}
at_rc2 = {l.strip() for l in git_lines(["ls-tree", "-r", "--name-only", "v0.1.0-rc2"]) if l.strip()}

def demo_note(path):
    p = rel(path)
    if not p.startswith("mr-moqui/"):
        return "n/a (other repo)"
    inner = p[len("mr-moqui/"):]
    if inner in changed_after:
        return "changed after 4db19b6d2: check"
    if inner not in at_rc2:
        return "not at v0.1.0-rc2"
    return "likely applies"

rows = []
for root in (os.path.join(MOQUI, "crates"), os.path.join(SRC, "mr-gpl-helper")):
    for path in walk(root):
        try:
            lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
        except OSError:
            continue
        end = test_mod_start(lines)
        for i, line in enumerate(lines[:end]):
            s = line.strip()
            if s.startswith("//"):
                continue
            for label, rx in PATTERNS:
                if not rx.search(line):
                    continue
                window = "\n".join(lines[max(0, i - 6): i + 4])
                if label == "lines() on reader" and not re.search(r"(BufReader|reader|stdout|stream|socket|stdin|lines\(\)\s*\{|\.lines\(\)\s*$)", window):
                    continue
                if label == "lines() on reader" and re.search(r"(text|body|content|s|line|output|stdout_text|string)\.lines\(\)", line) and "BufReader" not in window:
                    continue
                if label == "tar archive" and "tar" not in window:
                    continue
                if label == "image decode" and label == "image decode" and ".decode()?" in line and not re.search(r"image|png|jpeg|gif|webp|Image", window):
                    continue
                if label == "body collect().await" and not re.search(r"(body|Body|incoming|into_body|BodyExt)", window):
                    continue
                fn, fj = enclosing_fn(lines, i)
                fn_body = "\n".join(lines[fj:min(len(lines), i + 3)])
                bounded = bool(LIMIT_NEAR.search(window))
                filelike = bool(FILE_HINT.search(window)) and not re.search(r"(TcpStream|socket|into_body|Body|upgrade)", window)
                rows.append((crate_of(path), rel(path), i + 1, label, s[:160], fn, "near-limit" if bounded else "-",
                             "file" if filelike else ("socket?" if SOCKET_HINT.search(window) else "-"),
                             reach_guess(path, fn, window), demo_note(path)))

# recursion over parsed trees with no depth check: a fn that calls itself, in parser-like files
PARSERY = re.compile(r"(parse|parser|xml|json|ast|expr|script|template|markdown|html|yaml|toml|sexp|tree|node|eval|"
                     r"render|interp|grammar|lexer|token|decode|pdu|asn|der|sdp|sip|stanza|cbor|msgpack|bencode|"
                     r"ftl|freemarker|query|filter|condition|mnode|ical|vcard|mime)", re.I)
for root in (os.path.join(MOQUI, "crates"), os.path.join(SRC, "mr-gpl-helper")):
    for path in walk(root):
        if not PARSERY.search(rel(path)):
            continue
        try:
            lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
        except OSError:
            continue
        end = test_mod_start(lines)
        starts = []
        for i, line in enumerate(lines[:end]):
            m = re.match(r"(\s*)(?:pub(?:\([^)]*\))?\s+)?(?:async\s+)?fn\s+(\w+)", line)
            if m:
                starts.append((i, len(m.group(1)), m.group(2)))
        for k, (i, indent, name) in enumerate(starts):
            stop = starts[k + 1][0] if k + 1 < len(starts) else end
            body = lines[i + 1:stop]
            sig = lines[i]
            if name in ("new", "drop", "fmt", "from", "default", "clone", "eq", "hash", "deref", "next"):
                continue
            calls = [j for j, l in enumerate(body) if re.search(r"(?:(?<![\w.:])|Self::|self\.)" + re.escape(name) + r"\(", l)
                     and not l.strip().startswith("//")]
            if not calls:
                continue
            text = sig + "\n" + "\n".join(body)
            if re.search(r"(depth|level|nest|MAX_DEPTH|DEPTH|budget|remaining|fuel|stack\.len|limit)", text):
                continue
            ln = i + 1 + calls[0] + 1
            rows.append((crate_of(path), rel(path), i + 1, "recursion w/o depth word", sig.strip()[:160], name, "-",
                         "-", reach_guess(path, name, text), demo_note(path)))

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("crate\tfile\tline\tpattern\tcode\tfn\tlimit_near\tsource_kind\treach_guess\tdemo\n")
    for r in rows:
        fh.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")

from collections import Counter
print("leads", len(rows))
print(Counter(r[3] for r in rows).most_common())
print(Counter(r[8] for r in rows).most_common())
