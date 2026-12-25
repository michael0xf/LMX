#!/bin/sh
# run-218-extra.sh (helper, 25 December 2026): two checks on kernel 218 after run-218.sh: the negative control of the sha256 test (a wrong digest
# for "abc" must give exit 3), and the probe N4 (a C call that the doors method does not list, c.strcmp: the refusal sentence, which may name it).
MINE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/lm3-first
T=/tmp/k3-helper-lm3-218-20261225-218
K=218 sh "$MINE/build-test.sh" 20261225-218 case-sha256-broken "$MINE/controls/sha256_abc_broken.lm2" 'SHA256Vectors\run'
ROOT="$T" PROBES="$MINE/probes/d" sh "$MINE/run-c.sh" case-lm3h N4.lm3
echo "extra done"
