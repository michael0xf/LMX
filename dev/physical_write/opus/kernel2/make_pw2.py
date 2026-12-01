r"""opus, 2026-11-30: the candidate of the second physical-write design (dev/physical_write/opus/DESIGN-PHYSICAL-WRITE-2.md,
draft 5 with the debt wording a5434392d; Fable 9.15-9.19). Over the published base (17ef30dab): kernel run ea55840d,
graph 54ffb461, walk da21b813, emitter 242bc66d; the self-tests graph_fn_data_typed 2110681b, graph_scalar_working
010bbcb7.

- 2.1 lmx_graph.lm2: lmx_graph_write_element -- the address checks of the element write and lmx_graph_slot_store;
  lmx_graph_write_slot becomes the barrier of immutability, then lmx_graph_write_element. lmx_graph_replace_leaf (run)
  and lmx_graph_index_write_parts write by lmx_graph_write_element; the publication keeps lmx_graph_write_slot.
- 2.2 lmx_walk_values.lm2: lmx_walk_value_prepare_scalar_place and lmx_walk_value_store_place take the parameter
  barrier; the former functions are barrier 1. lmx_graph_run.lm2: lmx_graph_scalar_store_place (barrier parameter),
  lmx_graph_scalar_store_cell is barrier 1; lmx_graph_store_path_scalar stores into its fresh cell with barrier 0.
- 2.3 lmx_graph_run.lm2 and l2_graph_tool.lm2: the choice of contract 2 for a place of kind 6 goes from the shared branch
  of the bare name and the path; lmx_graph_group_expression: a group whose one field is a declaration form
  (lmx_graph_declaration_place_name, the proved declaring contract; Fable 9.20) is no expression. The index form stays.
- 2.4 lmx_graph_run.lm2: lmx_graph_place_type (the record lmx_graph_binding_leaf selects; the kind by the base of the
  full type; a declaration record by lmx_graph_own_kind); lmx_graph_int_typed and lmx_graph_reference_holding_typed
  make the new record with the full type of the place; lmx_graph_eval_assignment, lmx_graph_store_path_int,
  lmx_graph_path_int_store, lmx_graph_store_path_reference and lmx_graph_path_reference_store use them.
- Self-tests: graph_fn_data_typed :368 (the immutable node takes target), graph_scalar_working :437 (Protected answers
  0, the fresh cell of type -FOREIGN holds y's bytes, immutable_x stays).
tools/build.lm2: walk_value_names grows from 200 to 202 (the two new walker entries), so the build runs
build-self first (to_fable2_fast_build.md:47).

    python -I make_pw2.py REPO OUT_DIR
writes OUT_DIR/src/l2src/{lmx_graph_run,lmx_graph,lmx_walk_values,l2_graph_tool,l2_graph_build}.lm2,
OUT_DIR/tests/dyn/{graph_fn_data_typed,graph_scalar_working}.lm2, OUT_DIR/pw2.patch and OUT_DIR/inputs.sha256 (the
published one with the rows of the changed files); REPO is not changed.
"""
import difflib
import hashlib
import io
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
SRC = {
    "run": "src/l2src/lmx_graph_run.lm2",
    "graph": "src/l2src/lmx_graph.lm2",
    "walk": "src/l2src/lmx_walk_values.lm2",
    "tool": "src/l2src/l2_graph_tool.lm2",
    "fdt": "tests/dyn/graph_fn_data_typed.lm2",
    "gsw": "tests/dyn/graph_scalar_working.lm2",
    "tools": "tools/build.lm2",
}
BASE = {"run": "ea55840d32444b52", "graph": "54ffb461", "walk": "da21b813", "tool": "242bc66d", "fdt": "2110681b",
        "gsw": "010bbcb7", "tools": "5cf3c719"}
text = {k: io.open(repo / "selfbuild" / p, encoding="utf-8", newline="").read() for k, p in SRC.items()}
base = dict(text)
for k in text:
    h = hashlib.sha256(text[k].encode("utf-8")).hexdigest()
    if not h.startswith(BASE[k]):
        raise SystemExit("%s: base %s, expected %s" % (k, h[:16], BASE[k]))


def put(key, old, new):
    n = text[key].count(old)
    if n != 1:
        raise SystemExit("%s: not unique (%d): %r" % (key, n, old[:90]))
    text[key] = text[key].replace(old, new)


