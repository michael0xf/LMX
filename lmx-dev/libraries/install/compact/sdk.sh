# Sourced by ../build.sh after the target package rows have been applied.
case "$target" in
    linux)
        dll=liblmx_loader.so
        set -- -shared -Wl,-z,defs "-Wl,--version-script=$here/compact/exports.map" ;;
    mac)
        dll=liblmx_loader.dylib
        set -- -dynamiclib "-Wl,-install_name,@loader_path/$dll" \
            -Wl,-exported_symbol,_lmx_loader_check -Wl,-exported_symbol,_lmx_loader_apply ;;
    win)
        dll=lmx_loader.dll
        set -- -shared ;;
esac
binary=$out/product/$dll
vf="$vf -DSODIUM_STATIC"
sdk_check() {
    case "$target" in
        linux) set -- -L"$out/product" '-Wl,-rpath,$ORIGIN' -llmx_loader ;;
        mac) set -- -L"$out/product" -llmx_loader ;;
        win)
            printf '%s\n' 'LIBRARY lmx_loader.dll' EXPORTS lmx_loader_check lmx_loader_apply >"$out/product/lmx_loader.def"
            set -- "$out/product/lmx_loader.def" ;;
    esac
    "$cc" -std=c99 "$here/compact/check.c" "$@" -o "$out/product/check$suffix"
}
