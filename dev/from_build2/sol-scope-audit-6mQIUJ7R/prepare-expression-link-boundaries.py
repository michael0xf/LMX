"""Retain the original operand boundary when a written operation selects a link."""

from pathlib import Path

work = Path(__file__).resolve().parent
base = work / "overlay-operator-table" / "src/l2src/lmx_graph_run.lm2"
out = work / "overlay-expression-link-boundaries" / "src/l2src/lmx_graph_run.lm2"
text = base.read_text(encoding="utf-8")


def replace(old, new):
    global text
    if text.count(old) != 1:
        raise ValueError(f"Expected one match for {old!r}")
    text = text.replace(old, new)


replace(
    """    while: lmx_graph_grouped_name(g, raw) != 0
        raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)
    if: lmx_graph_written_group(g, raw) != 0
        return: c.lmx_walk_value_cell(g\\arena, raw, whole)
""",
    """    while: lmx_graph_grouped_name(g, raw) != 0
        raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)
    if: lmx_graph_written_group(g, raw) != 0
        raw := lmx_graph_expression_group(g, scope, raw)
        return: c.lmx_walk_value_cell(g\\arena, raw, whole)
""",
)

replace(
    """    chosen[0] := 0
    if: used > stream\\next && at + 1U = stop
""",
    """    chosen[0] := 0
    # Construction has already selected the sides of this written operation.
    if: c.lmx_expr_is_chain(g, holder) != 0
        size_t: count c.lmx_graph_count(holder)
        if: at + 1U = count || (count = 3U && at = 0U)
            chosen[0] := 1
            return: 0
        ---
    ---
    if: used > stream\\next && at + 1U = stop
""",
)

replace(
    """            if: status = 0
                target := (cast: (c.Lmx@) role\\target)
                if: target != 0 && role\\sides = 0
""",
    """            if: status = 0
                target := (cast: (c.Lmx@) role\\target)
                if: target != 0 && role\\sides = 0 && c.lmx_expr_is_chain(g, holder) != 0
                    role\\target := 0
                    role\\deferred := 1
                    target := 0
                ---
                if: target != 0 && role\\sides = 0
""",
)

replace(
    """        if: sides != 0
            status := 2
        else:
            c.lmx_walk_value_clear(@ value)
            status := lmx_graph_consume_stream(g, target, target, 0U, c.lmx_graph_count(target), target, @ value, place, number, @ matched)
""",
    """        if: sides != 0
            status := 2
        else:
            if: number != 0
                status := lmx_graph_number_from_group(g, target, number)
            else:
                c.lmx_walk_value_clear(@ value)
                status := lmx_graph_consume_stream(g, target, target, 0U, c.lmx_graph_count(target), target, @ value, place, number, @ matched)
            ---
""",
)

out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(text, encoding="utf-8", newline="\n")
