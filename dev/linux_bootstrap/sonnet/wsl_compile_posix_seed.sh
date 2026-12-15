#!/bin/bash
# sonnet, 4 Dec 2026 (OPUS-SONNET-WSL-BUILD-20261204-02). Run INSIDE WSL (Ubuntu): compile the C that the Windows chain generated
# for the POSIX target (cross_target_probe.sh / cross_target_phases.sh) with gcc and link the tool, the frontend and the runtime
# object, with the recipe's flags and the POSIX ones of the Linux delivery (_POSIX_C_SOURCE=200809L, _DEFAULT_SOURCE, -pthread).
#   bash wsl_compile_posix_seed.sh PROBE_STAGE_DIR OUT_DIR    (both are paths as WSL sees them; OUT_DIR must not exist)
# PROBE_STAGE_DIR holds headers/ and the phase folders opus-lnx-rt01, opus-lnx-tool01, opus-lnx-feh01.
set -u
P=${1:?probe stage dir}; OUT=${2:?out dir}
CC=${LM_CC:-${CC:-gcc}}
[[ ! -e $OUT ]] || { echo "refused: $OUT exists"; exit 5; }
LOCK=/mnt/c/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
mkdir -p "$(dirname "$LOCK")"; mkdir "$LOCK" 2>/dev/null || { echo "refused: machine.lock.d exists (a Windows producer holds the machine)"; exit 4; }
trap 'rmdir "$LOCK" 2>/dev/null; echo "lock released"' EXIT
mkdir -p "$OUT/logs" "$OUT/c" || exit 5
cp -r "$P/headers" "$OUT/headers"
SUF=${SUF:-01}   # the suffix of the phase folders (lnx_phase_again.sh makes opus-lnx-rt02 and so on)
for f in opus-lnx-rt$SUF/driver.c opus-lnx-tool$SUF/lmxtool.c opus-lnx-feh$SUF/l2trans.c opus-lnx-feh$SUF/backend.c opus-lnx-feh$SUF/l2_libc.c; do cp "$P/$f" "$OUT/c/"; done
STRICT="-Wall -Wextra -Werror=implicit-function-declaration -Werror=implicit-int -Werror=incompatible-pointer-types -Werror=discarded-qualifiers"
PARAMS="--param ggc-min-heapsize=16384 --param ggc-min-expand=20"
POSIX="-D_POSIX_C_SOURCE=200809L -D_DEFAULT_SOURCE -pthread"
HOSTED="-Dmain=l2_generated_main -Dlmx_root_launch=l2_driver_root_launch -Dlmx_root_launch_tapped=l2_driver_root_launch_tapped -Dlmx_merge_owned=l2_driver_merge_owned -Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned -Dlmx_merge_used_owned=l2_driver_merge_used_owned -Dlmx_service_post=l2_driver_service_post"
cd "$OUT" || exit 5
step() { local n=$1; shift; local s=$(date +%s); "$@" > logs/$n.log 2> logs/$n.err; local rc=$?
  echo "$n rc=$rc ($(( $(date +%s) - s )) s) errors=$(grep -c ' error' logs/$n.err)"; [[ $rc == 0 ]] || { grep -m6 ' error' logs/$n.err | cut -c1-230; }; return $rc; }
echo "compiler: $($CC --version | head -1)"
step l1trans $CC -pipe -std=c99 -O0 $STRICT $PARAMS $POSIX -I headers c/backend.c -o l1trans.exe
step l2_libc $CC -pipe -std=c99 -O2 -fstrict-aliasing -DLMX_OBSERVE_WALK=0 $STRICT -I headers $PARAMS $POSIX -c c/l2_libc.c -o l2_libc.o
step driver $CC -pipe -std=c99 -O2 -fstrict-aliasing -DLMX_OBSERVE_WALK=0 $STRICT -I headers $PARAMS $POSIX -c c/driver.c -o driver.o
step driver-observe $CC -pipe -std=c99 -O2 -fstrict-aliasing -DLMX_OBSERVE_WALK=1 $STRICT -I headers $PARAMS $POSIX -c c/driver.c -o driver-observe.o
step l2trans $CC -pipe -std=c99 -O2 -fno-strict-aliasing -DLMX_OBSERVE_WALK=0 $STRICT -I headers $PARAMS $POSIX $HOSTED -c c/l2trans.c -o l2trans.o
step lmxtool $CC -pipe -std=c99 -O0 -DLMX_OBSERVE_WALK=0 $STRICT -I headers $PARAMS $POSIX $HOSTED -c c/lmxtool.c -o lmxtool.o
[[ -f l2trans.o && -f driver.o && -f l2_libc.o ]] && step l2trans-link $CC l2trans.o driver.o l2_libc.o -pthread -o l2trans-host.exe
[[ -f lmxtool.o && -f driver.o && -f l2_libc.o ]] && step lmxtool-link $CC lmxtool.o driver.o l2_libc.o -pthread -o lmxtool-tool.exe
ls -la *.exe *.o 2>/dev/null | awk '{print $5, $9}'
