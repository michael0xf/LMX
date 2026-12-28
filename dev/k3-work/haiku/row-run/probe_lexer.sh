#!/bin/bash
# probe_lexer.sh (haiku, 28 December 2026): the lexer probe of the graph1 scratch tree, translated and run with the jg1 tool.
# Built by dev/k3-work/haiku/lexer-reference/make_probe.py into the tree before this runs. Output: /tmp/k3-coder-haiku-lexprobe.
exec bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/row-run/row_run.sh /tmp/k3-haiku-graph1/tree /tmp/k3-coder-fast-jg1/generations/b/3/lmx lexer_probe.lm2 'LexerCheck\run' /tmp/k3-coder-haiku-lexprobe
