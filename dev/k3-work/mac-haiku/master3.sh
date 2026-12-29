#!/bin/bash
# master3.sh: all of mac-haiku's lanes in one line, one job of mine at a time, in mac's order: the Astra collector, the release tool,
# the 233 facts and named-row, examples' computed-once, mac-sonnet's intern-find, the immutable-in-CODE rows, the two-modifiers table
# (mac-haiku, 30 December 2026). A lane that cannot start stops the line.
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
cd "$ROOT" || exit 1
H=dev/k3-work/mac-haiku
bash $H/astra/astra-chain.sh
bash $H/release/release-job.sh || { echo "stopped: no release tool" >> build/mac-haiku/master3.log; exit 1; }
bash $H/release/rel-queue.sh
bash $H/computed-once/cbo-queue.sh
bash $H/intern/intern-part1.sh
bash $H/immutable-code-rows/imm-queue.sh
bash $H/two-modifiers/two-mod-queue.sh
echo "master3 done $(date '+%H:%M:%S')" >> build/mac-haiku/master3.log
