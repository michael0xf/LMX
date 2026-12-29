#!/usr/bin/env bash
# Reproduce the two possible C orders in 234cm in a disposable directory.
set -euo pipefail
ulimit -s 65536
[[ $# = 1 ]] || { echo "usage: bash $0 TOOL" >&2; exit 2; }
tool=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
mkdir src src/test
cp "$tool.lmx" lmx.lmx
cp "$tool.build" lmx.build
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' >src/recipe.lm2
printf 'Order.run()\n' >src/program.lm2
cp "$here/order.lm2" src/test/order.lm2
# Replace only the single unordered comparison in the generated copy.
python3 - "$tool.c" lmx.c <<'PY'
from pathlib import Path
import re,sys
source=Path(sys.argv[1]).read_text()
cond=re.compile(r'^(    if \()(l_Walk_state_many_slot_to_size_t_shaped_[a-f0-9]+\(state, cell\)) != (l_Walk_state_many_slot_to_size_t_shaped_[a-f0-9]+\(state, cell \+ 1U\))\) \{$',re.M)
if len(cond.findall(source)) != 1:
    sys.exit("expected the single unsequenced comparison of 234cm")
src=cond.sub(r"""    size_t lhs, rhs;
    if (getenv("LMX_PROBE_RL")) {
        rhs = \3;
        lhs = \2;
    } else {
        lhs = \2;
        rhs = \3;
    }
    if (lhs != rhs) {""",source)
Path(sys.argv[2]).write_text(src)
PY
. "$root/tools/lmx_dev/target_row.sh"
lmx_target "$PWD/lmx.build" "$(gcc -print-file-name=libatomic.so.1)"
gcc $CFLAGS -I"$root/third_party/sljit/sljit_src" -o lmx lmx.c $LIBS
run() {
    local tag=$1 want=$2 rc=0
    mkdir "$tag"
    ./lmx "$PWD/src/recipe.lm2" "$PWD/src" "$PWD/src/program.lm2" "$PWD/$tag" >"$tag.log" 2>&1 || rc=$?
    if [[ "$rc" != "$want" ]]; then cat "$tag.log";exit 1;fi
    echo "$tag $rc"
}
unset LMX_PROBE_RL
run left_first 11
grep -E 'different shapes .* b$' left_first.log
export LMX_PROBE_RL=1
run right_first 11
grep -E 'different shapes .* a$' right_first.log
# Remove just the extra group on the left. The same field paths now compile.
sed -i 's/((a\\x a\\y) a\\z)/(a\\x a\\y a\\z)/' src/test/order.lm2
run equal_shape 0
