# name_probe.gdb (helper, 29 December 2026): the product start of the so2 build (lmx.c:197846, the statement after lm0_graph is set), then name_probe.py, then the kill.
# Run: gdb -batch -x name_probe.gdb --args ./lmx   (lmx.lmx beside it; the start without arguments)
set pagination off
set confirm off
set disable-randomization off
python import sys
python sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
break lmx.c:197846
commands
silent
python exec(open("/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/name_probe.py").read())
kill
quit
end
run
