#!/bin/bash
# watch_logs.sh (haiku, 24 December 2026): prints the lines of my two job logs that report what they did (the verdicts, the C difference, the acceptance,
# the wrapper probe), each with the log's name; ALL-DONE when both logs have their end lines. Read-only.
for f in /tmp/k3-haiku-var2.log /tmp/k3-haiku-w3.log; do
  [ -f "$f" ] || continue
  tr -d '\r' < "$f" | grep -E "VAR2|W3-END|build exit|GENERATIONS|changed bodies|functions:|native rows|only in|PASS|FAIL|NOT-RUN|RESULT|REFUS|refus|Traceback|rror|=== " | sed "s|^|$(basename "$f"): |"
done
v=0; w=0
grep -q "VAR2-END" /tmp/k3-haiku-var2.log 2>/dev/null && v=1
grep -q "W3-END" /tmp/k3-haiku-w3.log 2>/dev/null && w=1
[ $v -eq 1 ] && [ $w -eq 1 ] && echo "ALL-DONE"
exit 0
