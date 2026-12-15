"""SOL-SONNET-OPENED-ADMISSION-20261204-14: reading W of a universal reference, judged statically.

Copies lmx_graph_run.lm2 of the checkout into work/ (beside this script), edits the copy and writes universal.patch with
paths relative to the repository root. The checkout is only read. In the L2 text `~` stands for the backslash.

    python -I -B apply_universal.py
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-opened-admission-sonnet"
NAME = "dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2"
base = (ROOT / NAME).read_bytes().decode("utf-8")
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


HELPERS = """# Is formal a universal reference, `@: name` -- a pointer leaf of depth one to anything? 1 or 0; 0 without memory too,
# which leaves the actual unproven.
fn: lmx_graph_static_universal (c.LmxGraph@: g; @: formal) int
    c.Lmx@: pointer 0
    c.Lmx@: universal 0
    if: formal = 0 || c.lmx_graph_kind(g, formal) != 10
        return: 0
    pointer := lmx_graph_formal_pointer_type(g, formal)
    universal := c.lmx_types_pointer_of((cast: (c.LmxArena@) g~arena), 0, 1U)
    if: pointer = 0 || universal = 0
        return: 0
    return: (cast: (int) (c.lmx_graph_leaf_canonical(pointer) = c.lmx_graph_leaf_canonical(universal)))
end: lmx_graph_static_universal

# Reading W of one actual for a universal reference: admitted (1) or not proven (0), never refused. The two forms:
# - `@X` whose X the check can prove written;
# - a written group, which the run passes as the Structure it is, by its own address, reading none of its fields
#   (lmx_graph_read_formal_value, contract 2). It is judged by the very admission of the run on that address.
# Not proven: a parenthesised name or path (the run READS it), an operator expression (the run evaluates it), a group
# with a composition field, and every other form -- a name, a path, a number, a declaration. 0, or 4 without memory.
fn: lmx_graph_static_reference (c.LmxGraph@: g; c.LmxGraphFrame@: proof; c.Lmx@: expression; c.Lmx@: data; size_t: slot; @: raw; int@: verdict) int
    c.LmxWalkValue: value
    @: source void 0
    int: status 0
    verdict[0] := 0
    source := lmx_graph_call_address_source(g, raw)
    if: source != 0
        if: lmx_graph_call_written_head(g, (cast: (c.Lmx@) proof~body), expression, source, 1, 1, 1) != 0
            verdict[0] := 1
        return: 0
    ---
    if: c.lmx_graph_kind(g, raw) != 4 || lmx_graph_grouped_name(g, raw) != 0 || lmx_graph_written_group(g, raw) = 0
        return: 0
    if: lmx_graph_group_composes(g, raw) != 0 || lmx_graph_group_composes(g, lmx_graph_ungroup(g, raw)) != 0
        return: 0
    c.lmx_walk_value_clear(@ value)
    if: c.lmx_walk_value_cell(g~arena, raw, @ value) != c.LMX_WALK_OK
        return: 0
    # The pointer branch of the admission only allocates the reference: no code, no conversion, no field of the group.
    # code is not used on that branch.
    status := lmx_graph_admit_value(g, 0, data, slot, @ value, @ value)
    if: status = 0
        verdict[0] := 1
    if: status = 3
        return: 4
    return: 0
end: lmx_graph_static_reference

"""

marker = real("fn: lmx_graph_static_actual (c.LmxGraph@: g; c.LmxGraphFrame@: proof;")
assert text.count(marker) == 1
at = text.index(marker)
text = text[:at] + real(HELPERS) + text[at:]

edit("""    int: status 0
    verdict[0] := 0
    if: kind = 0 || c.lmx_graph_kind(g, formal) != 10
        return: 0
""", """    int: status 0
    verdict[0] := 0
    if: lmx_graph_static_universal(g, formal) != 0
        return: lmx_graph_static_reference(g, proof, expression, data, slot, raw, verdict)
    if: kind = 0 || c.lmx_graph_kind(g, formal) != 10
        return: 0
""")

target = HERE / "work" / NAME
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(text.encode("utf-8"))
patch = "".join(difflib.unified_diff(base.splitlines(True), text.splitlines(True), "a/" + NAME, "b/" + NAME))
(HERE / "universal.patch").write_bytes(patch.encode("utf-8"))
print(NAME, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], "->", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
