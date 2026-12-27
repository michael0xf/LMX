#!/bin/sh
# run3_v2.sh (mac-haiku, 27 December 2026): the interpreted twin endturn_past_catch_in_v2.lm2 over three kernels, each with its own tool and its
# own pristine folder: 225 (677f60eed, build/mac-haiku/k225-pristine with build/mac/tool225), 224 (join224-full base-root with its base-gen tool),
# 223 (group2-223 kernel-3 with its gen tool). One after another, as one window job; logs and program outputs go under build/mac-haiku/endturn225-v2/.
# Run from the repository root:  sh dev/k3-work/mac-haiku/endturn225/run3_v2.sh
set -u
RUN=dev/k3-work/mac-haiku/block-l2/run_case_full.py
SRC=dev/k3-work/mac-haiku/endturn225/endturn_past_catch_in_v2.lm2
ENTRY='EndturnTwinIn\check'
O=build/mac-haiku/endturn225-v2
mkdir -p "$O"
python3 -B "$RUN" build/mac-haiku/k225-pristine build/mac/tool225/3/lmx "$SRC" "$ENTRY" "$O/k225" > "$O/k225.log" 2>&1
echo "225: exit $?"
python3 -B "$RUN" build/mac-haiku/join224-full/base-root build/mac-haiku/join224-full/base-gen/b/3/lmx "$SRC" "$ENTRY" "$O/k224" > "$O/k224.log" 2>&1
echo "224: exit $?"
python3 -B "$RUN" build/mac-haiku/group2-223/kernel-3 build/mac-haiku/group2-223/gen/b/3/lmx "$SRC" "$ENTRY" "$O/k223" > "$O/k223.log" 2>&1
echo "223: exit $?"
