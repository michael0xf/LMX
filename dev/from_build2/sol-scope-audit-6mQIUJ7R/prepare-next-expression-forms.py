"""Wire the conditional's written and receiver forms to one lazy selection."""

from pathlib import Path

job = Path(__file__).resolve().parent
base = job / "tree-next-expression-forms-source" / "src/l2src"
sonnet = job.parent / "sol-ternary-builder-sonnet/work"
overlay = job / "overlay-next-expression-forms" / "src/l2src"
overlay.mkdir(parents=True, exist_ok=True)


def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one match for {old!r}")
    return text.replace(old, new)


def write(name, text):
    (overlay / name).write_text(text, encoding="utf-8", newline="\n")


name = "l2_graph_build.lm2"
builder = (base / name).read_text(encoding="utf-8")
draft = next(sonnet.rglob(name)).read_text(encoding="utf-8")
fn = "fn: lm_graph_build_expression "
helpers = draft[draft.index("# The one prepared representation"):draft.index(fn)]
helpers = replace(
    helpers,
    "c.LmP0Field@: question; c.LmP0Field@@: cursor; int@: boundary; int: described; @@: out) int",
    "c.LmP0Field@: question; c.LmP0Field@@: cursor; int: priority; int@: boundary; int: described; @@: out) int",
)
helpers = replace(helpers, "cursor, 10, boundary, described, @ no", "cursor, priority, boundary, described, @ no")
helpers = helpers.replace("the conditional's own level (10)", "the conditional's own priority")
builder = replace(builder, "# boundary is 1 for a P0 separator and 2 for a closed short frame on a new line.\n",
                  helpers + "# boundary is 1 for a P0 separator and 2 for a closed short frame on a new line.\n")
check = draft[draft.index("        # The conditional binds weaker"):draft.index("        # The occurrence step is a structural unit")]
check = replace(
    check,
    """            if: least > 10
                break
            status := lm_graph_build_conditional(g, scope, left, item, cursor, boundary, described, @ left)
""",
    """            char@: choice c.lmx_graph_intern("?:", 2U)
            c.lmx_expr_row(choice, @ priority, @ infix, @ unary, @ lazy, @ argument)
            if: priority < least
                break
            status := lm_graph_build_conditional(g, scope, left, item, cursor, priority, boundary, described, @ left)
""",
)
check = check.replace(" (20) and stronger than the assignments (a compound's right side is read\n        # at 1): level 10. Inside an operand of a stronger operator it stays unread for the caller.", " and stronger than assignments.\n        # Its binding level is read from the common table.")
builder = replace(builder, "        # The occurrence step is a structural unit", check + "        # The occurrence step is a structural unit")
builder = replace(
    builder, "        # A prefix operator applied in the compact form",
    """        # The exact receiver spells the same operation and supplies its three raw operands.
        if: head = c.lmx_graph_intern("?:", 2U)
            @: arguments void 0
            status := lm_graph_build_sequence(g, 0, scope, lm_graph_p0_body(frame), 0, 0, (cast: (c.LmP0Trailer@) frame\\trailer), described, 0, @ arguments)
            if: status != 0
                return: status
            if: c.lmx_graph_count((cast: (c.Lmx@) arguments)) != 3U
                return: lm_graph_choice_refused(nd, "expected a condition and two branches")
            @: condition void c.lmx_graph_get_in(g, (cast: (c.Lmx@) arguments), 0U)
            @: yes void c.lmx_graph_get_in(g, (cast: (c.Lmx@) arguments), 1U)
            @: no void c.lmx_graph_get_in(g, (cast: (c.Lmx@) arguments), 2U)
            if: condition = 0 || yes = 0 || no = 0
                return: lm_graph_choice_refused(nd, "expected a condition and two branches")
            return: lm_graph_build_choice(g, condition, yes, no, out)
        ---
        # A prefix operator applied in the compact form""",
)
write(name, builder)

