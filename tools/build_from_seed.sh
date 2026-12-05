#!/bin/bash
# Build the tool, the frontend bundle and the runtime objects of the L2 chain from seed/ with gcc alone (no LMX
# binary), into a NEW folder build2/seed-build/LABEL with the file names dev/leaf_writer/opus/l1/lw_build.sh expects.
# seed/README.md explains the seed; tools/seed_refresh.sh makes it. Opus, 4 Dec 2026 (the author's rule: the C snapshot
# of the kernel is in git, nothing else of build2/ is).
#
#   bash tools/build_from_seed.sh [--env] [--label NAME]
#
# --env     print only the path of seed.env on stdout (all other messages go to stderr); the build scripts source it.
# --label   the folder name under build2/seed-build/ (default: seed-<12 hex of the manifest hash>). A folder with a
#           finished build of the same seed is reused; a folder that exists without DONE is refused, never deleted.
# The common machine.lock.d is held during the gcc steps unless LMX_SEED_LOCK_HELD=1 (the caller already holds it).
# LMX_GCC names the compiler (default: the one the recipes record, then gcc from PATH).
set -u
say() { echo "$@" >&2; }
env_only=0; label=""
while [[ $# -gt 0 ]]; do
  case $1 in
    --env) env_only=1; shift ;;
    --label) label=${2:-}; shift 2 ;;
    *) say "usage: bash tools/build_from_seed.sh [--env] [--label NAME]"; exit 2 ;;
  esac
done
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
R=$(cd "$HERE/.." && { pwd -W 2>/dev/null || pwd; })
[[ $R != *" "* ]] || { say "SEED-REFUSED: the root path holds a space: $R"; exit 2; }
# One rule per platform (the old project's principle: one description, the host picks the platform; no case per file).
# TARGET names the seed: win = seed/, linux = seed/linux/ (its own C, headers, manifest and base stage seed/linux/base;
# refresh-probe makes all of them from the cross-target probe stage).
TARGET=${LMX_SEED_TARGET:-}
HOST_UNAME=$(uname -s 2>/dev/null || echo unknown)
if [[ -z $TARGET ]]; then
  case "$HOST_UNAME" in
    MINGW*|MSYS*|CYGWIN*) TARGET=win ;;
    # Darwin uses the linux (POSIX) seed: same L2_OS_TARGET=default C, pthread, no Win32.
    # A separate seed/darwin/ is not required for the first Mac self-build (5 Dec 2026).
    Linux|Darwin) TARGET=linux ;;
    *) say "SEED-REFUSED: unknown host $HOST_UNAME; set LMX_SEED_TARGET=win|linux"; exit 6 ;;
  esac
fi
export LMX_SEED_TARGET=$TARGET
STRIP_DEBUG="-Wl,--strip-debug"
if [[ $TARGET == win ]]; then SD=$R/seed; DEFAULT_CC=C:/Qt/Tools/mingw1310_64/bin/gcc.exe; OSC=""; OSL=""; OSL_TOOL="-lshell32 -lbcrypt"
else SD=$R/seed/$TARGET; DEFAULT_CC=gcc
  # the Linux delivery's flags (dev/linux_bootstrap/README.md): POSIX feature macros at compile time, -pthread at compile and link
  OSC="-D_POSIX_C_SOURCE=200809L -D_DEFAULT_SOURCE -pthread"; OSL="-pthread"; OSL_TOOL="-pthread"
  if [[ $HOST_UNAME == Darwin ]]; then
    # Apple clang + fortified headers need fortify off; Apple ld has no --strip-debug (tools/darwin_cc.sh).
    DEFAULT_CC=$R/tools/darwin_cc.sh
    OSC="$OSC -D_FORTIFY_SOURCE=0"
    STRIP_DEBUG="-Wl,-S"
  fi
fi
[[ -f $SD/MANIFEST.tsv ]] || { say "SEED-REFUSED: there is no seed for the $TARGET target ($SD/MANIFEST.tsv)"; exit 6; }
# The interpreter that actually runs: on Windows `python3` may resolve to a foreign broken
# one (the OSGeo case, 5 Dec 2026) -- take the first candidate that passes a start test.
PYBIN=
for _c in python3 python; do
  if command -v "$_c" >/dev/null 2>&1 && "$_c" -I -B -c pass >/dev/null 2>&1; then PYBIN=$(command -v "$_c"); break; fi
