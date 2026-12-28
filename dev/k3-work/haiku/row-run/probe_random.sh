#!/bin/bash
# probe_random.sh (haiku, 28 December 2026): the parser random check of the graph1 scratch tree, its line 29 changed to `= 0`
# (the start returns the service's address, 0 where it could not be made), translated and run with the jg1 tool.
exec bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/row-run/row_run.sh /tmp/k3-haiku-graph1/tree /tmp/k3-coder-fast-jg1/generations/b/3/lmx parser_random.lm2 'ParserRandomCheck\run' /tmp/k3-coder-haiku-random-graph1
