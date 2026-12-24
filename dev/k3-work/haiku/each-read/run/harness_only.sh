#!/bin/bash
# harness_only.sh (haiku, 24 December 2026): the parser-set product of befda36a8 (product 2 as the tool, TinyCC through the acceptance driver) and its run
# on the probe copy with the twenty head-line records; the driver makes its own out folder, which must not exist yet.
set -u
TOOL=/tmp/k3-haiku-gen-befda36a8/b/3/lmx
bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/each-read/run/run_harness.sh /tmp/k3-haiku-read-befda36a8 "$TOOL" /tmp/k3-coder-haiku-read-c
echo "HARNESS-END $(date +%H:%M:%S)"
