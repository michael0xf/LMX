#!/bin/bash
# opus, 2026-11-29: the build of the S3 candidate of the structural-call design (dev/structural_call/opus/
# DESIGN-STRUCTURAL-CALL.md §6): the tool with the subcommand graph-program, by build-self first
# (to_fable2_fast_build.md:47-48). Base: the accepted set graph-parts-p0a402 (stage-p0a4-02, A4 59867c678; selfbuild
# unchanged since). Changed files: Sonnet's dry copies dev/structural_call/sonnet/s3/selfbuild/ (patch a0c2b1c2).
# One heavy producer: the common machine.lock.d is taken for the whole script; each build runs under the restored
# memory guard dev/acceptance/guarded_build.ps1. Nothing is removed.
#   bash s3_build.sh
set -u
R=C:/Nyasha_Planet/LMX
CF=$R/build2/codex_fix250generationchain01
TZ=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
LOCK=$TZ/machine.lock.d
B=$CF/cold-candidate48/full48/g2/frontend
BASE=$R/build2/coder-grammar-20261127/stage-p0a4-02
T0=$BASE/coder-p0a402-tool01/lmxtool-tool.exe
FE0=$BASE/coder-p0a402-feh01/l2trans.exe
RT0=$BASE/coder-p0a402-rt02
TREE=$R/dev/structural_call/sonnet/s3/selfbuild
S=$R/build2/opus-s3/stage-s3-01
A=$R/build2/opus-s3/s3-01
TAG=opus-s301
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $R/dev/acceptance/guarded_build.ps1"
[ -e "$S" ] && { echo "S3-REFUSED: the stage exists $S"; exit 5; }
[ -e "$A" ] && { echo "S3-REFUSED: the receipts exist $A"; exit 5; }
mkdir -p "$A"
if mkdir "$LOCK" 2>/dev/null; then echo "s3 build $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "S3-REFUSED: machine.lock.d exists (another producer holds the machine)"; exit 4
fi
finish() { rm -f "$A.lock.txt"; rmdir "$LOCK" 2>/dev/null; }
trap finish EXIT
echo "start $(date '+%H:%M:%S')"
echo "accepted: tool $(sha256sum $T0 | cut -c1-8) frontend $(sha256sum $FE0 | cut -c1-8) runtime $(sha256sum $RT0/driver.o | cut -c1-8)"
# d7_stage.py wants a tree root with src/: the build input tree is assembled in build2 from the dry copies.
IN=$R/build2/opus-s3/tree-s3-01
[ -e "$IN" ] && { echo "S3-REFUSED: the input tree exists $IN"; exit 5; }
mkdir -p "$IN/src" "$IN/tools"
cp "$TREE/tools/build.lm2" "$TREE/tools/lmxtool_methods.lm2" "$IN/tools/" && cp "$TREE/inputs.sha256" "$IN/" \
  || { echo "S3-STOPPED at the input tree"; exit 3; }
python -I C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/d7_stage.py "$BASE" "$S" "$IN" tools/build.lm2 tools/lmxtool_methods.lm2 inputs.sha256 > $A/stage.log 2>&1 \
  || { echo "S3-STOPPED at the stage"; cat $A/stage.log; exit 3; }
echo "stage: $(tail -n 1 $A/stage.log)"
for f in tools/build.lm2 tools/lmxtool_methods.lm2 inputs.sha256; do
  cmp -s "$S/$f" "$TREE/$f" || { echo "S3-STOPPED: $f of the stage is not the dry copy"; exit 3; }
done
$T0 0 entry 0 -- verify $S/inputs.sha256 $S > $A/verify-stage.log 2>&1
rc=$?
echo "verify stage exit $rc | $(tail -n 1 $A/verify-stage.log)"
[ $rc = 0 ] || { echo "S3-STOPPED at verify stage"; exit 3; }
cd "$S" || exit 2
$PS -Tool $T0 -Dir $S -Log $A/build-self.log -Out $A/build-self.log.guard -FloorMB 600 -ToolArgs " 0 entry 0 -- build-self $R $S $B $FE0 $RT0/driver.o $TAG-tool01"
rc=$?
echo "build-self exit $rc | $(tail -n 1 $A/build-self.log.guard)"
[ $rc = 0 ] || { echo "S3-STOPPED at build-self"; tail -n 5 $A/build-self.log; exit 3; }
T1=$S/$TAG-tool01/lmxtool-tool.exe
echo "new tool: $(sha256sum $T1 | cut -c1-16)"
echo "S3-BUILT $(date '+%H:%M:%S')"
