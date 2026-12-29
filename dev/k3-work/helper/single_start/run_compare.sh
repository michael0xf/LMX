#!/bin/sh
# run_compare.sh (helper, 26 December 2026): the list road and the single road with the same tool (the generation-3 tool of the list-road
# check listE), six trial cases, two places each; then the C and the words of each case compared byte by byte. WSL only.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/single_start
T=/tmp/k3-coder-fast-listE/generations/b/3/lmx
O=/tmp/share-trial-helper
cd "$D" || exit 2
echo "=== list road"
LMX_CASE_START=list python3 "$D/run_list.py" "$D/test6.list" "$T" 900 2 > "$O/list_stream.txt" 2> "$O/list_err.txt"
echo "list driver exit $?"; cat "$O/list_stream.txt"; cat "$O/list_err.txt"
echo "=== single road, the same tool"
LMX_CASE_START=single python3 "$D/run_list.py" "$D/test6s.list" "$T" 900 2 > "$O/single_stream.txt" 2> "$O/single_err.txt"
echo "single driver exit $?"; cat "$O/single_stream.txt"; cat "$O/single_err.txt"
echo "=== comparison (list road against single road)"
for n in fork_probe p0 p0k p1a p1b p1c; do
  a="$O/list6/$n"; b="$O/list6s/$n"
  if [ -f "$a/product/lmx.c" ] && [ -f "$b/product/lmx.c" ]; then
    cmp -s "$a/product/lmx.c" "$b/product/lmx.c" && echo "$n: C equal to the byte ($(wc -c < "$a/product/lmx.c") bytes)" || echo "$n: C DIFFERS"
  else
    echo "$n: C in one road only: list [$(ls "$a/product" 2>/dev/null | tr '\n' ' ')] single [$(ls "$b/product" 2>/dev/null | tr '\n' ' ')]"
  fi
  cmp -s "$a/$n.words" "$b/$n.words" && echo "$n: words equal" || echo "$n: words DIFFER"
done
echo "(end)"
