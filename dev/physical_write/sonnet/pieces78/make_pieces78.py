"""Pieces 7 and 8 of the physical write (OPUS-SONNET-PW-PIECES78-20261130-01), as dry copies and one patch.

    python -I -B dev/physical_write/sonnet/pieces78/make_pieces78.py

Reads selfbuild/ (graph_fn_data_typed from the dry copy of the bound assertions) and writes, under this directory,
tools/build.lm2, tests/dyn/*.lm2 and pieces78.patch (against selfbuild/). Nothing is built or run.
"""
from pathlib import Path
import difflib
import re

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
NL = "\n"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def once(text, old, new):
    assert text.count(old) == 1, old[:100]
    return text.replace(old, new)


# ---- piece 7: the export lists --------------------------------------------------------------------------------------
REMOVED = {"graph_names": ["lmx_graph_index_store"],
           "graph_run_names": ["lmx_graph_store_path_int", "lmx_graph_store_path_reference",
                               "lmx_graph_path_int_store", "lmx_graph_path_reference_store",
                               "lmx_graph_store_path_scalar"]}
ADDED = {"graph_names": [], "graph_run_names": ["lmx_graph_path_write_value", "lmx_graph_path_store_value"]}
COUNTS = {"graph_names": (116, 115, "lmx_graph"), "graph_run_names": (98, 95, "lmx_graph_run")}


def export_list(text, name):
    lines = text.split(NL)
    entry = re.compile(r'^    %s\[(\d+)\] := "(\w+)"$' % name)
    found = [(i, entry.match(l)) for i, l in enumerate(lines) if entry.match(l)]
    first, last = found[0][0], found[-1][0]
    old_count, new_count, module = COUNTS[name]
    assert [int(m.group(1)) for _, m in found] == list(range(old_count)), name
    assert last - first + 1 == old_count, name
    names = [m.group(2) for _, m in found]
    for removed in REMOVED[name]:
        assert names.count(removed) == 1, removed
    kept = [n for n in names if n not in REMOVED[name]] + ADDED[name]
    assert len(kept) == new_count and len(set(kept)) == new_count, (name, len(kept))
    lines[first:last + 1] = ['    %s[%d] := "%s"' % (name, i, n) for i, n in enumerate(kept)]
    text = NL.join(lines)
    text = once(text, "    char@@: %s c.calloc(%dU, sizeof(char@))\n" % (name, old_count),
                "    char@@: %s c.calloc(%dU, sizeof(char@))\n" % (name, new_count))
    text = once(text, '"%s", %s, %d, 1) != 0' % (module, name, old_count),
                '"%s", %s, %d, 1) != 0' % (module, name, new_count))
    moves = [(names.index(n), kept.index(n), n) for n in names if n in kept and names.index(n) != kept.index(n)]
    print(name, old_count, "->", new_count)
    for removed in REMOVED[name]:
        print("  removed [%d] %s" % (names.index(removed), removed))
    for added in ADDED[name]:
        print("  added   [%d] %s" % (kept.index(added), added))
    print("  renumbered:", " ".join("%d->%d" % (a, b) for a, b, _ in moves))
    return text


