"""SOL-SONNET-DECL-EXPRESSION-SCOPE-CHECK-20261203-08: declarations consumed in expressions in the one-name-per-level check.

Copies lmx_graph_run.lm2 of tree-declaration-expression-v2 into work/ (beside this script), edits the copy and writes
scope.patch with paths relative to that tree. The tree is only read. In the L2 text `~` stands for the backslash.

    python -I -B apply_scope.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-declaration-scope-sonnet"
TREE = ROOT / "build2/sol-scope-audit-6mQIUJ7R/tree-declaration-expression-v2"
NAME = "src/l2src/lmx_graph_run.lm2"
base = (TREE / NAME).read_bytes().decode("utf-8")
text = base
eol = "\r\n" if "\r\n" in text else "\n"


def real(s):
    return s.replace("~", chr(92)).replace("\n", eol)


def edit(old, new):
    global text
    found = text.count(real(old))
    if found != 1:
        raise SystemExit("expected one %r, found %d" % (old[:90], found))
    text = text.replace(real(old), real(new))


HELPERS = """# One more name of a level. 0, 2 for a second declaration of it (said), 4 without memory.
fn: lmx_graph_level_name (c.LmxCopyMap@: names; char@: name; @: holder) int
    if: c.lmx_copy_map_get(names, (cast: (@) name)) != 0
        c.fprintf(c.stderr, "graph: a second declaration of the variable '%s' on one level~n", name)
        return: 2
    if: c.lmx_copy_map_put(names, (cast: (@) name), holder) != 0
        return: 4
    return: 0
end: lmx_graph_level_name

# The declarations a consumed operand executes, by its record only: nothing is evaluated or resolved. It follows what an
# expression consumes -- a group of one, the operands of operators, `?:`, an index, the value of an assignment -- and
# stops at an application (its actuals are forms or the callee's) and at any other Structure, which is DATA. A form
# with no value operand is not counted: `int(k)` reads a known k (lmx_graph_declaration_value). 0, 2 or 4.
fn: lmx_graph_operand_declarations (c.LmxGraph@: g; @: raw; c.LmxCopyMap@: names) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: record (cast: (c.Lmx@) raw)
    c.Lmx@: branches 0
    c.Lmx@: description 0
    c.Lmx@: required 0
    char@: word 0
    size_t: size 0U
    size_t: count 0U
    size_t: i 0U
    int: status 0
    if: c.lmx_graph_kind(g, raw) = 10
        if: c.lmx_graph_name_of(g, raw) = 0 || c.lmx_graph_leaf_read(g, raw, @ description, @ size) != 0
            return: 0
        required := c.lmx_types_absent_of(description)
        if: (required != 0 && c.lmx_graph_leaf_kind(required) = 1) || c.lmx_graph_leaf_kind(description) != 1
            return: 0
        return: lmx_graph_level_name(names, c.lmx_graph_name_of(g, raw), raw)
    if: state = 0 || c.lmx_graph_kind(g, raw) != 4
        return: 0
    count := c.lmx_graph_count(record)
    if: c.lmx_graph_name_of(g, raw) != 0
        if: c.lmx_graph_record_class(g, raw) != c.LMX_TYPE_CTOR_DECLARATION || count < 2U
            return: 0
        word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, record, 0U))
        if: word = 0
            return: 0
        status := lmx_graph_level_name(names, word, raw)
        if: status = 0 && count = 2U
            status := lmx_graph_operand_declarations(g, c.lmx_graph_get_in(g, record, 1U), names)
        return: status
    if: count = 1U
        if: c.lmx_graph_get_in(g, record, 0U) = raw
            return: 0
        return: lmx_graph_operand_declarations(g, c.lmx_graph_get_in(g, record, 0U), names)
    if: c.lmx_expr_conditional_form(g, raw) != 0
        status := lmx_graph_operand_declarations(g, c.lmx_graph_get_in(g, record, 0U), names)
        branches := (cast: (c.Lmx@) c.lmx_graph_get_in(g, record, 2U))
        while: status = 0 && i < c.lmx_graph_count(branches)
            status := lmx_graph_operand_declarations(g, c.lmx_graph_get_in(g, branches, i), names)
            i := i + 1U
        return: status
    if: count = 3U
        word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, record, 0U))
        if: word = state~w_assign || (word != 0 && c.lmx_expr_compound_base(word) != 0)
            if: c.lmx_graph_index_form(g, c.lmx_graph_get_in(g, record, 1U)) != 0
                status := lmx_graph_operand_declarations(g, c.lmx_graph_get_in(g, record, 1U), names)
            if: status = 0
                status := lmx_graph_operand_declarations(g, c.lmx_graph_get_in(g, record, 2U), names)
            return: status
    ---
    if: c.lmx_expr_is_chain(g, raw) != 0 || c.lmx_graph_index_form(g, raw) != 0
        while: status = 0 && i < count
            status := lmx_graph_operand_declarations(g, c.lmx_graph_get_in(g, record, i), names)
            i := i + 1U
        ---
    ---
    return: status
