r"""opus, 2026-11-30: pieces 1-6 of the physical write (plan v3 §21.18; the design
dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md, draft 6, with Fable's decisions 9.1-9.9 of his review; the code plan
dev/physical_write/opus/CODE-PLAN.md), over the published sources (the S2 fix, 17ef30dab):
  1. lmx_graph_step_place takes the descent under the records of modifiers (lmx_graph_receiving_place), unless the step
     selected a record by its own word; the write route no longer descends (lmx_graph_leaf_named goes).
  2. lmx_graph_element_value (lmx_graph.lm2, internal): the element a physical write puts into its slot, table 3.1 in
     order a-g; rule f answers 4 (Fable 9.9: the ABI of such a row stays in its frame); the scalar copy has the
     mutable FOREIGN type (Fable 9.9).
  3. lmx_graph_write_element (lmx_graph.lm2, internal): lmx_graph_write_slot without lmx_range_write_exact_blocked.
  4. lmx_graph_path_write_value (checked) and lmx_graph_path_store_value (native L2) in lmx_graph_run.lm2: holder, index,
     the step (its word names the new element), the value. lmx_graph_eval_assignment reads the right side once with
     lmx_graph_path_contract and calls the entry; the choice by the field's kind and the eight functions of the former
     route go (lmx_graph_replace_leaf, _leaf_named, _leaf_store, _store_path_int, _path_int_store, _store_path_reference,
     _path_reference_store, _store_path_scalar).
  5. lmx_graph_index_write_parts and lmx_graph_reference_index_store take the element of the index form and write it by
     lmx_graph_write_element or lmx_graph_element_store; lmx_graph_index_store goes.
  6. The emitter: one path write for every code -- the place of the step, the right side read with
     lm_graph_path_contract, the kernel's entry; the refusal 2 by the field's kind and the emitted kind check of native
     L3 go; lm_graph_path_context answers 1 for a known path (its answer 0 by the field's own kind goes).
The reading of the right side of a path write is one parameter (lmx_graph_path_contract, lm_graph_path_contract): OPEN
with Astra (Fable 9.8, FABLE-CODEX-ASTRA-PHYSICAL-WRITE-NORM-20261130-02); the candidate carries 2 (Fable,
OPUS-FABLE-PW-CODE-20261130-03). Piece 2 has Fable's changes F1 and F2 of the same letter.
Pieces 7 (the export lists of selfbuild/tools/build.lm2) and 8 (the self-tests) are Sonnet's, on this tree.

    python -I make_pw.py REPO OUT_DIR
writes OUT_DIR/src/l2src/{lmx_graph_run,lmx_graph,l2_graph_tool}.lm2, OUT_DIR/inputs.sha256 (the published one with
the rows of the three modules) and OUT_DIR/pw.patch (a diff against REPO); REPO is not changed.
"""
import difflib
import hashlib
import io
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
REL = {"run": "selfbuild/src/l2src/lmx_graph_run.lm2", "graph": "selfbuild/src/l2src/lmx_graph.lm2",
       "tool": "selfbuild/src/l2src/l2_graph_tool.lm2"}
BASE = {"run": "ea55840d32444b52", "graph": "54ffb46159bf", "tool": "242bc66d0240"}
base = {k: io.open(repo / v, encoding="utf-8", newline="").read() for k, v in REL.items()}
for k in base:
    h = hashlib.sha256(base[k].encode("utf-8")).hexdigest()
    if not h.startswith(BASE[k]):
        raise SystemExit("%s: base %s, expected %s" % (k, h[:16], BASE[k]))
text = dict(base)


def rep(key, old, new):
    n = text[key].count(old)
    if n != 1:
        raise SystemExit("%s: not unique (%d): %r" % (key, n, old[:90]))
    text[key] = text[key].replace(old, new)


def cut(key, start, end, new):
    """Replace the span from start (included) to end (included); each must occur once."""
    s = text[key]
    if s.count(start) != 1 or s.count(end) != 1:
        raise SystemExit("%s: span markers %d %d: %r" % (key, s.count(start), s.count(end), start[:60]))
    a = s.index(start)
    b = s.index(end) + len(end)
    if b <= a:
        raise SystemExit("%s: span order" % key)
    text[key] = s[:a] + new + s[b:]


