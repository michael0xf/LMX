# alloc_product.gdb (helper, 29 December 2026; fifth's request): the product start of the xsealed build (lmx.c:198116, the statement after lm0_graph is set), with the
# sealed allocations logged (alloc_probe.py) from the start of the process. Run: ALLOC_OUT=... gdb -batch -x alloc_product.gdb --args ./lmx (lmx.lmx beside it).
set pagination off
set confirm off
set disable-randomization off
python import sys
python exec(open("/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/alloc_probe.py").read())
break lmx.c:198116
commands 2
silent
python final_report()
kill
quit
end
run