# ---------------------------------------------------------------- 2.1, lmx_graph.lm2
put("graph", r"""# The checked element write (runtime replacement, separate from the constructor's raw put): a writable element of a
# node of this arena, then the same void* store, without a requirement on the stored address,
# (lmx_graph_slot_store) with the index it has checked. The write takes effect on its element and keeps every native
# entry (kernel-implementation §6.5).
fn: lmx_graph_write_slot (c.LmxGraph@: g; c.Lmx@: holder; size_t: index; @: value) int
    c.LmxArena@: arena 0
    @: cell void 0
    c.LmxPointerCellRead: read 0
    c.LmxPointerCellWrite: write 0
    if: g = 0
        return: 1
    arena := (cast: (c.LmxArena@) g\arena)
    if: c.lmx_graph_node_in(arena, (cast: (@) holder)) = 0
        return: 1
    cell := c.lmx_graph_cell_in(arena, holder, index)
    if: cell = 0 || c.lmx_value_cell_access(arena, cell, @ read, @ write) != 0 || write = 0 || c.lmx_range_write_exact_blocked(arena, cell, 0, 0, 0U) != 0
        return: 1
return: lmx_graph_slot_store(g, holder, index, value)""",
    r"""# The checked element write (runtime replacement, separate from the constructor's raw put): a writable element of a
# node of this arena, then the same void* store, without a requirement on the stored address,
# (lmx_graph_slot_store) with the index it has checked. The write takes effect on its element and keeps every native
# entry (kernel-implementation §6.5). No modifier is checked: a write into the clean graph (S\x := v) and the physical
# write by the array rules (S[n] := v) take this write (the second physical-write design, 2.1; the book
# #receiver-replacement). 0, or 1.
fn: lmx_graph_write_element (c.LmxGraph@: g; c.Lmx@: holder; size_t: index; @: value) int
    c.LmxArena@: arena 0
    @: cell void 0
    c.LmxPointerCellRead: read 0
    c.LmxPointerCellWrite: write 0
    if: g = 0
        return: 1
    arena := (cast: (c.LmxArena@) g\arena)
    if: c.lmx_graph_node_in(arena, (cast: (@) holder)) = 0
        return: 1
    cell := c.lmx_graph_cell_in(arena, holder, index)
    if: cell = 0 || c.lmx_value_cell_access(arena, cell, @ read, @ write) != 0 || write = 0
        return: 1
    return: lmx_graph_slot_store(g, holder, index, value)
end: lmx_graph_write_element

# The same write behind the barrier of immutability (lmx_range_write_exact_blocked: an immutable type of the element,
# a sealed profile) -- the publication of a constructed field (lmx_graph_publish), which is no assignment. 0, or 1.
fn: lmx_graph_write_slot (c.LmxGraph@: g; c.Lmx@: holder; size_t: index; @: value) int
    c.LmxArena@: arena 0
    @: cell void 0
    if: g = 0
        return: 1
    arena := (cast: (c.LmxArena@) g\arena)
    if: c.lmx_graph_node_in(arena, (cast: (@) holder)) = 0
        return: 1
    cell := c.lmx_graph_cell_in(arena, holder, index)
    if: cell != 0 && c.lmx_range_write_exact_blocked(arena, cell, 0, 0, 0U) != 0
        return: 1
return: lmx_graph_write_element(g, holder, index, value)""")
put("graph", r"""    if: lmx_graph_write_slot(g, inner, (cast: (size_t) magnitude), address) != 0
        return: 4""",
    r"""    if: lmx_graph_write_element(g, inner, (cast: (size_t) magnitude), address) != 0
        return: 4""")