done
[ -n "$PYBIN" ] || { say "SEED-REFUSED: no python (3.8 or newer)"; exit 6; }
PY="$PYBIN -I -B $R/tools/seed_tool.py"
$PY verify >&2 || { say "SEED-REFUSED: $SD differs from its MANIFEST.tsv"; exit 6; }
[[ -n $label ]] || { if [[ $TARGET == win ]]; then label=seed-$($PY hash) || exit 6; else label=seed-$TARGET-$($PY hash) || exit 6; fi; }
[[ $label =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]] || { say "SEED-REFUSED: invalid label $label"; exit 2; }
OUT=$R/build2/seed-build/$label
finish_env() {
  if [[ $env_only == 1 ]]; then echo "$OUT/seed.env"; else say "seed build ready: $OUT/seed.env"; fi
}
if [[ -e $OUT/DONE ]]; then
  [[ $(cat "$OUT/DONE") == "$($PY hash)" ]] || { say "SEED-REFUSED: $OUT was built from another seed"; exit 5; }
  say "seed build reused: $OUT"; finish_env; exit 0
fi
[[ ! -e $OUT ]] || { say "SEED-REFUSED: $OUT exists without DONE (a stopped build); remove it or pass another --label"; exit 5; }

# The compiler as the recipes choose it (LM_CC, then CC, then the host default); LMX_GCC wins over all of them.
GCC=${LMX_GCC:-${LM_CC:-${CC:-$DEFAULT_CC}}}
[[ -x $GCC ]] || GCC=$(command -v "$GCC") || GCC=$(command -v gcc) || { say "SEED-REFUSED: no compiler ($GCC; set LMX_GCC)"; exit 6; }

LOCK=$R/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
if [[ ${LMX_SEED_LOCK_HELD:-0} != 1 ]]; then
  mkdir -p "$(dirname "$LOCK")"
  mkdir "$LOCK" 2>/dev/null || { say "SEED-REFUSED: machine.lock.d exists (another producer holds the machine)"; exit 4; }
  echo "seed build $label $$, $(date '+%H:%M:%S')" > "$LOCK.seed.txt" 2>/dev/null
  trap 'rm -f "$LOCK.seed.txt"; rmdir "$LOCK" 2>/dev/null' EXIT
fi
mkdir -p "$OUT/logs" || exit 5
cp -r "$SD/headers" "$OUT/headers" || exit 5
# RT0, when the seed has one of its own (the Windows seed does: the runtime of the base stage s2k04); otherwise the seed's runtime is RT0.
HAVE_RT0=0
if [[ -d $SD/rt0 ]]; then HAVE_RT0=1; cp -r "$SD/rt0/headers" "$OUT/rt0-headers" || exit 5; fi
H=$OUT/headers
C=$SD/c

STRICT="-Wall -Wextra -Werror=implicit-function-declaration -Werror=implicit-int -Werror=incompatible-pointer-types -Werror=discarded-qualifiers"
PARAMS="--param ggc-min-heapsize=16384 --param ggc-min-expand=20"
# The renames of a source that becomes a library of the hosted runtime (the l2trans.o and lmxtool.o recipes).
HOSTED="-Dmain=l2_generated_main -Dlmx_root_launch=l2_driver_root_launch -Dlmx_root_launch_tapped=l2_driver_root_launch_tapped -Dlmx_merge_owned=l2_driver_merge_owned -Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned -Dlmx_merge_used_owned=l2_driver_merge_used_owned -Dlmx_service_post=l2_driver_service_post"

