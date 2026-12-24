#!/bin/bash
# Makes the tree a wave reads: shared clones of the release set at the commits of the live checkouts. Usage: snapshot.sh <mr-moqui> <base> <wave>
set -e
M=$1; T=$2/tree-w$3; [ -e "$T" ] && { echo "$T exists"; exit 1; }
git clone -q --shared "$M" "$T"
for r in mr-mantle mr-boss mr-marble mr-pass mr-l10n; do git clone -q --shared "$M/runtime/components/addon/$r" "$T/runtime/components/addon/$r"; done
git clone -q --shared "$M/helpers/mr-gpl-helper" "$T/helpers/mr-gpl-helper"
for d in . runtime/components/addon/mr-{mantle,boss,marble,pass,l10n} helpers/mr-gpl-helper; do n=$(basename $(realpath $M/$d)); echo "$n $(git -C $T/$d rev-parse HEAD)"; done > "$2/commits-w$3.txt"
