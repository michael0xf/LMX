#!/bin/sh
# run-218.sh (helper, 25 December 2026): the runner v3 and its tests on kernel 218 (commit 05ae3c39d2; /home/mtk/k3-tool is built from it), in one
# room run: the export of the commit (1-export.sh), the runner as case-lm3h (build-c.sh), the sha256 and sodium tests (tests-sha-sodium.sh), and the
# probe set of probes/d with its outputs beside the texts, named with case-lm3h. Kernel 217 is untouched: its folder is still /tmp/k3-helper-lm3-217-...
MINE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/lm3-first
S=20261225-218
export K=218 C=05ae3c39d2
echo "== export $C as kernel $K"
sh "$MINE/1-export.sh" "$S" || { echo "export failed"; exit 1; }
echo "== runner case-lm3h"
sh "$MINE/build-c.sh" "$S" case-lm3h lm3.lm2; echo "build-c exit $?"
echo "== tests"
S="$S" sh "$MINE/tests-sha-sodium.sh"
echo "== probes case-lm3h"
ROOT="/tmp/k3-helper-lm3-218-$S" PROBES="$MINE/probes/d" sh "$MINE/run-c.sh" case-lm3h N1.lm3 N2.path N3.lm3 P1.lm3 P2.lm3 P3.lm3 P4.lm3 P5.lm3 S1.lm2 J1.lm2 J2.lm2 C0.lm2 P1.lm2 K1.lm3
echo "run-218 done"
