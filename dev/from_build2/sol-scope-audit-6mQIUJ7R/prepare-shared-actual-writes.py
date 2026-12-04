"""Share provisional receiving-place writes between ordinary call preparations."""

from pathlib import Path


job = Path(__file__).resolve().parent
module = Path("src/l2src/lmx_graph_run.lm2")
base = job / "tree-actual-writes-draft-v2" / module
target = job / "overlay-shared-actual-writes" / module
body = base.read_text(encoding="utf-8")


def edit(part, old, new):
    if part.count(old) != 1:
        raise ValueError("Cannot locate edit: " + old[:100])
    return part.replace(old, new)


def function(name, next_marker):
    start = body.index(f"fn: {name} (")
    end = body.index(next_marker, start)
    return start, end, body[start:end]


helpers = r"""# The actual receiver and the expression share one complete Value per DATA slot.
fn: lmx_graph_prepare_actual_writes (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: code; c.Lmx@: data; size_t: width; c.LmxGraphActualWrites@: writes; c.LmxExecutionRoots@: roots) int
    writes\scope := scope
    writes\code := code
    writes\data := data
    writes\activation := (cast: (c.LmxActivation@) g\arena\activation)
    writes\width := width
    writes\values := (cast: (c.LmxWalkValue@) c.calloc(width + 1U, c.sizeof(c.LmxWalkValue)))
    writes\supplied := (cast: (int@) c.calloc(width + 1U, sizeof(int)))
    if: writes\values = 0 || writes\supplied = 0
        return: 4
    c.lmx_execution_roots_push(g\arena, roots, (cast: (@) writes\values), width, 0, 0U, (cast: (@) data), 0)
    g\actual_writes := (cast: (@) writes)
    return: 0
end: lmx_graph_prepare_actual_writes

sub: lmx_graph_record_actual_value (c.LmxGraph@: g; c.Lmx@: code; size_t: slot; c.LmxWalkValue@: value)
    c.LmxGraphActualWrites@: writes (cast: (c.LmxGraphActualWrites@) g\actual_writes)
    if: writes != 0 && writes\code = code && slot < writes\width
        c.memcpy((cast: (@) (writes\values + slot)), (cast: (const: @) value), c.sizeof(c.LmxWalkValue))
        writes\supplied[slot] := 1
    ---
end: lmx_graph_record_actual_value

fn: lmx_graph_collect_actual_values (c.LmxGraphActualWrites@: writes; c.LmxWalkValue@: values; size_t@: bindings) size_t
    size_t: slot 0U
    size_t: count 0U
    while: slot < writes\width
        if: writes\supplied[slot] != 0
            c.memcpy((cast: (@) (values + count)), (cast: (const: @) (writes\values + slot)), c.sizeof(c.LmxWalkValue))
            bindings[count] := slot
            count := count + 1U
        ---
        slot := slot + 1U
    ---
    return: count
end: lmx_graph_collect_actual_values

sub: lmx_graph_dispose_actual_writes (c.LmxGraphActualWrites@: writes)
    c.free((cast: (@) writes\values))
    c.free((cast: (@) writes\supplied))
end: lmx_graph_dispose_actual_writes

"""
anchor = "# A named write within a written actual belongs to the selected receiving DATA."
body = edit(body, anchor, helpers + anchor)
start, end, part = function("lmx_graph_pair_written", "# The value a declaration written as a field")
part = edit(part, r"""    c.LmxGraphActualWrites@: writes 0
    if: run != 0
        writes := (cast: (c.LmxGraphActualWrites@) g\actual_writes)
    ---
""", "")
part = edit(part, r"""        if: status = 0 && writes != 0 && writes\code = code
            c.memcpy((cast: (@) (writes\values + bindings[i])), (cast: (const: @) (values + i)), c.sizeof(c.LmxWalkValue))
            writes\supplied[bindings[i]] := 1
        ---""", """        if: status = 0 && run != 0
            lmx_graph_record_actual_value(g, code, bindings[i], values + i)
        ---""")
body = body[:start] + part + body[end:]

start, end, part = function("lmx_graph_call_selected", "# Does a call of name")
refactor = r"""    c.memset((cast: (@) (@ writes)), 0, c.sizeof(c.LmxGraphActualWrites))
    roots_mark := c.lmx_execution_roots_mark(g\arena)
    c.lmx_execution_roots_push(g\arena, @ actual_roots, (cast: (@) values), width, 0, 0U, (cast: (@) code), 0)
    if: values != 0 && bindings != 0
        prior := (cast: (@) g\actual_writes)
        status := lmx_graph_prepare_actual_writes(g, scope, code, c.lmx_graph_method_data(g, code), width, @ writes, @ write_roots)
        if: status = 0
            status := lmx_graph_pair_written(g, scope, code, expression, whole, values, bindings, @ stage, 1, carry)
        ---
        g\actual_writes := prior
    ---
"""
first = part.index("    writes\\scope := scope")
last = part.index("    if: status = 0 && stage != 0", first)
part = part[:first] + refactor + part[last:]
first = part.index("        while: slot < width")
last = part.index("        status := lmx_graph_invoke_values", first)
part = part[:first] + "        supplied_count := lmx_graph_collect_actual_values(@ writes, values, bindings)\n" + part[last:]
part = edit(part, "    size_t: slot 0U\n", "")
part = edit(part, r"""    c.free((cast: (@) writes\values))
    c.free((cast: (@) writes\supplied))""", "    lmx_graph_dispose_actual_writes(@ writes)")
