#!/usr/bin/env python3
"""E5: inventory every unsafe site, FFI export and FFI import in the Rust sources of mr-moqui and mr-gpl-helper.

Counts a site the way moqui-host's test the_server_has_unsafe_code_only_at_the_listed_reviewed_sites does (the word
`unsafe` followed by `{`, `fn `, `impl `, `impl<`, `extern `, `trait `, or an `#[unsafe(` attribute; a line naming
`unsafe_code` counts once). Comments after `//` are ignored. Writes a CSV of sites and a CSV of exports.

usage: python3 -I e5_unsafe.py <src-root> <out-dir>
"""
import csv, os, re, sys

root, out = sys.argv[1], sys.argv[2]
REPOS = ["mr-moqui", "mr-gpl-helper"]
CLIENTS = {"moqui-browser", "moqui-client", "moqui-client-tauri", "moqui-desktop", "moqui-mobile",
           "tauri-plugin-sim-dialer", "tauri-plugin-sim-sms"}
WORD = re.compile(r"[A-Za-z0-9_]")
KEYS = ("fn ", "impl ", "impl<", "extern ", "trait ")
FN_RE = re.compile(r"^\s*(pub(\([^)]*\))?\s+)?(const\s+)?(async\s+)?(unsafe\s+)?(extern\s+\"[^\"]+\"\s+)?fn\s+([A-Za-z0-9_]+)")

# Heuristic tags from the site's own lines and the 15 lines above it. A tag says what the code does, not whether input
# reaches it; the untrusted column below is the inventory's judgment, kept separate.
TAGS = [
    ("jni", r"\bJNIEnv\b|\bjni::|JObject|JString|jobject|JavaVM"),
    ("objc/cocoa", r"msg_send!|objc2|NSString|cocoa::|\bId<"),
    ("win32", r"windows::|winapi|HWND|\bwindows_sys\b|CoInitialize"),
    ("cef", r"\bcef\b|cef_|Cef[A-Z]"),
    ("gtk/webkit", r"\bgtk\b|webkit|gobject|glib::"),
    ("libc-syscall", r"libc::|rustix::|nix::"),
    ("mmap", r"\bmmap|Mmap|memmap"),
    ("raw-slice", r"from_raw_parts|slice::from_raw|ptr::read|ptr::write|copy_nonoverlapping|as_ptr\(\)|\*const|\*mut"),
    ("transmute", r"transmute"),
    ("env-var", r"set_var|remove_var"),
    ("send-sync-impl", r"unsafe\s+impl(<[^>]*>)?\s+(Send|Sync)"),
    ("str-utf8-unchecked", r"from_utf8_unchecked|get_unchecked"),
    ("fork/exec", r"\bfork\b|pre_exec|setsid|setpgid|execv"),
    ("wasm", r"wasm|wasmtime|wasmer"),
    ("signal", r"\bsignal\b|sigaction|SIG[A-Z]+"),
    ("ffi-call", r"extern\s+\"C\"|ffi::|sys::"),
]


def kind_of(after, attribute):
    if attribute:
        return "attribute"
    for k, name in (("{", "block"), ("fn ", "fn"), ("impl", "impl"), ("extern ", "extern-block"), ("trait ", "trait")):
        if after.startswith(k):
            return name
    return "other"


def area_of(rel):
    parts = rel.split("/")
    if parts[0] == "mr-gpl-helper":
        return "gpl-helper", "mr-gpl-helper"
    if "/patches/" in rel:
        i = parts.index("patches")
        return "vendored-patch", parts[i + 1]
    if parts[1] == "crates":
        crate = parts[2]
        return ("client" if crate in CLIENTS else "server"), crate
    if parts[1] == "runtime" and "dev" in parts:
        return "dev-component", parts[parts.index("dev") + 1]
    return "other", parts[1]


def is_test(rel):
    name = os.path.basename(rel)
    return ("/tests/" in rel or name == "tests.rs" or name.endswith("_tests.rs") or name == "testnet.rs"
            or "/benches/" in rel or "/examples/" in rel)


