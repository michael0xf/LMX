#!/bin/sh
# A separate invocation reads the wire text. No live document or address
# from the producer is available to the receiving process.
set -eu
[ "$#" -eq 1 ] || { echo "usage: sh check_snapshot.sh TOOL" >&2; exit 2; }
tool=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
here=$(cd "$(dirname "$0")" && pwd)
map=$(cd "$here/../.." && pwd)
root=$(cd "$map/../.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
mkdir -p "$work/src/modules" "$work/out"
sh "$map/src/native/bind.sh" "$work/src/modules"
python3 -B "$map/src/native/bind_marks.py" "$work/src/modules"
cp "$here/check_snapshot.lm2" "$work/src/modules/"
printf '%s\n' 'MixFull.start\run()' > "$work/program.lm2"
cd "$work"
"$tool" "$here/recipe.lm2" "$work/src" "$work/program.lm2" "$work/out"
. "$root/tools/lmx_dev/target_row.sh"
flags=$work/out/lmx.build
if [ ! -f "$flags" ]; then flags=$tool.build; fi
lmx_target "$flags" "${ATOMIC:-}"
compiler=${CC:-tcc}
"$compiler" $CFLAGS -O0 -o "$work/out/lmx" "$work/out/lmx.c" $LIBS
unset MIX_SNAPSHOT_RECEIVER
"$work/out/lmx" >times || { cat times; exit 1; }
cat times
python3 -B - <<'PY'
from pathlib import Path
from statistics import median
import re

text = Path('times').read_text()
ages = [1000, 10000, 100000]
graphs = re.findall(r'^graph age=(\d+) (.+)$', text, re.M)
if [int(age) for age, _ in graphs] != ages or len({shape for _, shape in graphs}) != 1:
    raise SystemExit('the live document has changed shape')
for age in ages:
    samples = re.findall(rf'^age={age} two_sides_ms=([\d.]+)$', text, re.M)
    if len(samples) != 9:
        raise SystemExit(f'missing samples at age {age}')
    print(f'age={age} median_cpu_ms={median(map(float, samples)):.3f}')
PY
MIX_SNAPSHOT_RECEIVER=1 "$work/out/lmx"
