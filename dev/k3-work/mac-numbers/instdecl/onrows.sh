#!/bin/sh
# onrows.sh GEN OUT TABLE NAME…: the named rows of TABLE by a tool (GEN: 3/lmx and sources/, copied, not changed), then own_judge.
# OUT under build/mac-numbers/, must not exist; from the root, through window.py.
set -e
ROOT=$PWD
GEN=$(cd "$1" && pwd)
mkdir -p "$(dirname "$2")"
mkdir "$2"
D=$(cd "$2" && pwd)
TABLE=$3
shift 3
mkdir -p "$D/gen" "$D/tree" "$D/vendor"
git archive HEAD lmx-dev/libraries third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$D/tree"
cp -R "$GEN/3" "$D/gen/3"
cp -R "$GEN/sources" "$D/gen/sources"
for name in "$@"; do grep "^$name	" "$TABLE" >> "$D/rows.tsv"; done
for d in "$ROOT"/third_party/lmx_c99_compact/vendor/*; do
  case ${d##*/} in libbf|decnumber) cp -R "$D/tree/third_party/lmx_c99_compact/vendor/${d##*/}" "$D/vendor/" ;; *) ln -s "$d" "$D/vendor/${d##*/}" ;; esac
done
ln -s "$ROOT/third_party/sljit" "$D/../sljit" 2>/dev/null || true
LMX_PACKAGES=$D/tree/lmx-dev/libraries LMX_LIBRARIES=$D/vendor LMX_CASE_PREPARE=old sh dev/k3-work/mac/mac_acceptance.sh "$D/gen" "$D/out" --table "$D/rows.tsv" --jobs 1 > "$D/acc.log" 2>&1 || true
cut -c1-200 "$D/acc.log" | grep '| \|=== '
sh tools/lmx_dev/own_judge.sh "$D/out" "$D/rows.tsv" 2>&1 | tail -15 || true
