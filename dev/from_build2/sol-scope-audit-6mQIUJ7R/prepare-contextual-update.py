"""Prepare the fixed unit operand for the existing typed increment operation."""

from pathlib import Path


job = Path(__file__).resolve().parent
module = Path("src/l2src/lmx_graph_run.lm2")
source = job / "tree-next-forms-graph-retry" / module
target = job / "overlay-contextual-update" / module
text = source.read_text(encoding="utf-8")
old = """    if: rhs = 0
        status := c.lmx_expr_make_int(1, @ supplied)
    else:
        status := lmx_graph_eval_record(g, scope, rhs, @ supplied)
    ---
    if: status != 0
        return: status
"""
new = """    if: rhs = 0
        # The update step takes its numeric type from the selected place.
        if: c.lmx_walk_value_lit(@ supplied, (cast: (ullong) 1), 0, 0) != c.LMX_WALK_OK
            return: 4
        ---
    else:
        status := lmx_graph_eval_record(g, scope, rhs, @ supplied)
        if: status != 0
            return: status
        ---
    ---
"""
if text.count(old) != 1:
    raise SystemExit("The update unit expression was not found exactly once")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
