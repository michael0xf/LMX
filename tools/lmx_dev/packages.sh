#!/bin/sh
# tools/lmx_dev/packages.sh: the C of the packages that a case names (a row of the table whose note begins `packages: NAME;`).
# Sourced by prepare_case.sh (packages_write: the rows of each package, into the case) and by the acceptance's one.sh (packages_apply:
# the rows of the case, after lmx_target has set CFLAGS, LIBS and LMX_CSOURCES from the product's lmx.build). POSIX sh: no arrays, no local.
#
# A package is a folder of LMX_PACKAGES (default: <kernel-3>/../libraries) named NAME. Beside its modules (*.lm2, copied into the case as
# the recipe's packages) it may hold two files that declare its C, both in the package's own folder:
#   NAME.sources   one C file a line; a line starting with # is a comment; a blank line is nothing.
#   NAME.defines   rows `<row>.<kind>=<value>`; row is default, win, mac or linux; kind is one of
#                    defines     the switches of the compiler (CFLAGS), as lmx.build's switches
#                    libraries   the link libraries by name (-l<name>)
#                    include     one folder of headers (-I<folder>); repeatable
#                  The row of the machine is the one target_row.sh takes (mac on macOS, win under a Windows shell, linux on Linux); a
#                  machine the file does not name takes default. The machine's row, as a whole, replaces default's defines and libraries;
#                  the include rows of default and of the machine's row both apply.
#                  Why the kinds differ, so that nobody mends it: `include` ADDS, because a case wants several folders of headers at
#                  once (the package's own folder beside the library's common ones, and the machine row's beside default's), and each
#                  folder is one more -I. `defines` and `libraries` REPLACE, because a set of switches is one whole: the switches of two
#                  rows mixed compile what nobody wrote, and a machine row that names its switches means all of them.
# A library the compiler has none of: a package may bring a file <library>.def beside its defines, named as the library is named in a
# libraries row (advapi32.lib.def for advapi32.lib). The win32 TinyCC finds such a file in the -L folders by the name that a source's
# #pragma comment(lib, "advapi32.lib") gives. So packages_write writes one folder row, the package's own folder, once and before the
# libraries row of that library, and packages_apply turns it into -L<folder>. A library with no such file beside the package gives no folder row.
# A path in either file is in one of two places: a path starting with ./ is in the package's own folder; any other path is from the folder
# of the C libraries, LMX_LIBRARIES (the acceptance sets it; a package that names such a path without it is refused). A file or a folder
# that is not there is refused, and so is a row the file cannot read. A folder or file name with a space is not taken.
#
# packages_write <package folder> <NAME> <rows file>  appends the resolved rows of the package to the rows file, one a line:
#     defines<TAB>switches    include<TAB>folder    source<TAB>file
#     folder<TAB>the package's own folder, once, before the libraries row of a library that has its .def beside the package
#     libraries<TAB>name
# packages_apply <rows file> [generated C]  adds those rows to CFLAGS, LIBS and LMX_CSOURCES (the rows of an empty or missing file add nothing).

TAB=$(printf '\t')

# the row of this machine: mac on macOS, linux on Linux, win under a Windows shell, else default
packages_machine() {
    case $(uname -s) in
        Darwin) printf 'mac' ;;
        Linux) printf 'linux' ;;
        MINGW*|MSYS*|CYGWIN*) printf 'win' ;;
        *) printf 'default' ;;
    esac
}

