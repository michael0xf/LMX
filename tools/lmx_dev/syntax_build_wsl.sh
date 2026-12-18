#!/bin/sh
# The WSL phase of `rebuild-syntax` (tools/lmx_dev/native_syntax.py). It compiles the translated entry into the native kernel-3
# syntax checker with the pinned TinyCC 0.9.27 (Ubuntu, LP64) and the flags that the request names (the flags of the kernel
# natives, REPORT-T-20261211), and writes result.txt into the request directory. The coordinator starts it from the shared checkout:
#   wsl.exe -d Ubuntu -- sh /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/syntax_build_wsl.sh /mnt/c/Nyasha_Planet/LMX/build/lmx_dev/syntax-build
set -eu
REQ="$1"
value() {
    sed -n "s/^$1=//p" "$REQ/request.env"
}
TCC=$(value tcc)
TCC_LIBDIR=$(value tcc_libdir)
ATOMIC=$(value libatomic)
BIN=$(value binary)
if [ "$(sha256sum "$TCC" | cut -d' ' -f1)" != "$(value tcc_sha256)" ]; then
    echo "the pinned tcc does not have the recorded SHA-256" >&2
    exit 3
fi
if [ "$(sha256sum "$ATOMIC" | cut -d' ' -f1)" != "$(value libatomic_sha256)" ]; then
    echo "libatomic does not have the recorded SHA-256" >&2
    exit 3
fi
mkdir -p "$(dirname "$BIN")"
"$TCC" -B"$TCC_LIBDIR" $(value cflags) -o "$BIN" "$REQ/output.c" "$ATOMIC" $(value ldflags)
BIN_SHA=$(sha256sum "$BIN" | cut -d' ' -f1)
{
    echo "request_id=$(value request_id)"
    echo "binary_sha256=$BIN_SHA"
    echo "compiler_sha256=$(value tcc_sha256)"
    echo "atomic_sha256=$(value libatomic_sha256)"
} > "$REQ/result.txt"
echo "built $BIN $BIN_SHA"
