"""Attach provisional formal values to the existing written-argument receiver."""

from pathlib import Path


root = Path(__file__).resolve().parent
base = root / "tree-assignment-value-draft-v3"
overlay = root / "overlay-actual-writes-draft"


def edit(body, before, after):
    if body.count(before) != 1:
        raise ValueError(f"Expected one source occurrence: {before[:100]}")
    return body.replace(before, after)


def write(path, body):
    target = overlay / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(body, encoding="utf-8", newline="\n")


tool = Path("tools/build.lm2")
header = (base / tool).read_text(encoding="utf-8")
declarations = r"""    @: void group_demand
    @: void actual_writes
end: LmxGraph

struct: LmxGraphActualWrites
    @: Lmx scope
    @: Lmx code
    @: Lmx data
    @: LmxActivation activation
    @: LmxWalkValue values
    @: int supplied
    size_t: width
end: LmxGraphActualWrites

"""
header = edit(header, r"    @: void group_demand\nend: LmxGraph\n\n", declarations.replace("\n", r"\n"))
write(tool, header)

path = Path("src/l2src/lmx_graph_run.lm2")
body = (base / path).read_text(encoding="utf-8")
helpers = r"""# A named write within a written actual belongs to the selected receiving DATA.
# The caller supplies the lexical context of the RHS. Nothing is installed in
# the source DATA, and running code sees the provisional values through admission.
fn: lmx_graph_actual_assignment (c.LmxGraph@: g; c.Lmx@: scope; char@: name; @: raw; c.LmxWalkValue@: out; int@: matched) int
    c.LmxGraphActualWrites@: writes (cast: (c.LmxGraphActualWrites@) g\actual_writes)
    size_t: slot 0U
    int: status 0
    matched[0] := 0
    if: writes = 0 || scope != writes\scope || (cast: (c.LmxActivation@) g\arena\activation) != writes\activation
        return: 0
    c.Lmx@: data (cast: (c.Lmx@) writes\data)
    c.Lmx@: code (cast: (c.Lmx@) writes\code)
    slot := lmx_graph_formal_ordinal(g, data, name)
    if: slot >= writes\width
        return: 0
    matched[0] := 1
    status := lmx_graph_read_formal_value(g, scope, code, data, slot, raw, out, 1)
    if: status != 0
        return: status
    if: c.lmx_walk_scalar_snapshot(g\arena, out) != c.LMX_WALK_OK
        return: 4
    c.memcpy((cast: (@) (writes\values + slot)), (cast: (const: @) out), c.sizeof(c.LmxWalkValue))
    writes\supplied[slot] := 1
    return: 0
end: lmx_graph_actual_assignment

"""
start = "fn: lmx_graph_eval_assignment_value ("
body = edit(body, start, helpers + start)
before = """    if: op != 0
        return: lmx_graph_eval_compound(g, code, statement, op, mode, out)
    if: name = 0 && c.lmx_graph_deref_form(g, left) != 0"""
after = """    if: op != 0
        return: lmx_graph_eval_compound(g, code, statement, op, mode, out)
    if: name != 0 && out != 0
        int: matched 0
        status := lmx_graph_actual_assignment(g, code, name, c.lmx_graph_get_in(g, statement, 2U), out, @ matched)
        if: status != 0 || matched != 0
            return: status
        ---
    ---
    if: name = 0 && c.lmx_graph_deref_form(g, left) != 0"""
body = edit(body, before, after)

start_at = body.index("fn: lmx_graph_pair_written (")
end_at = body.index("# The value a declaration written as a field", start_at)
pair = body[start_at:end_at]
pair = edit(pair, "    int: taken 0\n", """    int: taken 0
    c.LmxGraphActualWrites@: writes 0
    if: run != 0
        writes := (cast: (c.LmxGraphActualWrites@) g\\actual_writes)
    ---
""")
pair = edit(pair, """        ---
        i := i + 1U
    if: status = 0""", r"""        ---
        if: status = 0 && writes != 0 && writes\code = code
            c.memcpy((cast: (@) (writes\values + bindings[i])), (cast: (const: @) (values + i)), c.sizeof(c.LmxWalkValue))
            writes\supplied[bindings[i]] := 1
        ---
        i := i + 1U
    if: status = 0""")
body = body[:start_at] + pair + body[end_at:]

start_at = body.index("fn: lmx_graph_call_selected (")
end_at = body.index("# Does a call of name", start_at)
selected = body[start_at:end_at]
selected = edit(selected, """    c.LmxExecutionRoots: actual_roots
    c.LmxExecutionRoots@: roots_mark 0""", r"""    c.LmxExecutionRoots: actual_roots
    c.LmxExecutionRoots: write_roots
    c.LmxExecutionRoots@: roots_mark 0
    c.LmxGraphActualWrites: writes
    @: prior void 0
    size_t: slot 0U
    size_t: supplied_count 0U""")
selected = edit(selected, """    roots_mark := c.lmx_execution_roots_mark(g\\arena)
    c.lmx_execution_roots_push(g\\arena, @ actual_roots, (cast: (@) values), count, 0, 0U, (cast: (@) code), 0)
    if: values != 0 && bindings != 0
        status := lmx_graph_pair_written(g, scope, code, expression, whole, values, bindings, @ stage, 1, carry)
    if: status = 0 && stage != 0
        status := 5
    if: status = 0
        status := lmx_graph_invoke_values(g, code, values, count, bindings, out)""", r"""    writes\scope := scope
    writes\code := code
    writes\data := c.lmx_graph_method_data(g, code)
    writes\activation := (cast: (c.LmxActivation@) g\arena\activation)
    writes\width := width
    writes\values := (cast: (c.LmxWalkValue@) c.calloc(width + 1U, c.sizeof(c.LmxWalkValue)))
    writes\supplied := (cast: (int@) c.calloc(width + 1U, sizeof(int)))
    roots_mark := c.lmx_execution_roots_mark(g\arena)
    c.lmx_execution_roots_push(g\arena, @ actual_roots, (cast: (@) values), width, 0, 0U, (cast: (@) code), 0)
    c.lmx_execution_roots_push(g\arena, @ write_roots, (cast: (@) writes\values), width, 0, 0U, (cast: (@) writes\data), 0)
    if: values != 0 && bindings != 0 && writes\values != 0 && writes\supplied != 0
        prior := (cast: (@) g\actual_writes)
        g\actual_writes := (cast: (@) (@ writes))
        status := lmx_graph_pair_written(g, scope, code, expression, whole, values, bindings, @ stage, 1, carry)
        g\actual_writes := prior
    ---
    if: status = 0 && stage != 0
        status := 5
    if: status = 0
        while: slot < width
            if: writes\supplied[slot] != 0
                c.memcpy((cast: (@) (values + supplied_count)), (cast: (const: @) (writes\values + slot)), c.sizeof(c.LmxWalkValue))
                bindings[supplied_count] := slot
                supplied_count := supplied_count + 1U
            ---
            slot := slot + 1U
        ---
        status := lmx_graph_invoke_values(g, code, values, supplied_count, bindings, out)""")
selected = edit(selected, """    c.free((cast: (@) bindings))
    return: status""", r"""    c.free((cast: (@) bindings))
    c.free((cast: (@) writes\values))
    c.free((cast: (@) writes\supplied))
    return: status""")
body = body[:start_at] + selected + body[end_at:]
write(path, body)
