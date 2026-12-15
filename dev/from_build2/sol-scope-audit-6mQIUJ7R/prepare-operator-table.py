"""Integrate the checked bitwise operations into the common Expression table."""

from pathlib import Path


job = Path(__file__).resolve().parent
root = job.parents[1]
base = job / "tree-parser-and-groups-typed" / "src/l2src"
sonnet = root / "build2/sol-c-operators-sonnet/work"
overlay = job / "overlay-operator-table" / "src/l2src"
overlay.mkdir(parents=True, exist_ok=True)


def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one match for {old!r}")
    return text.replace(old, new)


def write(name, text):
    (overlay / name).write_text(text, encoding="utf-8", newline="\n")


name = "lmx_graph.lm2"
graph = next(sonnet.rglob(name)).read_text(encoding="utf-8")
start = graph.index("fn: lmx_expr_apply_int ")
end = graph.index("    if: opcode != 0\n", start)
part = graph[start:end]
begin = part.index("    int: opcode 0\n")
part = part[:begin] + """    int: opcode lmx_expr_bitwise_opcode(word)
"""
graph = graph[:start] + part + graph[end:]
start = graph.index("# Resolve an ordinary arithmetic word")
end = graph.index("# Apply the operation to complete numeric values", start)
part = graph[start:end]
split = part.index("    if: word[0] = '&'")
bitwise = part[split:part.index("end: lmx_expr_numeric_opcode")]
part = (
    """# The walker already owns the signed and unsigned bitwise contracts.
fn: lmx_expr_bitwise_opcode (char@: word) int
    if: word = 0
        return: 0
""" + bitwise + """end: lmx_expr_bitwise_opcode

""" + part[:split] + """    return: lmx_expr_bitwise_opcode(word)
end: lmx_expr_numeric_opcode

"""
)
write(name, graph[:start] + part + graph[end:])

name = "l2_graph_build.lm2"
builder = (base / name).read_text(encoding="utf-8")
builder = replace(
    builder,
    """    if: word != 0 && (word = state\\w_plus || word = state\\w_minus || word = state\\w_deref || word = state\\w_at || word = state\\w_not)
        if: boundary[0] != 0
            return: 2
        status := lm_graph_build_expression(g, scope, cursor, 130, boundary, described, @ right)
""",
    """    if: word = state\\w_deref || word = state\\w_at
        unary := 1
        argument := 130
    else:
        c.lmx_expr_row(word, @ priority, @ infix, @ unary, @ lazy, @ argument)
    ---
    if: unary != 0
        if: boundary[0] != 0
            return: 2
        status := lm_graph_build_expression(g, scope, cursor, argument, boundary, described, @ right)
""",
)
builder = replace(
    builder,
    """        if: (frame\\flags & c.LM_P0_FRAME_COLON) = 0U && (head = state\\w_plus || head = state\\w_minus || head = state\\w_deref || head = state\\w_at || head = state\\w_not)
""",
    """        int: priority 0
        int: infix 0
        int: unary 0
        int: lazy 0
        int: argument 0
        if: (frame\\flags & c.LM_P0_FRAME_COLON) = 0U
            c.lmx_expr_row(head, @ priority, @ infix, @ unary, @ lazy, @ argument)
        ---
        if: (frame\\flags & c.LM_P0_FRAME_COLON) = 0U && (unary != 0 || head = state\\w_deref || head = state\\w_at)
""",
)
write(name, builder)

name = "lmx_graph_run.lm2"
runtime = (base / name).read_text(encoding="utf-8")
start = runtime.index("fn: lmx_graph_group_expression ")
end = runtime.index("# Extra anonymous parentheses", start)
part = runtime[start:end]
part = replace(
    part, "    int: grouped 0\n",
    "    if: c.lmx_expr_is_chain(g, raw) != 0\n        return: 1\n    int: grouped 0\n",
)
part = replace(
    part,
    "        return: (cast: (int) (word = state\\w_plus || word = state\\w_minus || word = state\\w_not || word = state\\w_deref || word = state\\w_at))\n",
    "        return: (cast: (int) (word = state\\w_deref || word = state\\w_at))\n",
)
part = replace(
    part,
    "        return: (cast: (int) (word = state\\w_apply || word = state\\w_deref || word = state\\w_index || word = state\\w_plus || word = state\\w_minus || word = state\\w_star || word = state\\w_slash || word = state\\w_percent || word = state\\w_eq || word = state\\w_ne || word = state\\w_lt || word = state\\w_le || word = state\\w_gt || word = state\\w_ge || word = state\\w_and || word = state\\w_or))\n",
    "        return: (cast: (int) (word = state\\w_apply || word = state\\w_deref || word = state\\w_index))\n",
)
runtime = runtime[:start] + part + runtime[end:]
start = runtime.index("# sign (the words of lmx_graph_group_expression")
start = runtime.rfind("\n", 0, start - 1) + 1
end = runtime.index("# The record a description is read from:", start)
runtime = runtime[:start] + """# Identify an ordinary expression of the shared operator table for static admission.
fn: lmx_graph_primitive_operator (c.LmxGraph@: g; @: raw) int
    return: c.lmx_expr_is_chain(g, raw)
end: lmx_graph_primitive_operator

""" + runtime[end:]
write(name, runtime)

name = "l2_graph_tool.lm2"
emitter = next(sonnet.rglob(name)).read_text(encoding="utf-8")
emitter = replace(
    emitter,
    """            c.fprintf(f, "        if: lmx_expr_apply_int(lmx_graph_intern(\\"%s\\", %uU), l2_t%d, l2_t%d, @ l2_t%d) != 0\\n            %s\\n", word, (cast: (unsigned) c.strlen(word)), left, right, left, leave_failure)
""",
    """            unsigned: width (cast: (unsigned) c.strlen(word))
            c.fprintf(f, "        if: lmx_expr_apply_int(lmx_graph_intern(\\"%s\\", %uU), l2_t%d, l2_t%d, @ l2_t%d) != 0\\n            %s\\n", word, width, left, right, left, leave_failure)
""",
)
write(name, emitter)