# ---- piece 8: graph_fn_data_typed -----------------------------------------------------------------------------------
def typed_data(text):
    text = once(text, "    @: code_array c.LmxArray 0\n    int: number 0\n    if: holder = 0",
                "    @: code_array c.LmxArray 0\n    @: written void 0\n    @: written_pool c.LmxPool 0\n"
                "    @: scalar_pool c.LmxPool 0\n    int: number 0\n    if: holder = 0")
    text = once(text, r"""    if: c.lmx_graph_index_write(g, (cast: (@: void) protected_node), 0, (cast: (@: void) target)) = 0 || c.lmx_graph_get_in(g, protected_node, 0U) != scalar || (cast: (c.LmxEntry) c.lmx_native_entry(arena, protected_node)) != (cast: (c.LmxEntry) c.fd_callback)
        return: 166
""", r"""    # An index write is a physical write (the book, #correspondence-stability; the plan v3, §21.18): a node of the
    # immutable type takes it too. Element 0 becomes the address of target, and the native entry stays.
    if: c.lmx_graph_index_write(g, (cast: (@: void) protected_node), 0, (cast: (@: void) target)) != 0
        return: 166
    if: c.lmx_graph_get_in(g, protected_node, 0U) != (cast: (@: void) target)
        return: 166
    if: (cast: (c.LmxEntry) c.lmx_native_entry(arena, protected_node)) != (cast: (c.LmxEntry) c.fd_callback)
        return: 166
""")
    return once(text, r"""    if: c.lmx_graph_index_write(g, (cast: (@: void) holder), 0, scalar) = 0 || c.lmx_graph_get_in(g, holder, 0U) != (cast: (@: void) target)
        return: 169
""", r"""    # A profile scalar by index gives a new cell of the mutable FOREIGN type with the ABI and the profile of the
    # scalar's pool, a copy of its bytes (table 3.1, rule c); the scalar stays.
    if: c.lmx_graph_index_write(g, (cast: (@: void) holder), 0, scalar) != 0
        return: 169
    written := c.lmx_graph_get_in(g, holder, 0U)
    written_pool := c.lmx_range_cell_pool(arena, written)
    scalar_pool := c.lmx_range_cell_pool(arena, scalar)
    if: written = scalar || written = (cast: (@: void) target) || written_pool = 0 || scalar_pool = 0
        return: 182
    if: written_pool\type != c.LMX_TYPE_FOREIGN || written_pool\scalar_abi != scalar_pool\scalar_abi
        return: 182
    if: written_pool\profile != scalar_pool\profile
        return: 182
    if: c.memcmp(written, @ precise, abi\size) != 0 || c.memcmp(scalar, @ precise, abi\size) != 0
        return: 182
    # target goes back into the holder: the lines below read it there.
    if: c.lmx_graph_index_write(g, (cast: (@: void) holder), 0, (cast: (@: void) target)) != 0
        return: 183
    if: c.lmx_graph_get_in(g, holder, 0U) != (cast: (@: void) target)
        return: 183
""")


