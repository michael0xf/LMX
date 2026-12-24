#!/bin/sh
# dev/k3-work/examples/tool_from_seed_mac.sh (examples, 23 December 2026): a tool of the current main on the M1 from
# seed/linux while the seed is older than the `mac:` branch: first the sources with their `mac:` blocks cut out are
# translated by the seed's tool (macOS then takes `default:`, with mac_shim.h), then that tool translates main as it is.
#   sh dev/k3-work/examples/tool_from_seed_mac.sh <out folder, not there yet>      (from the root of the checkout)
# The tool is <out>/b/lmx.
set -u
OUT=${1:?out folder}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
SHIM=$(pwd)/dev/k3-work/mac/mac_shim.h
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/seed" "$OUT/cut" "$OUT/whole" "$OUT/a" "$OUT/b" || exit 2
OUT=$(cd "$OUT" && pwd)
build() {  # <the C> <the binary>: the shim only for a C that has no branch for this system
    if grep -q -E '^#(el)?if defined\(__APPLE__\)' "$1"; then
        "$TCC" -pthread -D_GNU_SOURCE -o "$2" "$1" || { echo "not built: $1"; exit 2; }
    else
        "$TCC" -pthread -D_GNU_SOURCE -include "$SHIM" -o "$2" "$1" || { echo "not built: $1"; exit 2; }
    fi
}
translate() {  # <the tool> <the folder of the product> <the sources> <what>
    ( cd "$2" && "$1" "$3/recipe.lm2" "$3" "$3/tool-program.lm2" "$2" > run.out 2> run.err )
    code=$?
    echo "--- $4: exit $code"
    [ "$code" = 0 ] && [ -f "$2/lmx.c" ] || { head -12 "$2/run.out" | cut -c1-300; head -5 "$2/run.err"; echo "$4: no C"; exit 2; }
}
sed -E -e 's/^void __atomic_(load|store|exchange)\((size_t size[^;]*)\);/void lmx_seed_\1(\2) __asm__("___atomic_\1");/' \
       -e 's/__atomic_(load|store|exchange)\(sizeof/lmx_seed_\1(sizeof/g' seed/linux/lmx.c > "$OUT/seed/copy.c" || exit 2
build "$OUT/seed/copy.c" "$OUT/seed/lmx"
[ ! -f seed/linux/lmx.lmx ] || cp seed/linux/lmx.lmx "$OUT/seed/lmx.lmx"
# the C of the seed beside its binary (mac): a tool knows its own kernel by it and writes the translator's mark into the C of the programs
cp seed/linux/lmx.c "$OUT/seed/lmx.c" || exit 2
cp -R lmx-dev/kernel-3/. "$OUT/whole/" || exit 2
cp -R lmx-dev/kernel-3/. "$OUT/cut/" || exit 2
python3 -I - "$OUT/cut" <<'PY'
import pathlib, re, sys
for path in pathlib.Path(sys.argv[1]).rglob("*.lm2"):
    out, skip = [], None
    for line in path.read_text(encoding="utf-8").split("\n"):
        indent = len(line) - len(line.lstrip(" "))
        if skip is not None:
            if not line.strip() or indent > skip:
                continue
            skip = None
        if re.fullmatch(r" *mac:", line):
            skip = indent
            continue
        out.append(line)
    path.write_text("\n".join(out), encoding="utf-8")
PY
# a seed that has a branch for this system reads `mac:` itself: main is translated as it is, nothing cut
if grep -q -E '^#(el)?if defined\(__APPLE__\)' "$OUT/seed/copy.c"; then
    # two steps always (mac): the C of a tool is printed by the translator that made it, the C of the programs by the tool's own, and the two must be one
    translate "$OUT/seed/lmx" "$OUT/a" "$OUT/whole" "main as it is, by the seed's tool"
    build "$OUT/a/lmx.c" "$OUT/a/lmx"
    translate "$OUT/a/lmx" "$OUT/b" "$OUT/whole" "main as it is, by that"
    build "$OUT/b/lmx.c" "$OUT/b/lmx"
    echo "TOOL $OUT/b/lmx"
    exit 0
fi
translate "$OUT/seed/lmx" "$OUT/a" "$OUT/cut" "main without mac:, by the seed's tool"
build "$OUT/a/lmx.c" "$OUT/a/lmx"
translate "$OUT/a/lmx" "$OUT/b" "$OUT/whole" "main as it is, by that"
build "$OUT/b/lmx.c" "$OUT/b/lmx"
echo "TOOL $OUT/b/lmx"
