"""Give the unary updates the same single-place write as compound assignments."""
from pathlib import Path

root = Path(__file__).resolve().parent
base = root / "tree-expression-common-operators"
out = root / "overlay-expression-update"


def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one occurrence of {old!r}")
    return text.replace(old, new)


def read(name):
    return (base / name).read_text(encoding="utf-8")


def write(name, data):
    target = out / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(data, encoding="utf-8", newline="\n")


name = "src/l2src/lmx_graph.lm2"
data = read(name)
data = replace(data, "# The builtin row of word:", """# The two forms of each unary update have the same arithmetic base.
# Suffix forms return the value captured before the write.
fn: lmx_expr_update_base (char@: word; int@: suffix) char@
    c.LmxGraphState@: state lmx_graph_state()
    if: state = 0
        return: 0
    if: suffix != 0
        suffix[0] := 0
    if: word = lmx_graph_intern("++var", 5U)
        return: state\\w_plus
    if: word = lmx_graph_intern("--var", 5U)
        return: state\\w_minus
    if: word = lmx_graph_intern("var++", 5U)
        if: suffix != 0
            suffix[0] := 1
        return: state\\w_plus
    if: word = lmx_graph_intern("var--", 5U)
        if: suffix != 0
            suffix[0] := 1
        return: state\\w_minus
    return: 0
end: lmx_expr_update_base

fn: lmx_expr_update_form (c.LmxGraph@: g; @: raw; int@: suffix) char@
    c.Lmx@: form (cast: (c.Lmx@) raw)
    if: lmx_graph_kind(g, raw) != 4 || lmx_graph_count(form) != 1U
        return: 0
    return: lmx_expr_update_base(lmx_graph_name_of(g, raw), suffix)
end: lmx_expr_update_form

# The builtin row of word:""")
write(name, data)

name = "src/l2src/lmx_graph_run.lm2"
data = read(name)
data = replace(data,
               "fn: lmx_graph_compound_write (c.LmxGraph@: g; c.Lmx@: scope; char@: op; @: rhs; @: cell; c.LmxWalkPlace@: element; size_t: token; c.Lmx@: owner; size_t: slot; c.LmxWalkValue@: out) int",
               "fn: lmx_graph_update_write (c.LmxGraph@: g; c.Lmx@: scope; char@: op; @: rhs; int: suffix; @: cell; c.LmxWalkPlace@: element; size_t: token; c.Lmx@: owner; size_t: slot; c.LmxWalkValue@: out) int")
data = replace(data,
               """    status := lmx_graph_eval_record(g, scope, rhs, @ supplied)
    if: status != 0
        return: status
    status := c.lmx_expr_apply(op, @ old, @ supplied, @ result)""",
               """    if: suffix != 0 && out != 0 && c.lmx_walk_scalar_snapshot(g\\arena, @ old) != c.LMX_WALK_OK
        return: 4
    if: rhs = 0
        status := c.lmx_expr_make_int(1, @ supplied)
    else:
        status := lmx_graph_eval_record(g, scope, rhs, @ supplied)
    ---
    if: status != 0
        return: status
    status := c.lmx_expr_apply(op, @ old, @ supplied, @ result)""")
data = replace(data,
               """    if: status = 0 && out != 0
        c.memcpy((cast: (@) out), (cast: (const: @) (@ result)), c.sizeof(c.LmxWalkValue))
    return: status
end: lmx_graph_compound_write""",
               """    if: status = 0 && out != 0
        c.LmxWalkValue@: captured @ result
        if: suffix != 0
            captured := @ old
        c.memcpy((cast: (@) out), (cast: (const: @) captured), c.sizeof(c.LmxWalkValue))
    return: status
end: lmx_graph_update_write""")
data = replace(data,
               """fn: lmx_graph_eval_compound (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: expression; char@: op; int: mode; c.LmxWalkValue@: out) int
    @: left void lmx_graph_ungroup(g, c.lmx_graph_get_in(g, expression, 1U))
    @: rhs void c.lmx_graph_get_in(g, expression, 2U)
    char@: name c.lmx_graph_word_text(g, left)""",
               """fn: lmx_graph_eval_update (c.LmxGraph@: g; c.Lmx@: scope; @: place; @: rhs; char@: op; int: suffix; int: mode; c.LmxWalkValue@: out) int
    @: left void lmx_graph_ungroup(g, place)
    char@: name c.lmx_graph_word_text(g, left)""")
