# tools/lmx_dev/target_row.sh — what a C compiler needs beside a product's C, from the lmx.build the tool writes next to it
# (the recipe's `targets`). Sourced: `lmx_target <lmx.build> [<the file of the pinned libatomic>]` sets CFLAGS and LIBS from the
# rows of the branch `default:`. Where a library's file is on a machine is no fact of the target: it comes from the caller.
lmx_target() {
    if [ ! -f "$1" ]; then
        # a seed or a product written before the tool wrote lmx.build
        CFLAGS="-pthread -D_GNU_SOURCE"
        LIBS=${2:--latomic}
        return 0
    fi
    CFLAGS=$(sed -n 's/^default\.switches=//p' "$1" | tr -d '\r')
    LIBS=
    for lmx_library in $(sed -n 's/^default\.libraries=//p' "$1" | tr -d '\r'); do
        case $lmx_library in
            atomic) LIBS="$LIBS ${2:--latomic}" ;;
            *) LIBS="$LIBS -l$lmx_library" ;;
        esac
    done
}