# ---------------------------------------------------------------- 2.2, lmx_walk_values.lm2
put("walk", r"""# Prepare the same scalar write for a working Value or an explicit physical place.
# No payload, companion or working record changes until the caller commits it.
fn: lmx_walk_value_prepare_scalar_store (c.LmxArena@: arena; c.LmxWalkPlace@: place; c.LmxWalkValue@: value; c.LmxWalkValue@: out) int
""", r"""# Prepare the same scalar write for a working Value or an explicit physical place.
# No payload, companion or working record changes until the caller commits it.
fn: lmx_walk_value_prepare_scalar_store (c.LmxArena@: arena; c.LmxWalkPlace@: place; c.LmxWalkValue@: value; c.LmxWalkValue@: out) int
    return: lmx_walk_value_prepare_scalar_place(arena, place, value, out, 1)
end: lmx_walk_value_prepare_scalar_store

# The same preparation; barrier 0 leaves out the barrier of immutability -- a write into the clean graph, into the fresh
# cell of an immutable place (lmx_graph_scalar_store_place; the second physical-write design, 2.2: it checks no
# modifier).
fn: lmx_walk_value_prepare_scalar_place (c.LmxArena@: arena; c.LmxWalkPlace@: place; c.LmxWalkValue@: value; c.LmxWalkValue@: out; int: barrier) int
""")
put("walk", r"""    context := c.lmx_value_cell_context(arena, place\address)
    if: context = 0
        return: c.LMX_WALK_INVALID
    if: c.lmx_range_write_exact_blocked(arena, place\address, 0, 0, 0U) != 0
        return: c.LMX_WALK_THROWN + c.LMX_WALK_NAME_INTERPRETER
    status := lmx_walk_value_receive_scalar(value, place\type, (cast: (const: c.LmxScalarABI@) pool\scalar_abi), received_p)""",
    r"""    context := c.lmx_value_cell_context(arena, place\address)
    if: context = 0
        return: c.LMX_WALK_INVALID
    if: barrier != 0 && c.lmx_range_write_exact_blocked(arena, place\address, 0, 0, 0U) != 0
        return: c.LMX_WALK_THROWN + c.LMX_WALK_NAME_INTERPRETER
    status := lmx_walk_value_receive_scalar(value, place\type, (cast: (const: c.LmxScalarABI@) pool\scalar_abi), received_p)""")
put("walk", r"""    c.memcpy((cast: (@) out), (cast: (const: @) received_p), c.sizeof(c.LmxWalkValue))
    return: c.LMX_WALK_OK
end: lmx_walk_value_prepare_scalar_store""",
    r"""    c.memcpy((cast: (@) out), (cast: (const: @) received_p), c.sizeof(c.LmxWalkValue))
    return: c.LMX_WALK_OK
end: lmx_walk_value_prepare_scalar_place""")
put("walk", r"""# The physical writer may describe a native typed working cell. Admission,
# numeric storage, pointer context and write barriers remain the same operation.
fn: lmx_walk_value_store_with_writer (c.LmxArena@: arena; c.LmxWalkPlace@: place; c.LmxWalkValue@: value; c.LmxPointerCellWrite: write) int
""", r"""# The physical writer may describe a native typed working cell. Admission,
# numeric storage, pointer context and write barriers remain the same operation.
fn: lmx_walk_value_store_with_writer (c.LmxArena@: arena; c.LmxWalkPlace@: place; c.LmxWalkValue@: value; c.LmxPointerCellWrite: write) int
    return: lmx_walk_value_store_place(arena, place, value, write, 1)
end: lmx_walk_value_store_with_writer

# The same store; barrier 0 leaves out the barrier of immutability (lmx_graph_scalar_store_place; the second
# physical-write design, 2.2).
fn: lmx_walk_value_store_place (c.LmxArena@: arena; c.LmxWalkPlace@: place; c.LmxWalkValue@: value; c.LmxPointerCellWrite: write; int: barrier) int
""")
put("walk", r"""    if: value\present = 0 || place\address = 0 || place\descriptor != 0
        return: c.LMX_WALK_INVALID
    if: c.lmx_range_write_exact_blocked(arena, place\address, 0, 0, 0U) != 0
        return: c.LMX_WALK_THROWN + c.LMX_WALK_NAME_INTERPRETER
    int: base_type c.lmx_type_base(place\type)
    if: base_type = c.LMX_TYPE_FOREIGN
        scalar_pool := c.lmx_range_cell_pool(arena, place\address)
        status := lmx_walk_value_prepare_scalar_store(arena, place, value, received_p)""",
    r"""    if: value\present = 0 || place\address = 0 || place\descriptor != 0
        return: c.LMX_WALK_INVALID
    if: barrier != 0 && c.lmx_range_write_exact_blocked(arena, place\address, 0, 0, 0U) != 0
        return: c.LMX_WALK_THROWN + c.LMX_WALK_NAME_INTERPRETER
    int: base_type c.lmx_type_base(place\type)
    if: base_type = c.LMX_TYPE_FOREIGN
        scalar_pool := c.lmx_range_cell_pool(arena, place\address)
        status := lmx_walk_value_prepare_scalar_place(arena, place, value, received_p, barrier)""")
