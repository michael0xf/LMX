#!/bin/sh
# Claim D (helper, astra-d, 24 Dec 2026). One run of test_import.py from the root of an own extraction of commit dc29fac81.
# Only the own copy is used: the test writes into its tree (docs/build/adapter-consolidation). Evidence goes to the helper folder.
set -u
COMMIT=dc29fac816175f00ca031c12dc2e91a237c1efc8
ARCH=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/run/astra/main-src.tar
ROOT=/tmp/k3-helper-astra-d
EV=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/astra-d
T=$ROOT/tree
if [ -e "$ROOT" ]; then echo "already exists: $ROOT"; exit 5; fi
mkdir -p "$T" || exit 6
tar -x -f "$ARCH" -C "$T" || { echo "tar failed: $?"; exit 3; }
echo "$COMMIT" > "$T/.k3-work"
cd "$T" || exit 4
echo "tree=$(pwd)"
echo "commit=$(cat .k3-work)"
echo "python3=$(command -v python3) $(python3 --version 2>&1)"
for f in docs/core_catalog/sqlite_catalog/validation/test_import.py docs/core_catalog/tools/build_c_catalog.py docs/core_catalog/tools/lmx_declarations.py; do
  n=$(wc -c < "$f")
  echo "gitblob $f $( (printf 'blob %s\0' "$n"; cat "$f") | sha1sum | cut -d' ' -f1)"
done
grep -n -e 'paths=\[' -e "'bindings/ml.lm2'" docs/core_catalog/sqlite_catalog/validation/test_import.py
grep -n -e 'lmx_declarations' -e 'package_notation' docs/core_catalog/tools/build_c_catalog.py
python3 docs/core_catalog/sqlite_catalog/validation/test_import.py > d.out 2>&1
echo $? > d.exit
echo "exit=$(cat d.exit)"
echo "d.out lines=$(wc -l < d.out)"
cp d.out d.exit "$EV/" && echo "copied d.out d.exit to $EV"
