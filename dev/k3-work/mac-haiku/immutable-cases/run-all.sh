#!/bin/sh
# all immutable rows of mac-haiku's list (29 December 2026): the 13 of mac-opus's part, my ch09 five, my immutable cases and the merge cases,
# in one rows file (ROWS-ALL.tsv); the programs are copied into the run tree beforehand; mac's rows232.py on y3 over f39, one job
cd "$(git rev-parse --show-toplevel)" || exit 2
LMX_TABLE=tools/lmx_dev/acceptance_cases.tsv ROW_NAME=mhall ROWS=dev/k3-work/mac-haiku/immutable-cases/ROWS-ALL.tsv LMX_CASE_WAY=short \
  python3 -I build/texts/rows232.py y3 f39 1 '.*'
echo "done"
