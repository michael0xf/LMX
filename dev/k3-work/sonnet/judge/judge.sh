# judge.sh TOOLFOLDER TREE LABEL: the clean graph of a tool: the counts after a start and after a small translation by it. TOOLFOLDER holds lmx, lmx.c, lmx.lmx and
# lmx.build (a generations/b/3); TREE is a tree with tools/lmx_dev/target_row.sh (WSL, TinyCC). The counts wanted: NAMES dead=0, parent_elsewhere=0.
# Run in WSL through tools/lmx_dev/room_wsl.sh
S=$(cd "$(dirname "$0")" && pwd)
echo "== start"; bash "$S/meas.sh" "$1" "$3" "$2" > "/tmp/k3-judge-$3.txt" 2>&1; grep -a "^START\|^NAMES\|^LITERALS\|^STRUCTURES\|^REST" "/tmp/k3-judge-$3.txt"
echo "== after a small translation"; bash "$S/tr.sh" "$1" "$3" "$2" 2>&1 | grep -a "exit\|^APPEND\|^NAMES\|^LITERALS\|^STRUCTURES\|^REST"
