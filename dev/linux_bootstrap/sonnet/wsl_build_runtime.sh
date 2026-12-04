#!/bin/bash
# sonnet, 4 Dec 2026. Run INSIDE WSL: the recipe phase build-runtime run by the Linux tool, with the Linux frontend, on a Linux copy of a probe stage.
#   bash wsl_build_runtime.sh SEED_BUILD_DIR PROBE_STAGE_DIR OUT_DIR   (all as WSL sees them; OUT_DIR must not exist)
# SEED_BUILD_DIR: a build2/seed-build/LABEL of build_from_seed.sh on Linux (opus-seed-tool01, opus-seed-feh01); PROBE_STAGE_DIR: the stage whose
# headers, src, tests and tools it uses (cross_target_probe.sh / lnx_port_probe.sh). Takes machine.lock.d like every heavy producer.
set -u
SB=$1; P=$2; OUT=$3
[[ ! -e $OUT ]] || { echo "refused: $OUT exists"; exit 5; }
LOCK=/mnt/c/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
mkdir -p "$(dirname "$LOCK")"; mkdir "$LOCK" 2>/dev/null || { echo "refused: machine.lock.d exists"; exit 4; }
trap 'rmdir "$LOCK" 2>/dev/null; echo "lock released"' EXIT
mkdir -p "$OUT/stage" || exit 5
for d in headers src tests tools; do cp -r "$P/$d" "$OUT/stage/$d" || exit 5; done
cp "$P/inputs.sha256" "$P/inputs.list" "$OUT/stage/"
cd "$OUT/stage" || exit 5
export LM_CC=gcc
echo "build-runtime on Linux $(date '+%H:%M:%S'), compiler $(gcc --version | head -1)"
start=$(date +%s)
"$SB/opus-seed-tool01/lmxtool-tool.exe" 0 entry 0 -- build-runtime "$OUT" "$OUT/stage" "$SB/opus-seed-feh01" "$SB/opus-seed-feh01/l2trans.exe" opus-lnx-rt01 > "$OUT/build-runtime.log" 2> "$OUT/build-runtime.err"
rc=$?
echo "build-runtime rc=$rc in $(( $(date +%s) - start )) s"
tail -n 4 "$OUT/build-runtime.log" | cut -c1-200
ls -la "$OUT/stage/opus-lnx-rt01" 2>/dev/null | grep -E "driver(-observe)?\.(o|c)$" | awk '{print $5, $9}'
