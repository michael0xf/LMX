from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location
import re
import shutil
import sys
root=Path(sys.argv[1])
stage=Path(sys.argv[2])
label=sys.argv[3]
out=Path(sys.argv[4])
out.mkdir()
spec=spec_from_file_location("contract",root/"dev/pointer_forms/codex/p2911/check_compiled_return_contract.py")
m=module_from_spec(spec)
spec.loader.exec_module(m)
prefix=f"opus-{label}"
graph=stage/f"{prefix}-graph02/graph_trans-prod.exe"
fe=stage/f"{prefix}-feh01"
driver=stage/f"{prefix}-rt02/driver.o"
image=out/"image-generated.lm1"
m.run(out/"emit.log",out,graph,0,"entry",0,"--","emit-check",m.FN_SOURCE,image,"native",1,"Trial")
original=image.read_text(encoding="utf-8")
name=re.findall(r'fn: lm_graph_method(\d+)',original)
assert len(name)==1, name
marked,num=re.subn(rf'(    fn: lm_graph_method{name[0]} [^\n]+\n)',lambda mat:mat[1]+'        c.fputs("OLD-FN-ENTRY\\n", c.stdout)\n',original)
assert num==1
target=out/"image.lm1"
target.write_text(marked,encoding="utf-8",newline="\n")
m.run(out/"l1.log",stage/"src",fe/"l1trans.exe",target,out/"image.c")
gcc=shutil.which("gcc")
m.run(out/"cc.log",out,gcc,"-std=c99","-I",stage/"headers","-Werror=implicit-function-declaration","-Dmain=l2_generated_main","-Dlmx_root_launch_tapped=l2_driver_root_launch_tapped","-c","image.c","-o","image.o")
m.run(out/"link.log",out,gcc,"image.o",driver,fe/"l2_libc.o","-o","old.exe")
result=m.run(out/"run.log",out,out/"old.exe",0,"entry",4,"--")
snapshot=m.after(result)
assert all(field in snapshot for field in ("int: edited 1","size_t: before 3000000000","size_t: after 0")), snapshot
assert result.splitlines().count("OLD-FN-ENTRY")==2
print("baseline reached old generated entry twice; second result was refused after edit")
