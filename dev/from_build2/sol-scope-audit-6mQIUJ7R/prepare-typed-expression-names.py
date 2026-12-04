import hashlib
from pathlib import Path
import shutil


job = Path(__file__).resolve().parent
base = job / "tree-declaration-expression-release"
tree = job / "tree-typed-expression-names-v2"
runtime = "src/l2src/lmx_graph_run.lm2"
emitter = "src/l2src/l2_graph_tool.lm2"
sources = {path: (base / path).read_text(encoding="utf-8") for path in (runtime, emitter)}


def edit(path, fragment, replacement):
    if sources[path].count(fragment) != 1:
        raise ValueError(f"Expected one source fragment in {path}: {fragment[:85]}")
    sources[path] = sources[path].replace(fragment, replacement)


begin = sources[runtime].index("# A bare int name reads the current working value")
end = sources[runtime].index("# A value reader retains refusal status", begin)
edit(runtime, sources[runtime][begin:end], r"""# Read the binding once. A leaf's numeric representation belongs to its
# primitive type, and a written group keeps its existing demanded reading.
fn: lmx_graph_numeric_name (c.LmxGraph@: g; c.Lmx@: scope; char@: name; c.LmxWalkValue@: out) int
    c.LmxGraphWork@: row 0
    @: value void 0
    int: number 0
    int: status lmx_graph_input_take(g, name)
    if: status != 0
        return: status
    value := lmx_graph_resolve_binding_context(g, scope, name, @ row, 1, @ status)
    if: status != 0
        return: status
    if: row != 0
        status := lmx_graph_work_load(g, @ row)
        if: status != 0
            return: status
        value := row\cell
    ---
    if: value = 0
        return: 3
    if: c.lmx_graph_kind(g, value) = 10
        status := c.lmx_graph_leaf_walk_value(g, value, out)
        if: status != 0
            return: status
        if: out\present = 0
            return: 5
        if: out\kind = c.LMX_WALK_VALUE_NUMBER
            return: 0
        if: c.lmx_type_base(out\type) != c.LMX_TYPE_LMX
            return: 4
        status := lmx_graph_result_int(g, out, @ number)
    else:
        if: c.lmx_graph_kind(g, value) = 4
            status := lmx_graph_number_from_group(g, (cast: (c.Lmx@) value), @ number)
        else:
            if: row != 0
                if: lmx_graph_scalar_pool(g, value) != 0 || lmx_graph_own_kind(g, value) != 1
                    return: 4
                number := row\number
            else:
                status := c.lmx_graph_value_int(g, value, @ number)
            ---
        ---
    ---
    if: status != 0
        return: status
    return: c.lmx_expr_make_int(number, out)
end: lmx_graph_numeric_name

fn: lmx_graph_named_int (c.LmxGraph@: g; c.Lmx@: scope; char@: name; int@: out) int
    c.LmxWalkValue: value
    int: status lmx_graph_numeric_name(g, scope, name, @ value)
    if: status != 0
        return: status
    return: lmx_graph_result_int(g, @ value, out)
end: lmx_graph_named_int

""")

edit(runtime, "fn: lmx_graph_occurrence_leaf (c.LmxGraph@: g; c.Lmx@: scope; size_t@: tree; @@: place; int@: number) int",
     "fn: lmx_graph_occurrence_leaf (c.LmxGraph@: g; c.Lmx@: scope; size_t@: tree; @@: place; int@: number; c.LmxWalkValue@: numeric) int")