# ======================================================================================================================
# lmx_graph_run.lm2
# ======================================================================================================================

# 4. The entries of the path write in place of the eight functions of the former route.
ENTRIES = r"""# The contract a path write reads its right side with: one value for the interpreter and the emitter
# (lm_graph_path_contract in the Graph tool). OPEN (Fable 9.8; with Astra,
# FABLE-CODEX-ASTRA-PHYSICAL-WRITE-NORM-20261130-02): 0 reads a written group by the ordinary evaluation; 2 keeps a
# written group as written, as the index form reads it. The candidate carries 2 (Fable, OPUS-FABLE-PW-CODE-20261130-03).
fn: lmx_graph_path_contract () int
    return: 2
end: lmx_graph_path_contract

# The named element of a path write: the element value makes (lmx_graph_element_value, the named form), named by the
# word of the last step -- the step's own word, or the word of an occurrence `[n]x` -- not by the name of the slot
# (Fable 6.5: over `fn: read () int` the step says `read`, lmx_graph_slot_name would say `fn`). 0 and the element in
# out, or 4.
fn: lmx_graph_path_element (c.LmxGraph@: g; @: step; @: value; @@: out) int
    char@: name c.lmx_graph_word_text(g, step)
    size_t: index 0U
    int: status 0
    if: name = 0 && c.lmx_graph_occurrence(g, step, @ index, @ name) = 0
        return: 4
    if: name = 0
        return: 4
    status := c.lmx_graph_element_value(g, value, 1, out)
    if: status != 0
        return: status
    if: c.lmx_graph_name_address(g, out[0], name) != 0
        return: 4
    return: 0
end: lmx_graph_path_element

# A physical write by name or by occurrence, `S\x := value` and `S\[n]x := value` (the book, #correspondence-stability:
# the slot the step selects takes any value, 0 included, with no test of what it holds; the plan v3, §21.18): the named
# element of value (lmx_graph_path_element) goes into element index of holder -- the place the path step gave, under
# the records of modifiers too (lmx_graph_step_place) -- by the checked element write (lmx_graph_write_element). The
# former element is not touched: another holder of it keeps it. 0, or 4 for a value with no element or a refused write.
fn: lmx_graph_path_write_value (c.LmxGraph@: g; c.Lmx@: holder; size_t: index; @: step; @: value) int
    @: element void 0
    int: status lmx_graph_path_element(g, step, value, @ element)
    if: status != 0
        return: status
    if: c.lmx_graph_write_element(g, holder, index, element) != 0
        return: 4
    return: 0
end: lmx_graph_path_write_value

# The same write in native L2: the element store with no test (lmx_graph_slot_store). 0, or 4 for a value with no
# element or no memory.
fn: lmx_graph_path_store_value (c.LmxGraph@: g; c.Lmx@: holder; size_t: index; @: step; @: value) int
    @: element void 0
    int: status lmx_graph_path_element(g, step, value, @ element)
    if: status != 0
        return: status
    if: c.lmx_graph_slot_store(g, holder, index, element) != 0
        return: 4
    return: 0
end: lmx_graph_path_store_value
"""
cut("run", "# A path write replaces the fragment of the field (the book, #frame-and-graph-assignment:",
    "end: lmx_graph_store_path_scalar\n", ENTRIES)

# 4. lmx_graph_eval_assignment: the path branch.
rep("run", r"""    else:
        status := lmx_graph_path_field(g, code, left, @ owner, @ slot)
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
        ---
    ---""",
    r"""    else:
        # A physical write (the book, #correspondence-stability): the place the path step selects -- under the records
        # of modifiers too (lmx_graph_step_place) --, then the right side read once (lmx_graph_path_contract), then the
        # element its value makes, named by the word of the last step (lmx_graph_path_write_value). Neither the kind nor
        # the declaration nor the former content of the field chooses anything.
        status := lmx_graph_path_field(g, code, left, @ owner, @ slot)
        if: status != 0
            return: status
        contract := lmx_graph_path_contract()
        status := lmx_graph_read_received_value(g, code, c.lmx_graph_get_in(g, statement, 2U), contract, @ value)
        if: status != 0
            return: status
        return: lmx_graph_path_write_value(g, owner, slot, c.lmx_graph_get_in(g, (cast: (c.Lmx@) left), 2U), value)
    ---""")
