#!/bin/sh
# tools/lmx_dev/prepare_program.sh (helper, 26 December 2026): the preparation program of the cases (tools/lm3/case/prepare.lm2 with its module
# case.lm2), built by a kernel tool and kept, so that the acceptance and prepare_case.sh take it by LMX_PREPARE and build it once.
#   sh prepare_program.sh [TOOL]
# Standard output: the path of the program, once. Standard error: one line for each try that failed; the last line says how the program was had:
# kept (built before by the same tool and the same inputs) or built by which tool. Exit 0; 2 when no tool builds it.
# THE TOOLS, in this order: TOOL when given (the table's tool, or the tool a check names: LMX_PREPARE_TOOL); the shared tool (LMX_SHARED_TOOL, else
# /home/mtk/k3-tool/lmx); the tool built from the seed (build/seed/2/lmx: tools/build_from_seed.sh). A tool that cannot build it passes to the next.
# THE ROOT: LMX_REPO, else the root above this script. The program is built by tools/lm3/build.sh in program mode (LM3_PROGRAM), which takes its
# own two files and does not call prepare_case.sh: there is no recursion. The build runs with LM3_TARGET=linux, whatever the caller's environment
# holds, and without the uname shim that a win32 runner build puts on PATH: a win32 product must never be kept as the Linux program.
# THE KEPT PROGRAM: ${LMX_PREPARE_CACHE:-$HOME/.cache/lmx/prepare}/<key>/prepare-program, with prepare-program.lmx beside it. The key is the first 16
# hex digits of the sha256 of the tool, of the program's inputs (tools/lm3/case/prepare.lm2, case.lm2, tools/lm3/build.sh, the working tree's
# tools/lmx_dev/target_row.sh and packages.sh, this script) and of the tool's lmx.build when it has one, and of the build's fixed settings. A changed
# input is built again. macOS has no sha256sum before 15: shasum -a 256 is used there, and an empty key is refused.
set -u
here=$(cd "$(dirname "$0")" && pwd) || exit 2
REPO=${LMX_REPO:-$(cd "$here/../.." && pwd)} || exit 2
BUILD=$REPO/tools/lm3/build.sh
CASE=$REPO/tools/lm3/case
SHARED=${LMX_SHARED_TOOL:-/home/mtk/k3-tool/lmx}
SEED=$REPO/build/seed/2/lmx
CACHE=${LMX_PREPARE_CACHE:-$HOME/.cache/lmx/prepare}
given=${1:-}
# the compiler of the program's build: TinyCC, at the path this machine has for it (build.sh takes the same defaults; on macOS host.sh's LMX_TCC).
# They are passed to the build, and they are in the key: the compiler is an input of the product (26 December)
case $(uname -s) in
    Darwin)
        PROG_TCC=${TCC:-${LMX_TCC:-${HOME:-}/.local/opt/lmx-tcc-mac/bin/tcc}}
        PROG_TCC_LIBDIR=${TCC_LIBDIR:-}
        ;;
    *)
        PROG_TCC=${TCC:-/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc}
        PROG_TCC_LIBDIR=${TCC_LIBDIR:-/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc}
        ;;
esac
# the compiler of the program's C (28 December, Opus): gcc -O1 where Linux has one — the same case folders byte for byte, half the processor time of each
# preparation (speed: 0.46 -> 0.22 s user a row) — else TinyCC. The compiler and its version are in the key, so a kept program of TinyCC is not taken for gcc's
PROG_CC=tcc
if [ "$(uname -s)" != Darwin ] && command -v gcc > /dev/null 2>&1; then PROG_CC=gcc; fi

# sha256 of standard input, the first 16 hex digits: sha256sum, else shasum -a 256
sha_stdin() {
    if command -v sha256sum > /dev/null 2>&1; then
        sha256sum | cut -d' ' -f1 | cut -c1-16
    else
        shasum -a 256 | cut -d' ' -f1 | cut -c1-16
    fi
}
# the sha256 of one file
sha16() { sha_stdin < "$1"; }

# the PATH of the build: the uname shim of a win32 runner build (a folder named machine inside an lm3-build folder) is left out
child_path() {
    printf '%s' "$PATH" | tr ':' '\n' | grep -v 'lm3-build\.[^/]*/machine$' | paste -sd: -
}

# the C files the tool's lmx.build names as sources (its rows `<row>.sources=`, named from the folder of the C libraries, LMX_LIBRARIES, which build.sh
# takes from third_party/lmx_c99_compact/vendor): the sha256 of each, so that a change of one of them is built again (26 December). A named file
# that is not there is named in the key too, so the key then differs from every kept one.
vendor_named() {
    v_build=$1
    [ -f "$v_build" ] || return 0
    v_vendor=$REPO/third_party/lmx_c99_compact/vendor
    tr -d '\r' < "$v_build" | sed -n 's/^[A-Za-z_0-9]*\.sources=//p' | tr ' ' '\n' | while read -r v_name; do
        [ -n "$v_name" ] || continue
        if [ -f "$v_vendor/$v_name" ]; then
            sha16 "$v_vendor/$v_name"
        else
            echo "missing-source:$v_name"
        fi
    done
}

