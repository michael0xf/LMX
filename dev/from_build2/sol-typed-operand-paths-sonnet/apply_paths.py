"""SOL-SONNET-TYPED-PATH-INDEX-20261204-09: keep the numeric type of a path, a dense element and a call result.

Copies lmx_graph_run.lm2 of tree-typed-expression-names-v2 into work/ (beside this script), edits the copy and writes
paths.patch with paths relative to that tree. The tree is only read. In the L2 text `~` stands for the backslash.

    python -I -B apply_paths.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-typed-operand-paths-sonnet"
TREE = ROOT / "build2/sol-scope-audit-6mQIUJ7R/tree-typed-expression-names-v2"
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


HELPERS = """# An operand, behind its groups of one, whose int reading drops the type: 1 a path or an index, 2 an ordinary call, else 0.
# The unary read `~p` (two fields) is none of them: it stays the conversion into int (lmx_graph_deref_as_int).
fn: lmx_graph_typed_form (c.LmxGraph@: g; @: raw; @@: inner) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: record 0
    @: held void raw
    char@: name 0
    char@: word 0
    while: c.lmx_graph_kind(g, held) = 4 && c.lmx_graph_name_of(g, held) = 0 && c.lmx_graph_count((cast: (c.Lmx@) held)) = 1U && c.lmx_graph_get_in(g, (cast: (c.Lmx@) held), 0U) != held
        held := c.lmx_graph_get_in(g, (cast: (c.Lmx@) held), 0U)
    ---
    inner[0] := held
    if: state = 0 || c.lmx_graph_kind(g, held) != 4 || c.lmx_graph_record_class(g, held) = c.LMX_TYPE_CTOR_DECLARATION
        return: 0
    record := (cast: (c.Lmx@) held)
    name := c.lmx_graph_name_of(g, held)
    if: c.lmx_graph_application_parts(g, held, 0, 0, 0) != 0
        if: name != 0 && (name = state~w_typeof || name = state~w_length || name = state~w_fncall || name = state~w_call || name = state~w_merge || lmx_graph_language_word(state, name) != 0)
            return: 0
        return: 2
    if: name = 0 && c.lmx_graph_count(record) = 3U
        word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, record, 1U))
        if: word = state~w_deref || word = state~w_index
            return: 1
    ---
    return: 0
end: lmx_graph_typed_form

# Its one evaluation. A number of a type the shared arithmetic takes keeps that type; anything else is received as int
# from the SAME cell or Value, as before, so nothing is evaluated again, on a refusal included.
fn: lmx_graph_typed_form_value (c.LmxGraph@: g; c.Lmx@: scope; @: raw; int: form; c.LmxWalkValue@: out) int
    c.LmxWalkValue: value
    @: cell void 0
    int: number 0
    int: grouped 0
    int: status 0
    c.lmx_walk_value_clear(@ value)
    status := lmx_graph_mixed_region(g, scope, raw, @ value, @ grouped)
    if: status != 0
        return: status
    if: grouped = 0 && form = 2
        status := lmx_graph_eval_application_value(g, scope, (cast: (c.Lmx@) raw), 1, @ value)
        if: status != 0
            return: status
        ---
    ---
    if: grouped = 0 && form = 1
        status := lmx_graph_eval_value(g, scope, raw, @ cell)
        if: status != 0
            return: status
        if: lmx_graph_store_source(g, cell, @ value) = 0 && value~present != 0 && value~kind = c.LMX_WALK_VALUE_NUMBER && c.lmx_walk_value_numeric(@ value) = c.LMX_WALK_OK
            c.memcpy((cast: (@) out), (cast: (const: @) (@ value)), c.sizeof(c.LmxWalkValue))
            return: 0
        status := c.lmx_graph_int_value(g, cell, @ number)
        if: status != 0
            return: status
        return: c.lmx_expr_make_int(number, out)
    ---
    if: value~present != 0 && value~kind = c.LMX_WALK_VALUE_NUMBER && c.lmx_walk_value_numeric(@ value) = c.LMX_WALK_OK
        c.memcpy((cast: (@) out), (cast: (const: @) (@ value)), c.sizeof(c.LmxWalkValue))
        return: 0
    status := lmx_graph_result_int(g, @ value, @ number)
    if: status != 0
        return: status
    return: c.lmx_expr_make_int(number, out)
end: lmx_graph_typed_form_value

"""

marker = real("fn: lmx_graph_occurrence_leaf (")
at = text.index(marker)
text = text[:at] + real(HELPERS) + text[at:]

edit("""    int: temporary 0
    int: prior_reading 0
""", """    int: temporary 0
    @: inner void 0
    int: form 0
    int: prior_reading 0
""")
edit("""            else:
                if: scope != 0
                    status := lmx_graph_eval(g, scope, (cast: (c.Lmx@) tree[3]), tree[1], tree[1] + 1U, number)
                else:
                    status := lmx_graph_eval_number(g, scope, c.lmx_graph_get_in(g, (cast: (c.Lmx@) tree[3]), tree[1]), number)
                ---
""", """            else:
                if: numeric != 0 && scope != 0
                    form := lmx_graph_typed_form(g, raw, @ inner)
                if: form != 0
                    status := lmx_graph_typed_form_value(g, scope, inner, form, numeric)
                else:
                    if: scope != 0
                        status := lmx_graph_eval(g, scope, (cast: (c.Lmx@) tree[3]), tree[1], tree[1] + 1U, number)
                    else:
                        status := lmx_graph_eval_number(g, scope, c.lmx_graph_get_in(g, (cast: (c.Lmx@) tree[3]), tree[1]), number)
                    ---
                ---
""")
edit("""    if: status = 0 && numeric != 0 && name = 0
        status := c.lmx_expr_make_int(temporary, numeric)
""", """    if: status = 0 && numeric != 0 && name = 0 && form = 0
        status := c.lmx_expr_make_int(temporary, numeric)
""")

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "paths.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