name = "lmx_graph.lm2"
graph = (base / name).read_text(encoding="utf-8")
graph = replace(
    graph, """    if: word = state\\w_or
        priority[0] := 20""",
    """    if: word = lmx_graph_intern("?:", 2U)
        priority[0] := 10
        infix[0] := 1
        lazy[0] := 2
        return: 1
    if: word = state\\w_or
        priority[0] := 20""",
)
graph = replace(
    graph,
    """        if: word = lmx_graph_intern("**", 2U)
            upper := (cast: (llong) priority)""",
    """        if: word = lmx_graph_intern("**", 2U) || word = lmx_graph_intern("?:", 2U)
            upper := (cast: (llong) priority)""",
)
graph = replace(graph, "# The builtin row of word:", """# One conditional value is the full value of the selected raw branch.
fn: lmx_expr_conditional_form (c.LmxGraph@: g; @: raw) int
    if: c.lmx_graph_kind(g, raw) != 4 || c.lmx_graph_name_of(g, raw) != 0
        return: 0
    c.Lmx@: choice (cast: (c.Lmx@) raw)
    if: c.lmx_graph_count(choice) != 3U
        return: 0
    char@: operator c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, choice, 1U))
    return: (cast: (int) (operator = c.lmx_graph_intern("?:", 2U)))
end: lmx_expr_conditional_form

# The builtin row of word:""")
write(name, graph)

name = "lmx_graph_run.lm2"
runtime = (base / name).read_text(encoding="utf-8")
runtime = replace(
    runtime,
    """    if: g = 0 || out = 0
        return: 4
    status := lmx_graph_mixed_region(g, scope, raw, out, @ grouped)""",
    """    if: g = 0 || out = 0
        return: 4
    if: c.lmx_expr_conditional_form(g, raw) != 0
        return: lmx_graph_eval_chain_value(g, scope, (cast: (c.Lmx@) raw), out)
    status := lmx_graph_mixed_region(g, scope, raw, out, @ grouped)""",
)
runtime = replace(
    runtime,
    """    raw := value
    int: grouped 0
    if: lmx_graph_composition_field(g, raw) = 1""",
    """    raw := value
    int: grouped 0
    if: c.lmx_expr_conditional_form(g, raw) != 0
        status := lmx_graph_eval_chain_value(g, scope, (cast: (c.Lmx@) raw), @ result)
        if: status != 0
            return: status
        return: lmx_graph_result_cell(g, @ result, out)
    if: lmx_graph_composition_field(g, raw) = 1""",
)
runtime = replace(
    runtime, "fn: lmx_graph_eval_tree ",
    """# The right occurrence supplies one group of two branches. Consume only
# the chosen field with the lexical context of the original occurrence.
fn: lmx_graph_eval_choice (c.LmxGraph@: g; c.Lmx@: scope; size_t@: right; int: truth; c.LmxWalkValue@: out) int
    c.LmxActivation@: active (cast: (c.LmxActivation@) g\\arena\\activation)
    c.LmxGraphFrame@: frame 0
    c.Lmx@: holder 0
    c.Lmx@: origin 0
    @: raw void 0
    int: previous 0
    int: status 0
    if: right = 0 || right[0] != 0U || right[5U] != 0U
        return: 2
    raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) right[3]), right[1U])
    if: c.lmx_graph_kind(g, raw) != 4
        return: 2
    holder := (cast: (c.Lmx@) raw)
    if: c.lmx_graph_count(holder) != 2U || c.lmx_graph_separator_after(g, holder, 0U) = 0
        return: 2
    raw := c.lmx_graph_get_in(g, holder, (cast: (size_t) (truth = 0)))
    if: raw = 0
        return: 2
    origin := (cast: (c.Lmx@) right[4U])
    if: origin != 0
        scope := origin
        if: active != 0 && active\\frame != 0
            frame := (cast: (c.LmxGraphFrame@) active\\frame)
            previous := frame\\reading_link_fields
            frame\\reading_link_fields := 1
        ---
    ---
    status := lmx_graph_eval_record(g, scope, raw, out)
    if: frame != 0
        frame\\reading_link_fields := previous
    return: status
end: lmx_graph_eval_choice

fn: lmx_graph_eval_tree """,
)
runtime = replace(
    runtime,
    """    if: tn[3] = 2U
        status := c.lmx_expr_truth(@ acc, @ truth)""",
    """    if: tn[3] = 4U
        status := c.lmx_expr_truth(@ acc, @ truth)
        if: status != 0
            return: status
        return: lmx_graph_eval_choice(g, scope, (cast: (size_t@) tn[5U]), truth, out)
    if: tn[3] = 2U
        status := c.lmx_expr_truth(@ acc, @ truth)""",
)
runtime = replace(
    runtime,
    """    return: c.lmx_expr_int_of(@ value, out)

# Consume the nested expression itself.""",
    """    return: lmx_graph_result_int(g, @ value, out)

# Consume the nested expression itself.""",
)
runtime = replace(
    runtime,
    """    return: c.lmx_expr_is_chain(g, raw)
end: lmx_graph_primitive_operator""",
    """    if: c.lmx_expr_conditional_form(g, raw) != 0
        return: 0
    return: c.lmx_expr_is_chain(g, raw)
end: lmx_graph_primitive_operator""",
)
write(name, runtime)

