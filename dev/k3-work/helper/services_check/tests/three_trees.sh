#!/bin/bash
# Three stub trees for services_check.sh: a part passes; a part's build fails, so its part is not run and counts as not passed;
# a part is not in the tree, so it is not counted. Usage: bash three_trees.sh SCRIPT BASE (BASE must not exist yet).
set -u
S=$1; BASE=$2
[ -e "$BASE" ] && { echo "BASE $BASE exists: give a new folder" >&2; exit 2; }
mkdir -p "$BASE/bin" "$BASE/tool" || exit 2
printf '#!/bin/sh\n[ "$1" = -v ] && echo "tcc version 0.9.27 (stub)"\nexit 0\n' > "$BASE/bin/tcc-stub" && chmod +x "$BASE/bin/tcc-stub"
: > "$BASE/libatomic.so"
for f in lmx lmx.c lmx.lmx lmx.build; do : > "$BASE/tool/$f"; done
checks=0; fails=0
ok()  { checks=$((checks + 1)); echo "PASS $1"; }
bad() { checks=$((checks + 1)); fails=$((fails + 1)); echo "FAIL $1"; }
stub() { mkdir -p "$(dirname "$1")" && printf '#!/bin/sh\nexit %s\n' "$2" > "$1" && chmod +x "$1"; }
base_tree() {  # the required folders, and the service package, which passes
  local d
  for d in docs/com.mtk.map docs/runtime_server lmx-dev/libraries/service tools/astra_mcp tools/lmx_dev third_party/lmx_c99_compact; do
    mkdir -p "$1/$d"
  done
  stub "$1/lmx-dev/libraries/service/check.sh" 0
}
run() {  # case name, tree: keeps the output, the error output and the exit code of the run
  CC="$BASE/bin/tcc-stub" ATOMIC="$BASE/libatomic.so" bash "$S" "$BASE/tool" "$2" "$BASE/out-$1" > "$BASE/$1.out" 2> "$BASE/$1.err"
  echo $? > "$BASE/$1.rc"
  cmp -s "$BASE/out-$1/summary.txt" "$BASE/$1.out" && ok "$1: the summary file equals the output" || bad "$1: summary file differs"
}

# 1. a part passes: the service package and the cursors check, both pass
base_tree "$BASE/t1"
stub "$BASE/t1/docs/com.mtk.map/http/shared/check_cursor.sh" 0
run pass "$BASE/t1"
[ "$(cat "$BASE/pass.rc")" = 0 ] && ok "pass: exit 0" || bad "pass: exit $(cat "$BASE/pass.rc")"
grep -q '^service-package PASS ' "$BASE/pass.out" && ok "pass: service-package PASS" || bad "pass: no service-package PASS line"
grep -q '^cursors PASS ' "$BASE/pass.out" && ok "pass: cursors PASS" || bad "pass: no cursors PASS line"
[ "$(tail -n 1 "$BASE/pass.out")" = 'SERVICES 2 of 2' ] && ok "pass: last line SERVICES 2 of 2" || bad "pass: last line is $(tail -n 1 "$BASE/pass.out")"

# 2. a part's build fails: orders is not run; orders_catalogue uses the same build script, so it is not run either
base_tree "$BASE/t2"
stub "$BASE/t2/docs/com.mtk.map/http/shared/check_cursor.sh" 0
stub "$BASE/t2/docs/com.mtk.map/http/orders/build.sh" 1
stub "$BASE/t2/docs/com.mtk.map/http/orders/check.sh" 0
run buildfail "$BASE/t2"
[ "$(cat "$BASE/buildfail.rc")" = 1 ] && ok "buildfail: exit 1" || bad "buildfail: exit $(cat "$BASE/buildfail.rc")"
grep -q '^build orders FAIL ' "$BASE/buildfail.out" && ok "buildfail: build orders FAIL" || bad "buildfail: no build orders FAIL line"
grep -q '^orders not run 0 s: build orders did not pass' "$BASE/buildfail.out" && ok "buildfail: orders not run" || bad "buildfail: no orders not-run line"
grep -q '^orders_catalogue not run 0 s: build orders_catalogue did not pass' "$BASE/buildfail.out" && ok "buildfail: orders_catalogue not run" || bad "buildfail: no orders_catalogue not-run line"
[ "$(tail -n 1 "$BASE/buildfail.out")" = 'SERVICES 2 of 4' ] && ok "buildfail: last line SERVICES 2 of 4" || bad "buildfail: last line is $(tail -n 1 "$BASE/buildfail.out")"

# 3. a part is not in the tree: cursors has no script here; it is not a failure and it is not counted
base_tree "$BASE/t3"
run notintree "$BASE/t3"
[ "$(cat "$BASE/notintree.rc")" = 0 ] && ok "notintree: exit 0" || bad "notintree: exit $(cat "$BASE/notintree.rc")"
grep -q '^cursors not in this tree 0 s: docs/com.mtk.map/http/shared/check_cursor.sh is not in this tree' "$BASE/notintree.out" && ok "notintree: cursors not in this tree" || bad "notintree: no cursors not-in-tree line"
[ "$(tail -n 1 "$BASE/notintree.out")" = 'SERVICES 1 of 1' ] && ok "notintree: last line SERVICES 1 of 1" || bad "notintree: last line is $(tail -n 1 "$BASE/notintree.out")"

echo "CASES $((checks - fails)) passed of $checks"
[ "$fails" -eq 0 ]