put("walk", r"""    if: place\context != 0
        c.lmx_value_context_copy(place\context, 0)
    ---
    return: c.LMX_WALK_OK
end: lmx_walk_value_store_with_writer""",
    r"""    if: place\context != 0
        c.lmx_value_context_copy(place\context, 0)
    ---
    return: c.LMX_WALK_OK
end: lmx_walk_value_store_place""")

# ---------------------------------------------------------------- 2.2, lmx_graph_run.lm2
put("run", r"""fn: lmx_graph_scalar_store_cell (c.LmxGraph@: g; @: cell; @: raw) int
    c.LmxPool@: pool lmx_graph_scalar_pool(g, cell)
    c.LmxWalkPlace: place
    c.LmxWalkValue: value
    c.LmxWalkValue: received
    c.LmxWalkValue@: received_p @ received
    if: pool = 0 || c.lmx_walk_value_cell(g\arena, raw, @ value) != c.LMX_WALK_OK || c.lmx_walk_cell_place(g\arena, cell, 0, @ place) != c.LMX_WALK_OK
        return: 4
    if: c.lmx_walk_value_prepare_scalar_store(g\arena, @ place, @ value, received_p) != c.LMX_WALK_OK || c.lmx_walk_value_scalar_storage(g\arena, received_p, (cast: (int) pool\type), (cast: (const: c.LmxScalarABI@) pool\scalar_abi)) != c.LMX_WALK_OK
        return: 4
    if: c.lmx_walk_value_store(g\arena, @ place, received_p) != c.LMX_WALK_OK
        return: 4
    return: 0
end: lmx_graph_scalar_store_cell""",
    r"""fn: lmx_graph_scalar_store_cell (c.LmxGraph@: g; @: cell; @: raw) int
    return: lmx_graph_scalar_store_place(g, cell, raw, 1)
end: lmx_graph_scalar_store_cell

# The same store; barrier 0 leaves out the barrier of immutability -- a write into the clean graph, into the fresh cell
# of an immutable place (lmx_graph_store_path_scalar; the second physical-write design, 2.2: it checks no modifier).
fn: lmx_graph_scalar_store_place (c.LmxGraph@: g; @: cell; @: raw; int: barrier) int
    c.LmxPool@: pool lmx_graph_scalar_pool(g, cell)
    c.LmxWalkPlace: place
    c.LmxWalkValue: value
    c.LmxWalkValue: received
    c.LmxWalkValue@: received_p @ received
    c.LmxPointerCellWrite: write c.lmx_pointer_store_known
    if: pool = 0 || c.lmx_walk_value_cell(g\arena, raw, @ value) != c.LMX_WALK_OK || c.lmx_walk_cell_place(g\arena, cell, 0, @ place) != c.LMX_WALK_OK
        return: 4
    if: c.lmx_walk_value_prepare_scalar_place(g\arena, @ place, @ value, received_p, barrier) != c.LMX_WALK_OK || c.lmx_walk_value_scalar_storage(g\arena, received_p, (cast: (int) pool\type), (cast: (const: c.LmxScalarABI@) pool\scalar_abi)) != c.LMX_WALK_OK
        return: 4
    if: c.lmx_walk_value_store_place(g\arena, @ place, received_p, write, barrier) != c.LMX_WALK_OK
        return: 4
    return: 0
end: lmx_graph_scalar_store_place""")
put("run", r"""    if: lmx_graph_scalar_store_cell(g, fresh, value) != 0 || lmx_graph_replace_leaf(g, owner, slot, fresh) != 0
        return: 4""",
    r"""    if: lmx_graph_scalar_store_place(g, fresh, value, 0) != 0 || lmx_graph_replace_leaf(g, owner, slot, fresh) != 0
        return: 4""")

