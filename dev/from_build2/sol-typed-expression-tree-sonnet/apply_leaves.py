"""SOL-SONNET-TYPED-EXPRESSION-LEAVES-20261203-04: typed operands in lmx_graph_eval_tree (draft).

Copies lmx_graph_run.lm2 of tree-next-forms-graph-retry into work/ (beside this script), edits the copy and writes
leaves.patch with paths relative to that tree. The tree is only read. In the L2 text `~` stands for the backslash.

    python -I -B apply_leaves.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-typed-expression-tree-sonnet"
TREE = ROOT / "build2/sol-scope-audit-6mQIUJ7R/tree-next-forms-graph-retry"
NAME = "src/l2src/lmx_graph_run.lm2"
base = (TREE / NAME).read_bytes().decode("utf-8")
text = base


def edit(old, new):
    global text
    eol = "\r\n" if "\r\n" in text else "\n"
    old, new = old.replace("~", chr(92)).replace("\n", eol), new.replace("~", chr(92)).replace("\n", eol)
    found = text.count(old)
    if found != 1:
        raise SystemExit("expected one %r, found %d" % (old[:90], found))
    text = text.replace(old, new)


HELPERS = """# 1 for a number whose type the int reading cannot carry: unsigned, unsigned long, size_t and the two char types. An int
# keeps its own route.
fn: lmx_graph_typed_number (c.LmxWalkValue@: value) int
    int: ty 0
    if: value = 0 || value~present = 0 || value~kind != c.LMX_WALK_VALUE_NUMBER
        return: 0
    ty := c.lmx_type_base(value~type)
    return: (cast: (int) (ty = c.LMX_TYPE_UNSIGNED || ty = c.LMX_TYPE_ULONG || ty = c.LMX_TYPE_SIZE_T || ty = c.LMX_TYPE_CHAR || ty = c.LMX_TYPE_UNSIGNED_CHAR))
end: lmx_graph_typed_number

# Does the cell hold such a number now? Reads the cell only. out receives the value when it does.
fn: lmx_graph_typed_cell (c.LmxGraph@: g; @: cell; c.LmxWalkValue@: out) int
    c.LmxWalkValue: held
    if: cell = 0
        return: 0
    c.lmx_walk_value_clear(@ held)
    if: lmx_graph_store_source(g, cell, @ held) != 0 || lmx_graph_typed_number(@ held) = 0
        return: 0
    c.memcpy((cast: (@) out), (cast: (const: @) (@ held)), c.sizeof(c.LmxWalkValue))
    return: 1
end: lmx_graph_typed_cell

# One operand of an expression, read once. A typed number keeps its type; every other operand is read as before, as an
# int (a written group and a link such as S keep lmx_graph_eval_number's computation). Whatever has been evaluated is
# never evaluated again: no branch falls back to another reader after an evaluation.
fn: lmx_graph_operand_value (c.LmxGraph@: g; c.Lmx@: scope; @: raw; c.LmxWalkValue@: out) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.LmxGraphWork@: row 0
    char@: name 0
    char@: word 0
    char@: head 0
    @: value void 0
    @: cell void 0
    int: kind (cast: (int) c.lmx_graph_kind(g, raw))
    int: number 0
    int: grouped 0
    int: status 0
    if: kind = 2
        # The name is resolved as lmx_graph_named_int resolves it, to see what it holds; the typed reading is the
        # record reader's.
        name := c.lmx_graph_word_text(g, raw)
        status := lmx_graph_input_take(g, name)
        if: status != 0
            return: status
        value := lmx_graph_resolve_binding_context(g, scope, name, @ row, 1, @ status)
        if: status != 0
            return: status
        if: row != 0
            status := lmx_graph_work_load(g, @ row)
            if: status != 0
                return: status
            cell := (cast: (@) row~cell)
        else:
            cell := value
        ---
        if: lmx_graph_typed_cell(g, cell, out) != 0
            return: lmx_graph_eval_record(g, scope, raw, out)
    ---
    if: kind = 4
        status := lmx_graph_mixed_region(g, scope, raw, 0, @ grouped)
        if: status != 0
            return: status
        head := c.lmx_graph_name_of(g, raw)
        if: grouped = 0 && head = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 3U
            word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 1U))
        ---
        # A field path or an index: the place is selected once, then read by its type.
        if: word != 0 && (word = state~w_deref || word = state~w_index)
            status := lmx_graph_eval_value(g, scope, raw, @ value)
            if: status != 0
                return: status
            if: lmx_graph_typed_cell(g, value, out) != 0
                return: 0
            status := c.lmx_graph_int_value(g, value, @ number)
            if: status != 0
                return: status
            return: c.lmx_expr_make_int(number, out)
        # An application: called once; its typed result is kept, any other is projected as before.
        if: grouped = 0 && (head = 0 || (head != state~w_typeof && head != state~w_length && head != state~w_fncall && head != state~w_call && head != state~w_merge && lmx_graph_language_word(state, head) = 0)) && c.lmx_graph_application_parts(g, raw, 0, 0, 0) != 0
            c.lmx_walk_value_clear(out)
            status := lmx_graph_eval_application_value(g, scope, (cast: (c.Lmx@) raw), 1, out)
            if: status != 0 || lmx_graph_typed_number(out) != 0
                return: status
            status := lmx_graph_result_int(g, out, @ number)
            if: status != 0
                return: status
            return: c.lmx_expr_make_int(number, out)
    ---
    status := lmx_graph_eval_number(g, scope, raw, @ number)
    if: status != 0
        return: status
    return: c.lmx_expr_make_int(number, out)
