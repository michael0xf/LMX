# python -I dev/k3-work/opus/removal_list.py [OUT], from the root: the tracked files that leave with the bootstrap, by FORMER-TREES-20261221.md, sections 2, 8 and 9.
# It removes nothing. It prints a table by path and writes the list, one path a line, to OUT. A path of the page that matches no tracked file is told.
import subprocess,sys
WHOLE="selfbuild l1src l2src lm1 dev/from_build2 dev/l2src_sandbox dev/l1src_sandbox lmx-dev/bootstrap lmx-dev/gate lmx-dev/kernel-draft lmx-dev/redesign/astra/kernel-draft tools/l2".split()
NOTES="dev/leaf_writer dev/pointer_forms/sonnet dev/pointer_forms/helper dev/pointer_forms/haiku".split()   # the Markdown reports stay
SEED_STAYS={"seed/README.md","seed/linux/lmx.c"}
ONE="""bin/l1trans.exe tools/bootstrap_l1.bat tools/bootstrap_l1.sh tools/build_l2src.ps1 tools/build_l2src.py tools/build_parser_dev.py tools/gate_dynarray_capacity.ps1
tools/gate_p0_header.ps1 tools/gate_row_accounting_probe.ps1 tools/import_parser_tests.py tools/l2_harness.ps1 tools/l2_provenance_probe.ps1 tools/l2_s2_migrate_main.py
tools/l3_type_budget.py tools/own_lookup_audit.py tools/peak_mem.ps1 tools/ps51_proc.ps1 tools/run_l3_selftest.py tools/run_walk_selftest.py tools/run_self_build.ps1
tools/run_self_build.sh tools/run_vm_patha_smoke.ps1 tools/seed_refresh.sh tools/seed_tool.py tools/test_l2_walk_graph_facts.ps1
tmp_cwd_audit_105.py tmp_cwd_ladder_109.py tmp_image_ladder_109.py tmp_emstop_reply.txt L1_PIN.txt""".split()
r=subprocess.run(["git","-c","core.quotepath=false","ls-tree","-r","-l","-z","HEAD"],capture_output=True,check=True).stdout.decode("utf-8","surrogateescape")
files={}
for e in r.split("\0"):
    if e:
        meta,p=e.split("\t",1); s=meta.split()[3]; files[p]=int(s) if s.isdigit() else 0
out=[]; rows=[]
def row(name,ps): rows.append((name,len(ps),sum(files[p] for p in ps)/1048576)); out.extend(ps)
for w in WHOLE: row(w+"/",[p for p in files if p.startswith(w+"/")])
for n in NOTES: row(n+"/ but *.md",[p for p in files if p.startswith(n+"/") and not p.lower().endswith(".md")])
row("seed/ but README.md, linux/lmx.c",[p for p in files if p.startswith("seed/") and p not in SEED_STAYS])
row("tools/l2_*_test.c, lmx_implements_templates*_test.c",[p for p in files if p.startswith(("tools/l2_","tools/lmx_implements_templates")) and p.endswith("_test.c")])
row("single files",[p for p in ONE if p in files])
for n,c,mb in rows: print("%6d %8.2f MB  %s%s"%(c,mb,n,"" if c else "   NOTHING THERE"))
gone=[p for p in ONE if p not in files]
if gone: print("not tracked any more:",*gone)
assert len(out)==len(set(out)), "a file listed twice"
bad=[p for p in out if p.startswith(("lmx-dev/old/","lmx-dev/kernel-3/","src/","tests/parser/","LMX_blog/","html/","docs/","third_party/"))]; assert not bad, bad[:3]
print("%6d %8.2f MB  together, of %d tracked"%(len(out),sum(files[p] for p in out)/1048576,len(files)))
if len(sys.argv)>1: open(sys.argv[1],"w",encoding="utf-8",errors="surrogateescape",newline="\n").write("\n".join(sorted(out))+"\n")
