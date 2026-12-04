import hashlib
import re
import shutil
import sys
from pathlib import Path


job = Path(__file__).resolve().parent
root = job.parents[1]
relative = "src/l2src/lmx_graph_run.lm2"
stage = job / sys.argv[1]
shutil.copytree(job / "tree-system-diagnostics-v7", stage)
path = stage / relative
source = root / "dev/pointer_forms/helper/s5" / relative
path.write_bytes(source.read_bytes())
manifest = stage / "inputs.sha256"
digest = hashlib.sha256(path.read_bytes()).hexdigest()
inputs, changes = re.subn(rf"(?m)^\S+( +\*?{re.escape(relative)})$", rf"{digest}\1", manifest.read_text(encoding="utf-8"))
assert changes == 1
manifest.write_text(inputs, encoding="utf-8", newline="\n")
print(stage)