end: lmx_graph_operand_value

# The leaf of an expression tree, in the context of its source occurrence (as lmx_graph_occurrence_leaf establishes it):
# a leaf that must obtain a link keeps that route and its int; any other is read by lmx_graph_operand_value.
fn: lmx_graph_tree_operand (c.LmxGraph@: g; c.Lmx@: scope; size_t@: tree; c.LmxWalkValue@: out) int
    c.Lmx@: origin (cast: (c.Lmx@) tree[4U])
    c.LmxActivation@: active (cast: (c.LmxActivation@) g~arena~activation)
    c.LmxGraphFrame@: frame 0
    @: raw void 0
    int: prior_reading 0
    int: number 0
    int: status 0
    if: origin != 0
        scope := origin
        if: active != 0 && active~frame != 0
            frame := (cast: (c.LmxGraphFrame@) active~frame)
            prior_reading := frame~reading_link_fields
            frame~reading_link_fields := 1
        ---
    ---
    raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) tree[3]), tree[1])
    if: tree[5U] != 0U
        status := lmx_graph_obtain_leaf(g, scope, raw, 0, @ number)
        if: status = 0
            status := c.lmx_expr_make_int(number, out)
        ---
    else:
        status := lmx_graph_operand_value(g, scope, raw, out)
    ---
    if: frame != 0
        frame~reading_link_fields := prior_reading
    return: status
end: lmx_graph_tree_operand

# A written integer literal (the int cell the builder put in the record) against a value of an unsigned type is a literal
# of no type of its own: the walker gives it that type. A computed int, a name and a group stay what they are.
fn: lmx_graph_literal_adopts (c.LmxGraph@: g; size_t@: node; c.LmxWalkValue@: literal; c.LmxWalkValue@: other) int
    int: ty 0
    ullong: magnitude (cast: (ullong) 0)
    if: node[0] != 0U || node[5U] != 0U
        return: 0
    if: c.lmx_graph_kind(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) node[3]), node[1])) != 1
        return: 0
    if: literal~kind != c.LMX_WALK_VALUE_NUMBER || c.lmx_type_base(literal~type) != c.LMX_TYPE_INT || literal~number < 0
        return: 0
    if: other~kind != c.LMX_WALK_VALUE_NUMBER
        return: 0
    ty := c.lmx_type_base(other~type)
    if: ty = c.LMX_TYPE_UNSIGNED || ty = c.LMX_TYPE_ULONG || ty = c.LMX_TYPE_SIZE_T
        magnitude := (cast: (ullong) literal~number)
        if: c.lmx_walk_value_lit(literal, magnitude, 0, 0) != c.LMX_WALK_OK
            return: 4
        ---
    ---
    return: 0
end: lmx_graph_literal_adopts