# the key of one tool: the hashes of the tool and of the program's inputs, hashed once more; a missing input or an empty key is a refusal
key_of() {
    k_tool=$1
    for k_in in "$CASE/prepare.lm2" "$CASE/case.lm2" "$BUILD" "$REPO/tools/lmx_dev/target_row.sh" "$REPO/tools/lmx_dev/packages.sh" "$here/prepare_program.sh"; do
        [ -f "$k_in" ] || { echo "prepare_program: no $k_in" >&2; return 2; }
    done
    k_key=$(
        {
            sha16 "$k_tool"
            for k_in in "$CASE/prepare.lm2" "$CASE/case.lm2" "$BUILD" "$REPO/tools/lmx_dev/target_row.sh" "$REPO/tools/lmx_dev/packages.sh" "$here/prepare_program.sh"; do
                sha16 "$k_in"
            done
            [ ! -f "$(dirname "$k_tool")/lmx.build" ] || sha16 "$(dirname "$k_tool")/lmx.build"
            vendor_named "$(dirname "$k_tool")/lmx.build"
            [ ! -f "$PROG_TCC" ] || sha16 "$PROG_TCC"
            [ "$PROG_CC" != gcc ] || gcc -dumpfullversion
            printf 'LM3_TARGET=linux CC=%s TCC_LIBDIR=%s ENTRY=Prepare\\run uname=%s\n' "$PROG_CC" "$PROG_TCC_LIBDIR" "$(uname -s)"
        } | sha_stdin
    )
    [ -n "$k_key" ] || { echo "prepare_program: no sha256 tool (sha256sum or shasum -a 256) to key the program" >&2; return 2; }
    printf '%s\n' "$k_key"
}

# one try: the program with TOOL, kept or built; its path goes to standard output, the note to standard error; 0 when it is there
try_tool() {
    t_tool=$1
    t_label=$2
    [ -x "$t_tool" ] || { echo "prepare_program: $t_label: no executable tool at $t_tool" >&2; return 1; }
    t_key=$(key_of "$t_tool") || return 2
    t_dir=$CACHE/$t_key
    if [ -x "$t_dir/prepare-program" ] && [ -f "$t_dir/prepare-program.lmx" ]; then
        echo "prepare program $(sha16 "$t_dir/prepare-program") kept (key $t_key, built by $(cat "$t_dir/built-by" 2> /dev/null))" >&2
        printf '%s\n' "$t_dir/prepare-program"
        return 0
    fi
    mkdir -p "$t_dir" || { echo "prepare_program: cannot make the cache folder $t_dir" >&2; return 2; }
    # the product is built in a folder of its own: it reads its text beside it, under its name with the ending .lmx (build.sh writes that
    # file beside the product), so the two files move together (26 December: a binary without its .lmx does not start)
    t_build=$t_dir/build.$$
    mkdir -p "$t_build" || { echo "prepare_program: cannot make the build folder $t_build" >&2; return 2; }
    t_t0=$(date +%s)
    env LM3_TARGET=linux PATH="$(child_path)" LM3_SOURCES=$REPO LM3_REPO=$REPO LM3_PROGRAM=$CASE/prepare.lm2 LM3_ENTRY='Prepare\run' \
        CC=$PROG_CC TCC=$PROG_TCC TCC_LIBDIR=$PROG_TCC_LIBDIR \
        sh "$BUILD" "$t_tool" "$t_build/prepare-program" > "$t_dir/build.log" 2>&1
    t_rc=$?
    if [ "$t_rc" = 0 ] && [ -x "$t_build/prepare-program" ] && [ -f "$t_build/prepare-program.lmx" ]; then
        if mv "$t_build/prepare-program.lmx" "$t_dir/prepare-program.lmx" && mv "$t_build/prepare-program" "$t_dir/prepare-program"; then
            rm -rf "$t_build"
            echo "$t_label" > "$t_dir/built-by"
            echo "prepare program $(sha16 "$t_dir/prepare-program") built by $t_label (tool $(sha16 "$t_tool")) in $(( $(date +%s) - t_t0 )) s (key $t_key)" >&2
            printf '%s\n' "$t_dir/prepare-program"
            return 0
        fi
        rm -rf "$t_build"
        echo "prepare_program: $t_label: the built program could not be moved into $t_dir" >&2
        return 2
    fi
    echo "prepare_program: $t_label (tool $(sha16 "$t_tool")) did not build it, exit $t_rc: $(grep . "$t_dir/build.log" | tail -n 1 | cut -c1-160)" >&2
    rm -rf "$t_build"
    return 1
}

if [ -n "$given" ] && try_tool "$given" "the given tool"; then exit 0; fi
if try_tool "$SHARED" "the shared tool $SHARED"; then exit 0; fi
if [ -x "$SEED" ] && try_tool "$SEED" "the seed tool build/seed/2/lmx"; then exit 0; fi
[ -x "$SEED" ] || echo "prepare_program: there is no build/seed/2/lmx: build the tool first: sh tools/build_from_seed.sh" >&2
echo "prepare_program: no tool built the preparation program (tried: ${given:-no given tool}, $SHARED, $SEED)" >&2
exit 2
