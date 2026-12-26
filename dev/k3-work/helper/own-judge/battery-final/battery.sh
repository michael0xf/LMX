#!/bin/sh
# helper, 25 December 2026: the battery of one runner product: check.sh (her four checks and mine), the own judge against the shell on the red fixture
# and on the j218 folder (if it still exists), and judge.sh of the manifest. Usage: sh battery.sh PRODUCT (a WSL path). Outputs in battery/.
P=${1:?usage: battery.sh PRODUCT}
R=/mnt/c/Nyasha_Planet/LMX
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/205011052117/scratchpad/battery
mkdir -p "$S"
sh "$R/tools/lm3/check.sh" "$P" > "$S/check.txt" 2>&1
echo "check.sh exit $?" >> "$S/check.txt"
sh "$R/tools/lm3/own_judge_check.sh" "$P" "$R/tools/lm3/checks/own-judge-red" "$R/tools/lm3/checks/own-judge-red/cases.tsv" /tmp/ojc-red > "$S/red.txt" 2>&1
echo "red exit $?" >> "$S/red.txt"
if [ -d /tmp/k3-coder-fast-j218/generations/acceptance ]; then
    sh "$R/tools/lm3/own_judge_check.sh" "$P" /tmp/k3-coder-fast-j218/generations/acceptance "$R/tools/lmx_dev/acceptance_cases.tsv" /tmp/ojc-j218 > "$S/j218.txt" 2>&1
    echo "j218 exit $?" >> "$S/j218.txt"
else
    echo "j218 folder is gone" > "$S/j218.txt"
fi
PRODUCT="$P" sh "$R/tools/lm3/judge.sh" /tmp/judge-astra > "$S/manifest.txt" 2>&1
echo "manifest judge exit $?" >> "$S/manifest.txt"
echo "battery done" >> "$S/manifest.txt"
