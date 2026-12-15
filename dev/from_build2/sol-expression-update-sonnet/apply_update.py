"""SOL-SONNET-EXPRESSION-UPDATE-20261203-01: `++x`, `x++`, `--x`, `x--` in the clean-graph builder only.

Copies Sol's builder (tree-expression-common-operators) into work/ (beside this script), edits the copy and writes
update.patch with paths relative to that tree. The base is only read. In the L2 text `¤` stands for the backslash.

    python -I -B apply_update.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-expression-update-sonnet"
TREE = ROOT / "build2/sol-scope-audit-6mQIUJ7R/tree-expression-common-operators"
NAME = "src/l2src/l2_graph_build.lm2"
base = (TREE / NAME).read_bytes().decode("utf-8")
text = base


def edit(old, new):
    global text
    eol = "\r\n" if "\r\n" in text else "\n"
    old, new = old.replace("¤", chr(92)).replace("\n", eol), new.replace("¤", chr(92)).replace("\n", eol)
    found = text.count(old)
    if found != 1:
        raise SystemExit("expected one %r, found %d" % (old[:90], found))
    text = text.replace(old, new)


HELPERS = """# The attached updates `++x`, `x++`, `--x`, `x--` (OPERATION_FORMS.md §§7-8) are the applications their receiver forms
# build: `++var`(x), `var++`(x), `--var`(x), `var--`(x) -- a record named by the operation holding the one place operand
# (a name, a path, an index). minus selects `--`, suffix the form after the place. Nothing is read or written here. 0 and
# the record in out; 1 without memory.
fn: lm_graph_build_update (c.LmxGraph@: g; c.Lmx@: parent; int: minus; int: suffix; @: operand; @@: out) int
    char@: name 0
    c.Lmx@: record c.lmx_graph_lmx(g, parent, 1U)
    if: minus = 0 && suffix = 0
        name := c.lmx_graph_intern("++var", 5U)
    if: minus = 0 && suffix != 0
        name := c.lmx_graph_intern("var++", 5U)
    if: minus != 0 && suffix = 0
        name := c.lmx_graph_intern("--var", 5U)
    if: minus != 0 && suffix != 0
        name := c.lmx_graph_intern("var--", 5U)
    if: name = 0 || record = 0 || c.lmx_graph_name_address(g, (cast: (@) record), name) != 0 || lm_graph_build_put(g, record, 0U, operand) != 0
        return: 1
    out[0] := (cast: (@) record)
    return: 0
end: lm_graph_build_update

# After an operand `++` and `--` are its suffix, except when the token is written apart from that operand and against the
# following one (`x ++y`): then it begins the next expression. first is the first field of the expression being read,
# mark the field of the token; both stand in one list. 1 when the token is left to the next expression, else 0.
fn: lm_graph_update_yields (c.LmP0Field@: first; c.LmP0Field@: mark) int
    c.LmP0Field@: before first
    c.LmP0Field@: after lm_graph_next_active(lm_graph_p0_next(mark))
    c.LmP0Node@: token lm_graph_p0_value(mark)
    c.LmP0Node@: left 0
    c.LmP0Node@: right 0
    while: before != 0 && lm_graph_next_active(lm_graph_p0_next(before)) != mark
        before := lm_graph_next_active(lm_graph_p0_next(before))
    ---
    if: before = 0 || after = 0 || (token¤flags & c.LM_P0_NODE_SEPARATOR_AFTER) != 0U
        return: 0
    left := lm_graph_p0_value(before)
    right := lm_graph_p0_value(after)
    return: (cast: (int) (left¤span¤offset + left¤span¤length != token¤span¤offset && token¤span¤offset + token¤span¤length = right¤span¤offset))
end: lm_graph_update_yields

