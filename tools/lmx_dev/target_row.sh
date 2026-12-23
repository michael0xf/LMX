# tools/lmx_dev/target_row.sh — what a C compiler needs beside a product's C, from the lmx.build the tool writes next to it
# (the recipe's `targets`). Sourced: `lmx_target <lmx.build> [<the file of the pinned libatomic>]` sets CFLAGS and LIBS from the
# row of the target the script runs on (`mac:` on macOS, `win:` under a Windows shell), else of `default:`. Where a library's file is on a machine is no fact of the target: it comes from the caller.
lmx_target() {
    if [ ! -f "$1" ]; then
        # a seed or a product written before the tool wrote lmx.build
        CFLAGS="-pthread -D_GNU_SOURCE"
        LIBS=${2:--latomic}
        return 0
    fi
    lmx_row=default
    case $(uname -s) in
        Darwin) lmx_row=mac ;;
        MINGW*|MSYS*|CYGWIN*) lmx_row=win ;;
    esac
    grep -q "^$lmx_row\." "$1" || lmx_row=default
    CFLAGS=$(sed -n "s/^$lmx_row\.switches=//p" "$1" | tr -d '\r')
    LIBS=
    for lmx_library in $(sed -n "s/^$lmx_row\.libraries=//p" "$1" | tr -d '\r'); do
        case $lmx_library in
            atomic) LIBS="$LIBS ${2:--latomic}" ;;
            *) LIBS="$LIBS -l$lmx_library" ;;
        esac
    done
}
