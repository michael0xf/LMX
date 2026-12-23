#!/bin/sh
# start_counts.sh (speed, 23 December 2026), in WSL:  sh start_counts.sh RUN
# What the START of a tool makes, and how much of it a small program asks for. The tool is product 1 of my tree (tree.sh RUN:
# one translation by the shared tool). Two runs of its counting build: no launch values (the start alone), data_rows by the short way.
set -u
RUN=${1:?}
HERE=$(cd "$(dirname "$0")" && pwd)
W=/tmp/k3-speed-$RUN
K=$W/tree/lmx-dev/kernel-3
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
P=$W/start
rm -rf "$P" && mkdir -p "$P/one" "$P/tool" "$P/out" || exit 2
/home/mtk/k3-tool/lmx "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$P/one" > "$P/one.out" 2>&1 || { echo "the translation: exit $?"; exit 2; }
export PYTHONDONTWRITEBYTECODE=1
python3 "$HERE/../helper/sampler/instrument_counts.py" "$P/one/lmx.c" "$P/tool/a.c" > /dev/null || exit 2
python3 "$HERE/instrument_names.py" "$P/tool/a.c" "$P/tool/b.c" || exit 2
"$TCC" -B"$LIB" -pthread -o "$P/tool/cnt" "$P/tool/b.c" "$ATOMIC" 2> "$P/tcc.txt" || { head -5 "$P/tcc.txt"; exit 2; }
cp "$P/one/lmx.c" "$P/tool/cnt.c" && cp "$P/one/lmx.lmx" "$P/tool/cnt.lmx" || exit 2
CT_OUT="$P/start.counts" "$P/tool/cnt" > "$P/start.out" 2>&1
echo "start alone: exit $?"
sh "$W/tree/tools/lmx_dev/prepare_case.sh" "$K" "$P/src" "$K/tests/data_rows.lm2" 'DataRows\run' > /dev/null || exit 2
printf 'recipe:\n    product: "lmx.c"\n    program: test\n    checks:\n' > "$P/short.recipe.lm2"
CT_OUT="$P/small.counts" CT_NAMES="$P/names.txt" "$P/tool/cnt" "$P/short.recipe.lm2" "$P/src" "$P/src/program.lm2" "$P/out" > "$P/small.out" 2>&1
echo "small: exit $?"
cat "$P/names.txt"
python3 - "$P/start.counts" "$P/one/lmx.lmx" <<'PY'
import re, sys
calls = {}
for line in open(sys.argv[1]).read().split("\n")[1:]:
    p = line.split()
    if len(p) == 2:
        calls[re.sub(r"_[0-9a-f]{16}$", "", p[1][2:] if p[1].startswith("l_") else p[1])] = int(p[0])
print("-- calls in the start alone")
for k, v in sorted(calls.items(), key=lambda kv: -kv[1]):
    if re.match(r"(Records_arena_description|Names_arena_bytes_count_intern|Names_arena_address_record|Names_name_index_row_put|Graph_arena_parent_count_create|RuntimeRecords_arena|Types_arena_family.*intern|Arena_arena_count_alignment|Text_value_is_(sign|word_byte))", k) and v:
        print("%10d %s" % (v, k))
text = open(sys.argv[2], "rb").read().split(b"\n")
com = [l for l in text if l.lstrip().startswith(b"#")]
print("-- lmx.lmx: %d bytes, %d lines; comments %d lines, %d bytes" % (sum(map(len, text)) + len(text) - 1, len(text) - 1, len(com), sum(len(l) + 1 for l in com)))
PY
