import hashlib
from pathlib import Path
import shutil


job = Path(__file__).resolve().parent
base = job / "tree-declaration-expression-v2"
tree = job / "tree-declaration-expression-v3-fixed"
relative = "src/l2src/lmx_graph_run.lm2"
scope_review = job.parent / "sol-declaration-scope-sonnet" / "work" / relative
source = scope_review.read_text(encoding="utf-8")

untyped = r"lmx_graph_level_name(@ names, input\name, (cast: (@) input\holder))"
typed = r"lmx_graph_level_name(@ names, (cast: (char@) input\name), (cast: (@) input\holder))"
if source.count(untyped) != 1:
    raise ValueError("Expected one declaration cursor name")
source = source.replace(untyped, typed)

before = r"""        if: row\scope = frame\lexical_scope && row\name = name && (row\loaded & 16) != 0
            selected := i
"""
after = r"""        if: row\scope = frame\lexical_scope && row\name = name && (row\loaded & 16) != 0
            if: row\slot = (cast: (size_t) -1) && row\declared != 0 && c.lmx_graph_binding_leaf(g, row\declared) != c.lmx_graph_binding_leaf(g, raw)
                c.fprintf(c.stderr, "graph: a second declaration of the variable '%s' on one level\n", name)
                return: 2
            ---
            selected := i
"""
if source.count(before) != 1:
    raise ValueError("Expected one local declaration lookup")
source = source.replace(before, after)

before = """        else:
            status := lmx_graph_eval(g, scope, (cast: (c.Lmx@) tree[3]), tree[1], tree[1] + 1U, number)
        ---
"""
after = """        else:
            if: scope != 0
                status := lmx_graph_eval(g, scope, (cast: (c.Lmx@) tree[3]), tree[1], tree[1] + 1U, number)
            else:
                status := lmx_graph_eval_number(g, scope, c.lmx_graph_get_in(g, (cast: (c.Lmx@) tree[3]), tree[1]), number)
            ---
        ---
"""
if source.count(before) != 1:
    raise ValueError("Expected one numeric occurrence evaluation")
source = source.replace(before, after)

shutil.copytree(base, tree)
module = tree / relative
module.write_text(source, encoding="utf-8", newline="\n")
manifest = tree / "inputs.sha256"
previous = hashlib.sha256((base / relative).read_bytes()).hexdigest()
next_hash = hashlib.sha256(module.read_bytes()).hexdigest()
old = f"{previous}  {relative}\n"
contents = manifest.read_text(encoding="utf-8")
if contents.count(old) != 1:
    raise ValueError("Expected one matching input row")
manifest.write_text(contents.replace(old, f"{next_hash}  {relative}\n"), encoding="utf-8", newline="\n")
