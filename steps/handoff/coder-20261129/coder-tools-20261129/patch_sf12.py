"""Apply the patch of the two small fixes of the red rows (plan 29.3, д1 and д2; the decisions of Sol of 2026-11-25)
to the package's out/ copies from its base/ copies (HEAD), and place the results into the repository working tree.

    python patch_sf12.py           base/ -> out/
    python patch_sf12.py --place   also out/ -> the repository (which must hold HEAD's bytes or the candidate's)

д1 (checks_pointer_nulled_path): a named reference of kind 5 whose address itself is zero prints its name, its type
    and the zero; a referent without a name is another case and refuses as before. The expectation of the fixture
    changes only in the AFTER block for q (the source keeps `@: q int`).
д2 (declaration_site_missing): in the launch (lmx_graph_launch_value) a named field of the actuals that names no
    formal of the data is the refusal of a requirement: 3, as lmx_graph_work_require answers it; any other miss of the
    binding (an extra position, a field supplied twice, a required formal not supplied) stays 5. The cause leaves the
    same pass (lmx_graph_bind_fields_mode) through an optional out parameter; the boolean stays for the selection.
Every anchor must be found exactly once. LMX text is kept in raw strings.
"""
import hashlib
import shutil
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PKG = (REPO / "build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
       "w21-7-smallfix-12-coder")
GRAPH = "selfbuild/src/l2src/lmx_graph.lm2"
RUN = "selfbuild/src/l2src/lmx_graph_run.lm2"
EXPECTED = "selfbuild/tests/graph/checks_pointer_nulled_path.expected"

EDITS = {
    GRAPH: [
        (r'''        if: kind = 5
            name := lmx_graph_name_of(g, value)
            head := lmx_graph_name_of(g, c.lmx_arena_pointer_void_read(value))
''',
         r'''        if: kind = 5
            name := lmx_graph_name_of(g, value)
            # A null reference to data -- the address itself is zero -- prints its name, its type and the zero, as a
            # null reference to a Structure does below. A referent that has no name is another case: it refuses.
            if: name != 0 && c.lmx_arena_pointer_void_read(value) = 0
                c.fprintf(f, "@: %s int 0\n", name)
                i := i + 1U
                continue
            ---
            head := lmx_graph_name_of(g, c.lmx_arena_pointer_void_read(value))
'''),
    ],
    RUN: [
        (r'''# + 1 long). The caller tells what an unsupplied formal needs (a default of a call; none for a receiver). 1 or 0.
fn: lmx_graph_bind_fields_mode (c.LmxGraph@: g; c.Lmx@: formals; c.Lmx@: structure; size_t@: from; int: pure) int
''',
         r'''# + 1 long). The caller tells what an unsupplied formal needs (a default of a call; none for a receiver). 1 or 0.
# reason, when it is not 0, answers 1 for the one refusal that is a missing requirement -- a named field that names no
# formal of the signature -- and 0 for every other one and for success; the selection asks the boolean alone.
fn: lmx_graph_bind_fields_mode (c.LmxGraph@: g; c.Lmx@: formals; c.Lmx@: structure; size_t@: from; int: pure; int@: reason) int
'''),
        (r'''    if: from = 0
        return: 0
    while: i < n
        name := c.lmx_graph_slot_name(g, structure, i)
''',
         r'''    if: from = 0
        return: 0
    if: reason != 0
        reason[0] := 0
    ---
    while: i < n
        name := c.lmx_graph_slot_name(g, structure, i)
'''),
        (r'''        slot := i
        if: name != 0
            slot := lmx_graph_formal_ordinal(g, formals, name)
        if: slot >= width
            return: 0
''',
         r'''        slot := i
        if: name != 0
            slot := lmx_graph_formal_ordinal(g, formals, name)
            if: slot >= width && reason != 0
                reason[0] := 1
            ---
        ---
        if: slot >= width
            return: 0
'''),
        (r'''    return: lmx_graph_bind_fields_mode(g, formals, structure, from, 0)
''',
         r'''    return: lmx_graph_bind_fields_mode(g, formals, structure, from, 0, 0)
'''),
        (r'''    if: lmx_graph_bind_fields_mode(g, args, raw, from, 1) = 0
''',
         r'''    if: lmx_graph_bind_fields_mode(g, args, raw, from, 1, 0) = 0
'''),
        (r'''c.lmx_graph_get_in(g, expression, 0U)), from, 1)
''',
         r'''c.lmx_graph_get_in(g, expression, 0U)), from, 1, 0)
'''),
        (r'''    int: status 0
    if: data = 0
        data := code
''',
         r'''    int: status 0
    int: reason 0
    if: data = 0
        data := code
'''),
        (r'''    if: status = 0 && args != 0
        if: lmx_graph_bind_fields(g, data, args, from) = 0
            status := 5
        ---
    ---
''',
         r'''    if: status = 0 && args != 0
        reason := 0
        if: lmx_graph_bind_fields_mode(g, data, args, from, 0, @ reason) = 0
            # The fields do not give the formals of the data. A named field that names no formal is the refusal of a
            # requirement (3, as lmx_graph_work_require answers it); any other miss -- an extra position, a field
            # supplied twice, a required formal not supplied -- is 5.
            status := 5
            if: reason != 0
                status := 3
            ---
        ---
    ---
'''),
    ],
}