"""

# ---- 1. The helpers before the tree walker; its leaf and its fold -----------------------------------------------------
edit("""fn: lmx_graph_eval_tree (c.LmxGraph@: g; c.Lmx@: scope; size_t@: tn; c.LmxWalkValue@: out) int
""", HELPERS + """fn: lmx_graph_eval_tree (c.LmxGraph@: g; c.Lmx@: scope; size_t@: tn; c.LmxWalkValue@: out) int
""")
edit("""    if: tn[0] = 0U
        status := lmx_graph_occurrence_leaf(g, scope, tn, 0, @ number)
        if: status != 0
            return: status
        return: c.lmx_expr_make_int(number, out)
    word := (cast: (char@) tn[1])
    status := lmx_graph_eval_tree(g, scope, (cast: (size_t@) tn[4U]), @ acc)
""", """    if: tn[0] = 0U
        return: lmx_graph_tree_operand(g, scope, tn, out)
    word := (cast: (char@) tn[1])
    status := lmx_graph_eval_tree(g, scope, (cast: (size_t@) tn[4U]), @ acc)
""")
edit("""    while: i < tn[2]
        status := lmx_graph_eval_tree(g, scope, (cast: (size_t@) tn[4U + i]), @ next)
        if: status != 0
            return: status
        status := c.lmx_expr_apply(word, @ acc, @ next, @ acc)
""", """    while: i < tn[2]
        status := lmx_graph_eval_tree(g, scope, (cast: (size_t@) tn[4U + i]), @ next)
        if: status != 0
            return: status
        if: i = 1U
            status := lmx_graph_literal_adopts(g, (cast: (size_t@) tn[4U]), @ acc, @ next)
            if: status != 0
                return: status
            ---
        ---
        status := lmx_graph_literal_adopts(g, (cast: (size_t@) tn[4U + i]), @ next, @ acc)
        if: status != 0
            return: status
        status := c.lmx_expr_apply(word, @ acc, @ next, @ acc)
""")

# ---- 2. The value of an expression keeps the type of its operands (the fallback of the value reader) -------------------
edit("""                        status := lmx_graph_eval_number(g, scope, raw, @ number)
                        if: status != 0
                            return: status
                        value := c.lmx_graph_int(g, number)
                        if: value = 0
                            return: 4
                        ---
""", """                        # An expression of operators whose result is a typed number keeps it; an int stays the int cell.
                        int: mixed 0
                        status := lmx_graph_mixed_region(g, scope, raw, 0, @ mixed)
                        if: status != 0
                            return: status
                        if: mixed = 0 && c.lmx_expr_is_chain(g, raw) != 0
                            c.lmx_walk_value_clear(@ result)
                            status := lmx_graph_eval_chain_value(g, scope, (cast: (c.Lmx@) raw), @ result)
                            if: status != 0
                                return: status
                            if: lmx_graph_typed_number(@ result) != 0
                                return: lmx_graph_result_cell(g, @ result, out)
                            status := lmx_graph_result_int(g, @ result, @ number)
                        else:
                            status := lmx_graph_eval_number(g, scope, raw, @ number)
                        ---
                        if: status != 0
                            return: status
                        value := c.lmx_graph_int(g, number)
                        if: value = 0
                            return: 4
                        ---
""")

# ---- 3. A frame row's typed number is read again, as an int's is -------------------------------------------------------
edit("""        return: c.lmx_graph_value_int(g, row~cell, @ out~number)
    if: held~kind = c.LMX_WALK_VALUE_REFERENCE
""", """        return: c.lmx_graph_value_int(g, row~cell, @ out~number)
    # The other numbers of a leaf row are read again too: a write by another route leaves the row's snapshot old.
    if: lmx_graph_typed_number(held) != 0 && c.lmx_graph_kind(g, row~cell) = 10
        c.LmxWalkValue: current_leaf
        if: c.lmx_graph_leaf_walk_value(g, row~cell, @ current_leaf) != 0 || current_leaf~present = 0
            return: 4
        out~number := current_leaf~number
        out~natural := current_leaf~natural
        out~longnum := current_leaf~longnum
        out~wide := current_leaf~wide
        out~byte := current_leaf~byte
        return: 0
    if: held~kind = c.LMX_WALK_VALUE_REFERENCE
""")

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "leaves.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
