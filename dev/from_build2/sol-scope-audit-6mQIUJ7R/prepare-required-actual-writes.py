"""Defer required-place admission only when a written expression can fill it."""

from pathlib import Path


job = Path(__file__).resolve().parent
path = Path("src/l2src/lmx_graph_run.lm2")
base = job / "tree-shared-actual-writes" / path
source = job.parent / "sol-required-actual-sonnet" / "work" / path
body = base.read_text(encoding="utf-8")
analysis = source.read_text(encoding="utf-8")


def edit(part, old, new):
    if part.count(old) != 1:
        raise ValueError("Cannot locate edit: " + old[:100])
    return part.replace(old, new)


first = analysis.index("# Could evaluating the written actual part raw assign name?")
last = analysis.index("# Bind the written actuals of expression", first)
explore = analysis[first:last]
explore = edit(explore, "state = 0 || name = 0 || c.lmx_graph_kind(g, raw)", "state = 0 || c.lmx_graph_kind(g, raw)")
explore = edit(explore, "            if: middle = name\n", "            if: middle != 0 && (name = 0 || middle = name)\n")
body = edit(body, "# Bind the written actuals of expression to the formals", explore + "# Bind the written actuals of expression to the formals")
first = body.index("fn: lmx_graph_bind_formals (")
last = body.index("end: lmx_graph_bind_formals", first)
binder = body[first:last]
binder = edit(binder,
    """        if: seen[i] = 0 && lmx_graph_formal_required(g, formals, i) != 0
            status := 5""",
    """        if: seen[i] = 0 && lmx_graph_formal_required(g, formals, i) != 0
            if: code_actuals = 0 || lmx_graph_actuals_may_assign(g, expression, lmx_graph_formal_name_at(g, formals, i)) = 0
                status := 5
            ---
        ---""")
body = body[:first] + binder + body[last:]

# The possibility test is shared by preparation and preflight. An ordinary
# argument list does not allocate a second set of receiving places.
body = edit(body,
    """size_t: width; c.LmxGraphActualWrites@: writes; c.LmxExecutionRoots@: roots) int
    writes\\scope := scope""",
    """c.Lmx@: expression; size_t: width; c.LmxGraphActualWrites@: writes; c.LmxExecutionRoots@: roots) int
    if: lmx_graph_actuals_may_assign(g, expression, 0) = 0
        g\\actual_writes := 0
        return: 0
    ---
    writes\\scope := scope""")
body = edit(body,
    "lmx_graph_prepare_actual_writes(g, scope, code, c.lmx_graph_method_data(g, code), width, @ writes, @ write_roots)",
    "lmx_graph_prepare_actual_writes(g, scope, code, c.lmx_graph_method_data(g, code), expression, width, @ writes, @ write_roots)")
old = "lmx_graph_prepare_actual_writes(g, scope, code, data, width, @ writes, @ write_roots)"
if body.count(old) != 2:
    raise ValueError("Expected the direct and structural callers")
body = body.replace(old, "lmx_graph_prepare_actual_writes(g, scope, code, data, expression, width, @ writes, @ write_roots)")

required_check = r"""fn: lmx_graph_check_actual_writes (c.LmxGraph@: g; c.LmxGraphActualWrites@: writes) int
    c.Lmx@: data (cast: (c.Lmx@) writes\data)
    size_t: width lmx_graph_formal_width(g, data)
    size_t: slot 0U
    while: slot < width
        if: writes\supplied[slot] = 0 && lmx_graph_formal_required(g, data, slot) != 0
            return: 5
        ---
        slot := slot + 1U
    ---
    return: 0
end: lmx_graph_check_actual_writes

"""
body = edit(body, "sub: lmx_graph_dispose_actual_writes (", required_check + "sub: lmx_graph_dispose_actual_writes (")
body = edit(body, r"""    if: status = 0
        count := lmx_graph_collect_actual_values(@ writes, values, bindings)
        status := lmx_graph_invoke_values(g, code, values, count, bindings, out)""", r"""    if: status = 0 && writes\values != 0
        status := lmx_graph_check_actual_writes(g, @ writes)
        if: status = 0
            count := lmx_graph_collect_actual_values(@ writes, values, bindings)
        ---
    ---
    if: status = 0
        status := lmx_graph_invoke_values(g, code, values, count, bindings, out)""")
