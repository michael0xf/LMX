import hashlib
from pathlib import Path
import shutil


job = Path(__file__).resolve().parent
base = job / "tree-typed-expression-slot-read"
tree = job / "tree-typed-expression-release-draft"
relative = "src/l2src/lmx_graph.lm2"
before = (base / relative).read_bytes()
old = b"c.lmx_walk_value_numeric(left) != c.LMX_WALK_OK || c.lmx_walk_value_numeric(right) != c.LMX_WALK_OK"
new = rb"left = 0 || right = 0 || left\kind != c.LMX_WALK_VALUE_NUMBER || right\kind != c.LMX_WALK_VALUE_NUMBER"
assert before.count(old) == 1
after = before.replace(old, new)

manifest = (base / "inputs.sha256").read_bytes()
old_entry = f"{hashlib.sha256(before).hexdigest()}  {relative}\n".encode()
new_entry = f"{hashlib.sha256(after).hexdigest()}  {relative}\n".encode()
assert manifest.count(old_entry) == 1

shutil.copytree(base, tree)
(tree / relative).write_bytes(after)
(tree / "inputs.sha256").write_bytes(manifest.replace(old_entry, new_entry))
