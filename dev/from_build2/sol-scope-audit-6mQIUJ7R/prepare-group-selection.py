"""Use the same group boundary when considering a whole actual."""

from pathlib import Path

work = Path(__file__).resolve().parent
relative = Path("src/l2src/lmx_graph_run.lm2")
source = (work / "overlay-operator-table" / relative).read_text(encoding="utf-8")
target = work / "overlay-group-selection" / relative
old = """    while: lmx_graph_grouped_name(g, raw) != 0
        raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)
    if: lmx_graph_written_group(g, raw) != 0
        return: c.lmx_walk_value_cell(g\\arena, raw, whole)
"""
new = old.replace("        return:", "        raw := lmx_graph_expression_group(g, scope, raw)\n        return:")
if source.count(old) != 1:
    raise ValueError("Expected the whole actual's common group read")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(source.replace(old, new), encoding="utf-8", newline="\n")
