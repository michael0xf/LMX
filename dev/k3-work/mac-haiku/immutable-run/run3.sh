#!/bin/sh
# merge cases of mac-haiku (29 December 2026): the part mac-haiku-merge, by mac's rows232.py on y3 over f39, one job; the table is not read
cd "$(git rev-parse --show-toplevel)" || exit 2
LMX_TABLE=tools/lmx_dev/acceptance_cases.tsv ROW_NAME=mhmerge ROWS=/dev/null LMX_CASE_WAY=short \
  python3 -I build/texts/rows232.py y3 f39 1 '.*' mac-haiku-merge
echo "done"
