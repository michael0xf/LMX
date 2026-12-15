import hashlib
from pathlib import Path
import shutil


job = Path(__file__).resolve().parent
base = job / "tree-declaration-expression-v3-fixed"
tree = job / "tree-declaration-expression-release"
relative = "src/l2src/l2_graph_tool.lm2"
source = (base / relative).read_text(encoding="utf-8")

before = """    # An assignment of `nil` is refused, an ambiguous admission (design/pointer-forms/NIL-ITEM.md): the place keeps
    # its value.
    if: lm_graph_nil_right(g, state, c.lmx_graph_get_in(g, statement, 2U)) != 0
        c.fprintf(f, \"        if: 1\\n            %s\\n\", leave_failure)
        return: 0
    if: c.lmx_expr_compound_base(c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, statement, 0U))) != 0 || lm_graph_declaring_operand(g, c.lmx_graph_get_in(g, statement, 2U)) != 0
"""
after = """    @: right void c.lmx_graph_get_in(g, statement, 2U)
    int: declaration lm_graph_declaring_operand(g, right)
    # A named primitive receiver such as int(k) checks the current value of k.
    # Literal nil operands keep their ordinary validation.
    if: declaration = 0 && lm_graph_nil_right(g, state, right) != 0
        c.fprintf(f, \"        if: 1\\n            %s\\n\", leave_failure)
        return: 0
    if: declaration != 0 || c.lmx_expr_compound_base(c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, statement, 0U))) != 0
"""
if source.count(before) != 1:
    raise ValueError("Expected one assignment admission branch")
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