end: lmx_graph_operand_declarations

# The expressions a statement of a code level consumes itself: an assignment or an operator expression, the condition of
# a control receiver, the operand of `return`, the initializer of a declaration. A code body is a level of its own
# (lmx_graph_call_levels); a callable, an application and a written Structure are not entered. 0, 2 or 4.
fn: lmx_graph_statement_declarations (c.LmxGraph@: g; @: raw; c.LmxCopyMap@: names) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: statement (cast: (c.Lmx@) raw)
    c.Lmx@: selected 0
    char@: head 0
    char@: word 0
    size_t: count 0U
    size_t: i 0U
    size_t: first 0U
    size_t: limit 0U
    int: status 0
    if: state = 0 || c.lmx_graph_kind(g, raw) != 4
        return: 0
    count := c.lmx_graph_count(statement)
    head := c.lmx_graph_name_of(g, raw)
    if: head = 0
        if: count = 3U
            word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, statement, 0U))
        if: (word != 0 && (word = state~w_assign || c.lmx_expr_compound_base(word) != 0)) || c.lmx_expr_is_chain(g, raw) != 0 || c.lmx_expr_conditional_form(g, raw) != 0
            return: lmx_graph_operand_declarations(g, raw, names)
        return: 0
    if: head = state~w_if || head = state~w_while || head = state~w_until || head = state~w_for || head = state~w_return
        while: status = 0 && i < count
            if: lmx_graph_code_body(g, statement, i, @ selected, @ first, @ limit) = 0
                status := lmx_graph_operand_declarations(g, c.lmx_graph_get_in(g, statement, i), names)
            i := i + 1U
        return: status
    if: count = 2U && c.lmx_graph_record_class(g, raw) = c.LMX_TYPE_CTOR_DECLARATION && c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, statement, 0U)) != 0
        return: lmx_graph_operand_declarations(g, c.lmx_graph_get_in(g, statement, 1U), names)
    return: 0
end: lmx_graph_statement_declarations

"""

# ---- the one check of a level: DATA as before; a code level also counts what its expressions declare ----------------
edit("""fn: lmx_graph_received_names (c.LmxGraph@: g; c.Lmx@: data) int
    c.LmxGraphInputCursor: cursor
""", HELPERS + """# The names of one level: the places data declares and, for a code level (code 1), what its statements' expressions
# declare. 0, 2 or 4.
fn: lmx_graph_level_names (c.LmxGraph@: g; c.Lmx@: data; int: code) int
    c.LmxGraphInputCursor: cursor
""")
edit("""        if: next = 1
            if: c.lmx_copy_map_get(@ names, (cast: (@) input~name)) != 0
                c.fprintf(c.stderr, "graph: a second declaration of the variable '%s' on one level~n", input~name)
                status := 2
            else:
                if: c.lmx_copy_map_put(@ names, (cast: (@) input~name), (cast: (@) input~holder)) != 0
                    status := 4
                ---
            ---
        ---
    ---
    c.lmx_copy_map_dispose(@ names)
    return: status
end: lmx_graph_received_names
""", """        if: next = 1
            status := lmx_graph_level_name(@ names, input~name, (cast: (@) input~holder))
        ---
    ---
    size_t: i 0U
    while: code != 0 && status = 0 && i < c.lmx_graph_count(data)
        status := lmx_graph_statement_declarations(g, c.lmx_graph_get_in(g, data, i), @ names)
        i := i + 1U
    ---
    c.lmx_copy_map_dispose(@ names)
    return: status
end: lmx_graph_level_names

fn: lmx_graph_received_names (c.LmxGraph@: g; c.Lmx@: data) int
    return: lmx_graph_level_names(g, data, 0)
end: lmx_graph_received_names
""")
edit("""        level := levels[at]
        at := at + 1U
        status := lmx_graph_received_names(g, level)
""", """        level := levels[at]
        at := at + 1U
        status := lmx_graph_level_names(g, level, 1)
""")

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "scope.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
