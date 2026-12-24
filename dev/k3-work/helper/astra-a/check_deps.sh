#!/bin/sh
# Read-only checks for the watch experiment (helper astra-a): inputs of the 23-Dec helper, the catalogue fields, tools present.
cd /tmp/k3-helper-astra-a/tree || exit 2
echo "== 23-Dec folder (the helper imports results.json at load time)"
ls -l lmx-dev/review/astra/23-Dec-2026/
echo "== catalogue.py: build_application and the fields it answers"
grep -nE "def (build_application|build_rows|stale_files|query_beside|beside_database)|'nodes'|staleFiles|producerSha256" tools/lmx_dev/catalogue.py | head -n 40
echo "== tools on PATH"
for t in python3 gcc cc tcc strace; do printf '%s: ' "$t"; command -v "$t" || echo "missing"; done
python3 --version