"""

edit("""# boundary is 1 for a P0 separator and 2 for a closed short frame on a new line.
fn: lm_graph_build_expression (""", HELPERS + """# boundary is 1 for a P0 separator and 2 for a closed short frame on a new line.
fn: lm_graph_build_expression (""")

# The expression's first field is kept: the loop moves item on.
edit("""    c.LmP0Field@: item cursor[0]
    c.LmP0Node@: nd 0
    c.LmP0Text@: token 0
    char@: word 0
    @: left void 0
    @: right void 0
    @: operator void 0
    c.Lmx@: expression 0
    # The atoms P0 makes of the brackets""", """    c.LmP0Field@: item cursor[0]
    c.LmP0Field@: first cursor[0]
    c.LmP0Node@: nd 0
    c.LmP0Text@: token 0
    char@: word 0
    @: left void 0
    @: right void 0
    @: operator void 0
    c.Lmx@: expression 0
    char@: plus_two c.lmx_graph_intern("++", 2U)
    char@: minus_two c.lmx_graph_intern("--", 2U)
    # The atoms P0 makes of the brackets""")

# ---- Prefix: the operand is a place -- a name with its paths, indices and suffixes (150); `**` (131) stays outside -----
edit("""    if: word = state¤w_deref || word = state¤w_at
        unary := 1
        argument := 130
    else:
        c.lmx_expr_row(word, @ priority, @ infix, @ unary, @ lazy, @ argument)
    ---
    if: unary != 0
""", """    int: updating 0
    if: word != 0 && (word = plus_two || word = minus_two)
        updating := 1
    if: word = state¤w_deref || word = state¤w_at
        unary := 1
        argument := 130
    else:
        c.lmx_expr_row(word, @ priority, @ infix, @ unary, @ lazy, @ argument)
    ---
    if: updating != 0
        if: boundary[0] != 0 || cursor[0] = 0
            return: 2
        status := lm_graph_build_expression(g, scope, cursor, 140, boundary, described, @ right)
        if: status != 0
            return: status
        status := lm_graph_build_update(g, 0, (cast: (int) (word = minus_two)), 0, right, @ left)
        if: status != 0
            return: status
        ---
    ---
    if: updating = 0 && unary != 0
""")
edit("""        left := (cast: (@) expression)
    else:
        status := lm_graph_build_node(g, 0, scope, nd, described, @ left)
""", """        left := (cast: (@) expression)
    ---
    if: updating = 0 && unary = 0
        status := lm_graph_build_node(g, 0, scope, nd, described, @ left)
""")

# ---- Suffix: binds like an index or a path step, left to right ----------------------------------------------------------
edit("""        # The occurrence step is a structural unit after the path operator, not an encoded name.
        if: word = state¤w_deref && 150 >= least
""", """        # `x++`, `x--`: the suffix takes the whole place read so far; in `a¤b++` the path step reads `b` above its level.
        if: word = plus_two || word = minus_two
            if: 150 < least || lm_graph_update_yields(first, item) != 0
                break
            boundary[0] := (cast: (int) ((nd¤flags & c.LM_P0_NODE_SEPARATOR_AFTER) != 0U))
            cursor[0] := lm_graph_next_active(lm_graph_p0_next(item))
            status := lm_graph_build_update(g, 0, (cast: (int) (word = minus_two)), 1, left, @ left)
            if: status != 0
                return: status
            continue
        # The occurrence step is a structural unit after the path operator, not an encoded name.
        if: word = state¤w_deref && 150 >= least
""")

# ---- The compact prefix `++(x)`, told by the written bytes: an exact `` `++` `` keeps its own name ----------------------
edit("""        # A prefix operator applied in the compact form `-(2 + 3)` is that operation, as everywhere in an expression
""", """        # `++(x)` and `--(x)` are the prefix updates of one place. The bytes as written decide: a backquoted head is a name.
        if: (frame¤flags & c.LM_P0_FRAME_COLON) = 0U && lm_graph_p0_length(text) = 2U && ((written[0] = '+' && written[1] = '+') || (written[0] = '-' && written[1] = '-'))
            status := lm_graph_build_sequence(g, 0, scope, lm_graph_p0_body(frame), 0, 0, (cast: (c.LmP0Trailer@) frame¤trailer), described, 0, @ value)
            if: status != 0
                return: status
            if: c.lmx_graph_count((cast: (c.Lmx@) value)) != 1U
                c.fprintf(c.stderr, "graph: %zu:%zu: an update takes one place operand¤n", (cast: (size_t) nd¤span¤line), (cast: (size_t) nd¤span¤column))
                return: 2
            return: lm_graph_build_update(g, parent, (cast: (int) (written[0] = '-')), 0, c.lmx_graph_get_in(g, value, 0U), out)
        ---
        # A prefix operator applied in the compact form `-(2 + 3)` is that operation, as everywhere in an expression
""")

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "update.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