# ---------------------------------------------------------------- 2.1 and 2.4, lmx_graph_run.lm2: the path stores
put("run", r"""# A path write replaces the fragment of the field (the book, #frame-and-graph-assignment: «An explicit
# `S\novalue := 5` replaces the graph fragment at S's selected structural place»): cell, named as the field, goes
# into the slot of the field's leaf -- under its qualifier records at the place lmx_graph_receiving_place gives, as a
# publication does -- through the one element write lmx_graph_write_slot. The former fragment is not touched:""",
    r"""# A write into the clean graph replaces the fragment of the field (the book, #frame-and-graph-assignment: «An explicit
# `S\novalue := 5` replaces the graph fragment at S's selected structural place»): cell, named as the field, goes
# into the slot of the field's leaf -- under its qualifier records at the place lmx_graph_receiving_place gives, as a
# publication does -- through the element write lmx_graph_write_element, which checks no modifier. The former
# fragment is not touched:""")
put("run", r"""fn: lmx_graph_replace_leaf (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int
    c.Lmx@: inner 0
    size_t: at 0U
    if: cell = 0 || lmx_graph_leaf_named(g, owner, slot, cell, @ inner, @ at) != 0
        return: 1
    return: c.lmx_graph_write_slot(g, inner, at, cell)
end: lmx_graph_replace_leaf""",
    r"""fn: lmx_graph_replace_leaf (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; @: cell) int
    c.Lmx@: inner 0
    size_t: at 0U
    if: cell = 0 || lmx_graph_leaf_named(g, owner, slot, cell, @ inner, @ at) != 0
        return: 1
    return: c.lmx_graph_write_element(g, inner, at, cell)
end: lmx_graph_replace_leaf

# The kind and the full type of the place a write into the clean graph replaces (the second physical-write design, 2.4;
# Fable 9.17):
# the record lmx_graph_binding_leaf selects -- through private records only, never under another modifier record. The
# kind follows the base of its full type: 1 an int, 5 a pointer to an int, 6 a pointer to an Lmx; a place without a value
# by the type of its written value with the same mark. A declaration record has its declared kind (lmx_graph_own_kind)
# and the plain type of that kind. An assignment never changes the type of its place. The type (with its immutable
# mark), 0 for a place that is no int and no reference; the kind in kind.
fn: lmx_graph_place_type (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int@: kind) int
    @: raw void c.lmx_graph_get_in(g, owner, slot)
    @: leaf void c.lmx_graph_binding_leaf(g, raw)
    int: full 0
    int: base 0
    int: value_type 0
    kind[0] := 0
    if: leaf = 0
        return: 0
    full := c.lmx_range_type_of(g\arena, leaf)
    base := c.lmx_type_base(full)
    value_type := base
    if: base = c.LMX_TYPE_UNINIT_INT
        value_type := c.LMX_TYPE_INT
    if: base = c.LMX_TYPE_UNINIT_GRAPH_INT_REF
        value_type := c.LMX_TYPE_GRAPH_INT_REF
    if: base = c.LMX_TYPE_UNINIT_GRAPH_LMX_REF
        value_type := c.LMX_TYPE_GRAPH_LMX_REF
    if: value_type = c.LMX_TYPE_INT
        kind[0] := 1
    if: value_type = c.LMX_TYPE_GRAPH_INT_REF
        kind[0] := 5
    if: value_type = c.LMX_TYPE_GRAPH_LMX_REF
        kind[0] := 6
    if: kind[0] = 0
        kind[0] := lmx_graph_own_kind(g, raw)
        if: kind[0] = 1
            return: c.LMX_TYPE_INT
        if: kind[0] = 5
            return: c.LMX_TYPE_GRAPH_INT_REF
        if: kind[0] = 6
            return: c.LMX_TYPE_GRAPH_LMX_REF
        return: 0
    ---
    if: c.lmx_type_is_immutable(full) != 0
        return: c.lmx_type_immutable(value_type)
    return: value_type
end: lmx_graph_place_type

# An int cell of the full type of its place (2.4): the plain int of lmx_graph_int, or a cell of the int family with the
# immutable mark (lmx_scalar_new_physical_profiled fills both families). 0 without memory.
fn: lmx_graph_int_typed (c.LmxGraph@: g; int: type; int: number) @
    @: cell void 0
    if: type = 0 || type = c.LMX_TYPE_INT
        return: c.lmx_graph_int(g, number)
    cell := c.lmx_scalar_new_physical_profiled(g\arena, type, 0)
    if: cell = 0 || c.lmx_int_store_known(cell, number) != 0
        return: 0
    return: cell
end: lmx_graph_int_typed

# A reference cell of kind holding address, of the full type of its place when that type carries the immutable mark
# (2.4); a plain type gives lmx_graph_reference_holding. 0 without memory.
fn: lmx_graph_reference_holding_typed (c.LmxGraph@: g; int: kind; int: type; @: address) @
    @: pointer void 0
    if: g = 0
        return: 0
    if: type = 0 || c.lmx_type_is_immutable(type) = 0
        return: c.lmx_graph_reference_holding(g, kind, address)
    pointer := c.lmx_arena_pointer_cells_profiled(g\arena, type, 0, sizeof(@), c.lmx_arena_pointer_void_read, c.lmx_arena_pointer_void_write, 1U)
    if: pointer = 0 || c.lmx_arena_pointer_void_write(pointer, address) != 0
        return: 0
    return: pointer
end: lmx_graph_reference_holding_typed""")
put("run", r"""fn: lmx_graph_store_path_int (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: number) int
    if: c.lmx_graph_kind(g, (cast: (@) owner)) != 4
        return: 4
    if: lmx_graph_own_kind(g, c.lmx_graph_get_in(g, owner, slot)) != 1
        return: 1
    return: lmx_graph_replace_leaf(g, owner, slot, c.lmx_graph_int(g, number))
end: lmx_graph_store_path_int""",
    r"""fn: lmx_graph_store_path_int (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: number) int
    int: kind 0
    int: type 0
    if: c.lmx_graph_kind(g, (cast: (@) owner)) != 4
        return: 4
    type := lmx_graph_place_type(g, owner, slot, @ kind)
    if: kind != 1
        return: 1
    return: lmx_graph_replace_leaf(g, owner, slot, lmx_graph_int_typed(g, type, number))
end: lmx_graph_store_path_int""")
put("run", r"""fn: lmx_graph_path_int_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: number) int
    @: cell void c.lmx_graph_int(g, number)
    if: cell = 0""",
    r"""fn: lmx_graph_path_int_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: number) int
    int: kind 0
    int: type 0
    @: cell void 0
    type := lmx_graph_place_type(g, owner, slot, @ kind)
    if: kind != 1
        type := 0
    cell := lmx_graph_int_typed(g, type, number)
    if: cell = 0""")
