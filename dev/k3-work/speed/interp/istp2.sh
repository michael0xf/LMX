# family_types by the tool of main (217) beside; the mend's named cases; the witness over the interpreter rows
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad; W=$S/istp; ulimit -s 524288
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
M=/tmp/k3-speed-istp/tree; K=$M/tree/lmx-dev/kernel-3; G=/home/mtk/k3-tool; cat $G/COMMIT | head -1; mkdir -p /tmp/k3-speed-istp/t217/o
cd /tmp/k3-speed-istp/t217/o && $G/lmx $M/s/recipe.lm2 $M/s $M/s/program.lm2 . >../t 2>&1 && $CC -o lmx lmx.c $A -lm >../cc 2>&1 && (cd $M/tree && LMX_KERNEL_TEST_ROOT=$M/tree LMX_KERNEL_TEST_MODULES=$K /usr/bin/time -f "tool217 user %U" /tmp/k3-speed-istp/t217/o/lmx >/dev/null) || echo "217 not built"
bash $W/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh $W/tree /tmp/k3-coder-fast-speed-istp-tree/generations/b/3/lmx /tmp/k3-coder-istp-acc $(cat $W/cases.txt) 2>&1 | grep -E "^=== [0-9]|FAIL" | head
rows=$(grep -v '^#' $W/wit/tools/lmx_dev/acceptance_cases.tsv | cut -f1 | grep -i interpret)
bash $W/wit/tools/lmx_dev/acceptance_by_tool_wsl.sh $W/wit /tmp/k3-coder-fast-speed-istp-wit/generations/b/3/lmx /tmp/k3-coder-istp-wit $rows 2>&1 | grep -E "^=== [0-9]"
echo "interpreter rows witness asks $(cat /tmp/k3-coder-istp-wit/*/run.err 2>/dev/null | grep -c '^WITNESS-ASK') differences $(cat /tmp/k3-coder-istp-wit/*/run.err 2>/dev/null | grep -c '^WITNESS is')"
uptime