def apply(rel, edits):
    text = (PKG / "base" / rel).read_bytes().decode("utf-8")
    for number, (old, new) in enumerate(edits, 1):
        count = text.count(old)
        if count != 1:
            raise SystemExit("%s edit %d: anchor found %d times:\n%s" % (rel, number, count, old[:160]))
        text = text.replace(old, new)
    (PKG / "out" / rel).parent.mkdir(parents=True, exist_ok=True)
    (PKG / "out" / rel).write_bytes(text.encode("utf-8"))
    base = (PKG / "base" / rel).read_bytes()
    print("%s: %d edits; base %s... -> out %s...; lines %d -> %d" % (
        rel, len(edits), hashlib.sha256(base).hexdigest()[:16], hashlib.sha256(text.encode("utf-8")).hexdigest()[:16],
        base.count(b"\n"), text.count("\n")))


def expectation():
    """The AFTER block of the dump for q: `@: q int` becomes `@: q int 0`; the source part of the expected file keeps
    the declaration `@: q int`."""
    base = (PKG / "base" / EXPECTED).read_bytes().decode("utf-8")
    # The file: `---`, the AFTER block, `---`, the source as the dumper prints it.
    _, after, source = base.split("---\n", 2)
    assert after.count("        @: q int\n") == 1 and source.count("@: q int") == 0, (after.count("        @: q int\n"), source.count("@: q int"))
    text = "---\n" + after.replace("        @: q int\n", "        @: q int 0\n") + "---\n" + source
    (PKG / "out" / EXPECTED).parent.mkdir(parents=True, exist_ok=True)
    (PKG / "out" / EXPECTED).write_bytes(text.encode("utf-8"))
    print("%s: AFTER for q `@: q int` -> `@: q int 0`; base %s... -> out %s..." % (
        EXPECTED, hashlib.sha256(base.encode("utf-8")).hexdigest()[:16], hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]))


def main():
    place = "--place" in sys.argv[1:]
    for rel, edits in EDITS.items():
        apply(rel, edits)
    expectation()
    if place:
        for rel in list(EDITS) + [EXPECTED]:
            data = (PKG / "out" / rel).read_bytes()
            have = (REPO / rel).read_bytes()
            if have not in (data, (PKG / "base" / rel).read_bytes()):
                raise SystemExit("neither HEAD nor the candidate in the repository: " + rel)
            shutil.copyfile(PKG / "out" / rel, REPO / rel)
        print("placed into the repository")


if __name__ == "__main__":
    main()
