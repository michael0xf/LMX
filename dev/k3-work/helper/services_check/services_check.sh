#!/bin/bash
# services_check.sh TOOL_DIR TREE OUT : the project's services, built and checked by the tool of TOOL_DIR.
#   TOOL_DIR  holds lmx, lmx.c, lmx.lmx and lmx.build (the tool as the generations make it); they are copied into OUT, not written.
#   TREE      a folder laid out already (this script makes no export). The parts run in it and may write there: give a copy
#             that can be thrown away.
#   OUT       a new folder, refused when it is there: the copy of the tool, the logs, the sqlite3 wrapper, one line per part,
#             and the summary.
# From the environment; nothing of any machine is written into this file:
#   CC            the TinyCC command, required; a compiler that is not TinyCC is refused. Options in it are fine.
#   ATOMIC        the libatomic file, required (its full path).
#   NODE          the node binary; default node on PATH.
#   PYTHON        a Python 3 binary; default python3 on PATH. The Commander's Python tests and the sqlite3 stand-in use it.
#   STEP_TIMEOUT  seconds for one step; default 900.
# sqlite3: the two parts that run the program (stock, orders_catalogue) use the program when it is on PATH. When it is not,
#   they use sqlite3_by_python.py beside this script, run by PYTHON, and their lines end with "(by Python's sqlite VERSION)".
#   Without the program and without the stand-in they are "not run".
# A part whose script TREE does not have is "not in this tree": not a failure, and not counted. A part whose build did not pass,
#   or whose program (node, python, sqlite3) is missing, is "not run" and counts as not passed. Nothing is written as passed
#   unless it passed.
# Output: one line per build, then one line per part, each with its seconds; then "SERVICES k of n", n being the parts that are
#   in the tree. Exit 0 only when n > 0 and k = n.
set -u
die() { echo "services_check: $*" >&2; exit 2; }
[ $# -eq 3 ] || die "usage: services_check.sh TOOL_DIR TREE OUT"
TOOL_DIR=$1; TREE=$2; OUT=$3
SELF_DIR=$(cd "$(dirname "$0")" && pwd)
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
TREE=$(cd "$TREE" && pwd)
NODE=${NODE:-node}; NODE_BIN=$(command -v "$NODE" 2>/dev/null || true)
PYTHON=${PYTHON:-python3}; PY_BIN=$(command -v "$PYTHON" 2>/dev/null || true)
mkdir -p "$OUT/tool" "$OUT/bin" "$OUT/logs" "$OUT/lines" "$OUT/status" "$OUT/built" || die "cannot make $OUT"
OUT=$(cd "$OUT" && pwd)
cp "$TOOL_DIR/lmx" "$TOOL_DIR/lmx.c" "$TOOL_DIR/lmx.lmx" "$TOOL_DIR/lmx.build" "$OUT/tool/" || die "cannot copy the tool into $OUT"
printf '#!/bin/sh\nexec %s "$@"\n' "$CC" > "$OUT/bin/cc" && chmod +x "$OUT/bin/cc" || die "cannot write the compiler wrapper"
export CC="$OUT/bin/cc" ATOMIC
[ -n "$NODE_BIN" ] && PATH="$(dirname "$NODE_BIN"):$PATH"
PATH="$OUT/bin:$PATH"; export PATH

# the sqlite3 program: the one on PATH when there is one; otherwise the stand-in beside this script, run by PYTHON
SQLITE_MODE=none; SQLITE_NOTE=""; SHIM_BIN=$OUT/shim
SHIM_PY=$SELF_DIR/sqlite3_by_python.py
SQLITE_WHY="sqlite3 is not on PATH, and no Python stand-in is available (PYTHON must run Python 3 and sqlite3_by_python.py must sit beside services_check.sh)"
if command -v sqlite3 >/dev/null 2>&1; then
  SQLITE_MODE=cli
elif [ -n "$PY_BIN" ] && [ -f "$SHIM_PY" ] && SQLITE_PY=$("$PY_BIN" "$SHIM_PY" --sqlite-version 2>/dev/null) && [ -n "$SQLITE_PY" ]; then
  SQLITE_MODE=python
  mkdir -p "$SHIM_BIN" || die "cannot make $SHIM_BIN"
  printf '#!/bin/sh\nexec "%s" "%s" "$@"\n' "$PY_BIN" "$SHIM_PY" > "$SHIM_BIN/sqlite3" && chmod +x "$SHIM_BIN/sqlite3" || die "cannot write the sqlite3 wrapper"
  SQLITE_NOTE=" (by Python's sqlite $SQLITE_PY)"
fi
if [ "$SQLITE_MODE" = python ]; then SQLITE_PATH="$SHIM_BIN:$PATH"; else SQLITE_PATH="$PATH"; fi

M=docs/com.mtk.map; H=$M/http/shared; ORD=$M/http/orders; N=$M/lmx_commander/native
TOOL=$OUT/tool/lmx; LOG=$OUT/logs; RESULTS=$OUT/lines; STATUS=$OUT/status; BUILT=$OUT/built; LIMIT=${STEP_TIMEOUT:-900}

# a step runs in TREE: NAME for its log, then the command; it sets STEP_RC, STEP_SECS and STEP_LAST (the log's last line)
step() {
  local sname=$1 s; shift; s=$(date +%s)
  ( cd "$TREE" && timeout "$LIMIT" "$@" ) > "$LOG/$sname.log" 2>&1; STEP_RC=$?
  STEP_SECS=$(( $(date +%s) - s ))
  STEP_LAST=$(grep -av '^[[:space:]]*$' "$LOG/$sname.log" | tail -n 1 | cut -c1-200)
}
# a part's result: KEY, its status (PASS, FAIL, NOTRUN or ABSENT), and its line; the summary reads both
record() { printf '%s\n' "$3" > "$RESULTS/$1"; printf '%s\n' "$2" > "$STATUS/$1"; }
# true when the script is in TREE
present() { [ -f "$TREE/$1" ]; }
# waits until build NAME has its decision; true when it passed
built() {
  while [ ! -e "$BUILT/ok.$1" ] && [ ! -e "$BUILT/fail.$1" ] && [ ! -e "$BUILT/skip.$1" ]; do sleep 1; done
  [ -e "$BUILT/ok.$1" ]
}
# why a part cannot run, empty when it can: first its builds in order, then the program it needs
reason() {  # NEED (node, python, sqlite or empty), then the builds it needs
  local need=$1 b; shift
  for b in "$@"; do built "$b" || { echo "build $b did not pass"; return 0; }; done
  case $need in
    node) [ -n "$NODE_BIN" ] || echo "node is not found: set NODE to the node binary" ;;
    python) [ -n "$PY_BIN" ] || echo "python is not found: set PYTHON to a Python 3 binary" ;;
    sqlite) [ "$SQLITE_MODE" != none ] || echo "$SQLITE_WHY" ;;
  esac
  return 0
}
# a build: NAME, its script (relative to TREE), why it is not run (empty to run it), then the command
build() {
  local name=$1 script=$2 why=$3; shift 3
  if ! present "$script"; then
    : > "$BUILT/skip.$name"; record "build-$name" ABSENT "build $name not in this tree 0 s: $script is not in this tree"; return 0
  fi
  if [ -n "$why" ]; then
    : > "$BUILT/skip.$name"; record "build-$name" NOTRUN "build $name not run 0 s: $why"; return 0
  fi
  step "build-$name" "$@"
  if [ "$STEP_RC" -eq 0 ]; then
    : > "$BUILT/ok.$name"; record "build-$name" PASS "build $name PASS $STEP_SECS s"
  else
    : > "$BUILT/fail.$name"; record "build-$name" FAIL "build $name FAIL $STEP_SECS s (exit $STEP_RC): $STEP_LAST"
  fi
  return 0
}
# a part: KEY, its script (relative to TREE), why it is not run (empty to run it), its note, then the command
service() {
  local key=$1 script=$2 why=$3 note=$4; shift 4
  if ! present "$script"; then
    record "$key" ABSENT "$key not in this tree 0 s: $script is not in this tree"; return 0
  fi
  if [ -n "$why" ]; then record "$key" NOTRUN "$key not run 0 s: $why"; return 0; fi
  step "$key" "$@"
  if [ "$STEP_RC" -eq 0 ]; then record "$key" PASS "$key PASS $STEP_SECS s$note"
  else record "$key" FAIL "$key FAIL $STEP_SECS s$note (exit $STEP_RC): $STEP_LAST"; fi
  return 0
}
# the stock product must print a line; it is waited for up to 60 seconds, then it is stopped
first_line() {  # the stock folder
  local f=$LOG/stock-first.log i=0 pid ok=1
  : > "$f"
  ( cd "$1" && exec ./product/lmx ) > "$f" 2>&1 &
  pid=$!
  while [ ! -s "$f" ] && [ "$i" -lt 300 ] && kill -0 "$pid" 2>/dev/null; do sleep 0.2; i=$((i+1)); done
  [ -s "$f" ] && ok=0
  kill "$pid" 2>/dev/null; wait "$pid" 2>/dev/null
  return $ok
}