# ---- piece 8: graph_mutation ----------------------------------------------------------------------------------------
PATHS_NEW = r"""    # A step is a word: the name of the element a path write makes.
    step_x := c.lmx_graph_word(g, "x", 1U)
    step_p := c.lmx_graph_word(g, "p", 1U)
    step_u := c.lmx_graph_word(g, "u", 1U)
    step_r := c.lmx_graph_word(g, "r", 1U)
    if: step_x = 0 || step_p = 0 || step_u = 0 || step_r = 0
        return: 1
    status := c.lmx_graph_path_write_value(g, source, 0U, step_x, c.lmx_graph_int(g, 9))
    now := c.lmx_graph_get_in(g, source, 0U)
    value := 0
    ok := (cast: (int) (status = 0 && now != x && c.lmx_graph_value_int(g, now, @ value) = 0 && value = 9))
    ok := (cast: (int) (ok != 0 && c.lmx_graph_name_of(g, now) = c.lmx_graph_name_of(g, x)))
    fails := fails + gm_report("int-path-write-replaces-the-fragment", ok)
    ok := (cast: (int) (c.lmx_graph_get_in(g, holder, 0U) = x && c.lmx_graph_value_int(g, x, @ value) = 0 && value = 1))
    fails := fails + gm_report("int-path-write-keeps-the-other-holder", ok)
    status := c.lmx_graph_path_write_value(g, source, 1U, step_p, (cast: (@) second))
    now := c.lmx_graph_get_in(g, source, 1U)
    ok := (cast: (int) (status = 0 && now != p && c.lmx_graph_target(g, now) = (cast: (@) second)))
    ok := (cast: (int) (ok != 0 && c.lmx_graph_name_of(g, now) = c.lmx_graph_name_of(g, p)))
    fails := fails + gm_report("reference-path-write-replaces-the-fragment", ok)
    ok := (cast: (int) (c.lmx_graph_get_in(g, holder, 1U) = p && c.lmx_graph_target(g, p) = (cast: (@) first)))
    fails := fails + gm_report("reference-path-write-keeps-the-other-holder", ok)
    status := c.lmx_graph_path_write_value(g, source, 2U, step_u, c.lmx_graph_int(g, 4))
    now := c.lmx_graph_get_in(g, source, 2U)
    ok := (cast: (int) (status = 0 && now != u && c.lmx_graph_kind(g, now) = 1))
    ok := (cast: (int) (ok != 0 && c.lmx_graph_value_int(g, now, @ value) = 0 && value = 4))
    ok := (cast: (int) (ok != 0 && c.lmx_graph_name_of(g, now) = c.lmx_graph_intern("u", 1U)))
    fails := fails + gm_report("place-without-value-path-write-replaces-the-fragment", ok)
    # A field whose element is a profile-scalar value cell (the named cells of a merge result): a new cell of the
    # value's scalar type replaces the fragment (table 3.1, rule c); the other holder keeps the old cell and its
    # value 3.
    if: c.lmx_graph_number(g, "3U", 2U, @ sc, @ n) != 2 || c.lmx_graph_number(g, "4U", 2U, @ four, @ n) != 2
        return: 1
    if: c.lmx_graph_name(g, sc, "r", 1U) != 0 || c.lmx_graph_put_in(g, source, 3U, sc) != 0 || c.lmx_graph_put_in(g, holder, 2U, sc) != 0
        return: 1
    status := c.lmx_graph_path_write_value(g, source, 3U, step_r, four)
    now := c.lmx_graph_get_in(g, source, 3U)
    pu := (cast: (unsigned@) now)
    pv := (cast: (unsigned@) sc)
    ok := (cast: (int) (status = 0 && now != sc && now != four && now != 0 && \pu = 4U))
    ok := (cast: (int) (ok != 0 && c.lmx_graph_name_of(g, now) = c.lmx_graph_name_of(g, sc)))
    fails := fails + gm_report("profile-scalar-path-write-replaces-the-fragment", ok)
    ok := (cast: (int) (c.lmx_graph_get_in(g, holder, 2U) = sc && \pv = 3U))
    fails := fails + gm_report("profile-scalar-path-write-keeps-the-other-holder", ok)
    # A value of another type than the former cell of the field: the new cell has the type of the value -- the pool of
    # the double, not the pool of the former unsigned cell (table 3.1, rule c; Fable 9.9).
    if: c.lmx_graph_number(g, "5.5", 3U, @ ratio, @ n) != 2
        return: 1
    status := c.lmx_graph_path_write_value(g, source, 3U, step_r, ratio)
    now := c.lmx_graph_get_in(g, source, 3U)
    pd := (cast: (double@) now)
    ok := (cast: (int) (status = 0 && now != 0 && now != ratio && \pd = (cast: (double) 5.5)))
    ok := (cast: (int) (ok != 0 && c.lmx_range_cell_pool(arena, now) = c.lmx_range_cell_pool(arena, ratio)))
    ok := (cast: (int) (ok != 0 && c.lmx_range_cell_pool(arena, now) != c.lmx_range_cell_pool(arena, sc)))
    ok := (cast: (int) (ok != 0 && c.lmx_graph_name_of(g, now) = c.lmx_graph_name_of(g, sc)))
    fails := fails + gm_report("scalar-path-write-takes-the-type-of-the-value", ok)
    # The unchecked entry of native L2 (lmx_graph_path_store_value) makes the same elements: an int gives a new int
    # cell, the number 0 gives {int 0}, a null reference gives a pointer record of its kind that holds zero (table 3.1,
    # rules b and d; Fable 9.9). The other holder keeps x and p.
    status := c.lmx_graph_path_store_value(g, source, 0U, step_x, c.lmx_graph_int(g, 11))
    now := c.lmx_graph_get_in(g, source, 0U)
    ok := (cast: (int) (status = 0 && c.lmx_graph_kind(g, now) = 1 && c.lmx_graph_value_int(g, now, @ value) = 0))
    ok := (cast: (int) (ok != 0 && value = 11 && c.lmx_graph_name_of(g, now) = c.lmx_graph_name_of(g, x)))
    ok := (cast: (int) (ok != 0 && c.lmx_graph_get_in(g, holder, 0U) = x))
    fails := fails + gm_report("unchecked-int-path-write-replaces-the-fragment", ok)
    status := c.lmx_graph_path_store_value(g, source, 1U, step_p, c.lmx_graph_int(g, 0))
    now := c.lmx_graph_get_in(g, source, 1U)
    value := 1
    ok := (cast: (int) (status = 0 && c.lmx_graph_kind(g, now) = 1 && c.lmx_graph_value_int(g, now, @ value) = 0))
    ok := (cast: (int) (ok != 0 && value = 0 && c.lmx_graph_name_of(g, now) = c.lmx_graph_name_of(g, p)))
    ok := (cast: (int) (ok != 0 && c.lmx_graph_get_in(g, holder, 1U) = p))
    fails := fails + gm_report("unchecked-path-write-of-zero-gives-an-int", ok)
    status := c.lmx_graph_path_store_value(g, source, 1U, step_p, c.lmx_graph_reference_holding(g, 6, 0))
    now := c.lmx_graph_get_in(g, source, 1U)
    ok := (cast: (int) (status = 0 && c.lmx_graph_kind(g, now) = 6 && c.lmx_arena_pointer_void_read(now) = 0))
    ok := (cast: (int) (ok != 0 && c.lmx_graph_name_of(g, now) = c.lmx_graph_name_of(g, p)))
    fails := fails + gm_report("unchecked-path-write-keeps-the-kind-of-a-null-structure-reference", ok)
    status := c.lmx_graph_path_store_value(g, source, 1U, step_p, c.lmx_graph_reference_holding(g, 5, 0))
    now := c.lmx_graph_get_in(g, source, 1U)
    ok := (cast: (int) (status = 0 && c.lmx_graph_kind(g, now) = 5 && c.lmx_arena_pointer_void_read(now) = 0))
    ok := (cast: (int) (ok != 0 && c.lmx_graph_name_of(g, now) = c.lmx_graph_name_of(g, p)))
    fails := fails + gm_report("unchecked-path-write-keeps-the-kind-of-a-null-int-reference", ok)
"""


