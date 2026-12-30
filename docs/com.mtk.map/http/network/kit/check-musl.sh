#!/bin/sh
# Audit every shipped Linux x86-64 ELF without executing it. The GUI loads
# its own interpreter and must resolve every DT_NEEDED inside the package.
set -eu
export LC_ALL=C
[ "$#" = 1 ] || { echo 'usage: sh check-musl.sh KIT' >&2; exit 2; }
cd "$1"
fail() { printf '%s\n' "$*" >&2; exit 1; }
inspect() {
    rows=$(readelf -WhldV --dyn-syms "$1") || fail "Invalid ELF: $1"
    case "$rows" in
        *GLIBC_*|*ld-linux*|*libc.so.6*) fail "Unexpected glibc dependency: $1" ;;
        *INTERP*) fail "Unexpected system interpreter: $1" ;;
    esac
    case "$rows" in *"Advanced Micro Devices X86-64"*) ;; *) fail "Expected x86-64: $1" ;; esac
    case "$rows" in *LOAD*) ;; *) fail "No loadable segments in $1" ;; esac
}
set -- lmx terminal/lmx client/lmx tree/lmx pair/lmx-pair check/lmx
if [ -d window ]; then set -- "$@" window/lmx; fi
for file do
    [ -x "$file" ] || fail "Missing executable: $file"
    inspect "$file"
    case "$rows" in *NEEDED*) fail "Expected static executable: $file" ;; esac
done
if [ -d window ]; then
    [ -x window/ld-musl-x86_64.so.1 ] || fail 'Missing bundled musl loader'
    for file in window/lmx-gui window/*.so window/*.so.*; do
        inspect "$file"
        needed=$(printf '%s\n' "$rows" | sed -n 's/.*Shared library: \[\(.*\)\]/\1/p')
        for dep in $needed; do
            case "$dep" in
                libc.so|libc.musl-x86_64.so.1) continue ;;
                */*) fail "Nonportable dependency: $dep in $file" ;;
            esac
            [ -f "window/$dep" ] || fail "Missing $dep required by $file"
        done
    done
fi
echo 'PASS Linux x86-64, no glibc imports or system interpreter.'
