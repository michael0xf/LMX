#!/bin/sh
# trial_once.sh N (haiku, 26 Dec 2026): one attempt of the five-minute trial of the memory section on kernel 224 (README night224).
# night224_all.sh calls it through the room. Exit 75: the quiet gate is closed (load or free memory); the caller waits four minutes and tries again.
# Mend 3 is the WATCH_CLANG line: the MemorySanitizer clang of Ubuntu 14, unpacked without root.
export WATCH_CLANG=/home/mtk/.local/opt/lmx-clang14/clang WATCH_FREE_MIB=2300 WATCH_DISK_MIB=780
N=${1:-1}
S=/tmp/k3-night224
OUT=$S/trial-$N
mkdir -p "$OUT" || exit 2
cd "$S/scripts" || exit 2
python3 -B "$S/scripts/instrument.py" --root "$S/root" --tool "$S/tool/lmx" --out "$OUT/memory" --mode memory --self-only --seconds 300
rc=$?
echo "trial attempt $N: rc=$rc at $(date +%H:%M:%S)"
exit $rc
