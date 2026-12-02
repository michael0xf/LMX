#!/bin/bash
# bash queue_pf_s5.sh PREV NEXT: start start_pf_s5.sh NEXT when PREV's parts chain is done.
# The overlay of NEXT is taken from HEAD at that moment: whatever is pushed to s5 before PREV's set ends goes in.
# Opus, 2 Dec 2026 (moved here from the session scratchpad for the handoff, from_opus.md).
until grep -q "chain done" C:/Nyasha_Planet/LMX/build2/opus-lw/chain-$1-parts.out 2>/dev/null; do sleep 30; done
bash C:/Nyasha_Planet/LMX/dev/leaf_writer/opus/l1/start_pf_s5.sh $2