sites, exports, imports = [], [], []
for repo in REPOS:
    for d, dirs, files in os.walk(os.path.join(root, repo)):
        dirs[:] = [x for x in dirs if x not in ("target", "node_modules", ".git")]
        for f in files:
            if not f.endswith(".rs"):
                continue
            path = os.path.join(d, f)
            rel = os.path.relpath(path, root)
            with open(path, encoding="utf-8", errors="replace") as fh:
                lines = fh.read().split("\n")
            area, crate = area_of(rel)
            test = is_test(rel)
            fn_name = ""
            in_cfg_test = False
            for i, line in enumerate(lines):
                m = FN_RE.match(line)
                if m:
                    fn_name = m.group(7)
                if re.match(r"\s*#\[cfg\(test\)\]", line):
                    in_cfg_test = True  # crude: rest of file after a #[cfg(test)] mod is treated as test code
                code = line.split("//")[0]
                b = code
                hits = []
                for mm in re.finditer(r"unsafe", code):
                    s, e = mm.start(), mm.end()
                    if (s > 0 and WORD.match(b[s - 1])) or (e < len(b) and WORD.match(b[e])):
                        continue
                    after = code[e:].lstrip()
                    attribute = code[:s].rstrip().endswith("#[") and after.startswith("(")
                    if attribute or after.startswith("{") or any(after.startswith(k) for k in KEYS):
                        hits.append(kind_of(after, attribute))
                if "unsafe_code" in code:
                    hits.append("lint-attr")
                if hits:
                    ctx = "\n".join(lines[max(0, i - 15): i + 4])
                    tags = [t for t, rx in TAGS if re.search(rx, ctx)]
                    reasoned = any("SAFETY:" in x for x in lines[max(0, i - 8): i + 1])
                for k in hits:
                    sites.append({
                        "repo": repo, "area": area, "crate": crate, "file": rel, "line": i + 1, "kind": k,
                        "fn": fn_name, "test_code": "yes" if (test or in_cfg_test) else "no",
                        "safety_comment": "yes" if reasoned else "no", "tags": " ".join(tags),
                        "code": line.strip()[:160],
                    })
                # exports and imports
                if "extern" not in code and "no_mangle" not in code:
                    continue
                if re.search(r"extern\s+\"(C|system|C-unwind)\"\s+fn\s", code) or re.search(r"#\[(unsafe\()?no_mangle", code):
                    name = ""
                    for j in range(i, min(i + 4, len(lines))):
                        mm = re.search(r"fn\s+([$A-Za-z0-9_]+)", lines[j])
                        if mm:
                            name = mm.group(1)
                            break
                    abi = re.search(r"extern\s+\"([^\"]+)\"", " ".join(lines[i:i + 3]))
                    exports.append({
                        "repo": repo, "area": area, "crate": crate, "file": rel, "line": i + 1,
                        "abi": abi.group(1) if abi else "", "name": name,
                        "jni": "yes" if name.startswith("Java_") else "no",
                        "no_mangle": "yes" if re.search(r"no_mangle", "\n".join(lines[max(0, i - 3): i + 1])) else "no",
                        "test_code": "yes" if (test or in_cfg_test) else "no", "code": line.strip()[:160],
                    })
                if re.search(r"^\s*(unsafe\s+)?extern\s+\"[^\"]+\"\s*\{", code):
                    imports.append({"repo": repo, "area": area, "crate": crate, "file": rel, "line": i + 1,
                                    "code": line.strip()[:160]})

os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "e5-unsafe-inventory.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(sites[0].keys()) + ["untrusted", "note"])
    w.writeheader()
    for s in sorted(sites, key=lambda s: (s["area"], s["file"], s["line"])):
        w.writerow(s)
with open(os.path.join(out, "e5-exports.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(exports[0].keys()))
    w.writeheader()
    # an `extern "C" fn` line under a `#[no_mangle]` line is one export: keep the fn line
    seen = set()
    for x in sorted(exports, key=lambda s: (s["file"], s["line"])):
        key = (x["file"], x["name"])
        if x["name"] and key in seen:
            continue
        seen.add(key)
        w.writerow(x)
with open(os.path.join(out, "e5-ffi-imports.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(imports[0].keys()) if imports else ["file"])
    w.writeheader()
    for x in imports:
        w.writerow(x)
print("sites", len(sites), "exports", len(seen), "import blocks", len(imports))
