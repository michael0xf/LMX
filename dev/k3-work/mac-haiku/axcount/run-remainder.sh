#!/bin/sh
# axis count, the remainder of table 232 (mac-haiku). NOT RUN YET: after mac's table, through the window, with mac's acceptance runner,
# the rows of remaining-rows.tsv: the 2433 rows that the stopped run did not pass (the 1344 that passed are in
# partial-20261229/completed-results.tsv). The out folder is build/mac-haiku/axcount/table2 (not there yet). The window's run stops
# with SIGTERM to its process (as the stop of 29 December did); a run that dies gives its window back by itself.
#   sh dev/k3-work/mac-haiku/axcount/run-remainder.sh
ROOT=$(git rev-parse --show-toplevel) || exit 2
cd "$ROOT" || exit 2
B=build/mac-haiku/axcount
TABLE=dev/k3-work/mac-haiku/axcount/partial-20261229/remaining-rows.tsv
OUT=$B/table2
[ -x "$B/gen/3/lmx" ] && [ -d "$B/gen/sources/tests" ] || { echo "no $B/gen (generation 3 and its sources)"; exit 2; }
[ -f "$TABLE" ] || { echo "no $TABLE"; exit 2; }
[ ! -e "$OUT" ] || { echo "the out folder is there already: $OUT"; exit 2; }
LMX_AXES_LOG="$ROOT/$B/table2.log" python3 -I dev/k3-work/texts/window/window.py run --jobs 2 --minutes 150 --mib 900 \
  "mac-haiku: axes count, remainder of table 232" -- sh dev/k3-work/mac/mac_acceptance.sh "$B/gen" "$OUT" --table "$TABLE"
echo "acceptance exit: $?"
echo "passed so far: $(grep -l '	PASS' "$OUT"/*/result.tsv 2>/dev/null | wc -l | tr -d ' ') of $(($(wc -l < "$TABLE") - 1)) rows"
