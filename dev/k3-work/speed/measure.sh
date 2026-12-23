#!/bin/sh
# measure.sh (speed, 23 December 2026), in WSL:  sh measure.sh RUN small|kernel
# One profile of the shared tool: its copy, the sources of the commit it was built from, the sampler deep.c.
#   small   the acceptance case data_rows: a traced run (the moments the files are opened) and a sampled run
#   kernel  the kernel translating itself: a sampled run
# The run folder is /tmp/k3-speed-RUN (the owner removes it when read). The sampled product is compared with the plain one.
set -u
RUN=${1:?}
WHAT=${2:?}
HERE=$(cd "$(dirname "$0")" && pwd)
CHECKOUT=$(cd "$HERE/../../.." && pwd)
W=/tmp/k3-speed-$RUN
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
rm -rf "$W"
mkdir -p "$W/tool" "$W/tree" "$W/plain" "$W/sampled"

cp /home/mtk/k3-tool/lmx /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx "$W/tool/" || exit 2
COMMIT=$(cat /home/mtk/k3-tool/COMMIT)
git -C "$CHECKOUT" archive "$COMMIT" lmx-dev/kernel-3 tools/lmx_dev | tar -x -C "$W/tree" || exit 2
"$TCC" -B"$LIB" -shared -o "$W/tool/libdeep.so" "$HERE/deep.c" || exit 2
"$TCC" -B"$LIB" -pthread -g -o "$W/tool/lmx_g" "$W/tool/lmx.c" "$ATOMIC" || exit 2
# the tool reads its graph and takes the kernel's C from the files beside it, under the name of its binary
cp "$W/tool/lmx.c" "$W/tool/lmx_g.c" && cp "$W/tool/lmx.lmx" "$W/tool/lmx_g.lmx" || exit 2

K=$W/tree/lmx-dev/kernel-3
if [ "$WHAT" = small ]; then
    S=$W/case
    sh "$W/tree/tools/lmx_dev/prepare_case.sh" "$K" "$S" "$K/tests/data_rows.lm2" 'DataRows\run' || exit 2
    set -- "$S/recipe.lm2" "$S" "$S/program.lm2"
else
    set -- "$K/recipe.lm2" "$K" "$K/tool-program.lm2"
fi
echo "tool commit $COMMIT; load $(cut -d' ' -f1-3 /proc/loadavg); available $(free -m | awk '/Mem:/{print $7}') MiB"

/usr/bin/time -f "plain: wall %e user %U sys %S peak_KiB %M" "$W/tool/lmx" "$@" "$W/plain"
echo "plain exit $?"
if [ "$WHAT" = small ]; then
    mkdir -p "$W/traced"
    strace -f -tt -e trace=execve,openat,exit_group -o "$W/trace.txt" "$W/tool/lmx" "$@" "$W/traced" > /dev/null 2>&1
fi
LD_PRELOAD="$W/tool/libdeep.so" SAMPLER_OUT="$W/samples.bin" "$W/tool/lmx_g" "$@" "$W/sampled"
echo "sampled exit $?"
sha256sum "$W/plain/lmx.c" "$W/sampled/lmx.c" | cut -c1-16
ls -l "$W/plain"

for view in tree self askers; do
    python3 "$HERE/report.py" "$W/tool/lmx_g" "$W/samples.bin" $view > "$W/$view.txt" 2>&1
done
echo "DONE $W"
