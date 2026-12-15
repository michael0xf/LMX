import hashlib
import re
import shutil
from pathlib import Path


job = Path(__file__).resolve().parent
relative = "src/l2src/l2_graph_tool.lm2"
reference = job / "tree-system-diagnostics-v6"
source = (reference / relative).read_text(encoding="utf-8")
needle = r"""        if: word = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 1U && c.lmx_graph_group_expression(g, scope, raw) != 0
            return: lm_graph_emit_record(g, f, scope, (cast: (c.Lmx@) raw), 0U, temps, decl_names, decl_slots, decl_n, temp)
        if: word = state\w_fncall
"""
replacement = r"""        if: word = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 1U && c.lmx_graph_group_expression(g, scope, raw) != 0
            return: lm_graph_emit_record(g, f, scope, (cast: (c.Lmx@) raw), 0U, temps, decl_names, decl_slots, decl_n, temp)
        if: word = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 2U && c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)) = state\w_at
            # An address used as a Value retains its target and receiving type.
            return: lm_graph_emit_evaluated(g, f, scope, (cast: (c.Lmx@) raw), temps, 3, temp)
        ---
        if: word = state\w_fncall
"""
assert source.count(needle) == 1
source = source.replace(needle, replacement)

stage = job / "tree-system-diagnostics-v7"
shutil.copytree(reference, stage)
path = stage / relative
path.write_text(source, encoding="utf-8", newline="\n")
manifest = stage / "inputs.sha256"
digest = hashlib.sha256(path.read_bytes()).hexdigest()
inputs, changes = re.subn(rf"(?m)^\S+( +\*?{re.escape(relative)})$", rf"{digest}\1", manifest.read_text(encoding="utf-8"))
assert changes == 1
manifest.write_text(inputs, encoding="utf-8", newline="\n")
print(stage)
