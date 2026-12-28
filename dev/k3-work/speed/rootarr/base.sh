# the tree of r1 with the mend taken out again, through the generations (r0): the C of both is then comparable
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-r0-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-r0; cp -r /tmp/k3-speed-r1-tree $T
python3 -I - $T/lmx-dev/kernel-3/kernel/walk.lm2 <<'PY'
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8", newline="").read()
i = s.index("                                    # the kernel stands under the root too:"); j = s.index("below := 0\n", i) + len("below := 0\n")
open(p, "w", encoding="utf-8", newline="").write(s[:i] + s[j:]); print("mend taken out")
PY
bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-r0 $T /home/mtk/k3-tool data_rows callback running layout_alias >/dev/null 2>&1
L=/tmp/k3-coder-fast-speed-r0/log; i=0; sleep 20; while [ $i -lt 200 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done
grep -E "GENERATIONS|FAST-DONE|=== [0-9]" /tmp/k3-coder-fast-speed-r0/log | cut -c1-200