put("run", r"""    @: target void 0
    @: cell void 0
    int: kind 0
    if: c.lmx_graph_kind(g, (cast: (@) owner)) != 4
        return: 4
    kind := lmx_graph_own_kind(g, c.lmx_graph_get_in(g, owner, slot))
    if: (kind != 5 && kind != 6) || c.lmx_graph_reference_payload(g, kind, value, @ target) != 0
        return: 4
    cell := c.lmx_graph_reference_holding(g, kind, target)""",
    r"""    @: target void 0
    @: cell void 0
    int: kind 0
    int: type 0
    if: c.lmx_graph_kind(g, (cast: (@) owner)) != 4
        return: 4
    type := lmx_graph_place_type(g, owner, slot, @ kind)
    if: (kind != 5 && kind != 6) || c.lmx_graph_reference_payload(g, kind, value, @ target) != 0
        return: 4
    cell := lmx_graph_reference_holding_typed(g, kind, type, target)""")
put("run", r"""fn: lmx_graph_path_reference_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: kind; @: value) int
    @: cell void c.lmx_graph_reference_holding(g, kind, c.lmx_graph_reference_target(g, value))
    if: cell = 0""",
    r"""fn: lmx_graph_path_reference_store (c.LmxGraph@: g; c.Lmx@: owner; size_t: slot; int: kind; @: value) int
    int: place_kind 0
    int: type 0
    @: cell void 0
    type := lmx_graph_place_type(g, owner, slot, @ place_kind)
    if: place_kind != kind
        type := 0
    cell := lmx_graph_reference_holding_typed(g, kind, type, c.lmx_graph_reference_target(g, value))
    if: cell = 0""")

