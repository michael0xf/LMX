#!/bin/bash
# services_check.sh TOOL_DIR TREE OUT : the project's services, built and checked by the tool of TOOL_DIR.
#   TOOL_DIR  holds lmx, lmx.c, lmx.lmx and lmx.build (the tool as the generations make it); they are copied into OUT, not written.
#   TREE      a folder laid out already (this script makes no export). The parts run in it and may write there: give a copy
#             that can be thrown away.
#   OUT       a new folder, refused when it is there: the copy of the tool, the logs, one line a part, the summary.
# From the environment; nothing of any machine is written here:
#   CC            the TinyCC command, required; a compiler that is not TinyCC is refused. Options in it are fine.
#   ATOMIC        the libatomic file, required (its full path).
#   NODE          the node binary; default: node on PATH. The parts that need it say so when it is missing.
#   STEP_TIMEOUT  seconds for one step; default 900.
#   sqlite3       the catalogue variant of the orders needs it on PATH; without it that part is «not run».
# A part that needs nothing of another part runs side by side with the others. A part whose build did not pass, or whose
# program or file is missing, is «not run» and counts as not passed: it is never written as passed.
# Output: one line a part with its seconds, the builds too; then «SERVICES k of n» (n services). Exit 0 only when k = n.
set -u
die() { echo "services_check: $*" >&2; exit 2; }
[ $# -eq 3 ] || die "usage: services_check.sh TOOL_DIR TREE OUT"
TOOL_DIR=$1; TREE=$2; OUT=$3
[ -e "$OUT" ] && die "OUT $OUT is there: give a new folder"
for f in lmx lmx.c lmx.lmx lmx.build; do
  [ -f "$TOOL_DIR/$f" ] || die "TOOL_DIR lacks $f (the tool is lmx, lmx.c, lmx.lmx and lmx.build)"
done
for d in docs/com.mtk.map docs/runtime_server lmx-dev/libraries/service tools/astra_mcp tools/lmx_dev third_party/lmx_c99_compact; do
  [ -d "$TREE/$d" ] || die "TREE lacks $d"
done
[ -n "${CC:-}" ] || die "CC is not set: give the TinyCC command, e.g. CC='<tcc> -B<its lib folder>'"
$CC -v 2>&1 | head -n 1 | grep -qi tcc || die "CC is not TinyCC: $CC"
[ -n "${ATOMIC:-}" ] && [ -f "$ATOMIC" ] || die "ATOMIC must name the libatomic file (its full path)"
NODE=${NODE:-node}; NODE_BIN=$(command -v "$NODE" 2>/dev/null || true)
SQLITE_BIN=$(command -v sqlite3 2>/dev/null || true)
mkdir -p "$OUT/tool" "$OUT/bin" "$OUT/logs" "$OUT/lines" || die "cannot make $OUT"
cp "$TOOL_DIR/lmx" "$TOOL_DIR/lmx.c" "$TOOL_DIR/lmx.lmx" "$TOOL_DIR/lmx.build" "$OUT/tool/" || die "cannot copy the tool into $OUT"
printf '#!/bin/sh\nexec %s "$@"\n' "$CC" > "$OUT/bin/cc" && chmod +x "$OUT/bin/cc" || die "cannot write the compiler wrapper"
export CC="$OUT/bin/cc" ATOMIC
[ -n "$NODE_BIN" ] && PATH="$(dirname "$NODE_BIN"):$PATH"
[ -n "$SQLITE_BIN" ] && PATH="$(dirname "$SQLITE_BIN"):$PATH"
PATH="$OUT/bin:$PATH"; export PATH

M=docs/com.mtk.map; H=$M/http/shared; TOOL=$OUT/tool/lmx
LOG=$OUT/logs; LINES=$OUT/lines; LIMIT=${STEP_TIMEOUT:-900}

# one step in TREE: $1 the name of its log, the rest the command; sets STEP_RC, STEP_SECS and STEP_LAST (the last line of its log)
step() {
  local name=$1 s; shift; s=$(date +%s)
  ( cd "$TREE" && timeout "$LIMIT" "$@" ) > "$LOG/$name.log" 2>&1; STEP_RC=$?
  STEP_SECS=$(( $(date +%s) - s ))
  STEP_LAST=$(grep -av '^[[:space:]]*$' "$LOG/$name.log" | tail -n 1 | cut -c1-200)
}
# one line: $1 its key (also the name of its file), $2 the line
say() { printf '%s\n' "$2" > "$LINES/$1"; }
# a build is decided by a marker in OUT: ok.NAME, fail.NAME or skip.NAME; built waits for the decision and is true when it passed
built() {
  while [ ! -e "$OUT/ok.$1" ] && [ ! -e "$OUT/fail.$1" ] && [ ! -e "$OUT/skip.$1" ]; do sleep 1; done
  [ -e "$OUT/ok.$1" ]
}
# a build: $1 its name, $2 why it is not run (empty to run it), the rest the command
build() {
  local name=$1 why=$2; shift 2
  if [ -n "$why" ]; then : > "$OUT/skip.$name"; say "build-$name" "build $name not run 0 s: $why"; return; fi
  step "build-$name" "$@"
  if [ "$STEP_RC" -eq 0 ]; then : > "$OUT/ok.$name"; say "build-$name" "build $name PASS $STEP_SECS s"
  else : > "$OUT/fail.$name"; say "build-$name" "build $name FAIL $STEP_SECS s (exit $STEP_RC): $STEP_LAST"; fi
}
# why a part cannot run: the first of its builds that did not pass; node, when it needs node and it is not there
reason() {  # $1 "node" or empty; the rest: the builds it needs
  local need=$1 b; shift
  for b in "$@"; do built "$b" || { echo "build $b did not pass"; return; }; done
  if [ "$need" = node ] && [ -z "$NODE_BIN" ]; then echo "node is not found: set NODE to the node binary"; fi
  return 0
}
# a service: $1 its key (also the name of its file), $2 why it is not run (empty to run it), the rest the check
service() {
  local key=$1 why=$2; shift 2
  if [ -n "$why" ]; then say "$key" "$key not run 0 s: $why"; return; fi
  step "$key" "$@"
  if [ "$STEP_RC" -eq 0 ]; then say "$key" "$key PASS $STEP_SECS s"
  else say "$key" "$key FAIL $STEP_SECS s (exit $STEP_RC): $STEP_LAST"; fi
}
# the stock product starts in its folder and must print a line within 60 seconds; then it is stopped
first_line() {  # $1 the stock folder
  local f=$LOG/stock-first.log i=0 pid ok=1
  : > "$f"
  ( cd "$1" && exec ./product/lmx ) > "$f" 2>&1 &
  pid=$!
  while [ ! -s "$f" ] && [ "$i" -lt 300 ] && kill -0 "$pid" 2>/dev/null; do sleep 0.2; i=$((i+1)); done
  [ -s "$f" ] && ok=0
  kill "$pid" 2>/dev/null; wait "$pid" 2>/dev/null
  return $ok
}

# the parts: one chain each; the chains run side by side, a part of a chain waits only for the builds it needs
chain_wwm() {
  build wwm "" env MODULES="$M/http/address.lm2 lmx-dev/libraries/door/json/values.lm2" EXTRA_PACKAGES="door wwm" PROGRAM="$H/program.lm2" sh "$M/http/app/check/build.sh" "$TOOL" "$OUT/wwm"
  ( service wwm_stress "$(reason node wwm)" env LMX_WWM_STRESS=1 "$NODE_BIN" "$H/check.mjs" "$OUT/wwm/product/lmx" ) &
  service wwm "$(reason node wwm server)" "$NODE_BIN" "$H/check.mjs" "$OUT/wwm/product/lmx" "$OUT/help"
  wait
}
chain_server() {
  build server "" sh docs/runtime_server/native/build.sh "$OUT/tool" "$OUT/help"
  ( service server "$(reason "" server)" sh docs/runtime_server/native/check.sh "$OUT/help" --development ) &
  ( service provider "$(reason node server)" "$NODE_BIN" tools/astra_mcp/native/check.mjs "$OUT/help/astra/product/lmx" ) &
  wait
}
chain_cursors() { service cursors "" sh "$H/check_cursor.sh" "$TOOL" "$OUT/cursors"; }
chain_package() { service service-package "" sh lmx-dev/libraries/service/check.sh "$TOOL"; }
chain_stock() {
  build generator "" sh lmx-dev/libraries/service/generator/build.sh "$TOOL" "$OUT/gen"
  local why; why=$(reason "" generator)
  build stock "$why" env SERVICE_GENERATOR="$OUT/gen/product/lmx" BUILD_CATALOGUE=0 sh lmx-dev/libraries/service/build.sh "$TOOL" lmx-dev/libraries/service/tests/stock.lmx "$OUT/stock"
  [ -n "$why" ] || why=$(reason "" stock)
  if [ -z "$why" ] && ! first_line "$OUT/stock"; then why="the stock product printed no line within 60 s (logs/stock-first.log)"; fi
  service stock "$why" sh lmx-dev/libraries/service/tests/stock.sh "$OUT/stock"
}
chain_orders() {
  build orders "" sh "$M/http/orders/build.sh" "$TOOL" "$OUT/orders"
  service orders "$(reason "" orders)" sh "$M/http/orders/check.sh" "$OUT/orders"
}
chain_orders_catalogue() {
  local why=""
  [ -n "$SQLITE_BIN" ] || why="sqlite3 is not on PATH: the catalogue of the orders needs it"
  build orders_catalogue "$why" env BUILD_CATALOGUE=1 sh "$M/http/orders/build.sh" "$TOOL" "$OUT/orders1"
  [ -n "$why" ] || why=$(reason "" orders_catalogue)
  service orders_catalogue "$why" sh "$M/http/orders/check.sh" "$OUT/orders1"
}
chain_commander() {
  local t="$M/lmx_commander/native/tests/operations.sh" why=""
  [ -f "$TREE/$t" ] || why="$t is not in this tree"
  ( service commander_small "$why" sh "$t" "$TOOL" ) &
  ( service commander_stress "$why" env LMX_FS_STRESS=100000 sh "$t" "$TOOL" ) &
  wait
}

trap 'kill $(jobs -p) 2>/dev/null; exit 130' INT TERM
chain_wwm & chain_server & chain_cursors & chain_package & chain_stock & chain_orders & chain_orders_catalogue & chain_commander &
wait

# the lines in a fixed order; the services are the lines without "build-"; the last line counts them
BUILDS="build-generator build-server build-wwm build-stock build-orders build-orders_catalogue"
SERVICES="server provider wwm wwm_stress cursors service-package stock orders orders_catalogue commander_small commander_stress"
: > "$OUT/summary.txt"
for key in $BUILDS $SERVICES; do
  if [ -s "$LINES/$key" ]; then line=$(cat "$LINES/$key"); else line="$key not run 0 s: no result was written"; fi
  echo "$line" | tee -a "$OUT/summary.txt"
done
n=0; k=0
for key in $SERVICES; do
  n=$((n+1))
  case "$(cat "$LINES/$key" 2>/dev/null)" in "$key PASS "*) k=$((k+1)) ;; esac
done
echo "SERVICES $k of $n" | tee -a "$OUT/summary.txt"
if [ "$k" -eq "$n" ]; then exit 0; fi
exit 1
