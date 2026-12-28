#!/bin/sh
# chain9.sh (mac-haiku, 28 December 2026): after the seventh chain (chain7), mac-sonnet's calls-that-can-fail table, revised (the root
# catches Bad), on the clean 230 by both roads: a check that the programs are accepted, and the 230 answers for mac-opus.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
W="python3 -I dev/k3-work/texts/window/window.py run"
while pgrep -f '[c]hain7[.]sh' >/dev/null && ! grep -q 'chain7 done' build/mac-haiku/chain7.log 2>/dev/null; do sleep 60; done
$W --jobs 1 --minutes 30 --mib 400 "mac-haiku: calls that can fail, revised (the root catches Bad), long road, clean 230" -- env LMX_CASE_WAY=long sh dev/k3-work/mac/mac_acceptance.sh build/mac-haiku/g230-mine build/mac-haiku/gfc2-long --table dev/k3-work/mac-haiku/group-failing-calls/ACCEPTANCE-ROWS.tsv --jobs 2 > build/mac-haiku/gfc2-long.log 2>&1
$W --jobs 1 --minutes 30 --mib 400 "mac-haiku: calls that can fail, revised, interpreter road, clean 230" -- env LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh build/mac-haiku/g230-mine build/mac-haiku/gfc2-short --table dev/k3-work/mac-haiku/group-failing-calls/ACCEPTANCE-LETTER-ROWS.tsv --jobs 2 > build/mac-haiku/gfc2-short.log 2>&1
echo "=== chain9 done: $(date '+%H:%M:%S')"
