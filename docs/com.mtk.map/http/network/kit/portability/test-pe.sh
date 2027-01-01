#!/bin/sh
# Feed small objdump import tables to the same LMX checker as release.sh.
# The checked targets are never started. This test needs no Windows SDK.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh test-pe.sh TOOL' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
sh "$here/build.sh" "$1" "$work/guard"
cat >"$work/objdump" <<'OBJECT'
#!/bin/sh
printf '%s\n' 'The Import Tables' " DLL Name: $DLL" " 00a2 <none> 0000 $MEMBER"
OBJECT
chmod 755 "$work/objdump"
export PATH="$work:$PATH"
inspect() {
    DLL=$1 MEMBER=$2 sh "$here/inspect.sh" "$work/guard/driver/product/lmx" win "$work"
}
reject() {
    if inspect "$1" "$2" >"$work/result" 2>&1; then
        echo "Unexpectedly accepted $1!$2" >&2
        exit 1
    fi
    grep -F "Forbidden dependency in terminal/lmx_commander: $1!$2" "$work/result"
}
for name in fabs fabsf fabsl cabsf fegetround isblank strtoumax vsscanf wcsftime; do
    inspect msvcrt.dll "$name" >/dev/null
done
reject msvcrt.dll _wfreopen_s
reject msvcrt.dll _wstat64
reject kernel32.dll fabs
reject msvcrt.dll fabs_extra
reject msvcrt.dll fab
reject msvcrt.dll __isoc23_sscanf
echo 'PASS: C99 function names in msvcrt.dll only.'
