"""SOL-SONNET-REQUIRED-ACTUAL-WRITE-20261203-05: a required input a nested assignment of an actual fills.

Copies lmx_graph_run.lm2 of tree-actual-writes-draft-v2 into work/ (beside this script), edits the copy and writes
required.patch with paths relative to that tree. The tree is only read. In the L2 text `~` stands for the backslash.

    python -I -B apply_required.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-required-actual-sonnet"
TREE = ROOT / "build2/sol-scope-audit-6mQIUJ7R/tree-actual-writes-draft-v2"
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


HELPERS = """# Could evaluating the written actual part raw assign name? A reading of the record only: nothing is evaluated and nothing
# is resolved. It follows what an expression reaches in this activation -- the operands of operators (a lazy one's right
# side too), a group of one, the right side of an assignment, a compound's operands, the condition and both branches of
# `?:`, an index -- and stops at an application, whose actuals are another call's, and at any other Structure, which an
# expression gives as data. A compound assignment needs the place's former value and so does not count as filling it.
# 1 or 0.
fn: lmx_graph_actual_may_assign (c.LmxGraph@: g; @: raw; char@: name) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: record (cast: (c.Lmx@) raw)
    c.Lmx@: branches 0
    char@: word 0
    char@: middle 0
    size_t: count 0U
    size_t: i 0U
    if: state = 0 || name = 0 || c.lmx_graph_kind(g, raw) != 4 || c.lmx_graph_name_of(g, raw) != 0
        return: 0
    count := c.lmx_graph_count(record)
    if: count = 1U
        return: lmx_graph_actual_may_assign(g, c.lmx_graph_get_in(g, record, 0U), name)
    if: count = 3U
        word := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, record, 0U))
        middle := c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, record, 1U))
        if: word = state~w_assign
            if: middle = name
                return: 1
            if: lmx_graph_actual_may_assign(g, c.lmx_graph_get_in(g, record, 1U), name) != 0
                return: 1
            return: lmx_graph_actual_may_assign(g, c.lmx_graph_get_in(g, record, 2U), name)
        if: word != 0 && c.lmx_expr_compound_base(word) != 0
            if: lmx_graph_actual_may_assign(g, c.lmx_graph_get_in(g, record, 1U), name) != 0
                return: 1
            return: lmx_graph_actual_may_assign(g, c.lmx_graph_get_in(g, record, 2U), name)
    ---
    if: c.lmx_expr_conditional_form(g, raw) != 0
        if: lmx_graph_actual_may_assign(g, c.lmx_graph_get_in(g, record, 0U), name) != 0
            return: 1
        branches := (cast: (c.Lmx@) c.lmx_graph_get_in(g, record, 2U))
        while: i < c.lmx_graph_count(branches)
            if: lmx_graph_actual_may_assign(g, c.lmx_graph_get_in(g, branches, i), name) != 0
                return: 1
            i := i + 1U
        return: 0
    if: c.lmx_expr_is_chain(g, raw) != 0 || (count = 3U && middle = state~w_index)
        while: i < count
            if: lmx_graph_actual_may_assign(g, c.lmx_graph_get_in(g, record, i), name) != 0
                return: 1
            i := i + 1U
        ---
    ---
    return: 0
end: lmx_graph_actual_may_assign

# The same question over the written actuals of a call. A top-level `name := value` is itself a named actual (it binds a
# formal and is counted as such); only what its value reaches is a nested assignment.
fn: lmx_graph_actuals_may_assign (c.LmxGraph@: g; c.Lmx@: expression; char@: name) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    @: raw void 0
    size_t: i 0U
    while: i < c.lmx_graph_count(expression)
        raw := c.lmx_graph_get_in(g, expression, i)
        if: c.lmx_graph_kind(g, raw) = 4 && c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 3U && c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)) = state~w_assign
            raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 2U)
        if: lmx_graph_actual_may_assign(g, raw, name) != 0
            return: 1
        i := i + 1U
    return: 0
end: lmx_graph_actuals_may_assign

"""

# ---- 1. The one binder: an unfilled required formal is admitted when a nested assignment of an actual could fill it ----
marker = "# Bind the written actuals of expression to the formals of a signature before any of them is evaluated"
at = text.index(marker)
text = text[:at] + HELPERS.replace("~", chr(92)).replace("\n", "\r\n" if "\r\n" in text else "\n") + text[at:]
edit("""    i := 0U
    while: i < width && status = 0
        if: seen[i] = 0 && lmx_graph_formal_required(g, formals, i) != 0
            status := 5
        i := i + 1U
    return: status
end: lmx_graph_bind_formals
""", """    i := 0U
    while: i < width && status = 0
        if: seen[i] = 0 && lmx_graph_formal_required(g, formals, i) != 0
            # code_actuals 2, the pairing of a selected call, which takes nested writes into the call and checks the required
            # formals again before the body (lmx_graph_call_selected): an assignment nested in an actual may fill it,
            # and whether it is reached is known only after the actuals.
            if: code_actuals != 2 || lmx_graph_actuals_may_assign(g, expression, lmx_graph_formal_name_at(g, formals, i)) = 0
                status := 5
            ---
        ---
        i := i + 1U
    return: status
end: lmx_graph_bind_formals
""")

edit("""    status := lmx_graph_bind_formals(g, args, expression, bindings, 0, seen, 1)
    c.free((cast: (@) seen))
    if: status != 0
        return: 0
    stage[0] := 2
""", """    # 2: written actuals of a code call whose nested writes this pairing takes (lmx_graph_bind_formals).
    status := lmx_graph_bind_formals(g, args, expression, bindings, 0, seen, 2)
    c.free((cast: (@) seen))
    if: status != 0
        return: 0
    stage[0] := 2
""")

# The static preflight (pure) admits it too: it refuses nothing a selected call may still fill, and the guard before the
# evaluation of a direct call (pure 0) stays strict.
edit("""    status := lmx_graph_bind_formals(g, args, expression, bindings, 0, seen, 1)
    c.free((cast: (@) seen))
    return: status
end: lmx_graph_bind_call_mode
""", """    int: actual_mode 1
    if: pure != 0
        actual_mode := 2
    status := lmx_graph_bind_formals(g, args, expression, bindings, 0, seen, actual_mode)
    c.free((cast: (@) seen))
    return: status
end: lmx_graph_bind_call_mode
""")

# ---- 2. The call: before the body, every required formal has been supplied by an actual or by a reached assignment ----
edit("""    if: status = 0 && stage != 0
        status := 5
    if: status = 0
        while: slot < width
            if: writes~supplied[slot] != 0
""", """    if: status = 0 && stage != 0
        status := 5
    if: status = 0
        c.Lmx@: formals (cast: (c.Lmx@) writes~data)
        size_t: required_at 0U
        while: required_at < lmx_graph_formal_width(g, formals) && status = 0
            if: lmx_graph_formal_required(g, formals, required_at) != 0 && writes~supplied[required_at] = 0
                int: bound 0
                size_t: actual 0U
                while: actual < count
                    if: bindings[actual] = required_at
                        bound := 1
                    actual := actual + 1U
                ---
                if: bound = 0
                    status := 5
                ---
            ---
            required_at := required_at + 1U
        ---
    if: status = 0
        while: slot < width
            if: writes~supplied[slot] != 0
""")

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "required.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
