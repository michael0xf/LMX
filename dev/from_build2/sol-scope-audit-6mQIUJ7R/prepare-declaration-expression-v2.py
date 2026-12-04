import hashlib
from pathlib import Path
import shutil


job = Path(__file__).resolve().parent
base = job / "tree-declaration-expression"
tree = job / "tree-declaration-expression-v2"
runtime = "src/l2src/lmx_graph_run.lm2"
emitter = "src/l2src/l2_graph_tool.lm2"
sources = {path: (base / path).read_text(encoding="utf-8") for path in (runtime, emitter)}


def edit(path, fragment, replacement):
    if sources[path].count(fragment) != 1:
        raise ValueError(f"Expected one source fragment in {path}: {fragment[:80]}")
    sources[path] = sources[path].replace(fragment, replacement)


previous = sources[runtime].index("# A reached declaration uses the existing writer")
finish = sources[runtime].index("# A value consumer keeps an application's authoritative result record.", previous)
edit(runtime, sources[runtime][previous:finish], r"""# A one-argument primitive receiver checks the reached value by the leaf's
# ordinary admission. It does not install or replace a binding.
fn: lmx_graph_check_primitive_value (c.LmxGraph@: g; c.Lmx@: scope; char@: name; c.Lmx@: required; c.LmxWalkValue@: out) int
    c.Lmx@: description 0
    @: admitted void 0
    int: status lmx_graph_eval_record(g, scope, c.lmx_graph_word_of(g, name), out)
    if: status != 0
        return: status
    if: out\present = 0
        return: 5
    description := c.lmx_graph_value_description_in(g\arena, out)
    if: description != 0 && c.lmx_graph_leaf_canonical(description) = c.lmx_graph_leaf_canonical(required)
        return: 0
    status := c.lmx_graph_leaf_with_value(g, required, out, @ admitted)
    if: status != 0
        return: status
    return: c.lmx_graph_leaf_walk_value(g, admitted, out)
end: lmx_graph_check_primitive_value

# The value consumer identifies the written occurrence. The ordinary writer
# opens the local place once, and the value is read from the installed place.
fn: lmx_graph_declaration_value (c.LmxGraph@: g; c.Lmx@: scope; @: raw; c.Lmx@: holder; size_t: slot; c.LmxWalkValue@: out; int@: matched) int
    @: inner void raw
    c.Lmx@: description 0
    c.Lmx@: required 0
    char@: name 0
    size_t: size 0U
    int: status 0
    matched[0] := 0
    while: c.lmx_graph_kind(g, inner) = 4 && c.lmx_graph_name_of(g, inner) = 0 && c.lmx_graph_count((cast: (c.Lmx@) inner)) = 1U
        holder := (cast: (c.Lmx@) inner)
        slot := 0U
        inner := c.lmx_graph_get_in(g, holder, slot)
        if: inner = (cast: (@) holder)
            return: 0
    ---
    if: c.lmx_graph_record_class(g, inner) = c.LMX_TYPE_CTOR_DECLARATION
        c.Lmx@: declaration (cast: (c.Lmx@) inner)
        name := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, declaration, 0U))
        if: holder = 0
            holder := (cast: (c.Lmx@) declaration\parent)
            slot := 0U
            while: slot < c.lmx_graph_count(holder) && c.lmx_graph_get_in(g, holder, slot) != inner
                slot := slot + 1U
        ---
    else:
        if: c.lmx_graph_kind(g, inner) != 10 || c.lmx_graph_leaf_read(g, inner, @ description, @ size) != 0
            return: 0
        name := c.lmx_graph_name_of(g, inner)
        if: name = 0
            return: 0
        required := c.lmx_types_absent_of(description)
        if: required != 0 && c.lmx_graph_leaf_kind(required) = 1
            matched[0] := 1
            return: lmx_graph_check_primitive_value(g, scope, name, required, out)
        ---
        if: holder = 0 || c.lmx_graph_leaf_kind(description) != 1
            return: 0
    ---
    matched[0] := 1
    if: name = 0 || slot >= c.lmx_graph_count(holder) || c.lmx_graph_get_in(g, holder, slot) != inner
        return: 4
    status := lmx_graph_block_declaration(g, scope, holder, slot, inner, 0)
    if: status != 0
        return: status
    return: lmx_graph_eval_record(g, scope, c.lmx_graph_word_of(g, name), out)
end: lmx_graph_declaration_value

""")
edit(runtime, "lmx_graph_declaration_value(g, scope, raw, out, @ grouped)",
     "lmx_graph_declaration_value(g, scope, raw, 0, 0U, out, @ grouped)")
edit(runtime, "lmx_graph_declaration_value(g, scope, raw, @ result, @ grouped)",
     "lmx_graph_declaration_value(g, scope, raw, 0, 0U, @ result, @ grouped)")
