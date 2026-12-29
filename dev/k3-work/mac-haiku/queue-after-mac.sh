#!/bin/sh
# queue-after-mac.sh: mac-numbers' check243, then rows233, each one job through window.py, started only when the window
# has no job of mac (a line with ': mac: ') waiting or running. Logs: build/mac-haiku/queue-after-mac.log (mac-haiku, 30 December 2026).
R=/Users/mtk0xf/nyahska_planet/git/LMX
W=$R/dev/k3-work/texts/window/window.py
cd "$R" || exit 2
while python3 -B "$W" list 2>/dev/null | grep -q ': mac: '; do sleep 60; done
echo "mac's jobs gone; check243 starts $(date '+%H:%M:%S')" >> build/mac-haiku/queue-after-mac.log
python3 -B "$W" run --jobs 1 --minutes 45 --mib 900 "mac-haiku: mac-numbers parts over 233 (check243)" -- sh dev/k3-work/mac-numbers/check243.sh build/mac-haiku/check243 > build/mac-haiku/check243-run.log 2>&1
echo "check243 exit $?" >> build/mac-haiku/check243-run.log
python3 -B "$W" run --jobs 1 --minutes 10 --mib 700 "mac-haiku: mac-numbers rows233 on 233M" -- sh dev/k3-work/mac-numbers/rows233/run.sh build/mac-haiku/rows233 > build/mac-haiku/rows233-run.log 2>&1
echo "rows233 exit $?" >> build/mac-haiku/rows233-run.log
echo "queue done $(date '+%H:%M:%S')" >> build/mac-haiku/queue-after-mac.log
