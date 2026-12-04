from pathlib import Path
import shutil
import subprocess

job=Path("build2/sol-scope-audit-6mQIUJ7R").resolve()
source=job/"overlay-next-expression-forms"
dest=job/"overlay-next-expression-forms-signed"
shutil.copytree(source,dest)
p=job/"prepare-signed-scalar.py"
s=p.read_text(encoding="utf-8")
s=s.replace('base=job/"tree-expression-common-operators"', 'base=job/"overlay-next-expression-forms"')
s=s.replace('overlay=job/"overlay-signed-scalar"', 'overlay=job/"overlay-next-expression-forms-signed"')
script=job/"add-signed-literals-to-next-forms.py"
script.write_text(s,encoding="utf-8",newline="\n")
subprocess.run(["python","-I","-B",script],check=True)
for target in sorted(dest.rglob("*.lm2")):
    subprocess.run(["python","-I","-B","dev/leaf_writer/opus/l1/check_dedent.py",str(target)],check=True)

