import hashlib
from pathlib import Path
import shutil


job = Path(__file__).resolve().parent
parent = job / "tree-joined-actual-writes"
tree = job / "tree-receiving-updates-effects"
relative_module = "src/l2src/lmx_graph_run.lm2"
source = (parent / relative_module).read_text(encoding="utf-8")
old = """    if: state = 0 || c.lmx_graph_kind(g, raw) != 4 || c.lmx_graph_name_of(g, raw) != 0
        return: 0
    if: name = 0 && c.lmx_expr_update_form(g, raw, 0) != 0
        return: 1
    count := c.lmx_graph_count(record)
"""
new = """    if: state = 0 || c.lmx_graph_kind(g, raw) != 4
        return: 0
    if: c.lmx_expr_update_form(g, raw, 0) != 0
        if: name = 0
            return: 1
        return: lmx_graph_actual_may_assign(g, c.lmx_graph_get_in(g, record, 0U), name)
    if: c.lmx_graph_name_of(g, raw) != 0
        return: 0
    count := c.lmx_graph_count(record)
"""
if source.count(old) != 1:
    raise ValueError("Expected one write-discovery guard")
source = source.replace(old, new)

old_effect = """    c.Lmx@: record 0
    size_t: i 0U
    if: c.lmx_graph_kind(g, raw) != 4
        return: 0
    # A declaration is a form whose initializer runs, never a written group read as data (the book, #declaration-arguments).
    if: c.lmx_graph_declaration_place_name(g, raw) != 0 || c.lmx_graph_application_parts(g, raw, 0, 0, 0) != 0
        return: 1
    if: contract = 2 && lmx_graph_written_group(g, raw) != 0
        return: 0
    record := (cast: (c.Lmx@) raw)
    if: c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_count(record) != 0U && c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, record, 0U)) = state\\w_assign
        return: 1
"""
new_effect = """    c.Lmx@: record 0
    char@: operator 0
    size_t: i 0U
    if: c.lmx_graph_kind(g, raw) != 4
        return: 0
    # A declaration is a form whose initializer runs, never a written group read as data (the book, #declaration-arguments).
    if: c.lmx_graph_declaration_place_name(g, raw) != 0 || c.lmx_graph_application_parts(g, raw, 0, 0, 0) != 0
        return: 1
    if: contract = 2 && lmx_graph_written_group(g, raw) != 0
        return: 0
    if: c.lmx_expr_update_form(g, raw, 0) != 0
        return: 1
    record := (cast: (c.Lmx@) raw)
    if: c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_count(record) != 0U
        operator := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, record, 0U))
        if: operator = state\\w_assign || c.lmx_expr_compound_base(operator) != 0
            return: 1
    ---
"""
if source.count(old_effect) != 1:
    raise ValueError("Expected one effect-discovery guard")
source = source.replace(old_effect, new_effect)

shutil.copytree(parent, tree)
module = tree / relative_module
module.write_text(source, encoding="utf-8", newline="\n")
manifest = tree / "inputs.sha256"
before = hashlib.sha256((parent / relative_module).read_bytes()).hexdigest()
after = hashlib.sha256(module.read_bytes()).hexdigest()
original = manifest.read_text(encoding="utf-8")
if original.count(f"{before}  {relative_module}\n") != 1:
    raise ValueError("Expected one matching input row")
manifest.write_text(original.replace(f"{before}  {relative_module}\n", f"{after}  {relative_module}\n"),
                    encoding="utf-8", newline="\n")
