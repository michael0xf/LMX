#!/bin/sh
# tools/lm3/build.sh TOOL OUT (helper, 25 December 2026; the packages come from git archive since this revision): builds the LM3 runner
# tools/lm3/lm3.lm2 into the product OUT with the kernel tool TOOL.
# Sources, each taken by git archive:
#   - the commit written in COMMIT beside the tool, for the kernel tree (lmx-dev/kernel-3), the kernel's tools (tools/lmx_dev: packages.sh,
#     target_row.sh, prepare_case.sh, prepare_program.sh), the vendored libraries (third_party/lmx_c99_compact/vendor), the crypto package
#     (lmx-dev/libraries/crypto) and the cJSON package (tools/lm3/pkg/json) with values.lm2 (lmx-dev/libraries/door/json). The crypto package
#     has the SHA-256 lines from 7c4fa9e4a on (05ae3c39d had none), so it comes from the commit as the rest of the kernel does.
#   - the runner (tools/lm3/lm3.lm2) from LM3_REV (default HEAD), so a committed runner is the one built. LM3_TREE=1 takes the runner and the json
#     package from the working tree instead (a development build; the product's line says so).
#   - LM3_SOURCES=<folder> takes the kernel tree, the tools, the vendor, the crypto package and values.lm2 from a folder export instead of a
#     commit, for a tool that has no COMMIT beside it (the tool 220 b/3, built from the export /tmp/k3-tree-opus-j220). The json package
#     then comes from the runner's revision.
#   - no git at the root of this script (a trial export: no .git of its own): every part, the runner and the json package included, is
#     copied from that folder (tar), and the last line of the build names the folder and the kernel text sha256 (the sha256 of the list of
#     the sha256 of each file of lmx-dev/kernel-3, sorted by path). A missing vendor/cjson stops a runner build, not a program build.
# The tool is shared and can be rebuilt by another agent; the first line of the build names the sources it used. Everything is exported to a
# temporary folder, removed when the script ends. The tool's companion files TOOL.c, TOOL.lmx and lmx.build must sit beside the tool.
# LM3_TARGET=win makes a win32 product (OUT is the .exe), compiled by the win32 cross compiler WIN32_TCC (default: the one in WSL) with the
# win row of lmx.build, named as Git Bash would name it (target_row.sh and packages.sh read the row from uname, so the name is set for them
# here). The C is the tool's; the product is run on Windows. The compiler is TinyCC only. Run it in WSL, through tools/lmx_dev/room_wsl.sh:
#   MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu -- sh -c 'export ROOM_WHO=...; bash <repo>/tools/lmx_dev/room_wsl.sh sh <repo>/tools/lm3/build.sh TOOL OUT'
# LM3_CASE_PACKAGES=<names> and LM3_PACKAGE_DIR=<folder>: program mode only, the packages of the case of the program (default: none, and $T/pkg). LM3_REPO=<checkout>: the root of the repository when the script is run from elsewhere (default: beside tools/).
# The product reads its script from standard input (see README.md).
TOOL=${1:?usage: build.sh TOOL OUT}
OUT=${2:?usage: build.sh TOOL OUT}
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=${LM3_REPO:-$(cd "$HERE/../.." && pwd)}
TARGET=${LM3_TARGET:-linux}
TCC=${TCC:-/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc}
TCC_LIBDIR=${TCC_LIBDIR:-/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc}
ATOMIC=${ATOMIC:-/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0}
W32=${WIN32_TCC:-/home/mtk/.local/opt/lmx-tcc-win32}
# the compiler of the runner's C (26 December, Opus): CC=tcc says TinyCC; CC=gcc or CC=clang says that one (refused where the machine has none);
# unset, the first of gcc and clang that the machine has, else TinyCC. The Linux product is then built at -O1 without -Werror.
lm3_cc() {
    case ${CC:-} in
        tcc) echo tcc ;;
        gcc|clang)
            if command -v "$CC" > /dev/null 2>&1; then echo "$CC"; else echo "lm3 build: CC=$CC is not on this machine" >&2; return 1; fi ;;
        '')
            for lm3_c in gcc clang; do
                if command -v "$lm3_c" > /dev/null 2>&1; then echo "$lm3_c"; return 0; fi
            done
            echo tcc ;;
        *) echo "lm3 build: CC=$CC is not tcc, gcc or clang" >&2; return 1 ;;
    esac
}
# The parts of the sources come one way for both cases (26 December, Opus's request): git archive of a commit when this script's root (REPO)
# is a repository, which means a .git of its own (a folder inside another repository is not one); else a copy of the parts from the folder
# REPO (tar). take REV DEST PATHS...: REV is the commit ("" for the folder). A failing archive or copy returns 2, and the caller stops.
have_git() { [ -e "$REPO/.git" ] && git -c "safe.directory=*" -C "$REPO" rev-parse --git-dir > /dev/null 2>&1; }
# sha256 of one file: sha256sum (Linux), or shasum (macOS)
sha256_file() { if command -v sha256sum > /dev/null 2>&1; then sha256sum "$1" | cut -d' ' -f1; else shasum -a 256 "$1" | cut -d' ' -f1; fi; }
take() {
    take_rev=$1; take_dest=$2; shift 2
    take_tar=$T/take.tar
    if have_git; then
        [ -n "$take_rev" ] || { echo "no commit to take $* from" >&2; return 2; }
        git -c "safe.directory=*" -C "$REPO" archive "$take_rev" -- "$@" > "$take_tar" || return 2
    else
        for take_p in "$@"; do
            [ -e "$REPO/$take_p" ] || { echo "the folder $REPO has no $take_p" >&2; return 2; }
        done
        tar -C "$REPO" -c "$@" > "$take_tar" || return 2
    fi
    tar -x -C "$take_dest" -f "$take_tar" || return 2
}
[ -x "$TOOL" ] || { echo "no tool: $TOOL" >&2; exit 2; }
for part in "$TOOL.c" "$TOOL.lmx" "$(dirname "$TOOL")/lmx.build"; do
    [ -r "$part" ] || { echo "short build needs the kernel tool's companion file: $part" >&2; exit 2; }
