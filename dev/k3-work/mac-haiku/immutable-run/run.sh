#!/bin/sh
# immutable rows (mac-haiku, 29 December 2026; mac-opus's order): the rows of the immutable-address part and of my ch09 part, by mac's rows232.py
# on the counting tool y3 over the tree f39, one job. The table itself is not read (ROWS=/dev/null): only the two parts.
cd "$(git rev-parse --show-toplevel)" || exit 2
LMX_TABLE=tools/lmx_dev/acceptance_cases.tsv ROW_NAME=mhch09 ROWS=/dev/null LMX_CASE_WAY=short \
  python3 -I build/texts/rows232.py y3 f39 1 '.*' immutable-address mac-haiku-ch09
echo "done"
