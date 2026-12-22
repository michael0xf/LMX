#!/bin/sh
# The WSL phase of the build of the native kernel-3 syntax checker (tools/lmx_dev/native_syntax.py). The kernel's own tool translates
# the checker's program (lmx-dev/kernel-3/tests/syntax_check.lm2) with the kernel of the checkout; the pinned TinyCC 0.9.27 (Ubuntu,
# LP64) builds the C with the flags of the kernel natives; the text of the program's graph goes beside the binary, which reads it
# when it starts; result.txt is written into the request directory. The tool is the seed of the checkout, compiled here, where the
# request names one; else the tool the request names. The service starts it:
#   wsl.exe -d Ubuntu -- sh /mnt/c/<checkout>/tools/lmx_dev/syntax_build_wsl.sh /mnt/c/<checkout>/build/lmx_dev/syntax-build
set -eu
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
if [ "$(sha256sum "$TCC" | cut -d' ' -f1)" != "$(value tcc_sha256)" ]; then
    echo "the pinned tcc does not have the recorded SHA-256" >&2
    exit 3
fi
if [ "$(sha256sum "$ATOMIC" | cut -d' ' -f1)" != "$(value libatomic_sha256)" ]; then
    echo "libatomic does not have the recorded SHA-256" >&2
    exit 3
fi
compile() {  # <the C> <the binary>
    "$TCC" -B"$TCC_LIBDIR" $(value cflags) -o "$2" "$1" "$ATOMIC" $(value ldflags)
}
W=$(mktemp -d /tmp/lmx-syntax-build.XXXXXX)
trap 'rm -rf "$W"' EXIT
mkdir -p "$W/sources/kernel" "$W/sources/test" "$W/product"
cp "$SOURCES"/kernel/*.lm2 "$W/sources/kernel/"
cp "$SOURCES/tests/syntax_check.lm2" "$W/sources/test/"
printf 'recipe:\n    components: kernel test\n    product: "lmx.c"\n    checks:\n' > "$W/sources/recipe.lm2"
printf 'SyntaxCheck\\launched\\run(Thread\\item_to_ref_lmx\\launch(Thread\\ref_lmx\\current()))\n' > "$W/sources/program.lm2"
if [ -n "$SEED" ]; then
    compile "$SEED/lmx.c" "$W/tool"
    # a tool with its imprint reads no text: a seed may be lmx.c alone
    [ ! -f "$SEED/lmx.lmx" ] || cp "$SEED/lmx.lmx" "$W/tool.lmx"
    TOOL="$W/tool"
fi
if [ ! -x "$TOOL" ]; then
    echo "no tool at $TOOL" >&2
    exit 4
fi
if ! ( cd "$W" && ulimit -v $((1212 * 1024)) && exec timeout 600 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2>&1 \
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
    echo "binary_sha256=$(sha256sum "$BIN" | cut -d' ' -f1)"
    echo "text_sha256=$(sha256sum "$BIN.lmx" | cut -d' ' -f1)"
    echo "tool_sha256=$(sha256sum "$TOOL" | cut -d' ' -f1)"
    echo "compiler_sha256=$(value tcc_sha256)"
    echo "atomic_sha256=$(value libatomic_sha256)"
} > "$REQ/result.txt"
echo "built $BIN"
