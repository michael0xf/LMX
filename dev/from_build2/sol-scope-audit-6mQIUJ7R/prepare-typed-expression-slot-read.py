import hashlib
from pathlib import Path
import shutil


job = Path(__file__).resolve().parent
base = job / "tree-typed-expression-operands"
tree = job / "tree-typed-expression-slot-read"
runtime = "src/l2src/lmx_graph_run.lm2"
source = (base / runtime).read_text(encoding="utf-8")


def edit(fragment, replacement):
    global source
    if source.count(fragment) != 1:
        raise ValueError(f"Expected one source fragment: {fragment[:80]}")
    source = source.replace(fragment, replacement)


edit(r"""    @: raw void lmx_graph_ungroup(g, written)
    char@: name c.lmx_graph_word_text(g, raw)
""", r"""    @: raw void lmx_graph_ungroup(g, written)
    @: cell void 0
    char@: name c.lmx_graph_word_text(g, raw)
""")
edit(r"""    if: middle = state\w_index || middle = state\w_deref || c.lmx_graph_application_parts(g, raw, 0, 0, 0) != 0 || kind = 10 || (kind = 0 && lmx_graph_scalar_pool(g, raw) != 0)
        status := lmx_graph_eval_record(g, scope, raw, out)
        if: status != 0
            return: status
""", r"""    int: slot_read (cast: (int) (middle = state\w_index || middle = state\w_deref))
    if: slot_read != 0 || c.lmx_graph_application_parts(g, raw, 0, 0, 0) != 0 || kind = 10 || (kind = 0 && lmx_graph_scalar_pool(g, raw) != 0)
        if: slot_read != 0
            status := lmx_graph_eval_value(g, scope, raw, @ cell)
            if: status != 0
                return: status
            # An index of a Structure provides an address. The numeric consumer
            # can read that slot only when it directly holds a numeric value.
            status := lmx_graph_store_source(g, cell, out)
        else:
            status := lmx_graph_eval_record(g, scope, raw, out)
        ---
        if: status != 0
            return: status
""")
edit(r"""        status := lmx_graph_result_int(g, out, @ number)
    else:
        status := lmx_graph_eval_number(g, scope, written, @ number)
""", r"""        if: slot_read != 0
            status := c.lmx_graph_int_value(g, cell, @ number)
        else:
            status := lmx_graph_result_int(g, out, @ number)
        ---
    else:
        status := lmx_graph_eval_number(g, scope, written, @ number)
""")

shutil.copytree(base, tree)
module = tree / runtime
module.write_text(source, encoding="utf-8", newline="\n")
manifest = tree / "inputs.sha256"
before = hashlib.sha256((base / runtime).read_bytes()).hexdigest()
after = hashlib.sha256(module.read_bytes()).hexdigest()
original = manifest.read_text(encoding="utf-8")
old = f"{before}  {runtime}\n"
if original.count(old) != 1:
    raise ValueError("Expected one matching input row")
manifest.write_text(original.replace(old, f"{after}  {runtime}\n"), encoding="utf-8", newline="\n")
