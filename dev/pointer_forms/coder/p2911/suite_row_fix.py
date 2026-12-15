"""The kernel self-test row of the place_spec stand goes to the ACTIVE copy of the list and with a valid MODES field.

    python -I -B dev/pointer_forms/coder/p2911/suite_row_fix.py REPO

coder, 4 December 2026. Helper's patch added the row to dev/leaf_writer/opus/l1/tree1c/tests/full-suite.tsv, which the
s5 line shadows: the list the build reads is dev/pointer_forms/sonnet/s5/tests/full-suite.tsv (the row of
inputs.sha256 a7ad107f...). Its header allows MODES n, f, nf or fn; the patch wrote `Inf`. This script removes the row
from the shadowed copy (the file returns to its HEAD bytes) and appends the valid row to the active one.
"""
import subprocess
import sys

repo = sys.argv[1]
ROW = b"machine\tdyn/graph_place_spec.lm2\t7\tnf\tgraph_place_spec_check\n"
SHADOWED = "dev/leaf_writer/opus/l1/tree1c/tests/full-suite.tsv"
ACTIVE = "dev/pointer_forms/sonnet/s5/tests/full-suite.tsv"

head = subprocess.run(["git", "-C", repo, "show", "HEAD:" + SHADOWED], capture_output=True, check=True).stdout
shadowed = repo + "/" + SHADOWED
current = open(shadowed, "rb").read()
if current.replace(b"machine\tdyn/graph_place_spec.lm2\t7\tInf\tgraph_place_spec_check\n", b"") != head:
    raise SystemExit("SUITE-ROW-REFUSED: the shadowed list differs from HEAD by more than the wrong row")
open(shadowed, "wb").write(head)
print("restored to HEAD bytes:", SHADOWED, "(%d bytes)" % len(head))

active = repo + "/" + ACTIVE
data = open(active, "rb").read()
if not data.endswith(b"\n"):
    raise SystemExit("SUITE-ROW-REFUSED: the active list does not end with a newline")
if b"dyn/graph_place_spec.lm2" in data:
    raise SystemExit("SUITE-ROW-REFUSED: the active list already names the stand")
if b"machine\tdyn/graph_call_explicit_roots.lm2\t7\tnf\tcer_roots_check\n" not in data:
    raise SystemExit("SUITE-ROW-REFUSED: the expected last row is not in the active list")
open(active, "wb").write(data + ROW)
print("row appended:", ACTIVE, "->", ROW.decode("ascii").strip())