done
case $TARGET in
    linux) ;;
    win) [ -x "$W32/x86_64-win32-tcc" ] || { echo "no win32 compiler: $W32/x86_64-win32-tcc" >&2; exit 2; } ;;
    *) echo "LM3_TARGET must be linux or win, not $TARGET" >&2; exit 2 ;;
esac
REV=${LM3_REV:-HEAD}
# RUN: the commit of REV when this script's root is a repository; empty for a folder (the parts then come from the folder, see take)
RUN=
if have_git; then
    RUN=$(git -c "safe.directory=*" -C "$REPO" rev-parse --verify "$REV^{commit}") || { echo "no commit $REV in the repository" >&2; exit 2; }
fi
# FULL: the kernel's source as the messages name it; FULLREV: its commit (empty for a folder)
FULLREV=
if [ -n "${LM3_SOURCES:-}" ]; then
    SRC=$(cd "$LM3_SOURCES" 2>/dev/null && pwd) || { echo "no folder LM3_SOURCES: $LM3_SOURCES" >&2; exit 2; }
    FULL="folder $SRC"
elif have_git; then
    COMMIT=$(cat "$(dirname "$TOOL")/COMMIT") || { echo "no COMMIT beside the tool (or give LM3_SOURCES=<folder>)" >&2; exit 2; }
    FULLREV=$(git -c "safe.directory=*" -C "$REPO" rev-parse --verify "$COMMIT^{commit}") || { echo "no commit $COMMIT in the repository" >&2; exit 2; }
    FULL=$FULLREV
else
    FULL="folder $REPO"
fi
T=$(mktemp -d /tmp/lm3-build.XXXXXX) || exit 2
trap 'rm -rf "$T"' EXIT
mkdir -p "$T/rev" "$T/pkg/crypto" "$T/pkg/json" "$T/case/product" || exit 2
if [ "$TARGET" = win ]; then
    # The machine is Windows for every step below, from the first: prepare_case.sh writes the packages' rows (packages_write reads uname -s), and
    # lmx_target reads the target row from it too. Without this shim the rows of linux went into the win32 C (HAVE_SYS_MMAN_H, sys/mman.h).
    mkdir -p "$T/machine" || exit 2
    printf '%s\n' '#!/bin/sh' 'if [ "$1" = -s ]; then echo MINGW64_NT-cross; else exec /usr/bin/uname "$@"; fi' > "$T/machine/uname" || exit 2
    chmod +x "$T/machine/uname" || exit 2
    PATH="$T/machine:$PATH"
    export PATH
