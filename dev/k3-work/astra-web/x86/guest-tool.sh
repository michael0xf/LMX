#!/bin/sh
# Full includes a native LMX Tool built from the same component sources.
set -eu
[ "$#" = 3 ] || { echo "usage: guest-tool.sh nt|dos HOST_LMX OUTPUT" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
tool=$(realpath "$2")
mkdir -p "$3/product"
out=$(cd "$3" && pwd)
src=$root/lmx-dev/kernel-3
ulimit -s 65536
{
    printf '%s\n' 'recipe:' '    components: kernel' '    product: "lmx.c"'
    cat "$here/targets.lm2"
    echo '    checks:'
} >"$out/recipe.lm2"
"$tool" "$out/recipe.lm2" "$src" "$src/tool-program.lm2" "$out/product"
# Splice reads the kernel item count for component-free recipes from
# neighboring C. Embed that metadata in the guest Tool built for the kit.
python3 -B - "$out/product/lmx.c" <<'PYTHON'
from pathlib import Path
import re
import sys

source = Path(sys.argv[1]).read_bytes()
header = re.match(rb"/\*@ text\*/\s*/\* text \d+ [0-9a-f]+ ([1-9]\d*) ", source)
if not header:
    raise ValueError("Missing Tool graph metadata")
source, changed = re.subn(
    rb"(static size_t l_Splice_arena_to_size_t_own_items_\w+\(KernelArena \* arena\)\s*\{).*?\n\}",
    rb"\1\n    return " + header[1] + rb"U;\n}", source, flags=re.S)
if changed != 1:
    raise ValueError("Expected a single Tool graph size reader")
Path(sys.argv[1]).write_bytes(source)
PYTHON
case "$1" in
    nt)
        sh "$here/nt/build.sh" "$out/product/lmx.c" "$out/nt"
        # Exercise the guest adapter's algorithm against the cross build.
        work=$(mktemp -d "$out/.adapt.XXXXXXXX")
        trap 'rm -rf "$work"' EXIT
        cp "$out/product/lmx.c" "$work/lmx.c"
        "${HOSTCC:-cc}" -O2 -o "$work/adapt" "$here/nt/adapt.c"
        (cd "$work" && ./adapt)
        python3 -B "$here/nt/adapt.py" "$work/lmx.c" "$work/expected.c"
        cmp "$work/expected.c" "$work/nt.c"
        "${CC:-i686-w64-mingw32-gcc}" -std=gnu99 -march=i686 -m32 -Werror -Os -static-libgcc \
            -D_WIN32_WINNT=0x0400 -DWINVER=0x0400 -mconsole \
            -Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0 \
            -Wl,--stack,8388608 -Wl,--no-insert-timestamp -s -o "$out/nt/adapt.exe" "$here/nt/adapt.c"
        sh "$here/nt/check.sh" "$out/nt/adapt.exe" adapter
        ;;
    dos) LMX_DOS_TOOL=1 sh "$here/dos/build.sh" "$out/product" "$out/dos" ;;
    *) exit 2 ;;
esac
