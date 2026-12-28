#!/bin/bash
# probe_pair_j231a.sh (haiku, 28 December 2026): the pair test (tests/pair.lm2, Pair\run) on the graph1 scratch tree with the
# corpus of graph1 (identical to the 230 corpus), translated and run with the j231a tool (where pair was green on the 230 corpus).
exec bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/row-run/row_run.sh /tmp/k3-haiku-graph1/tree /tmp/k3-coder-fast-j231a/generations/b/3/lmx pair.lm2 'Pair\run' /tmp/k3-coder-haiku-pair-j231a
