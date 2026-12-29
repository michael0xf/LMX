#!/bin/sh
# run.sh (helper, 29 December 2026; sonnet's request: judge.sh for 233D only, through the room, then the grep of its tail, verbatim). Both steps' output is kept
# in out.txt beside this file: the judge's own lines first, then the exit status, then the grep of /tmp/k3-judge-rest-233D.txt.
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work
OUT=$D/helper/sonnet-judge-233D/out.txt
bash "$D/sonnet/judge/judge.sh" /tmp/k3-coder-sonnet-rest-233D /tmp/k3-tree-sonnet-232 rest-233D > "$OUT" 2>&1
echo "== judge.sh exit $?" >> "$OUT"
echo "== grep of /tmp/k3-judge-rest-233D.txt (tail -6):" >> "$OUT"
grep -a "^OWNER\|^MEMORY\|^REACH" /tmp/k3-judge-rest-233D.txt 2>&1 | tail -n 6 >> "$OUT"
echo "== end" >> "$OUT"