name = "l2_graph_tool.lm2"
emitter = (base / name).read_text(encoding="utf-8")
emitter = replace(
    emitter,
    """    if: tn[3] = 2U
        finish := temps[0]""",
    """    if: tn[3] = 4U
        size_t@: raw (cast: (size_t@) tn[5U])
        c.Lmx@: branches 0
        int: otherwise temps[0]
        if: raw = 0 || raw[0] != 0U
            return: 2
        branches := (cast: (c.Lmx@) c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw[3U]), raw[1U]))
        if: c.lmx_graph_count(branches) != 2U || c.lmx_graph_separator_after(g, branches, 0U) = 0
            return: 2
        finish := otherwise + 1
        temps[0] := finish + 1
        c.fprintf(f, "        if: l2_t%d = 0\\n            goto: l2_label%d\\n", left, otherwise)
        status := lm_graph_emit_number(g, f, scope, branches, 0U, temps, decl_names, decl_slots, decl_n, @ right)
        if: status != 0
            return: status
        c.fprintf(f, "        l2_t%d: l2_t%d\\n        goto: l2_label%d\\n        l2_label%d:\\n", left, right, finish, otherwise)
        status := lm_graph_emit_number(g, f, scope, branches, 1U, temps, decl_names, decl_slots, decl_n, @ right)
        if: status != 0
            return: status
        c.fprintf(f, "        l2_t%d: l2_t%d\\n        l2_label%d:\\n", left, right, finish)
        temp[0] := left
        return: 0
    ---
    if: tn[3] = 2U
        finish := temps[0]""",
)
emitter = replace(
    emitter,
    """    if: type_form = 2 || type_form = 4 || (kind = 4 && c.lmx_graph_name_of(g, raw) = state\\w_nil)""",
    """    if: type_form = 2 || type_form = 4 || c.lmx_expr_conditional_form(g, raw) != 0 || (kind = 4 && c.lmx_graph_name_of(g, raw) = state\\w_nil)""",
)
write(name, emitter)

name = "../../tools/build.lm2"
recipe = (base / name).read_text(encoding="utf-8")
recipe = replace(recipe, "graph_names c.calloc(169U, sizeof(char@))", "graph_names c.calloc(170U, sizeof(char@))")
recipe = replace(recipe, '    graph_names[168] := "lmx_expr_update_form"',
                 '    graph_names[168] := "lmx_expr_update_form"\n    graph_names[169] := "lmx_expr_conditional_form"')
recipe = replace(recipe, '"lmx_graph", graph_names, 169, 1)', '"lmx_graph", graph_names, 170, 1)')
recipe_output = job / "overlay-next-expression-forms/tools/build.lm2"
recipe_output.parent.mkdir(parents=True, exist_ok=True)
recipe_output.write_text(recipe, encoding="utf-8", newline="\n")