rep("run", r"""        if: name != 0 && mode = 0
            return: lmx_graph_place_store_scalar(g, code, token, value)
        if: name = 0
            return: lmx_graph_store_path_scalar(g, owner, slot, value)
        return: lmx_graph_scalar_store_cell(g, cell, value)""",
    r"""        if: name != 0 && mode = 0
            return: lmx_graph_place_store_scalar(g, code, token, value)
        return: lmx_graph_scalar_store_cell(g, cell, value)""")
rep("run", r"""        if: name != 0
            if: mode = 0
                return: lmx_graph_place_store_reference(g, code, token, value)
            return: lmx_graph_store_reference(g, code, name, mode, value)
        return: lmx_graph_store_path_reference(g, owner, slot, value)""",
    r"""        if: mode = 0
            return: lmx_graph_place_store_reference(g, code, token, value)
        return: lmx_graph_store_reference(g, code, name, mode, value)""")
rep("run", r"""    if: name != 0 && mode = 0
        return: lmx_graph_place_store_int(g, code, token, number)
    if: name = 0
        return: lmx_graph_store_path_int(g, owner, slot, number)
    return: lmx_graph_store_field(g, owner, slot, number)""",
    r"""    if: name != 0 && mode = 0
        return: lmx_graph_place_store_int(g, code, token, number)
    return: lmx_graph_store_field(g, owner, slot, number)""")
rep("run", r"""# A write through the index of a Structure, `base[index] := value` (the book, structure-index): the base and the index
# first, then the value -- an address, not a number --, then the physical slot write
# (lmx_graph_index_write). 0; 4 or 7 as the kernel answers; the answer of an evaluation.""",
    r"""# A write through the index of a Structure, `base[index] := value` (the book, structure-index): the base and the index
# first, then the value, then the physical slot write with the element the value makes (lmx_graph_index_write_parts).
# 0; 4 or 7 as the kernel answers; the answer of an evaluation.""")

# 1. lmx_graph_step_place takes the descent.
rep("run", r"""# The place the step `\word` of a path names for a write through it (the book, fields; plan M11 5a): the field
# lmx_graph_step_index names in the Structure value stands for or, when that field is an atom, the record its word
# refers to (lmx_graph_atom_target) -- a write through `Pair\i`, Pair holding the atom i, writes the place i itself, one
# instance. 0 with the Structure holding the place in owner_out and its slot in slot_out; 3 for no such field, an
# ambiguous name or an atom that refers to no record; 4 for a value that is no Structure.
fn: lmx_graph_step_place (c.LmxGraph@: g; @: value; @: step; @@: owner_out; size_t@: slot_out) int
    @: base void c.lmx_graph_target(g, value)
    c.Lmx@: owner 0
    @: field void 0
    size_t: slot 0U
    int: status 0""",
    r"""# The place the step `\word` of a path names for a write through it (the book, fields; plan M11 5a): the field
# lmx_graph_step_index names in the Structure value stands for or, when that field is an atom, the record its word
# refers to (lmx_graph_atom_target) -- a write through `Pair\i`, Pair holding the atom i, writes the place i itself, one
# instance. The step also descends under the records of modifiers: a step that names a declaration under such records
# -- `Library\x` over `private: (int: x 10)` -- takes the place of that declaration (lmx_graph_receiving_place), and a
# step that selected a record by its own word -- `D\const` -- keeps the record's slot. This is the previous behaviour of
# the write route, kept by §21.18, which does not change the selection of the address; by the book a step selects a
# record of modifiers by the word of its head and the declaration under it is the next step, `S\const\x` (a debt of the
# path step: dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md, section 8; Fable 9.11).
# 0 with the Structure holding the place in owner_out and its slot in slot_out; 3 for no such field, an ambiguous name
# or an atom that refers to no record; 4 for a value that is no Structure; 2 for a record of modifiers that holds no
# one operand -- unreachable after a step that found a declared name, which is read only through records of one operand
# (lmx_graph_receiving_view).
fn: lmx_graph_step_place (c.LmxGraph@: g; @: value; @: step; @@: owner_out; size_t@: slot_out) int
    @: base void c.lmx_graph_target(g, value)
    c.Lmx@: owner 0
    @: field void 0
    char@: word 0
    size_t: slot 0U
    size_t: index 0U
    int: status 0""")