PS="powershell -NoProfile -ExecutionPolicy Bypass -File $R/dev/acceptance/guarded_build.ps1"
step() {   # step NAME args...: one gcc run under the commit watchdog of the recipes (floor 600 MB), when it exists
  local name=$1; shift
  local log=$OUT/logs/$name.log rc started=$SECONDS
  if command -v powershell >/dev/null 2>&1 && [[ -f $R/dev/acceptance/guarded_build.ps1 ]]; then
    $PS -Tool "$GCC" -Dir "$OUT" -Log "$log" -Out "$log.guard" -FloorMB 600 -ToolArgs "$*"; rc=$?
  else
    "$GCC" "$@" > "$log" 2> "$log.err"; rc=$?
  fi
  say "$name exit $rc, $((SECONDS - started)) s"
  if [[ $rc != 0 ]]; then say "SEED-BUILD-STOPPED at $name; log $log"; tail -n 8 "$log" "$log.err" >&2 2>/dev/null; exit 3; fi
}
mkdir -p "$OUT/opus-seed-feh01" "$OUT/opus-seed-rt02" "$OUT/opus-seed-tool01" || exit 5
F=$OUT/opus-seed-feh01; RT=$OUT/opus-seed-rt02; RT0=$RT; TL=$OUT/opus-seed-tool01
say "seed build $label ($TARGET target): compiler $GCC, $(date '+%H:%M:%S')"
step l1trans -pipe -std=c99 -O0 $STRICT $PARAMS $OSC -I $H $C/backend.c -o $F/l1trans.exe
step l2_libc -pipe -std=c99 -O2 -fstrict-aliasing -DLMX_OBSERVE_WALK=0 $STRICT -I $H $PARAMS $OSC -c $C/l2_libc.c -o $F/l2_libc.o
step driver -pipe -std=c99 -O2 -fstrict-aliasing -DLMX_OBSERVE_WALK=0 $STRICT -I $H $PARAMS $OSC -c $C/driver.c -o $RT/driver.o
step driver-observe -pipe -std=c99 -O2 -fstrict-aliasing -DLMX_OBSERVE_WALK=1 $STRICT -I $H $PARAMS $OSC -c $C/driver.c -o $RT/driver-observe.o
# RT0: the runtime object of the BASE stage's generation (s2k04 rt02), which lw_build.sh links into the new tool; it is compiled
# against its own headers, not against the stage headers above (seed/README.md).
if [[ $HAVE_RT0 == 1 ]]; then
  mkdir -p "$OUT/opus-seed-rt0" || exit 5; RT0=$OUT/opus-seed-rt0
  step rt0-driver -pipe -std=c99 -O2 -fstrict-aliasing -DLMX_OBSERVE_WALK=0 $STRICT -I $OUT/rt0-headers $PARAMS $OSC -c $SD/rt0/driver.c -o $RT0/driver.o
fi
step l2trans -pipe -std=c99 -O2 -fno-strict-aliasing -DLMX_OBSERVE_WALK=0 $STRICT -I $H $PARAMS $OSC $HOSTED -c $C/l2trans.c -o $F/l2trans.o
step l2trans-link $F/l2trans.o $RT/driver.o $F/l2_libc.o $OSL $STRIP_DEBUG -o $F/l2trans-host.exe
cp "$F/l2trans-host.exe" "$F/l2trans.exe" || exit 5
printf '0 entry 0 --\n' > "$F/launch.txt"   # the words of the driver that hosts the frontend (the bundle's launch declaration)
step lmxtool -pipe -std=c99 -O0 -DLMX_OBSERVE_WALK=0 $STRICT -I $H $PARAMS $OSC $HOSTED -c $C/lmxtool.c -o $TL/lmxtool.o
step lmxtool-link $TL/lmxtool.o $RT/driver.o $F/l2_libc.o $OSL_TOOL $STRIP_DEBUG -o $TL/lmxtool-tool.exe

$PY base "$OUT/base-stage" >&2 || { say "SEED-BUILD-STOPPED: the base stage"; exit 3; }
$PY compare "$OUT" > "$OUT/products-compare.txt"; compare_rc=$?
cat "$OUT/products-compare.txt" >&2
{
  echo "LW_SEED_ROOT=$OUT"
  echo "LW_SEED_T1=$TL/lmxtool-tool.exe"
  echo "LW_SEED_FE0=$F/l2trans.exe"
  echo "LW_SEED_RT0=$RT0"   # the runtime object lw_build.sh links into the new tool (the base stage's generation)
  echo "LW_SEED_RT=$RT"     # the runtime objects of the seed's own generation (a4e), as the frontend and the tool use them
  echo "LW_SEED_BASE=$OUT/base-stage"
  echo "LW_SEED_B=$F"   # the frontend-directory argument of the recipes: they pass it on and never read it
} > "$OUT/seed.env"
$PY hash > "$OUT/DONE"
say "SEED-BUILT $label (products compared with the accepted stage: exit $compare_rc)"
finish_env