def mutation(text):
    text = once(text, "# fragment»): the int and the reference route, through the kernel's two path entries; Source and Holder hold the\n"
                      "# same int cell x and the same reference cell p; Source's third field is an int place without a value.\n",
                "# fragment»): int, reference and scalar values through the kernel's two path entries, the checked one and that of\n"
                "# native L2; Source and Holder hold the same int cell x and the same reference cell p; Source's third field is an\n"
                "# int place without a value.\n")
    text = once(text, "    unsigned@: pv 0\n",
                "    unsigned@: pv 0\n    double@: pd 0\n    @: ratio void 0\n    @: step_x void 0\n    @: step_p void 0\n"
                "    @: step_u void 0\n    @: step_r void 0\n    int: ok 0\n")
    start = text.index("    status := c.lmx_graph_store_path_int(g, source, 0U, 9)\n")
    last = '    fails := fails + gm_report("unchecked-reference-path-write-takes-the-typed-null",'
    stop = text.index("\n", text.index(last)) + 1
    assert text.count(last) == 1
    text = text[:start] + PATHS_NEW + text[stop:]
    return once(text, "    status := c.lmx_graph_index_store(g, (cast: (@) view), 0 - 1, (cast: (@) second))\n",
                "    status := c.lmx_graph_reference_index_store(g, view, (cast: (ullong) 1), 1, (cast: (@) second))\n")


# ---- piece 8: graph_scalar_working ----------------------------------------------------------------------------------
PROTECTED_NEW = r"""    # `data\x := data\y` over data whose x is immutable (the book, #qualification; the plan v3, §21.18; Fable
    # 9.7): a path write is physical, so the launch answers 0. immutable_x keeps its bytes and its context. Element 0
    # takes a new cell of y's pool with y's bytes, the context of y's cell (its ref on the new cell) and the name x;
    # y and saved stay.
    if: c.lmx_graph_launch_value(g, 0, immutable_data, 0, protected_code, @ returned) != 0
        return: 132
    if: c.memcmp(immutable_x, @ zero, abi\size) != 0
        return: 132
    if: c.memcmp((cast: (const: @: void) context), (cast: (const: @: void) (@ before)), c.sizeof(c.LmxWalkValue)) != 0
        return: 132
    written := c.lmx_graph_get(immutable_data, 0U)
    if: written = immutable_x || written = y
        return: 132
    if: gs_expect(@ arena, written, abi, alias_source, model_a, physical, @ precise) != 0
        return: 132
    if: c.lmx_range_cell_pool(@ arena, written) != c.lmx_range_cell_pool(@ arena, y)
        return: 132
    if: c.lmx_graph_name_of(g, written) != c.lmx_graph_intern("x", 1U)
        return: 132
    ctx_y := c.lmx_value_cell_context(@ arena, y)
    ctx_new := c.lmx_value_cell_context(@ arena, written)
    c.memcpy((cast: (@: void) expected_p), (cast: (const: @: void) ctx_y), c.sizeof(c.LmxWalkValue))
    expected_p\ref := written
    if: c.memcmp((cast: (const: @: void) ctx_new), (cast: (const: @: void) expected_p), c.sizeof(c.LmxWalkValue)) != 0
        return: 132
    if: gs_expect(@ arena, y, abi, alias_source, model_a, physical, @ precise) != 0
        return: 132
    if: gs_expect(@ arena, saved, abi, source, model_b, physical, @ zero) != 0
        return: 132
    # A path write whose source is an immutable scalar (Fable 9.9): the field takes a new cell of the mutable type with
    # the same bytes and the field's name; the source keeps its bytes and its context.
    captured := c.lmx_walk_value_foreign_capture(@ arena, y, 0 - c.LMX_TYPE_FOREIGN, abi, physical, ctx_y, @ boxed_y)
    if: captured != c.LMX_WALK_OK
        return: 136
    immutable_y := boxed_y\ref
    ctx_new := c.lmx_value_cell_context(@ arena, immutable_y)
    if: immutable_y = 0 || ctx_new = 0 || c.lmx_range_type_of(@ arena, immutable_y) != 0 - c.LMX_TYPE_FOREIGN
        return: 136
    c.memcpy((cast: (@: void) (@ before)), (cast: (const: @: void) ctx_new), c.sizeof(c.LmxWalkValue))
    if: c.lmx_graph_path_write_value(g, immutable_data, 0U, c.lmx_graph_word(g, "x", 1U), immutable_y) != 0
        return: 136
    written := c.lmx_graph_get(immutable_data, 0U)
    written_pool := c.lmx_range_cell_pool(@ arena, written)
    if: written = immutable_y || written_pool = 0 || written_pool\type != c.LMX_TYPE_FOREIGN
        return: 136
    if: written_pool\scalar_abi != abi || written_pool\profile != physical
        return: 136
    if: c.memcmp(written, @ precise, abi\size) != 0
        return: 136
    if: c.lmx_graph_name_of(g, written) != c.lmx_graph_intern("x", 1U)
        return: 136
    if: c.memcmp(immutable_y, @ precise, abi\size) != 0
        return: 136
    if: c.memcmp((cast: (const: @: void) ctx_new), (cast: (const: @: void) (@ before)), c.sizeof(c.LmxWalkValue)) != 0
        return: 136
    # A profile-scalar cell that holds no value (its context has present 0) has no element, as the other places without
    # a value: the path write answers 4, and the element of the holder stays (table 3.1, rule c; Fable,
    # OPUS-FABLE-PW-CODE-20261130-03, F2).
    unfilled := gs_cell(g, "unfilled", abi, source, model_b, physical, 0)
    ctx_new := c.lmx_value_cell_context(@ arena, unfilled)
    if: unfilled = 0 || ctx_new = 0 || ctx_new\present != 0
        return: 137
    if: c.lmx_graph_path_write_value(g, immutable_data, 0U, c.lmx_graph_word(g, "x", 1U), unfilled) != 4
        return: 137
    if: c.lmx_graph_get(immutable_data, 0U) != written
        return: 137
"""