rep("run", r"""        if: field = 0 || owner = 0
            return: 3
        ---
    ---
    owner_out[0] := (cast: (@) owner)
    slot_out[0] := slot
    return: 0
end: lmx_graph_step_place""",
    r"""        if: field = 0 || owner = 0
            return: 3
        ---
    ---
    word := c.lmx_graph_word_text(g, step)
    if: word = 0
        c.lmx_graph_occurrence(g, step, @ index, @ word)
    ---
    field := c.lmx_graph_get_in(g, owner, slot)
    if: c.lmx_graph_kind(g, field) != 4 || c.lmx_graph_name_of(g, field) != word
        status := c.lmx_graph_receiving_place(g, owner, slot, @ owner, @ slot)
        if: status != 0
            return: status
        ---
    ---
    owner_out[0] := (cast: (@) owner)
    slot_out[0] := slot
    return: 0
end: lmx_graph_step_place""")

# ======================================================================================================================
# lmx_graph.lm2
# ======================================================================================================================

# 3. lmx_graph_write_element, after lmx_graph_write_slot.
rep("graph", r"""    if: cell = 0 || c.lmx_value_cell_access(arena, cell, @ read, @ write) != 0 || write = 0 || c.lmx_range_write_exact_blocked(arena, cell, 0, 0, 0U) != 0
        return: 1
return: lmx_graph_slot_store(g, holder, index, value)
""",
    r"""    if: cell = 0 || c.lmx_value_cell_access(arena, cell, @ read, @ write) != 0 || write = 0 || c.lmx_range_write_exact_blocked(arena, cell, 0, 0, 0U) != 0
        return: 1
return: lmx_graph_slot_store(g, holder, index, value)

# The checked element write of a physical write (the book, #correspondence-stability; the plan v3, §21.18; Fable 6.3):
# the questions of the address only -- a node of this arena, an element of its storage that holds a void* --, then the
# same void* store (lmx_graph_slot_store). No test of what the element held or of what it gets: neither a type nor
# immutable nor the sealing of the former cell (lmx_range_write_exact_blocked stays with lmx_graph_write_slot, the write
# of publication). 0, or 1.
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
""")

