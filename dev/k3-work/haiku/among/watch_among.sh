#!/bin/bash
# watch_among.sh (haiku, 24 December 2026): the lines of my among check job that say what it did (the trees, the generations, the sample, the failures),
# and AMONG-END when it has ended. The PASS lines of the cases are left out (they are many). Read only.
f=/tmp/k3-haiku-among.log
[ -f "$f" ] || exit 0
tr -d '\r' < "$f" | grep -E "tree|GEN-END|GENERATIONS|NOT EQUAL|sample|ACC-|cases compared|AMONG-END|===|FAIL|REFUSED|TCC|rror|Traceback|calls:" | cut -c1-200 | sed 's/^/among: /'
exit 0