edit(runtime, r"""    c.LmxGraphFrame@: frame 0
    int: prior_reading 0
    int: status 0
    if: origin != 0
""", r"""    c.LmxGraphFrame@: frame 0
    @: raw void c.lmx_graph_get_in(g, (cast: (c.Lmx@) tree[3]), tree[1])
    char@: name 0
    int: temporary 0
    int: prior_reading 0
    int: status 0
    if: numeric != 0
        number := @ temporary
        if: tree[5U] = 0U
            name := c.lmx_graph_word_text(g, raw)
        ---
    ---
    if: origin != 0
""")
edit(runtime, """    if: tree[5U] != 0U
        status := lmx_graph_obtain_leaf(g, scope, c.lmx_graph_get_in(g, (cast: (c.Lmx@) tree[3]), tree[1]), place, number)
    else:
        if: place != 0
            @: raw void c.lmx_graph_get_in(g, (cast: (c.Lmx@) tree[3]), tree[1])
""", """    if: name != 0
        status := lmx_graph_numeric_name(g, scope, name, numeric)
    else:
        if: tree[5U] != 0U
            status := lmx_graph_obtain_leaf(g, scope, raw, place, number)
        else:
            if: place != 0
""")
begin = sources[runtime].index("            # Preserve a DATA group; an expression or place keeps its ordinary address reading.\n")
end = sources[runtime].index("    if: frame != 0\n", begin)
original = sources[runtime][begin:end]
inner = "\n".join("    " + line for line in original.rstrip("\n").split("\n"))
edit(runtime, original, inner + "\n    ---\n    if: status = 0 && numeric != 0 && name = 0\n        status := c.lmx_expr_make_int(temporary, numeric)\n    ---\n")
edit(runtime, r"lmx_graph_occurrence_leaf(g, (cast: (c.Lmx@) side\scope), tree, @ target, 0)",
     r"lmx_graph_occurrence_leaf(g, (cast: (c.Lmx@) side\scope), tree, @ target, 0, 0)")
edit(runtime, "lmx_graph_occurrence_leaf(g, scope, tree, place, number)",
     "lmx_graph_occurrence_leaf(g, scope, tree, place, number, 0)")
edit(runtime, """    size_t: i 1U
    int: number 0
    int: truth 0
""", """    size_t: i 1U
    int: truth 0
""")
edit(runtime, """    if: tn[0] = 0U
        status := lmx_graph_occurrence_leaf(g, scope, tn, 0, @ number)
        if: status != 0
            return: status
        return: c.lmx_expr_make_int(number, out)
""", """    if: tn[0] = 0U
        return: lmx_graph_occurrence_leaf(g, scope, tn, 0, 0, out)
""")

entry = "fn: lmx_graph_eval_tree ("
edit(runtime, entry, r"""# An original integer literal without a suffix can adopt its neighbour's type.
fn: lmx_graph_contextualize_operand (c.LmxGraph@: g; size_t@: operand; c.LmxWalkValue@: typed; c.LmxWalkValue@: candidate) int
    @: raw void 0
    if: operand = 0 || operand[0] != 0U || operand[5U] != 0U || c.lmx_walk_value_numeric(typed) != c.LMX_WALK_OK || c.lmx_type_base(typed\type) = c.LMX_TYPE_INT
        return: 0
    if: candidate\kind != c.LMX_WALK_VALUE_NUMBER || c.lmx_type_base(candidate\type) != c.LMX_TYPE_INT || candidate\number < 0
        return: 0
    raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) operand[3U]), operand[1U])
    if: c.lmx_graph_kind(g, raw) = 1 && c.lmx_graph_name_of(g, raw) = 0
        if: c.lmx_walk_value_lit(candidate, (cast: (ullong) candidate\number), 0, 0) != c.LMX_WALK_OK
            return: 4
    ---
    return: 0
end: lmx_graph_contextualize_operand

""" + entry)
edit(runtime, """        status := c.lmx_expr_apply(word, @ acc, @ next, @ acc)
""", """        status := lmx_graph_contextualize_operand(g, (cast: (size_t@) tn[4U + i]), @ acc, @ next)
        if: status = 0 && i = 1U
            status := lmx_graph_contextualize_operand(g, (cast: (size_t@) tn[4U]), @ next, @ acc)
        ---
        if: status != 0
            return: status
        status := c.lmx_expr_apply(word, @ acc, @ next, @ acc)
""")

edit(runtime, r"""                        status := lmx_graph_eval_number(g, scope, raw, @ number)
                        if: status != 0
                            return: status
                        value := c.lmx_graph_int(g, number)
""", r"""                        word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, expression, 1U))
                        if: c.lmx_expr_is_chain(g, raw) != 0 && word != state\w_eq
                            status := lmx_graph_eval_chain_value(g, scope, expression, @ result)
                            if: status != 0
                                return: status
                            if: result\kind != c.LMX_WALK_VALUE_NUMBER || c.lmx_type_base(result\type) != c.LMX_TYPE_INT
                                return: lmx_graph_result_cell(g, @ result, out)
                            ---
                            number := result\number
                        else:
                            status := lmx_graph_eval_number(g, scope, raw, @ number)
                            if: status != 0
                                return: status
                        ---
                        value := c.lmx_graph_int(g, number)
""")