fi
# the kernel, its tools, its vendored libraries and the crypto package: the commit of the tool, or the folder LM3_SOURCES
if [ -n "${LM3_SOURCES:-}" ]; then
    for part in lmx-dev/kernel-3 lmx-dev/libraries/door/json/values.lm2 lmx-dev/libraries/crypto tools/lmx_dev third_party/lmx_c99_compact/vendor; do
        [ -e "$SRC/$part" ] || { echo "LM3_SOURCES has no $part" >&2; exit 2; }
    done
    mkdir -p "$T/lmx-dev/libraries/door/json" "$T/lmx-dev/libraries/crypto" "$T/tools" "$T/third_party/lmx_c99_compact" || exit 2
    cp -r "$SRC/lmx-dev/kernel-3" "$T/lmx-dev/" || exit 2
    cp "$SRC/lmx-dev/libraries/door/json/values.lm2" "$T/lmx-dev/libraries/door/json/" || exit 2
    cp -r "$SRC/lmx-dev/libraries/crypto/." "$T/lmx-dev/libraries/crypto/" || exit 2
    # the export's crypto package names no SHA-256 source (kernel 220's cases name none; the runner's hash door needs it): the runner's
    # revision gives the package, as it gives the json package and vendor/cjson below
    take "$RUN" "$T" lmx-dev/libraries/crypto || exit 2
    cp -r "$SRC/tools/lmx_dev" "$T/tools/" || exit 2
    cp -r "$SRC/third_party/lmx_c99_compact/vendor" "$T/third_party/lmx_c99_compact/" || exit 2
    # the export of kernel 220 holds no cJSON (vendor has decnumber, libbf, libsodium, sqlite3) while values.lm2 and wwm still name it: the runner's
    # revision supplies vendor/cjson, the library the json package names (the same folder as in the repository); a program names no json
    # package, so only a runner build takes it (a folder without it stops a runner build, and says so)
    if [ ! -d "$T/third_party/lmx_c99_compact/vendor/cjson" ] && [ -z "${LM3_PROGRAM:-}" ]; then
        take "$RUN" "$T" third_party/lmx_c99_compact/vendor/cjson || exit 2
        CJSON_FROM="the revision $RUN ($REV), which the folder lacks"
    fi
else
    take "$FULLREV" "$T" lmx-dev/kernel-3 lmx-dev/libraries/door/json/values.lm2 lmx-dev/libraries/crypto tools/lmx_dev third_party/lmx_c99_compact/vendor || exit 2
fi
K3=$T/lmx-dev/kernel-3
[ -d "$K3/kernel" ] && [ -d "$K3/tests" ] || { echo "no kernel-3 in $FULL" >&2; exit 2; }
TOOLS=$T/tools/lmx_dev
export LMX_LIBRARIES="$T/third_party/lmx_c99_compact/vendor"
# the runner and the json package: the working tree (LM3_TREE=1), or the revision REV, and the json package of the commit when there is one
if [ "${LM3_TREE:-0}" = 1 ]; then
    RUNNER_SRC=$HERE/lm3.lm2
    JSON_SRC=$HERE/pkg/json
    RUNNER_FROM="the working tree (LM3_TREE=1)"
    JSON_FROM="the working tree"
else
    take "$RUN" "$T/rev" tools/lm3/lm3.lm2 tools/lm3/pkg/json || exit 2
    RUNNER_SRC=$T/rev/tools/lm3/lm3.lm2
    JSON_SRC=$T/rev/tools/lm3/pkg/json
    if [ -n "$RUN" ]; then RUNNER_FROM="$RUN ($REV)"; else RUNNER_FROM="folder $REPO"; fi
    JSON_FROM=$RUNNER_FROM
    if [ -z "${LM3_SOURCES:-}" ]; then
        take "$FULLREV" "$T" tools/lm3/pkg/json || exit 2
        JSON_SRC=$T/tools/lm3/pkg/json
        JSON_FROM="$FULL"
    fi
