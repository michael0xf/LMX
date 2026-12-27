#!/bin/sh
# Replay the native M1 measurements on any host that builds the LMX checker.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh test-mac.sh TOOL' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
sh "$here/build.sh" "$1" "$work/guard"
mkdir -p "$work/kit/terminal" "$work/kit/tree" "$work/kit/client" "$work/kit/check" "$work/kit/pair"
for app in mix terminal/lmx_commander tree/lmx client/lmx pair/mix-pair check/lmx; do
    name=$(printf '%s' "$app" | tr / _)
    sed '/^#/d' "dev/k3-work/mac/kit-symbols/$name.txt" > "$work/kit/$app"
done
cat >"$work/otool" <<'OBJECT'
#!/bin/sh
[ "$1" = -L ] || exit 2
# The measurement wrapper passed both frameworks to every link. Only
# Commander links https.a and imports their symbols in the actual kit.
case "$2" in
    */terminal/lmx_commander)
        awk '/^[^[:space:]]/ {show=($0=="terminal/lmx_commander:")} show' "$MAC_LIBRARIES"
        exit $? ;;
esac
printf '%s:\n\t%s (compatibility version 1.0.0, current version 1.0.0)\n' "$2" "$SYSTEM"
OBJECT
cat >"$work/nm" <<'OBJECT'
#!/bin/sh
[ "$1" = -u ] && [ "$2" = -j ] || exit 2
cat "$3"
OBJECT
chmod 755 "$work/otool" "$work/nm"
export PATH="$work:$PATH" SYSTEM=/usr/lib/libSystem.B.dylib
export MAC_LIBRARIES="$PWD/dev/k3-work/mac/kit-symbols/libraries.txt"
inspect() {
    sh "$here/inspect.sh" "$work/guard/driver/product/lmx" mac "$work/kit"
}
reject() {
    if inspect >"$work/result" 2>&1; then
        echo "Unexpectedly accepted $1" >&2
        exit 1
    fi
    grep -F "$1" "$work/result" >/dev/null || { cat "$work/result" >&2; exit 1; }
}
inspect
SYSTEM=/usr/lib/libOther.dylib reject "Forbidden dependency in mix: /usr/lib/libOther.dylib"
framework=/System/Library/Frameworks/CoreFoundation.framework/Versions/A/CoreFoundation
SYSTEM="$framework" reject "Forbidden dependency in mix: $framework"
for symbol in _CFRelease _SCDynamicStoreCopyProxies _dlsym '_fopen$UNKNOWN' _not_in_the_kit; do
    printf '%s\n' "$symbol" > "$work/kit/mix"
    reject "Forbidden dependency in mix: nm:$symbol"
done
: > "$work/kit/mix"
reject 'Import check failed for'
echo 'PASS: Mach-O library, decorated symbol, program and empty table checks.'
