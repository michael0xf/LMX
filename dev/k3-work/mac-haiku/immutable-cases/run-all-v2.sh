#!/bin/sh
# the immutable rows after mac-opus's corrections (mac-haiku, 30 December 2026): ROWS-ALL-v2.tsv, the programs in the run tree f39; run after the 233J table
cd "$(git rev-parse --show-toplevel)" || exit 2
LMX_TABLE=tools/lmx_dev/acceptance_cases.tsv ROW_NAME=mhall2 ROWS=dev/k3-work/mac-haiku/immutable-cases/ROWS-ALL-v2.tsv LMX_CASE_WAY=short \
  python3 -I build/texts/rows232.py y3 f39 1 '.*'
echo "done"
