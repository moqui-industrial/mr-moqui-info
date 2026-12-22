#!/bin/bash
# Community Semgrep rules (semgrep/semgrep-rules, GitHub clone) over the seven repositories, offline (no network
# namespace), one run per rule set. usage: bash semgrep_community.sh <src-root> <cfg-root> <out-dir>
set -u
src=$1 cfg=$2 out=$3
sg=<work>/tools/venv/bin/semgrep
common=(--metrics=off --disable-version-check --no-git-ignore -j 4 --timeout 30 --max-target-bytes 2000000
        --exclude target --exclude node_modules --exclude .git --exclude '*.min.js' --exclude 'build/libs'
        --exclude dist --exclude 'webroot/lib' --exclude 'plans' )
run() { name=$1; shift; configs=(); for c in $1; do configs+=(--config "$cfg/$c"); done; shift
  unshare -n "$sg" scan "${common[@]}" "${configs[@]}" --sarif --output "$out/semgrep-community-$name.sarif" "$@" \
    > "$out/semgrep-community-$name.log" 2>&1; echo "$name exit $?"; }
cd "$src"
run rust "rust" mr-moqui/crates mr-gpl-helper
run js "javascript typescript" mr-moqui/runtime mr-mantle mr-boss mr-pass mr-marble mr-moqui/crates
run kotlin-java "kotlin java" mr-moqui/crates/moqui-mobile mr-moqui/crates/tauri-plugin-sim-dialer mr-moqui/crates/tauri-plugin-sim-sms
run deploy "dockerfile bash yaml" mr-moqui mr-gpl-helper mr-mantle mr-boss mr-pass mr-marble mr-l10n
run html "html" mr-moqui/runtime mr-mantle mr-boss mr-pass mr-marble
