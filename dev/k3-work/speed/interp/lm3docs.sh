# tools/lm3/check_docs.lm3 on the small tree of judge_docs.py: a runner with symbols (the kernel of the tool, with connected asking the index), then samples
R=/mnt/c/Nyasha_Planet/LMX; I=$R/dev/k3-work/speed/interp; M=/tmp/k3-speed-docs; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/b $M/keep
cat > $M/b/mend.py <<'PY'
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"
a = s.index("            connected:" + nl + "                arena :@KernelArena state\\arena")
old = "                slot_here :@@ Walk\\arena_named_to_ref_ref\\found(arena top module_word)" + nl
i = s.index(old, a); assert i - a < 2000
if "absent(state top module_word)" not in s[a:i]:
    s = s[:i] + "                if: Walk\\state_container_name_to_int\\absent(state top module_word) != 0" + nl + "                    return: 0" + nl + s[i:]
open(p, "w", encoding="utf-8", newline="").write(s)
PY
sed -e 's|"$TCC" -B|"$TCC" -g -B|' -e "s|^HERE=.*|HERE=$R/tools/lm3|" -e "s|^REPO=.*|REPO=$R|" -e "s#^\(git -c .*archive.*\)\$#\1\npython3 -I $M/b/mend.py \"\$T/lmx-dev/kernel-3/kernel/walk.lm2\"#" $R/tools/lm3/build.sh > $M/b/build.sh
head -1 /home/mtk/k3-tool/COMMIT; sh $M/b/build.sh /home/mtk/k3-tool/lmx $M/b/lmx >$M/b/log 2>&1 || { tail -5 $M/b/log; exit 1; }
cat > $M/b/keep.sh <<'SH'
#!/bin/sh
cat > /tmp/k3-speed-docs/keep/in; w=$(sed -n 2p /tmp/k3-speed-docs/keep/in); cp -r "$w" /tmp/k3-speed-docs/keep/work; sed -i "s|$w|/tmp/k3-speed-docs/keep/work|g" /tmp/k3-speed-docs/keep/in; printf '\n0\n'
SH
chmod +x $M/b/keep.sh
python3 -c "import sys; sys.path.insert(0,'$R/tools/lm3'); import judge_docs, pathlib; judge_docs.fixture(pathlib.Path('$M/tree'))" || exit 1
(cd $M/tree && PRODUCT=$M/b/keep.sh python3 tools/lm3/run_docs.py >/dev/null) || echo "keep run failed"
cd $M/tree || exit 1
/usr/bin/time -f "whole user %U elapsed %e" $M/b/lmx < $M/keep/in >$M/out 2>$M/err; echo "exit $?"; tail -1 $M/err; head -c 300 $M/out; echo
python3 -I $I/many.py 1 $M/b/lmx < $M/keep/in
python3 -I $I/lib.py 1 0 $M/b/lmx < $M/keep/in
uptime