data = replace(data,
               """    status := lmx_graph_compound_write(g, scope, op, rhs, cell, element, token, owner, slot, out)
    c.lmx_execution_roots_restore(g\\arena, mark)
    return: status
end: lmx_graph_eval_compound""",
               """    status := lmx_graph_update_write(g, scope, op, rhs, suffix, cell, element, token, owner, slot, out)
    c.lmx_execution_roots_restore(g\\arena, mark)
    return: status
end: lmx_graph_eval_update

fn: lmx_graph_eval_compound (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: expression; char@: op; int: mode; c.LmxWalkValue@: out) int
    @: left void c.lmx_graph_get_in(g, expression, 1U)
    @: rhs void c.lmx_graph_get_in(g, expression, 2U)
    if: rhs = 0
        return: 2
    return: lmx_graph_eval_update(g, scope, left, rhs, op, 0, mode, out)
end: lmx_graph_eval_compound

fn: lmx_graph_eval_unary_update (c.LmxGraph@: g; c.Lmx@: scope; @: raw; char@: op; int: suffix; c.LmxWalkValue@: out) int
    @: place void c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)
    return: lmx_graph_eval_update(g, scope, place, 0, op, suffix, -1, out)
end: lmx_graph_eval_unary_update""")
data = replace(data,
               """    if: n < 2U || c.lmx_expr_is_chain(g, raw) != 0 || c.lmx_graph_application_parts(g, raw, 0, 0, 0) != 0""",
               """    if: n < 2U || c.lmx_expr_is_chain(g, raw) != 0 || c.lmx_expr_update_form(g, raw, 0) != 0 || c.lmx_graph_application_parts(g, raw, 0, 0, 0) != 0""")
data = replace(data,
               """            # A language application still belongs to its existing receiver,
            # including a receiver this subset must explicitly refuse.""",
               """            if: c.lmx_expr_update_form(g, child, 0) != 0
                return: 1
            # A language application still belongs to its existing receiver,
            # including a receiver this subset must explicitly refuse.""")
data = replace(data,
               """    status := lmx_graph_application_head(g, scope, name, head, @ target, @ bound)
    if: status != 0
        return: status
    if: c.lmx_graph_fn_result(g, target) != 0""",
               """    status := lmx_graph_application_head(g, scope, name, head, @ target, @ bound)
    if: status = 3 && name != 0
        int: suffix 0
        char@: update c.lmx_expr_update_form(g, (cast: (@) application), @ suffix)
        if: update != 0
            c.LmxGraphWork@: selected 0
            c.LmxWalkValue@: held 0
            @: declared void 0
            int: answer 0
            @: written void lmx_graph_select_binding(g, scope, name, @ selected, @ held, @ declared, 0, @ answer)
            if: answer = 0 && written = 0 && selected = 0 && held = 0 && declared = 0
                c.LmxWalkValue@: output out
                if: want_result = 0
                    output := 0
                return: lmx_graph_eval_unary_update(g, scope, (cast: (@) application), update, suffix, output)
            ---
        ---
    ---
    if: status != 0
        return: status
    if: c.lmx_graph_fn_result(g, target) != 0""")
write(name, data)

name = "src/l2src/l2_graph_tool.lm2"
data = read(name)
data = replace(data,
               """    # A consumed value whose head is not an ordinary fn proven here (lm_graph_head_proven_fn) is read by the common""",
               """    if: want_result = 0 && c.lmx_expr_update_form(g, (cast: (@) application), 0) != 0
        c.fputs("        if: lmx_graph_eval_application_value(l2_g, lmx_call_code, ", f)
        status := lm_graph_emit_address(g, f, scope, application)
        c.fprintf(f, ", 0, 0) != 0\\n            %s\\n", leave_failure)
        return: status
    ---
    # A consumed value whose head is not an ordinary fn proven here (lm_graph_head_proven_fn) is read by the common""")
write(name, data)

name = "tools/build.lm2"
data = read(name)
data = replace(data, 'graph_names c.calloc(168U, sizeof(char@))', 'graph_names c.calloc(169U, sizeof(char@))')
data = replace(data, '    graph_names[167] := "lmx_graph_mark_separator"',
               '    graph_names[167] := "lmx_graph_mark_separator"\n    graph_names[168] := "lmx_expr_update_form"')
data = replace(data, '"lmx_graph", graph_names, 168, 1)', '"lmx_graph", graph_names, 169, 1)')
data = replace(data, 'graph_run_names c.calloc(107U, sizeof(char@))', 'graph_run_names c.calloc(108U, sizeof(char@))')
data = replace(data, '    graph_run_names[106] := "lmx_graph_compile_levels"',
               '    graph_run_names[106] := "lmx_graph_compile_levels"\n    graph_run_names[107] := "lmx_graph_eval_application_value"')
data = replace(data, '"lmx_graph_run", graph_run_names, 107, 1)', '"lmx_graph_run", graph_run_names, 108, 1)')
write(name, data)