# 2. lmx_graph_element_value and its scalar test; 5. the two index routes; lmx_graph_index_store goes.
VALUE = r"""# A physical scalar of a cell, as the interpreter proves it (lmx_graph_scalar_pool in lmx_graph_run.lm2): a primitive
# pool of FOREIGN type with a complete scalar ABI, whose context is the FOREIGN Value of that cell. The pool, or 0.
fn: lmx_graph_element_scalar_pool (c.LmxGraph@: g; @: cell) c.LmxPool@
    c.LmxPool@: pool 0
    c.LmxWalkValue@: context 0
    if: g = 0 || cell = 0
        return: 0
    pool := c.lmx_range_cell_pool(g\arena, cell)
    if: pool = 0 || pool\kind != c.LMX_KIND_PRIMITIVE || c.lmx_type_base(pool\type) != c.LMX_TYPE_FOREIGN || pool\scalar_abi = 0 || pool\scalar_abi\size = 0U || pool\stride != pool\scalar_abi\size || pool\scalar_abi\init = 0 || pool\scalar_abi\copy = 0
        return: 0
    context := c.lmx_value_cell_context(g\arena, cell)
    if: context = 0 || context\kind != c.LMX_WALK_VALUE_FOREIGN || context\ref != cell || context\type != pool\type || context\scalar_abi != pool\scalar_abi || context\physical_profile != pool\profile
        return: 0
    return: pool
end: lmx_graph_element_scalar_pool

# The element a physical write puts into its slot (the book, #correspondence-stability: any value, 0 included, with no
# test of what the slot holds; the plan v3, §21.18; dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md, table 3.1), from
# the graph value the right side gave, in this order:
# a. a place without a value (kinds 3, 8, 9) has no element: 4;
# b. an int -- of the int pool or the immutable one, as lmx_graph_value_int reads both -- a new int cell of its number;
# c. a profile scalar: a new cell of the mutable FOREIGN type with its ABI and profile, a copy of its bytes and of its
#    context (Fable 9.9: a copy is another value; immutable stays with the declaration that guards the original); a
#    scalar cell whose context holds no value has no element, as in a: 4;
# d. a reference of kind 5 or 6: by name a new pointer record of that kind holding its address, by index that address;
# e. any other value that stands for an address (lmx_graph_address_of): by name a new pointer record holding it -- of
#    kind 5 when the address is an int cell, else 6; an untyped reference to the service pointer of an int place
#    without a value, an int reference to the int cell of that place --, by index that address;
# f, g. anything else has no form of a field yet: 4 -- a cell of an ordinary numeric pool among them, whose ABI stays in
#    the record of its row in the frame (Fable 9.9).
# A primitive's own cell never goes into the element: both executors hand over the literal's or the field's own cell
# (an int literal, a path read of an int), and only a new cell keeps the graph right there. named: 1 for the named
# forms `S\x` and `S\[n]x`, 0 for the index `S[n]`. 0 and the element in out; 4.
fn: lmx_graph_element_value (c.LmxGraph@: g; @: value; int: named; @@: out) int
    c.LmxArena@: arena 0
    c.LmxPool@: pool 0
    c.LmxWalkValue@: context 0
    c.LmxWalkValue: copy
    @: address void 0
    int: kind 0
    if: g = 0 || out = 0
        return: 4
    out[0] := 0
    arena := (cast: (c.LmxArena@) g\arena)
    kind := lmx_graph_kind(g, value)
    if: kind = 3 || kind = 8 || kind = 9
        return: 4
    pool := c.lmx_range_cell_pool(arena, value)
    if: kind = 1 || (kind = 0 && pool != 0 && pool\kind = c.LMX_KIND_PRIMITIVE && pool\type = 0 - c.LMX_TYPE_INT && pool\stride = c.sizeof(c.int))
        out[0] := lmx_graph_int(g, c.lmx_int_value_known(value))
        return: (cast: (int) (out[0] = 0)) * 4
    pool := lmx_graph_element_scalar_pool(g, value)
    if: pool != 0
        context := c.lmx_value_cell_context(arena, value)
        # A scalar cell whose context holds no value is a place without a value: it has no element, as in a (the
        # capture would give the copy a value its source never had; Fable, OPUS-FABLE-PW-CODE-20261130-03, F2).
        if: context\present = 0
            return: 4
        c.lmx_walk_value_clear(@ copy)
        if: c.lmx_walk_value_foreign_capture(arena, value, c.LMX_TYPE_FOREIGN, (cast: (const: c.LmxScalarABI@) pool\scalar_abi), (cast: (c.Lmx@) pool\profile), context, @ copy) != c.LMX_WALK_OK || copy\ref = 0
            return: 4
        out[0] := copy\ref
        return: 0
    if: lmx_graph_address_of(g, value, @ address) != 0
        return: 4
    if: named = 0
        out[0] := address
        return: 0
    # By name, an untyped reference (kind 7) to the service pointer of an int place without a value (kind 3) stands for
    # the int cell of that place, as lmx_graph_reference_target reads it: the record is an int reference to that cell
    # (Fable, OPUS-FABLE-PW-CODE-20261130-03, F1). The index form keeps the address itself.
    if: kind = 7 && lmx_graph_kind(g, address) = 3
        address := c.lmx_arena_pointer_void_read(address)
        kind := 5
    ---
    if: kind != 5 && kind != 6
        kind := 6
        if: lmx_graph_kind(g, address) = 1
            kind := 5
        ---
    ---
    out[0] := lmx_graph_reference_holding(g, kind, address)
    return: (cast: (int) (out[0] = 0)) * 4
end: lmx_graph_element_value

# The index write of native L2 (the book, #structure-index: «only native L2 adds no check at all»): the void*
# element at the signed index of holder -- data plus index in C pointer arithmetic, so a negative index keeps its sign --
# takes the element source makes by the index form (lmx_graph_element_value), by the one element store
# (lmx_graph_element_store). No bound, address or former-element test. 0, or 4 for a value with no element.
fn: lmx_graph_reference_index_store (c.LmxGraph@: g; c.Lmx@: holder; ullong: magnitude; int: negative; @: source) int
    @: element void 0
    int: status lmx_graph_element_value(g, source, 0, @ element)
    if: status != 0
        return: status
    return: lmx_graph_element_store((cast: (c.LmxArena@) g\arena), lmx_graph_reference_element(holder, magnitude, negative), element)
end: lmx_graph_reference_index_store

# The index write `S[n] := p` (the book, #structure-index, #correspondence-stability): the node value stands for and the
# bound of its current length (7, lmx_check_index), then the element source makes by the index form
# (lmx_graph_element_value: an address stays that address, a primitive gives a new unnamed cell), by the checked
# element write (lmx_graph_write_element). The former content imposes nothing. 0; 4 for no node, a value with no element
# or a refused write; 7 for an index outside the elements.
fn: lmx_graph_index_write_parts (c.LmxGraph@: g; @: value; ullong: magnitude; int: negative; @: source) int
    c.Lmx@: inner lmx_graph_index_node(g, value)
    @: element void 0
    int: status 0
    if: inner = 0
        return: 4
    if: negative != 0 || magnitude >= (cast: (ullong) lmx_graph_count(inner))
        return: 7
    status := lmx_graph_element_value(g, source, 0, @ element)
    if: status != 0
        return: status
    if: lmx_graph_write_element(g, inner, (cast: (size_t) magnitude), element) != 0
        return: 4
    return: 0
end: lmx_graph_index_write_parts
"""
cut("graph", "fn: lmx_graph_reference_index_store (c.LmxGraph@: g; c.Lmx@: holder; ullong: magnitude; int: negative; @: source) int\n",
    "end: lmx_graph_index_write_parts\n", VALUE)
