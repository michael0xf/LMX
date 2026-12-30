#!/bin/sh
# Linux multilib test. Set RUN32=qemu-i386 on hosts without IA32 execution.
set -eu
[ "$#" = 2 ] || { echo 'usage: check.sh HOST_TOOL OUT_DIR' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
tool=$(realpath "$1")
mkdir -p "$2"
out=$(cd "$2" && pwd)
ulimit -s 65536
run32() {
    if [ -n "${RUN32:-}" ]; then "$RUN32" "$@"; else "$@"; fi
}
compile32() {
    "${CC32:-gcc}" -m32 -march=i386 -std=c99 -D_GNU_SOURCE -pthread \
        -Werror -O0 -include "$here/abi.h" "$@" -latomic -lm
}
sh "$here/generate-checks.sh" "$tool" "$out/tests"
sh "$here/panels/generate.sh" "$tool" "$out/panels"
for product in tests panels; do
    grep -Fq '(arena->platforms) = 56;' "$out/$product/lmx.c" ||
        { echo 'Rebuild the host Tool with core.sh first' >&2; exit 1; }
done
# Passing the same generated unit through both libc time ABIs catches a
# hard-coded time_t declaration independently from the width of a pointer.
for bits in 32 64; do
    set --
    if [ "$bits" = 64 ]; then set -- -D_FILE_OFFSET_BITS=64 -D_TIME_BITS=64; fi
    dest=$out/time$bits
    mkdir -p "$dest"
    cp "$out/tests/lmx.lmx" "$dest/"
    printf '%s\n' "typedef char expected_clock[(sizeof(time_t) * CHAR_BIT == $bits) ? 1 : -1];" > "$dest/clock.h"
    compile32 "$@" -include "$dest/clock.h" "$out/tests/lmx.c" -o "$dest/lmx"
    echo "i386 time_t = $bits"
    run32 "$dest/lmx"
done
# The 32-bit translator reads its own source and graph beside the binary.
# A fresh program must agree with the 64-bit host on the graph serialization.
mkdir -p "$out/tool32" "$out/translated"
cp "$(dirname "$tool")/lmx.c" "$(dirname "$tool")/lmx.lmx" "$out/tool32/"
compile32 -O1 "$out/tool32/lmx.c" -o "$out/tool32/lmx"
export RUN32
cat > "$out/tool32/launch" <<'SH'
#!/bin/sh
program=$(dirname "$0")/lmx
if [ -n "${RUN32:-}" ]; then exec "$RUN32" "$program" "$@"; fi
exec "$program" "$@"
SH
chmod +x "$out/tool32/launch"
sh "$here/panels/generate.sh" "$out/tool32/launch" "$out/translated"
cmp "$out/panels/lmx.lmx" "$out/translated/lmx.lmx"
compile32 -I"$here/panels/check" "$out/translated/lmx.c" -o "$out/translated/lmx"
run32 "$out/translated/lmx"
# Exercise the original targets as well, including the L1 declaration writer.
mkdir -p "$out/receivers/modules" "$out/receivers/product"
for unit in l1_receivers printer parser_stream l1_emit_header graph_dump test_file; do
    cp "$root/lmx-dev/kernel-3/tests/$unit.lm2" "$out/receivers/modules/"
done
printf '%s\n' 'recipe:' '    packages: modules' '    product: "lmx.c"' '    checks:' > "$out/receivers/recipe.lm2"
echo 'L1ReceiversCheck.run()' > "$out/receivers/main.lm2"
"$tool" "$out/receivers/recipe.lm2" "$out/receivers" "$out/receivers/main.lm2" "$out/receivers/product"
"${HOSTCC:-gcc}" -std=c99 -D_GNU_SOURCE -pthread -Werror "$out/receivers/product/lmx.c" -latomic -lm -o "$out/receivers/product/lmx"
LMX_KERNEL_TEST_ROOT="$root" "$out/receivers/product/lmx"
sh "$here/limits.sh" "$tool"