def scalar(text):
    text = once(text, "    c.LmxWalkValue: before\n    c.LmxWalkValue: absent\n",
                "    c.LmxWalkValue: before\n    c.LmxWalkValue: absent\n    c.LmxWalkValue: boxed_y\n"
                "    c.LmxWalkValue: expected\n    @: expected_p c.LmxWalkValue @ expected\n"
                "    @: ctx_y c.LmxWalkValue 0\n    @: ctx_new c.LmxWalkValue 0\n    @: written void 0\n"
                "    @: written_pool c.LmxPool 0\n    @: immutable_y void 0\n    @: unfilled void 0\n"
                "    int: captured 0\n")
    start = text.index("    if: c.lmx_graph_launch_value(g, 0, immutable_data, 0, protected_code, @ returned) != 4 ")
    stop = text.index("        return: 132\n", start) + len("        return: 132\n")
    return text[:start] + PROTECTED_NEW + text[stop:]


# ---- write the copies and the patch ---------------------------------------------------------------------------------
build = read("selfbuild/tools/build.lm2")
for name in ("graph_names", "graph_run_names"):
    build = export_list(build, name)
copies = {
    "tools/build.lm2": build,
    "tests/dyn/graph_fn_data_typed.lm2": typed_data(read("dev/physical_write/sonnet/selftest-dry/graph_fn_data_typed.lm2")),
    "tests/dyn/graph_mutation.lm2": mutation(read("selfbuild/tests/dyn/graph_mutation.lm2")),
    "tests/dyn/graph_scalar_working.lm2": scalar(read("selfbuild/tests/dyn/graph_scalar_working.lm2")),
}
patch = []
for path, text in copies.items():
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline=NL)
    before = read("selfbuild/" + path)
    patch += difflib.unified_diff(before.splitlines(True), text.splitlines(True), "a/selfbuild/" + path,
                                  "b/selfbuild/" + path)
(OUT / "pieces78.patch").write_text("".join(patch), encoding="utf-8", newline=NL)

long = [l for l in patch if l.startswith("+") and not l.startswith("+++") and len(l.rstrip(NL)) - 1 > 120]
print("added lines over 120 characters:", len(long))
for line in long:
    print("   ", len(line) - 2, line.strip()[:90])