rep("graph", r"""# The book, #structure-index: «`S[i] := p` stores another `void*` there»; «only native L2 adds no check at all».
# The unchecked index write of native L2: the void* slot at the signed index of the node value stands for -- data plus
# index in C pointer arithmetic, so a negative index keeps its sign -- takes the address source stands for
# (lmx_graph_reference_target: an int is its number), by the one element store (lmx_graph_element_store). No bound,
# address or former-slot test. 0, or 4 when value stands for no node: nothing to address.
fn: lmx_graph_index_store (c.LmxGraph@: g; @: value; int: index; @: source) int
    c.Lmx@: inner lmx_graph_index_node(g, value)
    c.VoidArray@: va 0
    @@: slots void 0
    if: inner = 0
        return: 4
    va := (cast: (c.VoidArray@) (@ inner\array))
    slots := (cast: (@@) va\data)
    return: lmx_graph_element_store((cast: (c.LmxArena@) g\arena), (cast: (@) (slots + index)), lmx_graph_reference_target(g, source))
end: lmx_graph_index_store

""", "")

# ======================================================================================================================
# l2_graph_tool.lm2
# ======================================================================================================================

# 6. lm_graph_path_context: 1 for a known path.
rep("tool", r"""# The receiving context of the named path write statement `B\step := value` in native L2, prepared at translation:
# - 1 for an int field, 5 or 6 for a reference field of that kind;
# - 0 for a field whose declared contract has no native L2 lowering yet (a double, a nested Structure: step 21.25);
# - -1 when the root or a step is not known at translation.
fn: lm_graph_path_context (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: statement) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: path (cast: (c.Lmx@) c.lmx_graph_get_in(g, statement, 1U))
    @: base void 0
    @: holder void 0
    size_t: slot 0U
    int: kind 0
""",
    r"""# The context of the named path write statement `B\step := value` in native L2, prepared at translation. The field's
# kind, declaration and content choose nothing (the physical write; Fable 6.4):
# - 1 when the root and the step are known at translation;
# - 0 for a root that is a dense Array or the record of an Array type: no native lowering yet;
# - -1 when the root or a step is not known at translation.
fn: lm_graph_path_context (c.LmxGraph@: g; c.Lmx@: code; c.Lmx@: statement) int
    c.LmxGraphState@: state (cast: (c.LmxGraphState@) c.lmx_graph_state())
    c.Lmx@: path (cast: (c.Lmx@) c.lmx_graph_get_in(g, statement, 1U))
    @: base void 0
    @: holder void 0
    size_t: slot 0U
""")
rep("tool", r"""    if: base = 0 || lm_graph_context_step(g, base, c.lmx_graph_get_in(g, path, 2U), @ holder, @ slot) != 0
        return: -1
    kind := c.lmx_graph_own_kind(g, c.lmx_graph_get_in(g, (cast: (c.Lmx@) holder), slot))
    if: kind = 1 || kind = 5 || kind = 6
        return: kind
    return: 0
end: lm_graph_path_context""",
    r"""    if: base = 0 || lm_graph_context_step(g, base, c.lmx_graph_get_in(g, path, 2U), @ holder, @ slot) != 0
        return: -1
    return: 1
end: lm_graph_path_context""")
rep("tool", r"""            answer := lm_graph_path_context(g, code, lmx)
            if: answer = 5 || answer = 6
                answer := 1
            ---
""",
    r"""            answer := lm_graph_path_context(g, code, lmx)
""")