# ---------------------------------------------------------------- 2.3 and 2.4, lmx_graph_eval_assignment
put("run", r"""        status := lmx_graph_path_field(g, code, left, @ owner, @ slot)
        if: status != 0
            return: status
        cell := c.lmx_graph_place_cell(g, owner, slot)
        if: cell = 0 && lmx_graph_scalar_pool(g, c.lmx_graph_get_in(g, owner, slot)) != 0
            cell := c.lmx_graph_get_in(g, owner, slot)
        if: cell = 0
            cell := c.lmx_graph_reference_cell(g, c.lmx_graph_get_in(g, owner, slot))
        kind := c.lmx_graph_kind(g, cell)
        # A declaration record -- R0's own places among them -- is written by its declared kind; the write replaces
        # its fragment (lmx_graph_store_path_int, lmx_graph_store_path_reference).
        if: cell = 0
            kind := lmx_graph_own_kind(g, c.lmx_graph_get_in(g, owner, slot))
        if: kind != 1 && kind != 5 && kind != 6 && lmx_graph_scalar_pool(g, cell) = 0
            return: 4
        ---""",
    r"""        status := lmx_graph_path_field(g, code, left, @ owner, @ slot)
        if: status != 0
            return: status
        # The kind of the place by the base of its full type, a declaration record -- R0's own places among them -- by
        # its declared kind (lmx_graph_place_type, the second physical-write design 2.4); a profile-scalar cell takes the
        # scalar branch (kind 0); any other place is refused.
        lmx_graph_place_type(g, owner, slot, @ kind)
        if: kind != 1 && kind != 5 && kind != 6
            kind := 0
            if: lmx_graph_scalar_pool(g, c.lmx_graph_get_in(g, owner, slot)) = 0
                return: 4
            ---
        ---""")
put("run", r"""    if: kind = 5 || kind = 6
        if: kind = 6
            contract := 2
        status := lmx_graph_read_received_value(g, code, c.lmx_graph_get_in(g, statement, 2U), contract, @ value)""",
    r"""    if: kind = 5 || kind = 6
        # The right side of `:=` in the CODE role is an Expression, read by its content, never by the kind of the place
        # (#assign-known; the second physical-write design, 2.3).
        status := lmx_graph_read_received_value(g, code, c.lmx_graph_get_in(g, statement, 2U), contract, @ value)""")
put("run", r"""        word := c.lmx_graph_name_of(g, child)
        if: word != 0
            # A language application still belongs to its existing receiver,""",
    r"""        word := c.lmx_graph_name_of(g, child)
        # A declaration form is DATA material, kept by the contract of its head (kernel rules §6.4), not an expression:
        # the content of a group decides how it is read (the second physical-write design, 2.3; Fable 9.19).
        if: word != 0 && c.lmx_graph_declaration_place_name(g, child) != 0
            return: 0
        if: word != 0
            # A language application still belongs to its existing receiver,""")

# ---------------------------------------------------------------- 2.3, l2_graph_tool.lm2
put("tool", r"""    if: kind != 1
        if: kind = 6
            contract := 2
        status := lm_graph_emit_received_operand(g, f, code, statement, 2U, contract, receiving_kind, temps, decl_names, decl_slots, decl_n, @ value)""",
    r"""    if: kind != 1
        # The right side of `:=` in the CODE role is an Expression, read by its content (#assign-known; the second
        # physical-write design, 2.3).
        status := lm_graph_emit_received_operand(g, f, code, statement, 2U, contract, receiving_kind, temps, decl_names, decl_slots, decl_n, @ value)""")

# ---------------------------------------------------------------- self-tests
put("fdt", r"""    if: c.lmx_graph_index_write(g, (cast: (@: void) protected_node), 0, (cast: (@: void) target)) = 0 || c.lmx_graph_get_in(g, protected_node, 0U) != scalar || (cast: (c.LmxEntry) c.lmx_native_entry(arena, protected_node)) != (cast: (c.LmxEntry) c.fd_callback)""",
    r"""    # The physical write by the array rules checks no modifier (the second physical-write design, 2.1): the immutable
    # node takes target, and its native entry stays.
    if: c.lmx_graph_index_write(g, (cast: (@: void) protected_node), 0, (cast: (@: void) target)) != 0 || c.lmx_graph_get_in(g, protected_node, 0U) != (cast: (@: void) target) || (cast: (c.LmxEntry) c.lmx_native_entry(arena, protected_node)) != (cast: (c.LmxEntry) c.fd_callback)""")
