import hashlib
from pathlib import Path
import shutil


job = Path(__file__).resolve().parent
base = job / "tree-typed-expression-names-v2"
tree = job / "tree-typed-expression-operands"
runtime = "src/l2src/lmx_graph_run.lm2"
operators = "src/l2src/lmx_graph.lm2"
sources = {path: (base / path).read_text(encoding="utf-8") for path in (runtime, operators)}


def edit(path, fragment, replacement):
    if sources[path].count(fragment) != 1:
        raise ValueError(f"Expected one source fragment in {path}: {fragment[:85]}")
    sources[path] = sources[path].replace(fragment, replacement)


marker = "# Each leaf keeps the lexical scope of the link that supplied it."
edit(runtime, marker, r"""# A numeric consumer retains the reached operand's type. Declaration
# operands still receive the source slot, so their writer sees the same place.
fn: lmx_graph_operator_value (c.LmxGraph@: g; c.Lmx@: scope; c.Lmx@: holder; size_t: slot; c.LmxWalkValue@: out) int
    @: written void c.lmx_graph_get_in(g, holder, slot)
    @: raw void lmx_graph_ungroup(g, written)
    char@: name c.lmx_graph_word_text(g, raw)
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    char@: middle 0
    int: kind c.lmx_graph_kind(g, raw)
    int: number 0
    int: matched 0
    int: ty 0
    int: status lmx_graph_declaration_value(g, scope, written, holder, slot, out, @ matched)
    if: status != 0 || matched != 0
        return: status
    if: name != 0
        return: lmx_graph_numeric_name(g, scope, name, out)
    if: kind = 4 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 3U
        middle := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 1U))
    ---
    if: c.lmx_expr_is_chain(g, raw) != 0 && middle != state\w_eq
        return: lmx_graph_eval_chain_value(g, scope, (cast: (c.Lmx@) raw), out)
    if: middle = state\w_index || middle = state\w_deref || c.lmx_graph_application_parts(g, raw, 0, 0, 0) != 0 || kind = 10 || (kind = 0 && lmx_graph_scalar_pool(g, raw) != 0)
        status := lmx_graph_eval_record(g, scope, raw, out)
        if: status != 0
            return: status
        if: out\kind = c.LMX_WALK_VALUE_FOREIGN && out\scalar_abi != 0
            ty := c.lmx_graph_scalar_type((cast: (const: c.LmxScalarABI@) out\scalar_abi))
            if: ty != c.LMX_TYPE_NONE && ty != c.LMX_TYPE_FOREIGN
                return: lmx_graph_result_receive_as(g, ty, (cast: (@) out\scalar_abi), out)
        ---
        if: c.lmx_walk_value_numeric(out) = c.LMX_WALK_OK
            return: 0
        status := lmx_graph_result_int(g, out, @ number)
    else:
        status := lmx_graph_eval_number(g, scope, written, @ number)
    ---
    if: status != 0
        return: status
    return: c.lmx_expr_make_int(number, out)
end: lmx_graph_operator_value

""" + marker)
edit(runtime, r"""    char@: name 0
    int: temporary 0
    int: prior_reading 0
    int: status 0
    if: numeric != 0
        number := @ temporary
        if: tree[5U] = 0U
            name := c.lmx_graph_word_text(g, raw)
        ---
    ---
""", r"""    int: temporary 0
    int: prior_reading 0
    int: status 0
    if: numeric != 0
        number := @ temporary
""")
edit(runtime, """    if: name != 0
        status := lmx_graph_numeric_name(g, scope, name, numeric)
    else:
        if: tree[5U] != 0U
""", """    if: tree[5U] = 0U && numeric != 0
        status := lmx_graph_operator_value(g, scope, (cast: (c.Lmx@) tree[3]), tree[1], numeric)
    else:
        if: tree[5U] != 0U
""")
edit(runtime, "if: status = 0 && numeric != 0 && name = 0", "if: status = 0 && numeric != 0 && tree[5U] != 0U")
edit(runtime, "raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) operand[3U]), operand[1U])\n    if: c.lmx_graph_kind(g, raw) = 1",
     "raw := lmx_graph_ungroup(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) operand[3U]), operand[1U]))\n    if: c.lmx_graph_kind(g, raw) = 1")

edit(runtime, r"""    if: tn[3] = 2U
        status := c.lmx_expr_truth(@ acc, @ truth)
        if: status != 0
            return: status
""", r"""    if: tn[3] = 2U
        if: c.lmx_walk_value_truth(@ acc, @ truth) != c.LMX_WALK_OK
            return: 4
""")
edit(runtime, r"""            status := c.lmx_expr_truth(@ next, @ truth)
            if: status != 0
                return: status
""", r"""            if: c.lmx_walk_value_truth(@ next, @ truth) != c.LMX_WALK_OK
                return: 4
""")

before_comparison = """    status := lmx_expr_int_of(left, @ a)
    if: status != 0
        return: status
    status := lmx_expr_int_of(right, @ b)
    if: status != 0
        return: status
    status := lmx_expr_apply_int(word, a, b, @ r)
    if: status != 0
        return: status
    return: lmx_expr_make_int(r, out)
"""
after_comparison = r"""    if: lmx_expr_int_of(left, @ a) = 0 && lmx_expr_int_of(right, @ b) = 0
        status := lmx_expr_apply_int(word, a, b, @ r)
        if: status != 0
            return: status
        return: lmx_expr_make_int(r, out)
    ---
    if: c.lmx_walk_value_numeric(left) != c.LMX_WALK_OK || c.lmx_walk_value_numeric(right) != c.LMX_WALK_OK
        return: 4
    opcode := c.LMX_WALK_OP_LT
    if: word = state\w_eq || word = state\w_ne
        opcode := c.LMX_WALK_OP_EQ
    ---
    if: word = state\w_gt || word = state\w_le
        status := c.lmx_walk_value_bin(opcode, right, left, @ result)
    else:
        status := c.lmx_walk_value_bin(opcode, left, right, @ result)
    ---
    if: status != c.LMX_WALK_OK
        return: 4
    r := result\number
    if: word = state\w_ne || word = state\w_ge || word = state\w_le
        r := (cast: (int) (r = 0))
    ---
    return: lmx_expr_make_int(r, out)
"""
edit(operators, before_comparison, after_comparison)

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