fi
if [ -n "${LM3_PROGRAM:-}" ]; then
    # a program of its own (for instance tools/lm3/case/prepare.lm2, with the modules beside it): no runner and no json; its entry is LM3_ENTRY
    PROG=$(cd "$(dirname "$LM3_PROGRAM")" && pwd)/$(basename "$LM3_PROGRAM")
    ENTRY=${LM3_ENTRY:?LM3_PROGRAM needs LM3_ENTRY, the entry method (for instance Prepare\\run)}
    PKGS=${LM3_CASE_PACKAGES:-}
    echo "== kernel, tools, vendor: $FULL (tool $TOOL); program $PROG, entry $ENTRY; target $TARGET"
else
    cp "$RUNNER_SRC" "$K3/tests/lm3.lm2" || exit 2
    cp "$JSON_SRC/json.sources" "$JSON_SRC/json.defines" "$T/pkg/json/" || exit 2
    cp "$T/lmx-dev/libraries/door/json/values.lm2" "$T/pkg/json/" || exit 2
    cp -r "$T/lmx-dev/libraries/crypto/." "$T/pkg/crypto/" || exit 2
    echo "== kernel, tools, vendor, crypto: $FULL (tool $TOOL); runner: $RUNNER_FROM; json: $JSON_FROM; target $TARGET"
    PROG=$K3/tests/lm3.lm2
    ENTRY='lm3\start\run'
    PKGS="crypto json"
fi

if [ -n "${LM3_PROGRAM:-}" ]; then
    # THE PROGRAM'S OWN SOURCES (26 December 2026): a program of its own is built without prepare_case.sh, which takes the preparation program from
    # its build (LMX_PREPARE, tools/lmx_dev/prepare_program.sh) and would recurse. Its closure is its own file and case.lm2 beside it; the closure
    # judge (tools/lm3/case/judge_closures.sh) checks that. It takes no packages; sources.packages is empty, as prepare_case.sh leaves it.
    [ -z "$PKGS" ] || { echo "LM3_PROGRAM takes no packages: $PKGS" >&2; exit 2; }
    printf '%s\n' "== program's own sources: $(basename "$PROG") and case.lm2 (test), entry $ENTRY"
    mkdir -p "$T/case/sources/test" || exit 2
    cp "$PROG" "$(dirname "$PROG")/case.lm2" "$T/case/sources/test/" || exit 2
    printf '%s()\n' "$ENTRY" > "$T/case/sources/program.lm2" || exit 2
    printf 'recipe:\n    program: test\n    product: "lmx.c"\n    checks:\n' > "$T/case/sources/recipe.lm2" || exit 2
    : > "$T/case/sources.packages" || exit 2
else
    printf '%s\n' "== prepare_case.sh, entry $ENTRY, packages ${PKGS:-none}"
    # the preparation program of this build: LMX_PREPARE, else the kept one, built by this build's tool first (prepare_case.sh asks prepare_program.sh)
    export LMX_REPO="$REPO" LMX_PREPARE_TOOL="${LMX_PREPARE_TOOL:-$TOOL}"
    # A whole-unit build treats the runner as kernel code and emits an empty C-door table.
    LMX_CASE_WAY=short LMX_PACKAGES="${LM3_PACKAGE_DIR:-$T/pkg}" LMX_CASE_PACKAGES="$PKGS" sh "$TOOLS/prepare_case.sh" "$K3" "$T/case/sources" "$PROG" "$ENTRY" 2> "$T/prepare.err" || { echo "prepare failed:" >&2; cat "$T/prepare.err" >&2; exit 3; }
fi

echo "== tool, four arguments"
# macOS refuses an address-space limit and has no `timeout`: both are host.sh's (26 December: every case of a table of 226 failed to prepare on a Mac)
( . "$TOOLS/host.sh" && cd "$T/case" && lmx_limit $((1212 * 1024)) && lmx_exec_timeout 900 "$TOOL" "$T/case/sources/recipe.lm2" "$T/case/sources" "$T/case/sources/program.lm2" "$T/case/product" > "$T/case/tool.out" 2> "$T/case/tool.err" )
trc=$?
echo "tool exit $trc"
if [ "$trc" != 0 ] || [ ! -f "$T/case/product/lmx.c" ]; then echo "the tool refused:" >&2; head -n 20 "$T/case/tool.out" >&2; exit 4; fi