edit(runtime, """    if: out = 0
        return: 2
    raw := value
    int: grouped 0
    if: c.lmx_expr_conditional_form(g, raw) != 0
""", """    if: out = 0
        return: 2
    int: grouped 0
    status := lmx_graph_declaration_value(g, scope, raw, 0, 0U, @ result, @ grouped)
    if: status != 0
        return: status
    if: grouped != 0
        return: lmx_graph_result_cell(g, @ result, out)
    ---
    raw := value
    if: c.lmx_expr_conditional_form(g, raw) != 0
""")
edit(runtime, """            status := lmx_graph_eval_number(g, scope, c.lmx_graph_get_in(g, (cast: (c.Lmx@) tree[3]), tree[1]), number)
""", """            status := lmx_graph_eval(g, scope, (cast: (c.Lmx@) tree[3]), tree[1], tree[1] + 1U, number)
""")
edit(runtime, """    return: lmx_graph_eval_number(g, scope, c.lmx_graph_get_in(g, expr, from), out)
""", """    @: raw void c.lmx_graph_get_in(g, expr, from)
    c.LmxWalkValue: value
    int: matched 0
    int: status lmx_graph_declaration_value(g, scope, raw, expr, from, @ value, @ matched)
    if: status != 0
        return: status
    if: matched != 0
        return: lmx_graph_result_int(g, @ value, out)
    ---
    return: lmx_graph_eval_number(g, scope, raw, out)
""")
edit(runtime, """        status := lmx_graph_read_received_value(g, code, c.lmx_graph_get_in(g, statement, 2U), 0, @ value)
        if: status != 0
            return: status
        if: name != 0 && mode = 0
            status := lmx_graph_place_store_scalar(g, code, token, value)
""", """        c.LmxWalkValue: declaration_value
        int: declared_rhs 0
        status := lmx_graph_declaration_value(g, code, c.lmx_graph_get_in(g, statement, 2U), statement, 2U, @ declaration_value, @ declared_rhs)
        if: status = 0
            if: declared_rhs != 0
                status := lmx_graph_result_cell(g, @ declaration_value, @ value)
            else:
                status := lmx_graph_read_received_value(g, code, c.lmx_graph_get_in(g, statement, 2U), 0, @ value)
            ---
        ---
        if: status != 0
            return: status
        if: name != 0 && mode = 0
            status := lmx_graph_place_store_scalar(g, code, token, value)
""")

number_entry = "fn: lm_graph_emit_number ("
edit(emitter, number_entry, r"""# A declaration at an explicitly consumed value position keeps its occurrence.
fn: lm_graph_declaring_operand (c.LmxGraph@: g; @: raw) int
    @: inner void raw
    @: child void 0
    while: c.lmx_graph_kind(g, inner) = 4 && c.lmx_graph_name_of(g, inner) = 0 && c.lmx_graph_count((cast: (c.Lmx@) inner)) = 1U
        child := c.lmx_graph_get_in(g, (cast: (c.Lmx@) inner), 0U)
        if: child = inner
            return: 0
        inner := child
    ---
    if: c.lmx_graph_record_class(g, inner) = c.LMX_TYPE_CTOR_DECLARATION
        return: 1
    return: (cast: (int) (c.lmx_graph_kind(g, inner) = 10 && c.lmx_graph_name_of(g, inner) != 0))
end: lm_graph_declaring_operand

fn: lm_graph_emit_runtime_expr (c.LmxGraph@: g; c.FILE@: f; c.Lmx@: scope; c.Lmx@: expr; size_t: from; size_t: to; int@: temps; int@: temp) int
    c.LmxGraphEmitScratch: leave_storage
    char@: leave_failure (cast: (char@) leave_storage\failure)
    int: id temps[0]
    lm_graph_emit_leave_text(leave_failure, temps[1], 1)
    temps[0] := id + 1
    c.fprintf(f, "        int: l2_t%d 0\n        if: lmx_graph_eval(l2_g, lmx_call_code, ", id)
    int: status lm_graph_emit_address(g, f, scope, expr)
    c.fprintf(f, ", %zuU, %zuU, @ l2_t%d) != 0\n            %s\n", from, to, id, leave_failure)
    temp[0] := id
    return: status
end: lm_graph_emit_runtime_expr

""" + number_entry)
edit(emitter, """    if: kind = 1
        left := temps[0]
""", """    if: lm_graph_declaring_operand(g, raw) != 0
        return: lm_graph_emit_runtime_expr(g, f, scope, holder, index, index + 1U, temps, temp)
    if: kind = 1
        left := temps[0]
""")
edit(emitter, r"""    if: to != from + 1U
        c.LmxGraphEmitScratch: leave_storage
        char@: leave_failure (cast: (char@) leave_storage\failure)
        int: id temps[0]
        lm_graph_emit_leave_text(leave_failure, temps[1], 1)
        temps[0] := id + 1
        c.fprintf(f, "        int: l2_t%d 0\n        if: lmx_graph_eval(l2_g, lmx_call_code, ", id)
        int: status lm_graph_emit_address(g, f, root, expr)
        c.fprintf(f, ", %zuU, %zuU, @ l2_t%d) != 0\n            %s\n", from, to, id, leave_failure)
        temp[0] := id
        return: status
""", """    if: to != from + 1U
        return: lm_graph_emit_runtime_expr(g, f, root, expr, from, to, temps, temp)
""")
edit(emitter, """    if: c.lmx_expr_compound_base(c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, statement, 0U))) != 0
        c.fputs("        if: lmx_graph_eval_assignment(l2_g, lmx_call_code, ", f)
""", """    if: c.lmx_expr_compound_base(c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, statement, 0U))) != 0 || lm_graph_declaring_operand(g, c.lmx_graph_get_in(g, statement, 2U)) != 0
        c.fputs("        if: lmx_graph_eval_assignment(l2_g, lmx_call_code, ", f)
""")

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
