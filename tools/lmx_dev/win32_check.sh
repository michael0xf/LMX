# tools/lmx_dev/win32_check.sh — the win32 branches, which Linux never compiles: each C file is compiled and linked by the cross
# compiler of the pinned TinyCC (x86_64-win32), not run. It prints one line; exit 0 where every file is clean or the check is not
# applicable, 1 where a file does not link or the compiler says anything.
# Usage: sh win32_check.sh <log folder> <name>=<C file> …      (a file that is not there is passed over)
W32=${LMX_TCC_WIN32:-/home/mtk/.local/opt/lmx-tcc-win32}
log=$1
shift
if [ ! -x "$W32/x86_64-win32-tcc" ] || [ ! -d "$W32/rt" ]; then
    echo "win32: not applicable, no cross compiler at $W32"
    exit 0
fi
bad=
checked=0
start=$(date +%s)
for pair in "$@"; do
    name=${pair%%=*}
    src=${pair#*=}
    [ -f "$src" ] || continue
    checked=$((checked + 1))
    if ! "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" \
        -o "$log/win32-$name.exe" "$src" > "$log/win32-$name.log" 2>&1 || [ -s "$log/win32-$name.log" ]; then
        bad="$bad $name"
    fi
    rm -f "$log/win32-$name.exe"
done
if [ "$checked" = 0 ]; then
    echo "win32: not applicable, no C of a program with an os: branch here"
    exit 0
fi
if [ -z "$bad" ]; then
    echo "win32: $checked programs compiled and linked, not a word ($(($(date +%s) - start)) s)"
    exit 0
fi
echo "win32: RED, of $checked programs these do not link or say something:$bad (win32-*.log)"
exit 1
