#!/bin/bash
# probe_pos.sh (haiku, 28 December 2026): the per-position lexer probe of the graph1 scratch tree, with the jg1 tool.
exec bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/row-run/row_run.sh /tmp/k3-haiku-graph1/tree /tmp/k3-coder-fast-jg1/generations/b/3/lmx lexer_pos_probe.lm2 'LexerCheck\run' /tmp/k3-coder-haiku-lexpos
