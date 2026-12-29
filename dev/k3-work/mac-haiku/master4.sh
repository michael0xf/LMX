#!/bin/bash
# master4.sh: mac-haiku's lanes after the Astra build was taken off the queue (mac, item 71 changed): the release tool of d17032612, the 233
# facts and named-row, examples' computed-once, mac-sonnet's intern-find, the immutable-in-CODE rows, the two-modifiers table. One job at a time.
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
cd "$ROOT" || exit 1
H=dev/k3-work/mac-haiku
bash $H/release/release-job.sh || { echo "stopped: no release tool $(date '+%H:%M:%S')" >> build/mac-haiku/master4.log; exit 1; }
bash $H/release/rel-queue.sh
bash $H/computed-once/cbo-queue.sh
bash $H/intern/intern-part1.sh
bash $H/immutable-code-rows/imm-queue.sh
bash $H/two-modifiers/two-mod-queue.sh
echo "master4 done $(date '+%H:%M:%S')" >> build/mac-haiku/master4.log
