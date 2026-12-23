#!/bin/sh
# short_profile.sh (speed, 23 December 2026), in WSL:  sh short_profile.sh RUN TOOL_FOLDER
# The sampled translation of data_rows by the SHORT way with the tool of TOOL_FOLDER (deep.c), and the share of the Builder's pass in it.
set -u
RUN=${1:?}
T=${2:?}
HERE=$(cd "$(dirname "$0")" && pwd)
W=/tmp/k3-speed-$RUN
K=$W/tree/lmx-dev/kernel-3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
P=$W/profile
rm -rf "$P" && mkdir -p "$P/tool" "$P/out" || exit 2
"$TCC" -B"$LIB" -shared -o "$P/tool/libdeep.so" "$HERE/deep.c" || exit 2
"$TCC" -B"$LIB" -pthread -g -o "$P/tool/lmx_g" "$T/lmx.c" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2> /dev/null || exit 2
cp "$T/lmx.c" "$P/tool/lmx_g.c" && cp "$T/lmx.lmx" "$P/tool/lmx_g.lmx" || exit 2
sh "$W/tree/tools/lmx_dev/prepare_case.sh" "$K" "$P/src" "$K/tests/data_rows.lm2" 'DataRows\run' > /dev/null || exit 2
printf 'recipe:\n    product: "lmx.c"\n    program: test\n    checks:\n' > "$P/short.recipe.lm2"
LD_PRELOAD="$P/tool/libdeep.so" SAMPLER_OUT="$P/samples.bin" "$P/tool/lmx_g" "$P/short.recipe.lm2" "$P/src" "$P/src/program.lm2" "$P/out" > "$P/run.out" 2>&1
echo "exit $?"
PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/report.py" "$P/tool/lmx_g" "$P/samples.bin" tree 3 | head -40
PYTHONDONTWRITEBYTECODE=1 python3 "$HERE/incl.py" "$P/tool/lmx_g" "$P/samples.bin" '^Builder_arena_root_from_graph' '^Builder_arena_structure_at_to_int_owed' '^Builder_arena_root_bytes_count_refusal'
