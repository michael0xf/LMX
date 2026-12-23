# tools/lmx_dev/host.sh — what differs by system inside the shell phases of the service (tool_check_wsl.sh,
# syntax_build_wsl.sh, syntax_many_wsl.sh), which run in the WSL VM, on Linux or on macOS. Sourced, with `here` naming the
# folder of the scripts. How a phase is started and how a path is written for it is host.py's answer.
lmx_host=$(uname -s)

# the command that prints `<sha256>  <file>` (macOS has no sha256sum before 15); used unquoted
LMX_SHA=sha256sum
[ "$lmx_host" != Darwin ] || LMX_SHA="shasum -a 256"

# the TinyCC of macOS, where the caller names none
LMX_MAC_TCC=${LMX_TCC:-${HOME:-}/.local/opt/lmx-tcc-mac/bin/tcc}

# a limit of the address space, in KiB, for what is started next. macOS refuses such a limit: none is set there
lmx_limit() {
    [ "$lmx_host" = Darwin ] || ulimit -v "$1"
}

# replaces this shell by the program with a time limit in seconds; exit 124 when the limit ends it, as `timeout` says it
lmx_exec_timeout() {
    if [ "$lmx_host" != Darwin ]; then
        exec timeout "$@"
    fi
    # macOS has no `timeout`
    exec perl -e '$s = shift; $p = fork; die "no fork\n" unless defined $p; if (!$p) { exec @ARGV; exit 127 }
        $SIG{ALRM} = sub { kill "KILL", $p; waitpid $p, 0; exit 124 }; alarm $s; waitpid $p, 0;
        exit($? & 127 ? 128 + ($? & 127) : $? >> 8)' "$@"
}

# lmx_cc <tcc> <libdir> <the C> <the binary> <switches, one string> <what is linked after the C> ...
lmx_cc() {
    lmx_tcc=$1 lmx_libdir=$2 lmx_c=$3 lmx_out=$4 lmx_switches=$5
    shift 5
    if [ "$lmx_host" != Darwin ]; then
        "$lmx_tcc" -B"$lmx_libdir" $lmx_switches -o "$lmx_out" "$lmx_c" "$@"
        return
    fi
    # macOS: no libatomic (TinyCC's libtcc1 has the atomic functions), and two things a C written before the kernel had
    # its `mac:` branch needs: the functions of mac_shim.h, and the old forms of __atomic_load/store/exchange, which this
    # TinyCC has as builtins of another form, bound by name in a copy of the C
    lmx_count=$#
    while [ "$lmx_count" -gt 0 ]; do
        lmx_word=$1
        shift
        case $lmx_word in
            -latomic|*libatomic*) ;;
            *) set -- "$@" "$lmx_word" ;;
        esac
        lmx_count=$((lmx_count - 1))
    done
    sed -E -e 's/^void __atomic_(load|store|exchange)\((size_t size[^;]*)\);/void lmx_seed_\1(\2) __asm__("___atomic_\1");/' \
           -e 's/__atomic_(load|store|exchange)\(sizeof/lmx_seed_\1(sizeof/g' "$lmx_c" > "$lmx_out.host.c" || return 1
    if ! grep -q 'defined(__APPLE__)' "$lmx_c"; then
        lmx_switches="$lmx_switches -include $here/mac_shim.h"
    fi
    "$lmx_tcc" -D_GNU_SOURCE $lmx_switches -o "$lmx_out" "$lmx_out.host.c" "$@"
}
