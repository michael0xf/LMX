#!/bin/sh
# DJGPP static ABI 1. Reuse the signed loader and FAT port from build.sh,
# but translate the compact-sdk entry independently of the two CLI clients.
set -eu
export LC_ALL=C LMX_COMPACT_SDK=1 LMX_CHAT=0
here=$(cd "$(dirname "$0")" && pwd)
dos=$(cd "$here/.." && pwd)
root=$(cd "$dos/../../../../.." && pwd)
tool=$1 deps=$2 out=$3
lib=$root/lmx-dev/libraries
install=$lib/install
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
build=$out/djgpp
mkdir -p "$build/product" "$build/src"
cp -R "$out/src/." "$build/src/"
cat "$install/compact/sdk.lm2" "$lib/api/table.lm2" >>"$build/src/install/install.lm2"
printf '%s\n' 'install.hostRequest\serve()' >"$build/program.lm2"
"$tool" "$out/recipe.lm2" "$build/src" "$build/program.lm2" "$build/product"
sh "$install/compact/graph.sh" "$build/product/lmx" "$build/embedded.c"
sh "$lib/api/kernel.sh" "$build/product/lmx.c" "$build/lmx_kernel_api.h"
sh "$lib/api/session.sh" "$build/embedded.c"

# DJGPP has one OS thread. Actor-local storage remains in threads.c.
# The process-wide key lasts until process exit (there is no DLL unload).
# DJGPP libc has no powl. values.inc takes an integer exponent, so the
# GCC long-double integer-power builtin can keep the full x87 precision.
"$cc" -std=gnu99 -march=i386 -Os -fno-strict-aliasing -Werror -Wno-attributes \
    -I"$dos/threads" -I"$dos" -I"$build" -I"$out" -I"$deps/net" \
    $(cat "$deps/data/cflags" "$deps/libs/cflags" "$deps/net/cflags") \
    -I"$install" -I"$install/compact" -I"$root/html/c-api" -I"$lib/api" \
    -DLMX_INSTALL_STANDALONE -DLMX_COMPACT_SDK=1 -Dpowl=__builtin_powil \
    -D__thread= '-Dpthread_key_delete(k)=((void)(k))' \
    -include "$dos/platform.h" -include "$dos/full/fs.h" -include "$here/port.h" \
    -fsanitize-coverage=trace-pc -c "$install/compact/host.c" -o "$build/host.o"

# Resolve only the archive members actually referenced by the compact
# graph. Do not distribute the full data/network/Commander archives.
set --
for archive in $(cat "$deps/libs/libs" "$deps/net/libs" "$deps/data/libs"); do
    case "$archive" in
        -lm) ;; # Link the consumer's own math runtime at the final link.
        *.a) set -- "$@" "$archive" ;;
        *) echo "Unexpected library: $archive" >&2; exit 1 ;;
    esac
done
"$("$cc" -print-prog-name=ld)" -r -o "$build/lmx.o" "$build/host.o" "$out/threads.o" \
    --start-group "$@" --end-group
ar=${DOS_AR:-$("$cc" -print-prog-name=ar)}
if ! "$ar" --version >/dev/null 2>&1; then ar=ar; fi
"$ar" rcs "$build/LIBLMX.A" "$build/lmx.o"
"$("$cc" -print-prog-name=nm)" -g --defined-only "$build/LIBLMX.A" >"$build/nm"
awk 'NF==3 {sub(/^_/, "", $3); print $3}' "$build/nm" | sort -u >"$build/symbols"
sed -n 's/^ *\(lmx_[A-Za-z0-9_]*\);$/\1/p' "$install/compact/exports.map" >"$build/EXPORTS.TXT"
test -s "$build/EXPORTS.TXT"
if grep -Fxv -f "$build/symbols" "$build/EXPORTS.TXT" ||
   grep -Ei 'sqlite3|^lmx_mcp|^nc_window' "$build/symbols"; then
    echo "Unexpected ABI 1 symbols in LIBLMX.A" >&2
    exit 1
fi

# The headers and sample linked here are the same 8.3 files shipped in ABI/.
cp "$root/html/c-api/lmx.h" "$build/LMX.H"
sed 's/__attribute__((visibility("default")))//' "$install/compact/lmx_loader.h" >"$build/LOADER.H"
sed -e 's/"lmx.h"/"LMX.H"/' -e 's/"lmx_loader.h"/"LOADER.H"/' \
    "$install/compact/check.c" >"$build/CHECK.C"
"$cc" -march=i386 -Os -s -x c "$build/CHECK.C" -x none "$build/LIBLMX.A" -lm -lemu -o "$build/CHECK.EXE"
sed -e 's/<lmx.h>/"LMX.H"/' -e 's/<lmx_loader.h>/"LOADER.H"/' \
    "$lib/api/bindings/cpp/lmx.hpp" >"$build/LMX.HPP"
cp "$here/check.cpp" "$build/CHECK.CPP"
"${DOS_CXX:-${cc%gcc}g++}" -march=i386 -std=gnu++11 -Os -s -x c++ "$build/CHECK.CPP" \
    -x none "$build/LIBLMX.A" -lm -lemu -o "$build/CHECKCPP.EXE"
if [ -n "${FREEDOS_BOOT:-}" ]; then
    MEM=${MEM:-256} TIMEOUT=${TIMEOUT:-550} DOS_STANDALONE=0 \
        sh "$dos/threads/boot.sh" check "$build/CHECK.EXE" >"$build/check.log" || {
            cat "$build/check.log" >&2
            exit 1
        }
    cat "$build/check.log"
    grep -q 'OK: embedded graph, signed list .*target freedos-i386' "$build/check.log"
    MEM=${MEM:-256} TIMEOUT=${TIMEOUT:-550} DOS_STANDALONE=0 \
        sh "$dos/threads/boot.sh" checkcpp "$build/CHECKCPP.EXE" >"$build/checkcpp.log"
    cat "$build/checkcpp.log"
    grep -q 'OK: LMX C++ ABI 1' "$build/checkcpp.log"
fi