# the parts: one chain each; the chains run side by side, and a part waits only for the builds and programs it needs
chain_wwm() {
  build wwm "$M/http/app/check/build.sh" "" env MODULES="$M/http/address.lm2 lmx-dev/libraries/door/json/values.lm2" EXTRA_PACKAGES="door wwm" PROGRAM="$H/program.lm2" sh "$M/http/app/check/build.sh" "$TOOL" "$OUT/wwm"
  ( service wwm_stress "$H/check.mjs" "$(reason node wwm)" "" env LMX_WWM_STRESS=1 "$NODE_BIN" "$H/check.mjs" "$OUT/wwm/product/lmx" ) &
  service wwm "$H/check.mjs" "$(reason node wwm server)" "" "$NODE_BIN" "$H/check.mjs" "$OUT/wwm/product/lmx" "$OUT/help"
  wait
}
chain_server() {
  build server docs/runtime_server/native/build.sh "" sh docs/runtime_server/native/build.sh "$OUT/tool" "$OUT/help"
  ( service server docs/runtime_server/native/check.sh "$(reason "" server)" "" sh docs/runtime_server/native/check.sh "$OUT/help" --development ) &
  service provider tools/astra_mcp/native/check.mjs "$(reason node server)" "" "$NODE_BIN" tools/astra_mcp/native/check.mjs "$OUT/help/astra/product/lmx"
  wait
}
chain_cursors() { service cursors "$H/check_cursor.sh" "" "" sh "$H/check_cursor.sh" "$TOOL" "$OUT/cursors"; }
chain_package() { service service-package lmx-dev/libraries/service/check.sh "" "" sh lmx-dev/libraries/service/check.sh "$TOOL"; }
chain_stock() {
  build generator lmx-dev/libraries/service/generator/build.sh "" sh lmx-dev/libraries/service/generator/build.sh "$TOOL" "$OUT/gen"
  build stock lmx-dev/libraries/service/build.sh "$(reason "" generator)" env SERVICE_GENERATOR="$OUT/gen/product/lmx" BUILD_CATALOGUE=0 sh lmx-dev/libraries/service/build.sh "$TOOL" lmx-dev/libraries/service/tests/stock.lmx "$OUT/stock"
  local why script=lmx-dev/libraries/service/tests/stock.sh
  why=$(reason "" generator stock); [ -n "$why" ] || why=$(reason sqlite)
  if [ -z "$why" ] && present "$script" && ! first_line "$OUT/stock"; then why="the stock product printed no line within 60 s"; fi
  service stock "$script" "$why" "$SQLITE_NOTE" env "PATH=$SQLITE_PATH" sh "$script" "$OUT/stock"
}
chain_orders() {
  build orders "$ORD/build.sh" "" sh "$ORD/build.sh" "$TOOL" "$OUT/orders"
  service orders "$ORD/check.sh" "$(reason "" orders)" "" sh "$ORD/check.sh" "$OUT/orders"
}
chain_orders_catalogue() {
  build orders_catalogue "$ORD/build.sh" "" env BUILD_CATALOGUE=1 sh "$ORD/build.sh" "$TOOL" "$OUT/orders1"
  local why; why=$(reason "" orders_catalogue); [ -n "$why" ] || why=$(reason sqlite)
  service orders_catalogue "$ORD/check.sh" "$why" "$SQLITE_NOTE" env "PATH=$SQLITE_PATH" sh "$ORD/check.sh" "$OUT/orders1"
}
chain_commander() {
  # the Commander's whole check (by Astra) builds the Commander itself, then runs its PTY and L2 tests; it needs python3.
  # check.sh passes the environment on, so the 100 000-file stress of the file operations is switched on here.
  # Its own limit: COMMANDER_TIMEOUT seconds, default 1800.
  # the commander step alone takes a GCC wrapper (the postgresql extension refuses TinyCC by its CMakeLists: strict C99 with GCC or Clang); the rest keeps TinyCC.
  ( LIMIT=${COMMANDER_TIMEOUT:-1800}; printf '#!/bin/sh\nexec gcc -O1 -w "$@"\n' > "$OUT/bin/gcc1" && chmod +x "$OUT/bin/gcc1" || die "cannot write the gcc wrapper"; service commander "$N/check.sh" "$(reason python)" "" env CC="$OUT/bin/gcc1" ATOMIC=-latomic PATH="/home/mtk/.local/opt/lmx-cmake/lib/python3.10/site-packages/cmake/data/bin:$PATH" LMX_FS_STRESS=100000 LMX_TEST_100K=1 sh "$N/check.sh" "$TOOL" ) &
  wait
}

trap 'kill $(jobs -p) 2>/dev/null; exit 130' INT TERM
chain_wwm & chain_server & chain_cursors & chain_package & chain_stock & chain_orders & chain_orders_catalogue & chain_commander &
wait

# the summary: the builds, then the parts, in a fixed order; a part with no result is not run
BUILDS="build-generator build-server build-wwm build-stock build-orders build-orders_catalogue"
SERVICES="server provider wwm wwm_stress cursors service-package stock orders orders_catalogue commander"
: > "$OUT/summary.txt"
for key in $BUILDS $SERVICES; do
  if [ -s "$RESULTS/$key" ]; then cat "$RESULTS/$key"; else echo "$key not run 0 s: no result was written"; fi | tee -a "$OUT/summary.txt"
done
n=0; k=0
for key in $SERVICES; do
  st=$(cat "$STATUS/$key" 2>/dev/null || echo NOTRUN)
  [ "$st" = ABSENT ] && continue
  n=$((n+1))
  [ "$st" = PASS ] && k=$((k+1))
done
echo "SERVICES $k of $n" | tee -a "$OUT/summary.txt"
if [ "$n" -eq 0 ]; then echo "services_check: no service is in this tree" >&2; exit 1; fi
[ "$k" -eq "$n" ]
