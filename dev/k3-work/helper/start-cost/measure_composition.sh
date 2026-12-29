#!/bin/sh
# measure_composition.sh (helper, 29 December 2026; fable_pc's request): the tree 233M with apply_one_chunk, apply_emit_mine and apply_waits, as one measurement
# with the same method as the other rows: generations (tools/lmx_dev/fast_check_wsl.sh, no cases), then sonnet's rest_and_start.sh on the generation folder
# (TinyCC by lmx.build plus -g, callgrind of the start without arguments, memory at rest and at the peak). The order of the three patches does not matter: checked
# by diff -r on two trees (helper, and fifth's own check). Nothing outside /tmp/k3-tree-helper-233mx and /tmp/k3-coder-fast-helper233mx is written.
set -u
R=/mnt/c/Nyasha_Planet/LMX
K=$R/dev/k3-work
T=/tmp/k3-tree-helper-233mx
if [ "${SKIP_PREPARE:-0}" != 1 ]; then
  rm -rf "$T"
  mkdir -p "$T" || exit 2
  # the same paths as the 233 build (fifth's sh: lmx-dev tools third_party docs); the whole repository is not needed and was too big
  git -c safe.directory='*' -C "$R" archive refs/opus/233M lmx-dev tools third_party docs | tar -x -C "$T" || { echo "archive failed"; exit 2; }
  [ -d "$T/lmx-dev/kernel-3/kernel" ] || { echo "archive has no kernel"; exit 2; }
  python3 -B "$K/sonnet/emit/apply_one_chunk.py" "$T" || { echo "one_chunk FAILED"; exit 3; }
  python3 -B "$K/sonnet/emit/apply_emit_mine.py" "$T" || { echo "emit_mine FAILED"; exit 3; }
  python3 -B "$K/fifth/static/apply_waits.py" "$T" || { echo "waits FAILED"; exit 3; }
  echo "applied: one_chunk, emit_mine, waits over refs/opus/233M; kernel files $(ls "$T/lmx-dev/kernel-3/kernel" | wc -l)"
  [ "${PREPARE_ONLY:-0}" = 1 ] && { echo "== prepared only $(date +%H:%M:%S)"; exit 0; }
fi
bash "$T/tools/lmx_dev/fast_check_wsl.sh" helper233mx "$T" - > /tmp/k3-helper-233mx-check.out 2>&1
echo "generations exit $? (log: /tmp/k3-coder-fast-helper233mx/log)"
grep -a "GENERATIONS\|FAST-DONE" /tmp/k3-coder-fast-helper233mx/log 2>/dev/null | head -n 3
G=/tmp/k3-coder-fast-helper233mx/generations/b/3
[ -f "$G/lmx.c" ] || { echo "no generation folder at $G"; exit 4; }
bash "$K/sonnet/judge/rest_and_start.sh" "helper233mx=$G"
echo "== measure_composition done $(date +%H:%M:%S)"