put("gsw", r"""    if: c.lmx_graph_launch_value(g, 0, immutable_data, 0, protected_code, @ returned) != 4 || c.memcmp(immutable_x, @ zero, abi\size) != 0 || c.memcmp((cast: (const: @: void) context), (cast: (const: @: void) (@ before)), c.sizeof(c.LmxWalkValue)) != 0 || c.lmx_graph_get(immutable_data, 0U) != immutable_x || gs_expect""",
    r"""    # A write into the clean graph checks no modifier (the second physical-write design, 2.2): a fresh cell of x's type,
    # immutable mark included, takes y's value; immutable_x, its bytes and its context stay.
    if: c.lmx_graph_launch_value(g, 0, immutable_data, 0, protected_code, @ returned) != 0 || c.memcmp(immutable_x, @ zero, abi\size) != 0 || c.memcmp((cast: (const: @: void) context), (cast: (const: @: void) (@ before)), c.sizeof(c.LmxWalkValue)) != 0 || c.lmx_graph_get(immutable_data, 0U) = immutable_x || c.lmx_range_type_of(@ arena, c.lmx_graph_get(immutable_data, 0U)) != 0 - c.LMX_TYPE_FOREIGN || c.memcmp(c.lmx_graph_get(immutable_data, 0U), @ precise, abi\size) != 0 || gs_expect""")

# ---------------------------------------------------------------- 2.2, tools/build.lm2: the walker's two new entries
# The header of lmx_walk_values is built from walk_value_names; lmx_graph_run.lm2 calls the two new walker functions
# through c., so they get prototypes there (pwc01 refused them, Fable 9.20 note). The list grows from 200 to 202.
put("tools", "    char@@: walk_value_names c.calloc(200U, sizeof(char@))",
    "    char@@: walk_value_names c.calloc(202U, sizeof(char@))")
put("tools", '    walk_value_names[199] := "lmx_walk_place_reference"\n',
    '    walk_value_names[199] := "lmx_walk_place_reference"\n'
    '    walk_value_names[200] := "lmx_walk_value_prepare_scalar_place"\n'
    '    walk_value_names[201] := "lmx_walk_value_store_place"\n')
put("tools", '"lmx_walk_values", walk_value_names, 200, 1)', '"lmx_walk_values", walk_value_names, 202, 1)')

# ---------------------------------------------------------------- write the tree
for k, rel in SRC.items():
    dst = out / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    io.open(dst, "w", encoding="utf-8", newline="").write(text[k])
build = io.open(repo / "selfbuild/src/l2src/l2_graph_build.lm2", encoding="utf-8", newline="").read()
old = "# Only construction assigns a parent while putting a written child; runtime writes go through lmx_graph_write_slot.\n"
new = ("# Only construction assigns a parent while putting a written child; runtime writes go through lmx_graph_write_element\n"
       "# (a write into the clean graph, the physical write by the array rules) and lmx_graph_write_slot (a publication).\n")
if build.count(old) != 1:
    raise SystemExit("build: comment not unique")
base["build"] = build
text["build"] = build.replace(old, new)
SRC["build"] = "src/l2src/l2_graph_build.lm2"
io.open(out / SRC["build"], "w", encoding="utf-8", newline="").write(text["build"])
patch = []
for k, rel in SRC.items():
    patch.extend(difflib.unified_diff(base[k].splitlines(True), text[k].splitlines(True), "a/" + rel, "b/" + rel))
io.open(out / "pw2.patch", "w", encoding="utf-8", newline="").write("".join(patch))
lines = (repo / "selfbuild/inputs.sha256").read_bytes().split(b"\n")
done = 0
for i, row in enumerate(lines):
    for rel in SRC.values():
        if row.endswith(b"  " + rel.encode()):
            lines[i] = hashlib.sha256((out / rel).read_bytes()).hexdigest().encode() + b"  " + rel.encode()
            done += 1
if done != len(SRC):
    raise SystemExit("inputs.sha256: %d rows of %d" % (done, len(SRC)))
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
for rel in list(SRC.values()) + ["src/l2src/l2_graph_build.lm2", "pw2.patch", "inputs.sha256"]:
    print(hashlib.sha256((out / rel).read_bytes()).hexdigest()[:16], rel)
