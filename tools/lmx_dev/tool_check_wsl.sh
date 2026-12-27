#!/bin/sh
# check:static and check:translate of the service: the kernel's own tool on the folder prepare_case.sh makes; nothing is compiled
# or run of the checked source. Runs in the WSL VM under Windows, else on the machine itself (host.py).
#   sh tool_check_wsl.sh <the checkout in the VM> <the source file in the VM> <the folder of the run in the VM> <static|translate> [<entry>]
# It writes into the folder of the run: tool.out (what the tool said), result.txt (tool_exit, tool_sha256, c_sha256), and for
# translate output.c, output.lmx and closure.txt (the sha256 and the path of each source taken). The tool is the seed's: seed/linux/lmx.c
# of the checkout compiled once per seed, or, while the checkout has none, the standing /home/mtk/k3-tool/lmx.
# Exit: 0 the tool was run (its exit is in result.txt); 20 nothing to translate; 3 no tool; 2 cannot.
set -u
CHECKOUT=${1:?}
FILE=${2:?}
RUN=${3:?}
PHASE=${4:?}
ENTRY=${5:-}
here=$(cd "$(dirname "$0")" && pwd) || exit 2
. "$here/host.sh"
TCCR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr
TCC=$TCCR/bin/tcc
TCC_LIBDIR=$TCCR/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
STANDING=/home/mtk/k3-tool/lmx
if [ "$lmx_host" = Darwin ]; then
    TCC=$LMX_MAC_TCC TCC_LIBDIR= STANDING=$HOME/.local/opt/lmx-mac-tool/lmx
    # the preparation program's build (prepare_program.sh, a child of this script) takes the compiler from the environment (26 December)
    export TCC TCC_LIBDIR
fi
W=$(mktemp -d /tmp/lmx-tool-check.XXXXXX) || exit 2
trap 'rm -rf "$W"' EXIT
seed="$CHECKOUT/seed/linux/lmx.c"
text="$CHECKOUT/seed/linux/lmx.lmx"; [ -f "$text" ] || text=""
if [ -f "$seed" ]; then
    key=$(cat "$seed" ${text:+"$text"} | $LMX_SHA | cut -c1-16)
    cache=/tmp/lmx-seed-tool-$key
    if [ ! -x "$cache/lmx" ]; then
        mkdir -p "$cache" || exit 2
        [ -x "$TCC" ] || { echo "no TinyCC at $TCC"; exit 3; }
        . "$here/target_row.sh"
        lmx_target "$(dirname "$seed")/lmx.build" "$ATOMIC"
        lmx_cc "$TCC" "$TCC_LIBDIR" "$seed" "$W/lmx" "$CFLAGS" $LIBS || { echo "the seed does not compile"; exit 3; }
        [ -z "$text" ] || cp "$text" "$cache/lmx.lmx" || exit 2
        # the companions a build of a program takes from beside the tool (build.sh refuses a tool without its .c and lmx.build; 26 December)
        cp "$seed" "$cache/lmx.c" && cp "$(dirname "$seed")/lmx.build" "$cache/lmx.build" || exit 2
        mv "$W/lmx" "$cache/lmx" || exit 2
    fi
    TOOL=$cache/lmx
else
    TOOL=$STANDING
fi
[ -x "$TOOL" ] || { echo "there is no tool: no seed/linux/lmx.c in the checkout and no $TOOL"; exit 3; }
env -u LMX_PREPARE LMX_PREPARE_TOOL=$TOOL sh "$here/prepare_case.sh" "$CHECKOUT/lmx-dev/kernel-3" "$W/sources" "$FILE" "$ENTRY"
prepared=$?
[ "$prepared" = 0 ] || exit "$prepared"
mkdir -p "$W/product" || exit 2
( cd "$W" && lmx_limit $((1212 * 1024)) && lmx_exec_timeout 900 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$RUN/tool.out" 2>&1
told=$?
# the paths of the prepared folder are named by their place in it: the folder is gone after the run
# (sed -i is not the same on every system, so the text is written beside and moved)
sed "s#$W/sources/##g" "$RUN/tool.out" > "$RUN/tool.out.new" && mv "$RUN/tool.out.new" "$RUN/tool.out"
{
    printf 'tool_exit=%s\n' "$told"
    printf 'tool_sha256=%s\n' "$($LMX_SHA < "$TOOL" | cut -c1-64)"
    if [ "$told" = 0 ] && [ -f "$W/product/lmx.c" ]; then printf 'c_sha256=%s\n' "$($LMX_SHA < "$W/product/lmx.c" | cut -c1-64)"; fi
} > "$RUN/result.txt" || exit 2
if [ "$PHASE" = translate ] && [ "$told" = 0 ]; then
    cp "$W/product/lmx.c" "$RUN/output.c" && cp "$W/product/lmx.lmx" "$RUN/output.lmx" || exit 2
    ( cd "$W/sources" && find . -name '*.lm2' | LC_ALL=C sort | xargs $LMX_SHA ) > "$RUN/closure.txt" || exit 2
fi
exit 0
