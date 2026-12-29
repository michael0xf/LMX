#!/bin/sh
# The acceptance by the tool on macOS: tools/lmx_dev/acceptance_by_tool_wsl.sh itself, with only what is Linux's replaced
# in a copy made for the run: no `ulimit -v` (macOS refuses it), `timeout` and `sha256sum` given from the run's own bin,
# TinyCC of this Mac without libatomic, any out folder, and no cross check of win32.
# A case that passed leaves only its result.tsv, c.sha (the hash of its C without the line of the sources' hash: two tools on one set of sources compare): the trees of a whole table are gigabytes.
#   sh dev/k3-work/mac/mac_acceptance.sh <a folder of mac_generations.sh> <out folder, not there yet> [--jobs N] [<case> …]
# Run from the root of the checkout. The tool is product 2 of the generations; the kernel and the tests are its sources.
set -u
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
# LMX_TESTS_DIR: the folder that stands as tests/ in the root of the run, as in the script of WSL (a release whose parser samples are not yet in the repository)
ln -s "${LMX_TESTS_DIR:-$ROOT/tests}" "$WORK/checkout/tests" || exit 2
ln -s "$ROOT/html" "$WORK/checkout/html" || exit 2
ln -s "$ROOT/docs" "$WORK/checkout/docs" || exit 2
ln -s "$ROOT/third_party" "$WORK/checkout/third_party" || exit 2
ln -s "$ROOT/lmx-dev/libraries" "$WORK/checkout/lmx-dev/libraries" || exit 2
# timeout: the alarm lives through exec; a case that runs past it ends by SIGALRM, exit 142 where Linux says 124
printf '#!/bin/sh\nexec perl -e '"'"'alarm shift; exec @ARGV or exit 127'"'"' "$@"\n' > "$WORK/bin/timeout"
printf '#!/bin/sh\nexec shasum -a 256 "$@"\n' > "$WORK/bin/sha256sum"
chmod +x "$WORK/bin/timeout" "$WORK/bin/sha256sum"
sed -e 's/ulimit -v \$((1212 \* 1024)) && //g' \
    -e 's/ || { \[ "\$(jobs -rp | wc -l)" -gt 0 \].*; }; do sleep/; do sleep/' \
    -e 's/| wc -l)$/| wc -l | tr -d " ")/' \
    -e "s|^HERE=.*|HERE=$ROOT/tools/lmx_dev|" \
    -e 's|\*) echo "the out folder is to stand under.*|*) ;;|' \
    -e "s|^export TCC=.*|export TCC=$TCC|" \
    -e "s|^export TCC_LIBDIR=.*|export TCC_LIBDIR=$(dirname "$TCC")/../lib/tcc|" \
    -e "s|^export CFLAGS LIBS\$|CFLAGS=\"\$CFLAGS -DMAC_OS_X_VERSION_MIN_REQUIRED=110000\"; LIBS=; export CFLAGS LIBS|" \
    -e '/^sh "\$HERE\/win32_check\.sh"/,/"held_bytes=/c\
true' \
    -e '/^result() {/s/; }$/; [ "$1" != PASS ] || mac_trim "$folder"; }/' \
    -e '/> "\$folder\/c\.sha"$/s/^    /    [ -f "$folder\/c.sha" ] || /' \
    -e "s|sed -i 's/^recipe:|perl -pi -e 's/^recipe:|g" \
    "$ROOT/tools/lmx_dev/acceptance_by_tool_wsl.sh" > "$WORK/driver.sh" || exit 2
# a passed case keeps only what tools/lmx_dev/own_judge.sh reads: the line of its C that says it is whole, and what it wrote to stderr
cat > "$WORK/bin/mac_trim" <<'TRIM'
#!/bin/sh
f=$1; c=$f/product/lmx.c; kept=
[ ! -f "$c" ] || { grep -m1 '(arena->kernel_end) = [1-9]' "$c" > "$f/own.c"; kept=1; LC_ALL=C grep -a -v '^/\* text ' "$c" | shasum -a 256 | cut -c1-64 > "$f/c.sha"; }
# LMX_C_REF=<file>: the lines by which this C differs from that one stay in c.own - two tools whose KERNELS differ compare the program's own part by it
[ ! -f "$c" ] || [ -z "${LMX_C_REF:-}" ] || sh "$(dirname "$0")/mac_c_lines" "$c" | diff "$LMX_C_REF" - | grep '^[<>]' > "$f/c.own"
find "$f" -mindepth 1 -maxdepth 1 ! -name result.tsv ! -name own.c ! -name run.err ! -name c.sha ! -name c.own -exec rm -rf {} +
[ -z "$kept" ] || { mkdir -p "$f/product" && mv "$f/own.c" "$f/product/lmx.c"; }
TRIM
# a C as lines to compare: without the hash of the sources, the head of the stored text and the count of the native rows; each row of the table on its own line
cat > "$WORK/bin/mac_c_lines" <<'LINES'
#!/bin/sh
LC_ALL=C sed '2s/ [0-9a-f]* \*\/$/ *\//' "$1" | LC_ALL=C grep -v -e '^/\* text ' -e 'lm_native_row_count\[1\] = ' | LC_ALL=C awk '{gsub(/}, \{/, "},\n{"); print}'
LINES
chmod +x "$WORK/bin/mac_trim"
PATH="$WORK/bin:$PATH" exec bash "$WORK/driver.sh" "$WORK/checkout" "$GEN/3/lmx" "$OUT" "$@"
