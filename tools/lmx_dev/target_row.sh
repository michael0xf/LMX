# tools/lmx_dev/target_row.sh — what a C compiler needs beside a product's C, from the lmx.build the tool writes next to it
# (the recipe's `targets`). Sourced: `lmx_target <lmx.build> [<the file of the pinned libatomic>]` sets CFLAGS and LIBS from the
# row of the target the script runs on (`mac:` on macOS, `win:` under a Windows shell), else of `default:`. Where a library's file is on a machine is no fact of the target: it comes from the caller.
# The row's `sources:` are C files of libraries, named from the folder of the libraries (`decnumber/decQuad.c`); that folder is the caller's, in LMX_LIBRARIES,
# as the folder of the components is. LMX_CSOURCES gets their paths, to be built beside the product's C; CFLAGS gets -I of each of their folders.
lmx_target() {
    LMX_CSOURCES=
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
    for lmx_source in $(sed -n "s/^$lmx_row\.sources=//p" "$1" | tr -d '\r'); do
        [ -n "${LMX_LIBRARIES:-}" ] || { echo "$1 names $lmx_source and LMX_LIBRARIES, the folder of the libraries, is not set" >&2; exit 2; }
        LMX_CSOURCES="$LMX_CSOURCES $LMX_LIBRARIES/$lmx_source"
        lmx_folder=$LMX_LIBRARIES
        case $lmx_source in */*) lmx_folder=$LMX_LIBRARIES/${lmx_source%/*} ;; esac
        case " $CFLAGS " in *" -I$lmx_folder "*) ;; *) CFLAGS="$CFLAGS -I$lmx_folder" ;; esac
    done
}
