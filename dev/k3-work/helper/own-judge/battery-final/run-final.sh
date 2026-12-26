#!/bin/sh
# helper, 25 December 2026: the final round for the runner with the kernel directory API: build.sh (her short recipe), then the battery of the
# product; the previous battery is kept in battery-1. Outputs: build-final.log and battery/.
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad
R=/mnt/c/Nyasha_Planet/LMX
P=/tmp/lm3-tools/own/lmx
mkdir -p /tmp/lm3-tools/own
if [ -d "$S/battery" ]; then rm -rf "$S/battery-1"; cp -r "$S/battery" "$S/battery-1"; fi
sh "$R/tools/lm3/build.sh" /home/mtk/k3-tool/lmx "$P" > "$S/build-final.log" 2>&1
echo "build exit $?" >> "$S/build-final.log"
if grep -q '^BUILT' "$S/build-final.log"; then
    sh "$S/battery.sh" "$P"
    echo "battery done" > "$S/final-done.txt"
else
    echo "build failed" > "$S/final-done.txt"
fi
