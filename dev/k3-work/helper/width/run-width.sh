#!/bin/sh
# helper, 26 December 2026: the width case of astra-1 (dev/k3-work/astra-1/machines/width.md, section "Повтор"), for 32 and 33 names, with the
# kernel's generation 3 as G3. It runs the commands of that section with two changes: the 32-bit product is a static build with gcc -m32 that
# runs natively (no qemu, as on x86-64 a static -m32 program runs directly), and every result is a sha256 line, so that the same script gives
# the same C on two machines (the 64-bit tool's C is the one to compare between them).
#
#   sh dev/k3-work/helper/width/run-width.sh G3 OUT     (from the repository root)
#
#   G3   the generation-3 folder of the kernel: lmx, lmx.c, lmx.lmx, lmx.build. Absolute path.
#   OUT  a folder for the results: created if missing, must be empty. Not build/ and not build2/.
#
# Optional environment: M32FLAGS, extra gcc flags for -m32 (the 32-bit headers and libraries); empty when gcc-multilib is installed system-wide.
# The 32-bit step runs only where gcc -m32 links and runs a static program (Linux x86-64); elsewhere the script says it skipped that step.
# It reads the repository and writes only under OUT.
set -eu

G3=${1:?usage: run-width.sh G3 OUT}
OUT=${2:?usage: run-width.sh G3 OUT}
case $G3 in /*) ;; *) echo "G3 must be an absolute path" >&2; exit 2 ;; esac
for f in lmx lmx.c lmx.lmx lmx.build; do
    [ -e "$G3/$f" ] || { echo "no $G3/$f" >&2; exit 2; }
done
[ -e "$OUT" ] || mkdir -p "$OUT" || exit 2
[ -d "$OUT" ] && [ -z "$(ls -A "$OUT")" ] || { echo "OUT must be an empty folder: $OUT" >&2; exit 2; }
S=$PWD/dev/k3-work/astra-1/machines/wide
[ -d "$S" ] || { echo "run from the repository root: no $S" >&2; exit 2; }
W=$OUT
RES=$OUT/results.txt

# sha256 of a file, with sha256sum (Linux) or shasum (macOS)
sha() { if command -v sha256sum > /dev/null 2>&1; then sha256sum "$1" | cut -c1-64; else shasum -a 256 "$1" | cut -c1-64; fi; }
say() { echo "$*" | tee -a "$RES"; }
: > "$RES"

# the target row of the kernel's build (flags and libraries of linux), as the build's own helper reads it
. tools/lmx_dev/target_row.sh
lmx_target "$G3/lmx.build" ""
flags="-D_TIME_BITS=64 -D_FILE_OFFSET_BITS=64"
flags32="$flags ${M32FLAGS:-}"

# can gcc -m32 link and run a static program here?
m32_ok() {
    printf 'int main(void) { return 0; }\n' > "$W/m32probe.c" &&
        gcc -m32 -static ${M32FLAGS:-} "$W/m32probe.c" -o "$W/m32probe" > /dev/null 2>&1 &&
        [ -x "$W/m32probe" ] && "$W/m32probe"
}
if m32_ok; then M32=yes; else M32=no; fi
say "generation 3: $G3 (lmx sha256 $(sha "$G3/lmx"); lmx.c sha256 $(sha "$G3/lmx.c"))"
say "gcc: $(gcc --version | head -n 1); -m32 static runs here: $M32; CFLAGS: $CFLAGS; LIBS: $LIBS"

# 1. the warnings of the kernel's C, 64-bit and 32-bit (-fsyntax-only), as in the section
for arch in 64 32; do
    if [ "$arch" = 32 ] && [ "$M32" = no ]; then say "32-bit syntax check: skipped (no -m32 here)"; break; fi
    if [ "$arch" = 32 ]; then fl=$flags32; else fl=$flags; fi
    gcc -m$arch $CFLAGS $fl -fsyntax-only -Wno-error \
        -Wpointer-to-int-cast -Wint-to-pointer-cast -Wsizeof-pointer-memaccess \
        -Wconversion -Wsign-conversion -Wformat=2 "$G3/lmx.c" 2> "$W/syntax$arch.log" || true
    say "syntax -m$arch: warnings sha256 $(sha "$W/syntax$arch.log") ($(wc -l < "$W/syntax$arch.log") lines)"
done
if [ "$M32" = yes ] && cmp -s "$W/syntax64.log" "$W/syntax32.log"; then say "syntax warnings 64 and 32: same"; elif [ "$M32" = yes ]; then say "syntax warnings 64 and 32: differ"; fi

# 2. the 32-bit product of the same C: static, with the shift check; it reads its program text beside it, under the name lmx.lmx
if [ "$M32" = yes ]; then
    # the tool finds its own kernel by the C beside it (its first line), so lmx.c, lmx.lmx and lmx.build all sit beside the product
    mkdir "$W/t32" || exit 2
    cp "$G3/lmx.c" "$G3/lmx.lmx" "$G3/lmx.build" "$W/t32/" || exit 2
    gcc -m32 -static $CFLAGS $flags32 -fsanitize=shift "$W/t32/lmx.c" -o "$W/t32/lmx" $LIBS > "$W/t32/compile.out" 2>&1 || {
        say "32-bit product: the compiler refused it (see $W/t32/compile.out)"; exit 1; }
    say "32-bit product: $W/t32/lmx (sha256 $(sha "$W/t32/lmx"))"
fi

# 3. the two programs: 33 names as the example is, 32 names with n32 removed and n31 in its place (as the section does)
for n in 32 33; do
    s=$W/src$n
    cp -R "$S" "$s" || exit 2
    if [ "$n" = 32 ]; then
        sed -e '/n32 :int/d' -e 's/n32/n31/g' -e 's/!= 32/!= 31/g' "$s/extra/wide.lm2" > "$s/extra/wide.new" && mv "$s/extra/wide.new" "$s/extra/wide.lm2"
    fi
    mkdir "$W/host$n" || exit 2
    if "$G3/lmx" "$s/recipe.lm2" "$s" "$s/program.lm2" "$W/host$n" > "$W/host$n.out" 2>&1; then
        say "names $n, 64-bit tool: exit 0; C sha256 $(sha "$W/host$n/lmx.c"); lmx.lmx sha256 $(sha "$W/host$n/lmx.lmx")"
    else
        say "names $n, 64-bit tool: exit $?"
    fi
    grep 'static int .*Wide_Outer_Inner_take.*;' "$W/host$n/lmx.c" | sed 's/^/   64-bit signature: /' | tee -a "$RES" || true
    [ "$M32" = yes ] || continue
    mkdir "$W/guest$n" || exit 2
    code=0
    "$W/t32/lmx" "$s/recipe.lm2" "$s" "$s/program.lm2" "$W/guest$n" > "$W/guest$n.out" 2> "$W/guest$n.err" || code=$?
    say "names $n, 32-bit tool: exit $code; C sha256 $(sha "$W/guest$n/lmx.c"); lmx.lmx sha256 $(sha "$W/guest$n/lmx.lmx")"
    if cmp -s "$W/host$n/lmx.lmx" "$W/guest$n/lmx.lmx"; then say "   lmx.lmx of 64-bit and 32-bit tools: same"; else say "   lmx.lmx of 64-bit and 32-bit tools: differ"; fi
    if cmp -s "$W/host$n/lmx.c" "$W/guest$n/lmx.c"; then say "   C of 64-bit and 32-bit tools: same"; else say "   C of 64-bit and 32-bit tools: differ"; fi
    grep 'static int .*Wide_Outer_Inner_take.*;' "$W/guest$n/lmx.c" | sed 's/^/   32-bit signature: /' | tee -a "$RES" || true
    say "   runtime messages of the 32-bit tool (stderr lines): $(wc -l < "$W/guest$n.err")"
    grep -i 'runtime error' "$W/guest$n.err" | head -n 3 | sed 's/^/   /' | tee -a "$RES" || true
done
say "done; results in $RES"
