"""SOL-SONNET-STATIC-ADMISSION-20261204-13: selection judged without evaluating anything.

Copies lmx_graph_run.lm2 of the checkout into work/ (beside this script), adds three functions to the copy and writes
static.patch with paths relative to the repository root. The checkout is only read. In the L2 text `~` stands for the
backslash.

    python -I -B apply_static.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-static-admission-sonnet"
NAME = "dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2"
base = (ROOT / NAME).read_bytes().decode("utf-8")
eol = "\r\n" if "\r\n" in base else "\n"


def real(s):
    return s.replace("~", chr(92)).replace("\n", eol)


STATIC = """# ---- Selection judged statically ------------------------------------------------------------------------------------------
# For a check that may evaluate nothing: no name or path is read, no initializer, default, model or actual runs. Two
# channels never mix: the return is whether the judgement could be made (0, or 4 without memory), the verdict out is
# what was proven. Verdicts of an actual and of a candidate: 0 not provable, 1 admitted, 4 refused by admission, 5 (a
# candidate only) refused by binding.

# The written forms judged here: 1 `@X`, an address whatever X is; 2 an int literal; 0 any other record.
fn: lmx_graph_static_form (c.LmxGraph@: g; @: raw) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    if: state = 0 || raw = 0
        return: 0
    if: c.lmx_graph_kind(g, raw) = 1 && c.lmx_graph_name_of(g, raw) = 0
        return: 2
    if: c.lmx_graph_kind(g, raw) = 4 && c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 2U
        if: c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)) = state~w_at
            return: 1
        ---
    ---
    return: 0
end: lmx_graph_static_form

# One written actual for one formal, by their written forms and the formal's stored description. Provable here: an int
# literal for a value leaf (the very store the run uses, into a scratch leaf), and `@X` -- an address, whatever X is --
# for a value leaf (refused) or a universal reference (admitted). Every other actual or formal is 0.
fn: lmx_graph_static_actual (c.LmxGraph@: g; c.Lmx@: data; size_t: slot; @: raw; int@: verdict) int
    c.LmxArena@: arena (cast: (c.LmxArena@) g~arena)
    @: formal void lmx_graph_formal_raw(g, data, slot)
    c.Lmx@: pointer 0
    c.Lmx@: universal 0
    c.Lmx@: held 0
    @: scratch void 0
    size_t: size 0U
    int: form lmx_graph_static_form(g, raw)
    int: status 0
    verdict[0] := 0
    if: form = 0 || formal = 0 || c.lmx_graph_kind(g, formal) != 10
        return: 0
    pointer := lmx_graph_formal_pointer_type(g, formal)
    if: pointer != 0
        # A number into a reference is an address by value, and a typed reference weighs the target: not judged here.
        if: form = 1
            universal := c.lmx_types_pointer_of(arena, 0, 1U)
            if: universal = 0
                return: 4
            if: c.lmx_graph_leaf_canonical(pointer) = c.lmx_graph_leaf_canonical(universal)
                verdict[0] := 1
            ---
        ---
        return: 0
    if: c.lmx_graph_leaf_read(g, formal, @ held, @ size) != 0
        return: 0
    if: c.lmx_graph_leaf_absent(held) != 0
        held := c.lmx_types_absent_of(held)
    if: held = 0 || c.lmx_graph_leaf_kind(held) != 1
        return: 0
    if: form = 1
        verdict[0] := 4
        return: 0
    scratch := c.lmx_arena_take_leaf(arena, held)
    if: scratch = 0
        return: 4
    # The writer of a literal keeps the two apart itself: a literal the row does not take is the conversion throw, 4 is a
    # bad cell or no memory.
    status := c.lmx_graph_leaf_store_atom(g, scratch, raw)
    if: status = 0
        verdict[0] := 1
        return: 0
    if: status = c.LMX_WALK_THROWN + c.LMX_WALK_NAME_CONVERT
        verdict[0] := 4
        return: 0
    return: 4
