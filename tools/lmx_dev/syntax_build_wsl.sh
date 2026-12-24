#!/bin/sh
# The shell phase (in the WSL VM under Windows, else on the machine itself) of the build of the native kernel-3 syntax checker (tools/lmx_dev/native_syntax.py). The kernel's own tool translates
# the checker's program (lmx-dev/kernel-3/tests/syntax_check.lm2) with the kernel of the checkout; the pinned TinyCC 0.9.27 (Ubuntu,
# LP64) builds the C with the flags of the kernel natives; the text of the program's graph goes beside the binary, which reads it
# when it starts; result.txt is written into the request directory. The tool is the seed of the checkout, compiled here, where the
# request names one; else the tool the request names. The service starts it:
#   wsl.exe -d Ubuntu -- sh /mnt/c/<checkout>/tools/lmx_dev/syntax_build_wsl.sh /mnt/c/<checkout>/build/lmx_dev/syntax-build
set -eu
here=$(cd "$(dirname "$0")" && pwd)
. "$here/host.sh"
REQ="$1"
value() {
    sed -n "s/^$1=//p" "$REQ/request.env"
}
TCC=$(value tcc)
TCC_LIBDIR=$(value tcc_libdir)
ATOMIC=$(value libatomic)
BIN=$(value binary)
SOURCES=$(value sources)
SEED=$(value seed)
TOOL=$(value tool)
# the program built: the syntax checker, unless the request names another of the kernel's test folder
ENTRY_FILE=$(value entry_file)
ENTRY_FILE=${ENTRY_FILE:-syntax_check.lm2}
PROGRAM=$(value program)
[ -n "$PROGRAM" ] || PROGRAM='SyntaxCheck.launched\run(Thread.item_to_ref_lmx\launch(Thread.ref_lmx\current()))'
if [ ! -x "$TCC" ]; then
    echo "no TinyCC at $TCC" >&2
    exit 3
fi
if [ "$($LMX_SHA "$TCC" | cut -d' ' -f1)" != "$(value tcc_sha256)" ]; then
    echo "the pinned tcc does not have the recorded SHA-256" >&2
    exit 3
fi
# a system whose TinyCC holds the atomic functions names no libatomic
if [ -n "$ATOMIC" ] && [ "$($LMX_SHA "$ATOMIC" | cut -d' ' -f1)" != "$(value libatomic_sha256)" ]; then
    echo "libatomic does not have the recorded SHA-256" >&2
    exit 3
fi
compile() {  # <the C> <the binary>
    lmx_cc "$TCC" "$TCC_LIBDIR" "$1" "$2" "$(value cflags)" ${ATOMIC:+"$ATOMIC"} $(value ldflags)
}
W=$(mktemp -d /tmp/lmx-syntax-build.XXXXXX)
trap 'rm -rf "$W"' EXIT
mkdir -p "$W/sources/kernel" "$W/sources/test" "$W/product"
cp "$SOURCES"/kernel/*.lm2 "$W/sources/kernel/"
cp "$SOURCES/tests/$ENTRY_FILE" "$W/sources/test/"
printf 'recipe:\n    components: kernel\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$W/sources/recipe.lm2"
printf '%s\n' "$PROGRAM" > "$W/sources/program.lm2"
if [ -n "$SEED" ]; then
    compile "$SEED/lmx.c" "$W/tool"
    # the tool reads its graph at its start from the text beside it
    cp "$SEED/lmx.lmx" "$W/tool.lmx"
    TOOL="$W/tool"
fi
if [ ! -x "$TOOL" ]; then
    echo "no tool at $TOOL" >&2
    exit 4
fi
if ! ( cd "$W" && lmx_limit $((1212 * 1024)) && lmx_exec_timeout 600 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2>&1 \
    || [ ! -f "$W/product/lmx.c" ] || [ ! -f "$W/product/lmx.lmx" ]; then
    echo "the tool did not write the checker:" >&2
    grep -v '^[[:space:]]*$' "$W/tool.out" | tail -n 8 >&2
    exit 5
fi
mkdir -p "$(dirname "$BIN")"
compile "$W/product/lmx.c" "$BIN.new"
# the text first, then the binary that reads it under its own name
cp "$W/product/lmx.lmx" "$BIN.lmx"
mv -f "$BIN.new" "$BIN"
{
    echo "request_id=$(value request_id)"
    echo "binary_sha256=$($LMX_SHA "$BIN" | cut -d' ' -f1)"
    echo "text_sha256=$($LMX_SHA "$BIN.lmx" | cut -d' ' -f1)"
    echo "tool_sha256=$($LMX_SHA "$TOOL" | cut -d' ' -f1)"
    echo "compiler_sha256=$(value tcc_sha256)"
    echo "atomic_sha256=$(value libatomic_sha256)"
} > "$REQ/result.txt"
echo "built $BIN"
