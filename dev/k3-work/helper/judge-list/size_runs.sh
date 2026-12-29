#!/bin/sh
# size_runs.sh (helper, 29 December 2026; opus's questions 1-3): the translation of programs of 1, 7, 70 and 700 declaration lines (plus the root line) by the
# 233 tool (fifth's b/3, tree sonnet-232) and by the 234 tool (opus's generations/tool-gcc, tree opus-bm234), each with LM_GAPS=1. One summary per run in
# /tmp/k3-helper-size/summary.txt: the APPEND lines in order and every report line (NAMES, REST, OWNER, GAPS, STRUCTURES, LITERALS). Done line: == size done.
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/judge-copy
W=/tmp/k3-helper-size
mkdir -p "$W" || exit 2
for N in 1 7 70 700; do
  F="$W/prog-$N.lm2"
  { echo 'Main:'; echo '    return: int'; echo '    run:'; i=1
    while [ "$i" -le "$N" ]; do echo "        n$i :int $i"; i=$((i + 1)); done
    echo '        return: 0'; echo 'Main\run()'; } > "$F" || exit 2
done
: > "$W/summary.txt"
for T in 233 234; do
  if [ "$T" = 233 ]; then G=/tmp/k3-fifth-v233g/b/3; TREE=/tmp/k3-tree-sonnet-232; else G=/tmp/k3-coder-fast-bm234/generations/tool-gcc; TREE=/tmp/k3-tree-opus-bm234; fi
  for N in 1 7 70 700; do
    L="t$T-n$N"
    sh "$S/tr_size.sh" "$G" "$L" "$TREE" "$W/prog-$N.lm2" > "$W/$L.status" 2>&1
    R="/tmp/k3-helper-size-$L/out/run.txt"
    { echo "=== tool $T, program $N lines: $(cat "$W/$L.status" | tr '\n' ' ')"
      grep -a "^APPEND\|^NAMES\|^REST\|^OWNER sealed chunks\|^GAPS\|^STRUCTURES\|^LITERALS\|^BUILDER" "$R" 2>/dev/null | cut -c1-240
    } >> "$W/summary.txt"
  done
done
echo "== size done $(date +%H:%M:%S)"