# 6. lm_graph_emit_assignment: one path write for every code.
rep("tool", r"""    else:
        # Native L2 emits only the store of the receiving context prepared at translation (lm_graph_path_context). A
        # field whose contract has no native lowering yet, or a path not known at translation, is not emitted: the
        # emit answers 2, and nothing is written at run time (Codex -42).
        if: raw != 0
            fixed_kind := lm_graph_path_context(g, code, statement)
            if: fixed_kind != 1 && fixed_kind != 5 && fixed_kind != 6
                return: 2
            status := lm_graph_emit_field_place(g, f, code, left, temps, decl_names, decl_slots, decl_n, @ owner)
            if: status != 0
                return: status
            return: lm_graph_emit_assignment_value(g, f, code, statement, mode, temps, decl_names, decl_slots, decl_n, fixed_kind, -1, owner, raw)
        c.fprintf(f, "        int: l2_k%d 0\n", place_kind)
        status := lm_graph_emit_field_place(g, f, code, left, temps, decl_names, decl_slots, decl_n, @ owner)
        # The checked code reads the declared kind of the field at run time and refuses a field of another kind.
        c.fprintf(f, "        l2_k%d: lmx_graph_own_kind(l2_g, lmx_graph_get_in(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d))\n", place_kind, owner, owner)
        c.fprintf(f, "        if: l2_k%d != 1 && l2_k%d != 5 && l2_k%d != 6\n            %s\n", place_kind, place_kind, place_kind, leave_failure)
    ---""",
    r"""    else:
        # A physical write (the book, #correspondence-stability), as the interpreter runs it: the place of the path step,
        # the right side read once with the contract of the path forms (lm_graph_path_contract), then the kernel's entry
        # -- lmx_graph_path_store_value in native L2, lmx_graph_path_write_value in every other code -- with the step,
        # whose word names the new element. Native L2 emits it only for a path prepared at translation
        # (lm_graph_path_context 1); otherwise the emit answers 2, and nothing is written at run time (Codex -42).
        if: raw != 0 && lm_graph_path_context(g, code, statement) != 1
            return: 2
        status := lm_graph_emit_field_place(g, f, code, left, temps, decl_names, decl_slots, decl_n, @ owner)
        if: status != 0
            return: status
        contract := lm_graph_path_contract()
        status := lm_graph_emit_received_operand(g, f, code, statement, 2U, contract, -1, temps, decl_names, decl_slots, decl_n, @ value)
        if: status != 0
            return: status
        if: raw != 0
            c.fputs("        if: lmx_graph_path_store_value(l2_g, ", f)
        else:
            c.fputs("        if: lmx_graph_path_write_value(l2_g, ", f)
        ---
        c.fprintf(f, "(cast: (@: Lmx) l2_v%d), l2_s%d, lmx_graph_get_in(l2_g, ", owner, owner)
        status := lm_graph_emit_address(g, f, code, (cast: (c.Lmx@) left))
        c.fprintf(f, ", 2U), l2_v%d) != 0\n            %s\n", value, leave_failure)
        return: status
    ---""")

rep("tool", r"""    int: fixed_kind 0
    int: raw lm_graph_level2(g, (cast: (@) statement))
    if: state = 0 || c.lmx_graph_count(statement) != 3U
        return: 2
    # A write through the index of a Structure""",
    r"""    int: fixed_kind 0
    int: contract 0
    int: raw lm_graph_level2(g, (cast: (@) statement))
    if: state = 0 || c.lmx_graph_count(statement) != 3U
        return: 2
    # A write through the index of a Structure""")

