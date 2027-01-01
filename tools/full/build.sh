#!/usr/bin/env bash
# Run in the repository root with a fresh build directory.
set -euo pipefail
build=${1:?pass the output directory}
mkdir -p "$build/native"
build=$(cd "$build" && pwd)
root=$PWD
export CMAKE_BUILD_PARALLEL_LEVEL=${JOBS:-4} LMX_DB_JOBS=${JOBS:-4}
ext=so
if [[ $(uname -s) == Darwin ]]; then ext=dylib; fi
cmake -S tools/full -B "$build" -G Ninja -DCMAKE_BUILD_TYPE=MinSizeRel \
    -DCMAKE_C_FLAGS=-fPIC -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
# Continue independent libraries after a compilation failure. Never accept a
# partial link. The per-target log identifies every failing translation unit.
ninja -C "$build" -j "$CMAKE_BUILD_PARALLEL_LEVEL" -k 0 full_inventory lmx_full_ports
python3 -B tools/full/native/link.py "$build" --no-build
cd "$build"
export LC_ALL=C
sed -n 's|.*/\([^/]*\.a\)$|\1|p' native/inputs.txt | sort > native/archives.txt
diff -u "$root/tools/full/archives.txt" native/archives.txt
binary=native/liblmx_full.$ext
mkdir -p native/package
if [[ $ext == so ]]; then
    strip --strip-unneeded -o "native/package/${binary##*/}" "$binary"
else
    strip -x -o "native/package/${binary##*/}" "$binary"
fi
python3 -B "$root/tools/full/audit.py" --binary "$binary" --map native/LINK.map \
    --inputs native/inputs.txt --output native/report.json --expect-archives 198 \
    --required-exports "$root/tools/full/required-exports.txt" \
    --after "native/package/${binary##*/}"
# A nonempty ar table alone does not prove any implementation was compiled.
python3 -B - "$root/tools/full" <<'PYTHON'
import json, sys
sys.path.insert(0, sys.argv[1])
from verify import check_inventory
with open('native/report.json') as report:
    check_inventory(json.load(report))
PYTHON
# Resolve names with the native loader without guessing any C prototypes.
UCX_VFS_ENABLE=n python3 -B "$root/tools/full/resolve.py" "native/package/${binary##*/}" \
    --inputs native/inputs.txt --output native/loader.json
