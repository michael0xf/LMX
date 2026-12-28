#!/bin/bash
# run_lexer_check.sh (haiku, 28 December 2026): the lexer check itself (tests/lexer.lm2, unchanged) on the graph1 scratch tree whose
# reference is the new list of dev/k3-work/haiku/lexer-reference (six lines updated); translated and run with the jg1 tool.
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/lexer-reference/lmx-dev/kernel-3/tests/lexer-reference.txt /tmp/k3-haiku-graph1/tree/lmx-dev/kernel-3/tests/lexer-reference.txt || exit 2
exec bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/row-run/row_run.sh /tmp/k3-haiku-graph1/tree /tmp/k3-coder-fast-jg1/generations/b/3/lmx lexer.lm2 'LexerCheck\run' /tmp/k3-coder-haiku-lexcheck
