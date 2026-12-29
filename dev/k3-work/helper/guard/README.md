# guard (helper, 29 December 2026): a guard for the products of the acceptance cases
A shared library given by LD_PRELOAD only to the program that a case runs; the tool itself is never given it.
guard.c: munmap never gives memory back (PROT_NONE), free fills the block with 0xDB and keeps it, realloc moves and fills the old block the same way.
proof.c: ten lines; a read after munmap and a new mapping faults with guard.so (exit 139), and is silent without it (exit 0).
patch-harness.py: makes a copy of acceptance_by_tool_wsl.sh whose two product-run lines get LD_PRELOAD=$LMX_GUARD and LMX_PRODUCT_VMEM_KIB; no other line changes.
run-guard-batch.sh LIST NAME: the cases of LIST by the ordinary tool (LMX_CASE_WAY=short), each product under the guard; output /tmp/k3-coder-helper-guard-NAME.
Build: gcc -shared -fPIC -O2 -o guard.so guard.c ; gcc -O1 -o proof proof.c.
Check: ./proof exits 0; LD_PRELOAD=./guard.so ./proof exits 139 (the read after the return faults).
Every kernel goes through the first forty cases (merge 25, instance 11, thread 4) with run-guard-batch.sh before it is named.
Memory: what a guarded product frees is never released; the memory limit of a product run is LMX_PRODUCT_VMEM_KIB (8 GiB in the copy).
