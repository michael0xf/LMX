#!/bin/sh
# made-ancestor N=1, N=75, N=750 (mac-haiku, 30 December 2026; mac-opus's corrected sys.thread(@(Big\...)) form), on the clone mh42 of mac-opus's tree f42; run after the 233J table
# TOOL is set by mac-opus's answer about the tool that gave the f42 answer (placeholder: y3 until they say otherwise)
cd "$(git rev-parse --show-toplevel)" || exit 2
TOOL=${TOOL:-y3}
LMX_TABLE=tools/lmx_dev/acceptance_cases.tsv ROW_NAME=mhma ROWS=dev/k3-work/mac-haiku/made-ancestor/ROWS-n1-n75-n750.tsv LMX_CASE_WAY=short \
  python3 -I build/texts/rows232.py "$TOOL" mh42 1 '.*'
echo "done"