edit(emitter, r"""        if: count = 2U && word = state\w_deref
            return: lm_graph_emit_evaluated_operand(g, f, scope, holder, index, temps, leave_failure, temp)
        status := lm_graph_emit_number(g, f, scope, holder, index, temps, decl_names, decl_slots, decl_n, @ number)
        if: status != 0
            return: status
        value := temps[0]
        temps[0] := temps[0] + 1
""", r"""        if: count = 2U && word = state\w_deref
            return: lm_graph_emit_evaluated_operand(g, f, scope, holder, index, temps, leave_failure, temp)
        if: c.lmx_expr_is_chain(g, raw) != 0
            return: lm_graph_emit_evaluated_operand(g, f, scope, holder, index, temps, leave_failure, temp)
        status := lm_graph_emit_number(g, f, scope, holder, index, temps, decl_names, decl_slots, decl_n, @ number)
        if: status != 0
            return: status
        value := temps[0]
        temps[0] := temps[0] + 1
""")

edit(emitter, "lm_graph_emit_chain(g, f, scope, expression, temps, decl_names, decl_slots, decl_n, temp)",
     "lm_graph_emit_chain(g, f, scope, holder, index, expression, temps, decl_names, decl_slots, decl_n, temp)")
chain = "fn: lm_graph_emit_chain (c.LmxGraph@: g; c.FILE@: f; c.Lmx@: scope; c.Lmx@: chain;"
edit(emitter, chain, r"""# A tree of immediate int literals can use the native int emitter.
# Bindings and other computed operands use the common runtime operator reader.
fn: lm_graph_literal_int_tree (c.LmxGraph@: g; size_t@: operand) int
    @: raw void 0
    size_t: i 0U
    if: operand[0] = 0U && operand[5U] = 0U
        raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) operand[3U]), operand[1U])
        return: (cast: (int) (c.lmx_graph_kind(g, raw) = 1 && c.lmx_graph_name_of(g, raw) = 0))
    if: operand[0] != 1U || operand[3U] = 4U
        return: 0
    while: i < operand[2U]
        if: lm_graph_literal_int_tree(g, (cast: (size_t@) operand[4U + i])) = 0
            return: 0
        ---
        i := i + 1U
    ---
    return: 1
end: lm_graph_literal_int_tree

fn: lm_graph_emit_chain (c.LmxGraph@: g; c.FILE@: f; c.Lmx@: scope; c.Lmx@: holder; size_t: index; c.Lmx@: chain;""")
edit(emitter, """    status := lm_graph_emit_tree(g, f, scope, tree, temps, decl_names, decl_slots, decl_n, temp)
    c.lmx_expr_free(tree)
    return: status

fn: lm_graph_emit_expr (""", """    if: lm_graph_literal_int_tree(g, tree) = 0
        c.lmx_expr_free(tree)
        return: lm_graph_emit_runtime_expr(g, f, scope, holder, index, index + 1U, temps, temp)
    ---
    status := lm_graph_emit_tree(g, f, scope, tree, temps, decl_names, decl_slots, decl_n, temp)
    c.lmx_expr_free(tree)
    return: status
end: lm_graph_emit_chain

fn: lm_graph_emit_expr (""")

shutil.copytree(base, tree)
manifest = tree / "inputs.sha256"
contents = manifest.read_text(encoding="utf-8")
for path, result in sources.items():
    before = hashlib.sha256((base / path).read_bytes()).hexdigest()
    old = f"{before}  {path}\n"
    if contents.count(old) != 1:
        raise ValueError(f"Expected one matching input row: {path}")
    (tree / path).write_text(result, encoding="utf-8", newline="\n")
    after = hashlib.sha256((tree / path).read_bytes()).hexdigest()
    contents = contents.replace(old, f"{after}  {path}\n")
manifest.write_text(contents, encoding="utf-8", newline="\n")
