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

# lmx_catalogue <root of the checkout> <tool> <product folder>: where the product's rows lie beside it (<product folder>/lmx.rows, its recipe asks `catalogue:`), the program of the
# application's catalogue (lmx-dev/libraries/catalogue) writes build.sqlite into the folder that holds src/ and the product folder. The program is built once for a tool and lies
# beside it, in a folder named by the module's checksum, so a changed module is built anew. 0 where there are no rows or the base is written.
lmx_catalogue() {
    [ -f "$3/lmx.rows" ] || return 0
    lmx_module=$1/lmx-dev/libraries/catalogue
    lmx_program=$(dirname "$2")/catalogue-$(cksum < "$lmx_module/catalogue.lm2" | cut -d' ' -f1)
    if [ ! -x "$lmx_program/product/lmx" ]; then
        # it runs on the machine that builds: where the target is another one (TARGET=win from Linux or macOS), HOSTCC is that machine's compiler, tcc where it is not named
        lmx_host_cc=${CC:-tcc}
        case ${TARGET:-}:$(command uname -s) in win:Linux|win:Darwin) lmx_host_cc=${HOSTCC:-tcc} ;; esac
        ( cd "$1" && unset TARGET && CC=$lmx_host_cc && export CC && sh lmx-dev/libraries/catalogue/build.sh "$2" "$lmx_program.$$" ) || return 1
        # builds that run side by side want the same program: each makes its own, and the first that is ready stands under the common name
        if [ -e "$lmx_program" ] || ! mv "$lmx_program.$$" "$lmx_program" 2>/dev/null; then rm -rf "$lmx_program.$$"; fi
    fi
    ( cd "$(dirname "$3")" && "$lmx_program/product/lmx" )
}