body = edit(body, r"""    if: status = 0
        supplied_count := lmx_graph_collect_actual_values(@ writes, values, bindings)
        status := lmx_graph_invoke_values(g, code, values, supplied_count, bindings, out)""", r"""    supplied_count := count
    if: status = 0 && writes\values != 0
        status := lmx_graph_check_actual_writes(g, @ writes)
        if: status = 0
            supplied_count := lmx_graph_collect_actual_values(@ writes, values, bindings)
        ---
    ---
    if: status = 0
        status := lmx_graph_invoke_values(g, code, values, supplied_count, bindings, out)""")
body = edit(body, r"""            if: writes\supplied[slot] = 0 && lmx_graph_formal_required(g, data, slot) != 0""", r"""            if: actuals\seen[slot] = 0 && (writes\values = 0 || writes\supplied[slot] = 0) && lmx_graph_formal_required(g, data, slot) != 0""")
body = edit(body, r"""        if: status = 0
            actuals\used := lmx_graph_collect_actual_values(@ writes, (cast: (c.LmxWalkValue@) actuals\values), (cast: (size_t@) actuals\bindings))
            status := lmx_graph_run_prepared""", r"""        if: status = 0 && writes\values != 0
            actuals\used := lmx_graph_collect_actual_values(@ writes, (cast: (c.LmxWalkValue@) actuals\values), (cast: (size_t@) actuals\bindings))
        ---
        if: status = 0
            status := lmx_graph_run_prepared""")

out = job / "overlay-required-actual-writes" / path
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(body, encoding="utf-8", newline="\n")

# Native fast calls may evaluate positional temporaries before invoking. A
# written assignment needs the selected DATA while evaluating those values.
tool_path = Path("tools/build.lm2")
tool = (job / "tree-shared-actual-writes" / tool_path).read_text(encoding="utf-8")
tool = edit(tool, "char@@: graph_run_names c.calloc(108U, sizeof(char@))", "char@@: graph_run_names c.calloc(109U, sizeof(char@))")
tool = edit(tool, 'graph_run_names[107] := "lmx_graph_eval_application_value"',
            'graph_run_names[107] := "lmx_graph_eval_application_value"\n    graph_run_names[108] := "lmx_graph_actuals_may_assign"')
tool = edit(tool, '"lmx_graph_run", graph_run_names, 108, 1)', '"lmx_graph_run", graph_run_names, 109, 1)')
out = job / "overlay-required-actual-writes" / tool_path
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(tool, encoding="utf-8", newline="\n")

emit_path = Path("src/l2src/l2_graph_tool.lm2")
emit = (job / "tree-shared-actual-writes" / emit_path).read_text(encoding="utf-8")
emit = edit(emit, "    if: want_result = 0 && c.lmx_expr_update_form(g, (cast: (@) application), 0) != 0",
            "    int: prepare_here c.lmx_graph_actuals_may_assign(g, actuals, 0)\n"
            "    if: want_result = 0 && (prepare_here != 0 || c.lmx_expr_update_form(g, (cast: (@) application), 0) != 0)")
emit = edit(emit, "if: want_result != 0 && lm_graph_head_proven_fn(g, scope, name) = 0",
            "if: want_result != 0 && (prepare_here != 0 || lm_graph_head_proven_fn(g, scope, name) = 0)")
(job / "overlay-required-actual-writes" / emit_path).write_text(emit, encoding="utf-8", newline="\n")
