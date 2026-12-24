#!/bin/sh
# The acceptance by the tool on macOS: tools/lmx_dev/acceptance_by_tool_wsl.sh itself, with only what is Linux's replaced
# in a copy made for the run: no `ulimit -v` (macOS refuses it), `timeout` and `sha256sum` given from the run's own bin,
# TinyCC of this Mac without libatomic, any out folder, and no cross check of win32.
# A case that passed leaves only its result.tsv: the trees of a whole table are gigabytes.
#   sh dev/k3-work/mac/mac_acceptance.sh <a folder of mac_generations.sh> <out folder, not there yet> [--jobs N] [<case> …]
# Run from the root of the checkout. The tool is product 2 of the generations; the kernel and the tests are its sources.
# PREPARE_OF names another prepare_case.sh (the cases' own code under `program:` of the recipe, for a tool that reads it beside `components:`)
set -u
export LMX_DEV_TOOLS="$(pwd)/tools/lmx_dev"
GEN=${1:-}
OUT=${2:-}
[ -x "$GEN/3/lmx" ] && [ -d "$GEN/sources/tests" ] && [ -n "$OUT" ] || { sed -n '6,7p' "$0"; exit 2; }
shift 2
[ -e "$OUT" ] || [ -e "$OUT.work" ] && { echo "the out folder is there already: $OUT"; exit 2; }
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
ROOT=$(pwd)
GEN=$(cd "$GEN" && pwd)
mkdir -p "$OUT.work/bin" "$OUT.work/checkout/lmx-dev" || exit 2
WORK=$(cd "$OUT.work" && pwd)
OUT="${WORK%.work}"
cp -R "$GEN/sources" "$WORK/checkout/lmx-dev/kernel-3" || exit 2
ln -s "$ROOT/tests" "$WORK/checkout/tests" || exit 2
ln -s "$ROOT/html" "$WORK/checkout/html" || exit 2
ln -s "$ROOT/docs" "$WORK/checkout/docs" || exit 2
ln -s "$ROOT/third_party" "$WORK/checkout/third_party" || exit 2
# the packages of a case (`packages: numbers;`) stand there
[ ! -d "$ROOT/lmx-dev/libraries" ] || { mkdir -p "$WORK/checkout/lmx-dev"; [ -e "$WORK/checkout/lmx-dev/libraries" ] || ln -s "$ROOT/lmx-dev/libraries" "$WORK/checkout/lmx-dev/libraries"; } || exit 2
# timeout: the alarm lives through exec; a case that runs past it ends by SIGALRM, exit 142 where Linux says 124
printf '#!/bin/sh\nexec perl -e '"'"'alarm shift; exec @ARGV or exit 127'"'"' "$@"\n' > "$WORK/bin/timeout"
printf '#!/bin/sh\nexec shasum -a 256 "$@"\n' > "$WORK/bin/sha256sum"
chmod +x "$WORK/bin/timeout" "$WORK/bin/sha256sum"
sed -e 's/ulimit -v \$((1212 \* 1024)) && //g' \
    -e 's/ || { \[ "\$(jobs -rp | wc -l)" -gt 0 \].*; }; do sleep/; do sleep/' \
    -e 's/| wc -l)$/| wc -l | tr -d " ")/' \
    -e "s|^HERE=.*|HERE=$ROOT/tools/lmx_dev|" \
    -e "s|^PREPARE=.*|PREPARE=${PREPARE_OF:-$ROOT/tools/lmx_dev/prepare_case.sh}|" \
    -e 's|\*) echo "the out folder is to stand under.*|*) ;;|' \
    -e "s|^export TCC=.*|export TCC=$TCC|" \
    -e "s|^export TCC_LIBDIR=.*|export TCC_LIBDIR=$(dirname "$TCC")/../lib/tcc|" \
    -e "s|^export CFLAGS LIBS\$|LIBS=; export CFLAGS LIBS|" \
    -e '/^sh "\$HERE\/win32_check\.sh"/,/"held_bytes=/c\
true' \
    -e '/^result() {/s/; }$/; [ "$1" != PASS ] || find "$folder" -mindepth 1 -maxdepth 1 ! -name result.tsv -exec rm -rf {} +; }/' \
    "$ROOT/tools/lmx_dev/acceptance_by_tool_wsl.sh" > "$WORK/driver.sh" || exit 2
PATH="$WORK/bin:$PATH" exec bash "$WORK/driver.sh" "$WORK/checkout" "$GEN/3/lmx" "$OUT" "$@"
