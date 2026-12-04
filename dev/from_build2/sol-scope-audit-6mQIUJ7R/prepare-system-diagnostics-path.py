import hashlib
import re
import shutil
from pathlib import Path


job = Path(__file__).resolve().parent
relative = "src/l2src/lmx_graph_run.lm2"
reference = job / "tree-system-diagnostics-v5"
source = (reference / relative).read_text(encoding="utf-8")


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


replace(r"""# Carry an unchanged external graph through a statically selected call only
""", r"""# Follow the written path only to an immediate numeric place. The same
# address proof used for explicit launch operands excludes computed owners
# and selectors. The value or initializer of the final place is not read.
fn: lmx_graph_preflight_path_int (c.LmxGraph@: g; c.Lmx@: body; c.Lmx@: use; @: raw) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: path (cast: (c.Lmx@) raw)
    c.Lmx@: owner 0
    c.Lmx@: description 0
    @: place void 0
    size_t: width 0U
    size_t: slot 0U
    if: c.lmx_graph_kind(g, raw) != 4 || c.lmx_graph_name_of(g, raw) != 0 || c.lmx_graph_count(path) != 3U
        return: 0
    if: c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, path, 1U)) != state\w_deref
        return: 0
    owner := (cast: (c.Lmx@) lmx_graph_call_written_head(g, body, use, c.lmx_graph_get_in(g, path, 0U), 1, 1, 0))
    if: owner = 0
        return: 0
    slot := lmx_graph_step_index(g, owner, c.lmx_graph_get_in(g, path, 2U))
    if: slot >= c.lmx_graph_count(owner)
        return: 0
    place := c.lmx_graph_get_in(g, owner, slot)
    if: lmx_graph_own_kind(g, place) = 1
        return: 1
    if: c.lmx_graph_leaf_read(g, place, @ description, @ width) != 0
        return: 0
    return: (cast: (int) (c.lmx_graph_leaf_kind(description) = 1))
end: lmx_graph_preflight_path_int

# Carry an unchanged external graph through a statically selected call only
""")
replace(r"""            if: lmx_graph_call_passive_operand(g, body, part, raw) = 0
                return: 0
            i := i + 1U
        if: i = c.lmx_graph_count(scope)
""", r"""            if: i = 1U && c.lmx_graph_count(scope) = 3U && c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, scope, 0U)) = state\w_assign
                if: lmx_graph_preflight_path_int(g, body, scope, raw) != 0
                    i := i + 1U
                    continue
                ---
            ---
            if: lmx_graph_call_passive_operand(g, body, part, raw) = 0
                return: 0
            i := i + 1U
        if: i = c.lmx_graph_count(scope)
""")
replace(r"""                    group := lmx_graph_preflight_numeric_place(g, @ frame, c.lmx_graph_get_in(g, current, 1U))
""", r"""                    @: destination void c.lmx_graph_get_in(g, current, 1U)
                    group := lmx_graph_preflight_numeric_place(g, @ frame, destination)
                    if: group = 0 && entry_graph != 0 && lmx_graph_call_unchanged(g, body, current, 0) != 0
                        group := lmx_graph_preflight_path_int(g, body, current, destination)
                    ---
""")

stage = job / "tree-system-diagnostics-v6"
shutil.copytree(reference, stage)
path = stage / relative
path.write_text(source, encoding="utf-8", newline="\n")
manifest = stage / "inputs.sha256"
digest = hashlib.sha256(path.read_bytes()).hexdigest()
inputs, changes = re.subn(rf"(?m)^\S+( +\*?{re.escape(relative)})$", rf"{digest}\1", manifest.read_text(encoding="utf-8"))
assert changes == 1
manifest.write_text(inputs, encoding="utf-8", newline="\n")
print(stage)