end: lmx_graph_static_actual

# One candidate against the call as written (reading W): the binding of the one binder, then each actual. A refusal by
# any actual refuses the candidate; it is admitted only when every actual is proven admitted.
fn: lmx_graph_static_pair (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: expression; int@: verdict) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: data c.lmx_graph_method_data(g, code)
    size_t: width lmx_graph_formal_width(g, data)
    size_t: count c.lmx_graph_count(expression)
    size_t@: bindings 0
    int@: seen 0
    @: raw void 0
    size_t: i 0U
    int: bound 0
    int: found 0
    int: unknown 0
    int: status 0
    verdict[0] := 5
    if: state = 0 || count > width || lmx_graph_call_shape(g, code, width) != 0
        return: 0
    bindings := (cast: (size_t@) c.calloc(count + 1U, sizeof(size_t)))
    seen := (cast: (int@) c.calloc(width + 1U, sizeof(int)))
    if: bindings = 0 || seen = 0
        c.free((cast: (@) bindings))
        c.free((cast: (@) seen))
        return: 4
    bound := lmx_graph_bind_formals(g, data, expression, bindings, 0, seen, 1)
    c.free((cast: (@) seen))
    if: bound = 0
        verdict[0] := 1
        while: i < count && status = 0 && verdict[0] != 4
            raw := c.lmx_graph_get_in(g, expression, i)
            if: c.lmx_graph_kind(g, raw) = 4 && c.lmx_graph_name_of(g, raw) = 0 && c.lmx_graph_count((cast: (c.Lmx@) raw)) = 3U && c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 0U)) = state~w_assign
                raw := c.lmx_graph_get_in(g, (cast: (c.Lmx@) raw), 2U)
            status := lmx_graph_static_actual(g, data, bindings[i], raw, @ found)
            if: status = 0 && found = 4
                verdict[0] := 4
            if: status = 0 && found = 0
                unknown := 1
            i := i + 1U
        ---
        if: verdict[0] = 1 && unknown != 0
            verdict[0] := 0
        ---
    ---
    c.free((cast: (@) bindings))
    if: bound = 4
        return: 4
    return: status
end: lmx_graph_static_pair

# The selection among candidates, by what is proven alone. diagnostic: 0 nothing proven wrong; 3 two candidates admit
# (no unproven one can undo that); 4 every candidate refused and one reached admission; 5 every candidate refused by
# binding. A sole actual may be a whole Structure with the opened reading (E, equal to W, no preference), which reads
# fields of a value; an address and an int literal have none, so a call with any other sole actual is not judged.
fn: lmx_graph_static_select (c.LmxGraph@: g; c.Lmx@@: candidates; size_t: n; c.Lmx@: expression; int@: diagnostic) int
    size_t: k 0U
    size_t: admitted 0U
    size_t: unknown 0U
    size_t: reached 0U
    int: verdict 0
    int: status 0
    diagnostic[0] := 0
    if: n = 0U
        return: 0
    if: c.lmx_graph_count(expression) = 1U && lmx_graph_static_form(g, c.lmx_graph_get_in(g, expression, 0U)) = 0
        return: 0
    while: k < n && status = 0
        status := lmx_graph_static_pair(g, candidates[k], expression, @ verdict)
        if: status = 0
            if: verdict = 1
                admitted := admitted + 1U
            if: verdict = 0
                unknown := unknown + 1U
            if: verdict = 4
                reached := reached + 1U
        ---
        k := k + 1U
    if: status != 0
        return: status
    if: admitted > 1U
        diagnostic[0] := 3
    if: admitted = 0U && unknown = 0U
        diagnostic[0] := 5
        if: reached != 0U
            diagnostic[0] := 4
        ---
    ---
    return: 0
end: lmx_graph_static_select

"""

marker = real("# The selection of the declaration by the call (the book, #declaration-selection): the")
assert base.count(marker) == 1
at = base.index(marker)
text = base[:at] + real(STATIC) + base[at:]
target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "static.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
