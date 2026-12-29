# rest_and_start.sh LABEL=TOOLFOLDER ... : the graph at rest and the price of the start of each tool, side by side (release text). TOOLFOLDER holds lmx.c, lmx.lmx and
# lmx.build (a generations folder); each tool is built from its C by TinyCC with -g. Per tool: start instructions (callgrind), peak resident of a native start,
# resident at the entry of Tool\arena_launch (graph loaded, nothing released), then judge.sh: dead name rows, stray parents, bytes of the arena. WSL, through
# tools/lmx_dev/room_wsl.sh; TREE (for target_row.sh) from the environment, default /tmp/k3-tree-sonnet-232
S=$(cd "$(dirname "$0")" && pwd); TREE=${TREE:-/tmp/k3-tree-sonnet-232}
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ulimit -s 524288
for arg in "$@"; do
  L=${arg%%=*}; G=${arg#*=}; P=/tmp/k3-coder-sonnet-rest-$L; rm -rf "${P:?}"; mkdir -p "$P"; cp "$G/lmx.c" "$G/lmx.lmx" "$G/lmx.build" "$P/" || { echo "$L: no tool at $G"; continue; }
  (cd "$TREE" && . tools/lmx_dev/target_row.sh && lmx_target "$P/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null && $TCC -B"$TCC_LIBDIR" $CFLAGS -g -o "$P/lmx" "$P/lmx.c" $LIBS 2>&1 | head -3)
  cd "$P" || continue
  /usr/bin/time -f "%M" -o time.txt ./lmx > /dev/null 2>&1; echo "== $L: peak resident of the start $(tail -n 1 time.txt) KiB"
  valgrind --tool=callgrind --callgrind-out-file=cg.out ./lmx > /dev/null 2> vg.err; echo "== $L: start instructions $(awk '/^totals:/ {print $2}' cg.out)"
  echo "== $L: at the entry of Tool arena_launch: $(timeout 600 gdb -q -batch -ex 'rbreak ^l_Tool_arena_launch_run_' -ex run -ex 'python import gdb; print("".join(l for l in open("/proc/%d/status" % gdb.selected_inferior().pid) if l.startswith("VmRSS") or l.startswith("VmHWM")))' ./lmx 2>/dev/null | grep -a '^Vm' | tr '\n' ' ')"
  echo "== $L: dead records and bytes"; bash "$S/judge.sh" "$P" "$TREE" "rest-$L" 2>&1 | grep -a "translation\|^NAMES\|^LITERALS\|^STRUCTURES\|^REST"
  grep -a "^OWNER" "/tmp/k3-judge-rest-$L.txt" | tail -3; grep -a "^MEMORY" "/tmp/k3-judge-rest-$L.txt" | tail -2
done
