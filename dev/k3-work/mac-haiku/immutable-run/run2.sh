#!/bin/sh
# immutable cases of mac-haiku (29 December 2026, mac-opus's list, both roads): the part mac-haiku-immutable, by mac's rows232.py on the counting tool y3
# over the tree f39, one job; the table is not read (ROWS=/dev/null)
cd "$(git rev-parse --show-toplevel)" || exit 2
LMX_TABLE=tools/lmx_dev/acceptance_cases.tsv ROW_NAME=mhimm ROWS=/dev/null LMX_CASE_WAY=short \
  python3 -I build/texts/rows232.py y3 f39 1 '.*' mac-haiku-immutable
echo "done"
