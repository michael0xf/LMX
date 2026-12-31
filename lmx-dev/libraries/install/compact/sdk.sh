# Sourced by ../build.sh after the target package rows have been applied.
# Keep the ABI manifest independent of the generated kernel and check it
# against both public headers before compiling the shared object.
sdk=$out/product
api=$here/../../../html/c-api
cp "$api/lmx.h" "$here/../api/lmx_module.h" "$here/compact/lmx_loader.h" "$here/compact/check.c" "$sdk/"
if [ "$mode" = sdk ]; then
    cp "$api/message.c" "$api/actors.c" "$api/example.c" "$api/example.py" "$here/../api/tests/table.c" "$sdk/"
    mkdir -p "$sdk/lmx"
    cp "$here/../api/python/lmx/"*.py "$sdk/lmx/"
    # Use an explicit source list. Keep local runtimes, caches and compiled
    # examples out of release archives, even after in-tree client builds.
    bindings=$here/../api/bindings
    mkdir -p "$sdk/bindings"
    cp "$bindings/files.txt" "$sdk/bindings/"
    while IFS= read -r file; do
        case "$file" in ""|/*|*..*) exit 2 ;; esac
        mkdir -p "$sdk/bindings/$(dirname "$file")"
        cp "$bindings/$file" "$sdk/bindings/$file"
    done <"$bindings/files.txt"
fi
sed -n 's/^ *\(lmx_[A-Za-z0-9_]*\);$/\1/p' "$here/compact/exports.map" >"$sdk/exports.txt"
{
    sed -n 's/^LMX_API .*LMX_CALL \(lmx_[A-Za-z0-9_]*\)(.*/\1/p' "$sdk/lmx.h"
    sed -n 's/^LI_API int \(lmx_loader_[A-Za-z0-9_]*\)(.*/\1/p' "$sdk/lmx_loader.h"
} >"$out/prototypes"
LC_ALL=C sort -u "$out/prototypes" >"$out/public"
[ "$(wc -l <"$out/public")" -eq 34 ] && cmp "$out/public" "$sdk/exports.txt" || {
    echo 'Expected the 32 ABI 1 functions and both loader exports.' >&2
    exit 1
}
case "$target" in
    linux)
        dll=liblmx.so
        set -- -shared -ldl -Wl,-z,defs "-Wl,--version-script=$here/compact/exports.map" ;;
    mac)
        dll=liblmx.dylib
        sed 's/^/_/' "$sdk/exports.txt" >"$out/exports.mac"
        set -- -dynamiclib "-Wl,-install_name,@loader_path/$dll" \
            "-Wl,-exported_symbols_list,$out/exports.mac"
        # GCC Darwin adds four weak runtime helpers to the public interface
        # even with an explicit export list. Keep those helpers internal.
        if "$cc" -nodefaultexport -E -x c - </dev/null >/dev/null 2>&1; then
            set -- "$@" -nodefaultexport
        fi ;;
    win)
        dll=lmx.dll
        { printf '%s\n' 'LIBRARY lmx.dll' EXPORTS; cat "$sdk/exports.txt"; } >"$sdk/lmx.def"
        # The SDK must load on hosts without the MinGW runtime installed.
        set -- -shared -static "$sdk/lmx.def" "-Wl,--out-implib,$sdk/liblmx.dll.a" ;;
esac
set -- -I"$sdk" "$@"
binary=$sdk/$dll
vf="$vf -DSODIUM_STATIC"
if [ "$mode" = compact-sdk ]; then
    vf="$vf -DLMX_COMPACT_SDK=1 -Os -ffunction-sections -fdata-sections"
    if [ "$target" != mac ]; then set -- "$@" -Wl,--gc-sections; fi
    if [ "$target" = linux ]; then set -- "$@" "-Wl,-soname,$dll"; fi
else
    vf="$vf -I$PWD/docs/com.mtk.map/http/app -I$LMX_LIBRARIES/llhttp/include -I$LMX_LIBRARIES/dyad/src"
fi
if [ "$target" = win ]; then
    # Match the Win64 HTTPS objects. Older MinGW headers otherwise hide
    # GetTickCount64 and the SRW lock functions used by bundled SQLite.
    vf="$vf -D_WIN32_WINNT=0x0601"
    if [ "$mode" = sdk ]; then vf="$vf -DCJSON_HIDE_SYMBOLS -I$PWD/docs/com.mtk.map/http/app/win"; fi
fi
sdk_exports() {
    # Inspect the linked binary, including cross-built DLLs. A linker can
    # silently accept a version script entry for an absent definition.
    export LC_ALL=C
    case "$target" in
        linux)
            "${NM:-nm}" -D -g --defined-only -P "$binary" >"$out/symbols"
            awk '{print $1}' "$out/symbols" >"$out/exported" ;;
        mac)
            # dyld resolves the Mach-O export trie. The object symbol table
            # reported by nm can also contain linker-generated symbols.
            xcrun objdump --macho --exports-trie "$binary" >"$out/symbols"
            awk '
                $1 ~ /^0x[[:xdigit:]]+$/ || $1 == "[re-export]" {
                    name = $2
                    sub(/^_/, "", name)
                    print name
                }
            ' "$out/symbols" >"$out/exported" ;;
        win)
            dump=$("$cc" -print-prog-name=objdump)
            "$dump" -p "$binary" >"$out/symbols"
            if grep -Ei 'DLL Name: (libgcc_s[^ ]*|libwinpthread[^ ]*)[.]dll' "$out/symbols" >&2; then
                echo 'Unexpected dependency on a separate MinGW runtime.' >&2
                exit 1
            fi
            awk '/^\[Ordinal\/Name Pointer\] Table/ { names=1; next }
                 names && /^$/ { exit }
                 names && /^[[:space:]]*\[/ { print $NF }' "$out/symbols" >"$out/exported" ;;
    esac
    sort "$out/exported" >"$out/exported.sorted"
    cmp "$sdk/exports.txt" "$out/exported.sorted" || {
        echo "Unexpected export list in $binary" >&2
        diff -u "$sdk/exports.txt" "$out/exported.sorted" >&2 || :
        if [ "$target" = mac ]; then head -60 "$out/symbols" >&2; fi
        exit 1
    }
}
sdk_check() {
    sdk_exports
    case "$target" in
        linux) set -- -L"$sdk" '-Wl,-rpath,$ORIGIN' -llmx ;;
        mac) set -- -L"$sdk" -llmx ;;
        win) set -- "$sdk/liblmx.dll.a" ;;
    esac
    "$cc" -std=c99 "$sdk/check.c" "$@" -o "$sdk/check$suffix"
}