export TCC TCC_LIBDIR ATOMIC
HERE=$TOOLS
export HERE
if [ "$TARGET" = win ]; then
    echo "== flags for win (the win row of lmx.build) and the win32 compiler"
    . "$TOOLS/packages.sh" || exit 2
    . "$TOOLS/target_row.sh" || exit 2
    lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
    packages_apply "$T/case/sources.packages"
    ( ulimit -v $((1212 * 1024)) && exec timeout 900 "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"$W32/rt/lib" $CFLAGS -o "$T/case/product/lmx.exe" "$T/case/product/lmx.c" $LMX_CSOURCES $LIBS > "$T/case/compile.out" 2>&1 )
    crc=$?
    echo "win32 compiler exit $crc"
    if [ "$crc" != 0 ] || [ ! -f "$T/case/product/lmx.exe" ]; then echo "the win32 compiler refused:" >&2; head -n 20 "$T/case/compile.out" >&2; exit 5; fi
    cp "$T/case/product/lmx.exe" "$OUT" || exit 6
else
    CCUSE=$(lm3_cc) || exit 2
    . "$TOOLS/packages.sh" || exit 2
    . "$TOOLS/target_row.sh" || exit 2
    lmx_target "$(dirname "$TOOL")/lmx.build" "$ATOMIC"
    packages_apply "$T/case/sources.packages"
    if [ "$CCUSE" = tcc ] && [ "$(uname -s)" = Darwin ]; then
        # macOS: host.sh's lmx_cc gives the Mac build its shims (mac_shim.h, the old atomic forms, no libatomic); a direct TinyCC call has none (26 December)
        echo "== flags (target_row.sh, packages.sh) and TinyCC for macOS (host.sh lmx_cc)"
        ( here=$TOOLS && . "$TOOLS/host.sh" && lmx_cc "$TCC" "$TCC_LIBDIR" "$T/case/product/lmx.c" "$T/case/product/lmx" "$CFLAGS" $LMX_CSOURCES $LIBS > "$T/case/compile.out" 2>&1 )
    elif [ "$CCUSE" = tcc ]; then
        echo "== flags (target_row.sh, packages.sh) and TinyCC"
        ( ulimit -v $((1212 * 1024)) && exec timeout 600 "$TCC" -B"$TCC_LIBDIR" $CFLAGS -o "$T/case/product/lmx" "$T/case/product/lmx.c" $LMX_CSOURCES $LIBS > "$T/case/compile.out" 2>&1 )
    else
        echo "== flags (target_row.sh, packages.sh) and $CCUSE -O1, without -Werror"
        CCFLAGS=$(printf '%s' "$CFLAGS" | sed 's/ -Werror//g')
        ( ulimit -v $((1212 * 1024)) && exec timeout 600 "$CCUSE" -O1 $CCFLAGS -o "$T/case/product/lmx" "$T/case/product/lmx.c" $LMX_CSOURCES $LIBS > "$T/case/compile.out" 2>&1 )
    fi
    crc=$?
    echo "$CCUSE exit $crc"
    if [ "$crc" != 0 ] || [ ! -x "$T/case/product/lmx" ]; then echo "the C compiler refused it:" >&2; head -n 20 "$T/case/compile.out" >&2; exit 5; fi
    cp "$T/case/product/lmx" "$OUT" || exit 6
fi
# the product reads the text of its program beside it: the product's name WITHOUT its extension, with the ending .lmx (the tool wrote it as lmx.lmx).
# Linux has no extension (lmx3 reads lmx3.lmx); win32 is lmx.exe, which reads lmx.lmx (the runner's message names the path it looked for).
cp "$T/case/product/lmx.lmx" "${OUT%.exe}.lmx" || exit 6
echo "BUILT: $OUT (target $TARGET; kernel source $FULL; runner $RUNNER_FROM; json $JSON_FROM)"
if [ -z "$RUN" ]; then
    # no git: the kernel's text is named by the sha256 of the list of the sha256 of each file of lmx-dev/kernel-3, sorted by path
    ( cd "$K3" && find . -type f | LC_ALL=C sort | while read -r kf; do printf '%s  %s\n' "$(sha256_file "$kf")" "$kf"; done ) > "$T/kernel.sums" || exit 6
    echo "built from $FULL, kernel text sha256 $(sha256_file "$T/kernel.sums")"
fi