# the place of a path named in a package's rows: ./ is in the package's own folder (the first argument), any other is from LMX_LIBRARIES
packages_place() {
    case $2 in
        ./*) printf '%s/%s' "$1" "${2#./}" ;;
        *)
            [ -n "${LMX_LIBRARIES:-}" ] || { echo "a package names $2 and LMX_LIBRARIES, the folder of the C libraries, is not set" >&2; return 2; }
            printf '%s/%s' "$LMX_LIBRARIES" "$2" ;;
    esac
}

# a subshell, so that the switch below is the function's own: the words of the rows are names and paths, never patterns
packages_write() (
    set -f
    pw_dir=$(cd "$1" 2> /dev/null && pwd) || { echo "no folder $1" >&2; return 2; }
    pw_name=$2
    pw_out=$3
    pw_def="$pw_dir/$pw_name.defines"
    pw_src="$pw_dir/$pw_name.sources"
    if [ -f "$pw_def" ]; then
        rows=$(tr -d '\r' < "$pw_def" | sed 's/^[[:space:]]*//') || return 2
        # every line is a comment, blank or one of the rows; a row the file cannot read is refused, never skipped
        bad=$(printf '%s\n' "$rows" | grep -v -E '^[[:space:]]*(#|$)' | grep -v -E '^(default|win|mac|linux)\.(defines|libraries|include)=' | head -n 1)
        [ -z "$bad" ] || { echo "$pw_def: a row it cannot read: $bad" >&2; return 2; }
        machine=$(packages_machine)
        chosen=default
        printf '%s\n' "$rows" | grep -q -E "^$machine\." && chosen=$machine
        for kind in defines libraries; do
            count=$(printf '%s\n' "$rows" | grep -c -E "^$chosen\.$kind=")
            [ "$count" -le 1 ] || { echo "$pw_def: $count rows $chosen.$kind, one at most" >&2; return 2; }
            value=$(printf '%s\n' "$rows" | sed -n "s/^$chosen\.$kind=//p" | sed 's/[[:space:]]*$//')
            [ -n "$value" ] || continue
            if [ "$kind" = defines ]; then
                printf 'defines%s%s\n' "$TAB" "$value" >> "$pw_out" || return 2
            else
                folder_row=0
                for lib in $value; do
                    case $lib in */*|*\\*) echo "$pw_def: a library is a name, not a path: $lib" >&2; return 2 ;; esac
                    if [ -f "$pw_dir/$lib.def" ] && [ "$folder_row" = 0 ]; then
                        printf 'folder%s%s\n' "$TAB" "$pw_dir" >> "$pw_out" || return 2
                        folder_row=1
                    fi
                    printf 'libraries%s%s\n' "$TAB" "$lib" >> "$pw_out" || return 2
                done
            fi
        done
        if [ "$chosen" = default ]; then
            includes=$(printf '%s\n' "$rows" | sed -n 's/^default\.include=//p' | sed 's/[[:space:]]*$//')
        else
            includes=$(printf '%s\n' "$rows" | sed -n -e 's/^default\.include=//p' -e "s/^$chosen\.include=//p" | sed 's/[[:space:]]*$//')
        fi
        includes=$(printf '%s\n' "$includes" | awk '!seen[$0]++')
        for folder in $includes; do
            place=$(packages_place "$pw_dir" "$folder") || return 2
            [ -d "$place" ] || { echo "$pw_def names the folder $place, which is not there" >&2; return 2; }
            printf 'include%s%s\n' "$TAB" "$place" >> "$pw_out" || return 2
        done
    fi
    if [ -f "$pw_src" ]; then
        files=$(tr -d '\r' < "$pw_src" | sed 's/^[[:space:]]*//; s/[[:space:]]*$//' | grep -v -E '^(#|$)')
        for file in $files; do
            place=$(packages_place "$pw_dir" "$file") || return 2
            [ -f "$place" ] || { echo "$pw_src names the file $place, which is not there" >&2; return 2; }
            printf 'source%s%s\n' "$TAB" "$place" >> "$pw_out" || return 2
        done
    fi
    return 0
)

# the rows of a case's packages, added to the flags of its compile (after lmx_target: the rows of the product's lmx.build come first)
packages_apply() {
    [ -f "$1" ] || return 0
    pa_db=
    while IFS="$TAB" read -r pa_kind pa_value; do
        case $pa_kind in
            defines) CFLAGS="$CFLAGS $pa_value" ;;
            include)
                CFLAGS="$CFLAGS -I$pa_value"
                if [ -f "$pa_value/lmx_clients.h" ]; then pa_db=$pa_value; fi ;;
            folder) LIBS="$LIBS -L$pa_value" ;;
            libraries) LIBS="$LIBS -l$pa_value" ;;
            source) LMX_CSOURCES="$LMX_CSOURCES $pa_value" ;;
        esac
    done < "$1"
    # Applications which only use db.sqlite have no server client dependencies.
    if [ -n "$pa_db" ] && [ -n "${2:-}" ] && grep -Eq '^#include [<"]lmx_clients[.]h[>"]' "$2"; then
        pa_libs=$(sh "$pa_db/build.sh") || return 2
        LIBS="$pa_libs $LIBS"
    fi
    export CFLAGS LIBS LMX_CSOURCES
}