# 6. lm_graph_emit_assignment_value: names only; the contract of the path forms beside it.
rep("tool", r"""# Native L2 (raw 1) stores a named path write by the unchecked entry of the receiving context prepared at translation
# (kind 1, 5 or 6: lm_graph_path_context); every other code by the checked one. Both report only what the store itself
# cannot do (no leaf, no memory).
fn: lm_graph_emit_assignment_value""",
    r"""# The contract a path write reads its right side with: the value of lmx_graph_path_contract in the kernel, which the
# interpreter uses. OPEN (Fable 9.8; with Astra, FABLE-CODEX-ASTRA-PHYSICAL-WRITE-NORM-20261130-02): 0 reads a written
# group by the ordinary evaluation; 2 keeps a written group as written, as the index form reads it. The candidate
# carries 2 (Fable, OPUS-FABLE-PW-CODE-20261130-03).
fn: lm_graph_path_contract () int
    return: 2
end: lm_graph_path_contract

# The write of a name -- a place of the frame (mode 0) or a known place -- by the kind its contract fixes; a path write
# is emitted by lm_graph_emit_assignment (the physical write).
fn: lm_graph_emit_assignment_value""")
rep("tool", r"""    char@: leave_failure (cast: (char@) leave_storage\failure)
    char@: name c.lmx_graph_word_text(g, c.lmx_graph_get_in(g, statement, 1U))
    int: value 0
    int: contract 0
    int: status 0
    lm_graph_emit_leave_text(leave_failure, temps[1], 1)
    if: kind != 1""",
    r"""    char@: leave_failure (cast: (char@) leave_storage\failure)
    int: value 0
    int: contract 0
    int: status 0
    lm_graph_emit_leave_text(leave_failure, temps[1], 1)
    if: kind != 1""")
rep("tool", r"""        if: name = 0 && raw != 0
            if: kind != 5 && kind != 6
                return: 2
            c.fprintf(f, "        if: lmx_graph_path_reference_store(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d, %d, l2_v%d) != 0\n            %s\n", owner, owner, kind, value, leave_failure)
            return: 0
        if: name = 0
            c.fprintf(f, "        if: lmx_graph_store_path_reference(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d, l2_v%d) != 0\n            %s\n", owner, owner, value, leave_failure)
            return: 0
""", "")
rep("tool", r"""    if: name = 0 && raw != 0
        c.fprintf(f, "        if: lmx_graph_path_int_store(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d, l2_t%d) != 0\n            %s\n", owner, owner, value, leave_failure)
        return: 0
    if: name = 0
        c.fprintf(f, "        if: lmx_graph_store_path_int(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d, l2_t%d) != 0\n            %s\n", owner, owner, value, leave_failure)
        return: 0
""", "")

# ======================================================================================================================
names = {"run": "lmx_graph_run.lm2", "graph": "lmx_graph.lm2", "tool": "l2_graph_tool.lm2"}
dst = out / "src/l2src"
dst.mkdir(parents=True, exist_ok=True)
patch = []
for key, name in names.items():
    io.open(dst / name, "w", encoding="utf-8", newline="").write(text[key])
    patch += difflib.unified_diff(base[key].splitlines(True), text[key].splitlines(True), "a/" + REL[key], "b/" + REL[key])
io.open(out / "pw.patch", "w", encoding="utf-8", newline="").write("".join(patch))
lines = (repo / "selfbuild/inputs.sha256").read_bytes().split(b"\n")
done = 0
for i, row in enumerate(lines):
    for name in names.values():
        rel = ("src/l2src/" + name).encode()
        if row.endswith(b"  " + rel):
            lines[i] = hashlib.sha256((dst / name).read_bytes()).hexdigest().encode() + b"  " + rel
            done += 1
if done != 3:
    raise SystemExit("inputs.sha256: %d rows" % done)
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
for name in sorted(names.values()):
    print(hashlib.sha256((dst / name).read_bytes()).hexdigest()[:16], name)
print(hashlib.sha256((out / "pw.patch").read_bytes()).hexdigest()[:16], "pw.patch")