body = body[:start] + part + body[end:]

start, end, part = function("lmx_graph_eval_call_value", "end: lmx_graph_eval_call_value")
part = edit(part, """    c.LmxWalkValue@: values (cast: (c.LmxWalkValue@) c.calloc(count + 1U, c.sizeof(c.LmxWalkValue)))
    size_t@: bindings (cast: (size_t@) c.calloc(count + 1U, sizeof(size_t)))""", r"""    c.Lmx@: data c.lmx_graph_method_data(g, code)
    size_t: width lmx_graph_formal_width(g, data)
    if: width < count
        width := count
    c.LmxWalkValue@: values (cast: (c.LmxWalkValue@) c.calloc(width + 1U, c.sizeof(c.LmxWalkValue)))
    size_t@: bindings (cast: (size_t@) c.calloc(width + 1U, sizeof(size_t)))""")
part = edit(part, r"""    c.LmxExecutionRoots: scope_roots
    c.LmxExecutionRoots@: roots_mark c.lmx_execution_roots_mark(g\arena)""", r"""    c.LmxExecutionRoots: scope_roots
    c.LmxExecutionRoots: write_roots
    c.LmxExecutionRoots@: roots_mark c.lmx_execution_roots_mark(g\arena)""")
part = edit(part, "(cast: (@) values), count, 0, 0U, (cast: (@) code), 0)", "(cast: (@) values), width, 0, 0U, (cast: (@) code), 0)")
part = edit(part, "    while: i < count && status = 0\n", r"""    c.LmxGraphActualWrites: writes
    @: prior void (cast: (@) g\actual_writes)
    c.memset((cast: (@) (@ writes)), 0, c.sizeof(c.LmxGraphActualWrites))
    if: status = 0
        status := lmx_graph_prepare_actual_writes(g, scope, code, data, width, @ writes, @ write_roots)
    while: i < count && status = 0
""")
part = edit(part, """        status := lmx_graph_read_actual_value(g, scope, code, bindings[i], raw, values + i)
        i := i + 1U""", """        status := lmx_graph_read_actual_value(g, scope, code, bindings[i], raw, values + i)
        if: status = 0
            lmx_graph_record_actual_value(g, code, bindings[i], values + i)
        ---
        i := i + 1U""")
part = edit(part, """    if: status = 0
        status := lmx_graph_invoke_values(g, code, values, count, bindings, out)""", r"""    g\actual_writes := prior
    if: status = 0
        count := lmx_graph_collect_actual_values(@ writes, values, bindings)
        status := lmx_graph_invoke_values(g, code, values, count, bindings, out)""")
part = edit(part, """    c.free((cast: (@) values))
    c.free((cast: (@) bindings))
    return: status""", """    c.free((cast: (@) values))
    c.free((cast: (@) bindings))
    lmx_graph_dispose_actual_writes(@ writes)
    return: status""")
body = body[:start] + part + body[end:]

# A structural call keeps its own positional cursor and name checks while its
# values enter the selected DATA by exactly the same receipt as a callable.
start, end, part = function("lmx_graph_actual_receive", "# The structural head has been selected")
part = edit(part, """        actuals\\seen[slot] := 1
        actuals\\bindings[actuals\\used] := slot""", r"""        lmx_graph_record_actual_value(g, code, slot, actuals\values + actuals\used)
        actuals\seen[slot] := 1
        actuals\bindings[actuals\used] := slot""")
body = body[:start] + part + body[end:]

start, end, part = function("lmx_graph_eval_structural", "end: lmx_graph_eval_structural")
part = edit(part, "    c.LmxExecutionRoots: values_root\n", r"""    c.LmxExecutionRoots: values_root
    c.LmxExecutionRoots: write_roots
    c.LmxGraphActualWrites: writes
    @: prior void 0
""")
part = edit(part, "    mark := c.lmx_execution_roots_mark(g\\arena)\n", r"""    c.memset((cast: (@) (@ writes)), 0, c.sizeof(c.LmxGraphActualWrites))
    mark := c.lmx_execution_roots_mark(g\arena)
""")
part = edit(part, "    status := lmx_graph_actual_sequence(g, scope, code, data, expression, actuals, 0, @ pending)\n", r"""    prior := (cast: (@) g\actual_writes)
        status := lmx_graph_prepare_actual_writes(g, scope, code, data, width, @ writes, @ write_roots)
        if: status = 0
            status := lmx_graph_actual_sequence(g, scope, code, data, expression, actuals, 0, @ pending)
        ---
        g\actual_writes := prior
""")
part = edit(part, "if: actuals\\seen[slot] = 0 && lmx_graph_formal_required(g, data, slot) != 0", "if: writes\\supplied[slot] = 0 && lmx_graph_formal_required(g, data, slot) != 0")
part = edit(part, r"""        if: status = 0
            status := lmx_graph_run_prepared""", r"""        if: status = 0
            actuals\used := lmx_graph_collect_actual_values(@ writes, (cast: (c.LmxWalkValue@) actuals\values), (cast: (size_t@) actuals\bindings))
            status := lmx_graph_run_prepared""")
part = edit(part, "    lmx_graph_release_data(g, @ received)\n    return: status\n", "    lmx_graph_dispose_actual_writes(@ writes)\n    lmx_graph_release_data(g, @ received)\n    return: status\n")
body = body[:start] + part + body[end:]

target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(body, encoding="utf-8", newline="\n")
