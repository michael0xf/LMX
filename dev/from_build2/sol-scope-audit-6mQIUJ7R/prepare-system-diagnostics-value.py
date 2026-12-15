import hashlib
import re
import shutil
from pathlib import Path


job = Path(__file__).resolve().parent
relative = "src/l2src/lmx_graph_run.lm2"
reference = job / "tree-system-diagnostics-v1"
source = (reference / relative).read_text(encoding="utf-8")
needle = r"""    if: lmx_graph_result_array(g, value) != 0
        # A returned Array already has an addressable header with its TypeRef.
        out[0] := value\ref
        return: 0
    ---
    # A scalar return was already saved before cleanup. Its ordinary result
"""
replacement = r"""    if: lmx_graph_result_array(g, value) != 0
        # A returned Array already has an addressable header with its TypeRef.
        out[0] := value\ref
        return: 0
    ---
    if: value\kind = c.LMX_WALK_VALUE_REFERENCE && c.lmx_type_base(value\type) = c.LMX_TYPE_LMX && c.lmx_range_classify(g\arena, value\ref) = c.LMX_KIND_STRUCT
        # A Structure result already has its graph address, like the Array above.
        out[0] := value\ref
        return: 0
    ---
    # A scalar return was already saved before cleanup. Its ordinary result
"""
assert source.count(needle) == 1
source = source.replace(needle, replacement)

needle = r"""fn: lmx_graph_system_level (c.LmxGraph@: g) c.Lmx@
    c.LmxGraphSpace@: space c.lmx_graph_space(g)
    if: space = 0
        return: 0
    return: (cast: (c.Lmx@) c.lmx_graph_space_find(g, (cast: (c.Lmx@) space\root), c.lmx_graph_intern("()system", 8U)))
end: lmx_graph_system_level
"""
replacement = r"""# Namespace rows compare name pointers. This private key is never interned,
# so a written identifier cannot refer to its row.
fn: lmx_graph_system_key () char@
    return: (cast: (char@) "system namespace")
end: lmx_graph_system_key

fn: lmx_graph_system_level (c.LmxGraph@: g) c.Lmx@
    c.LmxGraphSpace@: space c.lmx_graph_space(g)
    if: space = 0
        return: 0
    return: (cast: (c.Lmx@) c.lmx_graph_space_find(g, (cast: (c.Lmx@) space\root), lmx_graph_system_key()))
end: lmx_graph_system_level
"""
assert source.count(needle) == 1
source = source.replace(needle, replacement)
assert source.count('    char@: w_level c.lmx_graph_intern("()system", 8U)\n') == 1
source = source.replace('    char@: w_level c.lmx_graph_intern("()system", 8U)\n', '')
assert source.count(' || w_level = 0') == 1
source = source.replace(' || w_level = 0', '')
assert source.count('c.lmx_graph_space_put(g, root, w_level,') == 1
source = source.replace('c.lmx_graph_space_put(g, root, w_level,', 'c.lmx_graph_space_put(g, root, lmx_graph_system_key(),')

stage = job / "tree-system-diagnostics-v5"
shutil.copytree(reference, stage)
path = stage / relative
path.write_text(source, encoding="utf-8", newline="\n")
manifest = stage / "inputs.sha256"
digest = hashlib.sha256(path.read_bytes()).hexdigest()
inputs, changes = re.subn(rf"(?m)^\S+( +\*?{re.escape(relative)})$", rf"{digest}\1", manifest.read_text(encoding="utf-8"))
assert changes == 1
manifest.write_text(inputs, encoding="utf-8", newline="\n")
print(stage)
