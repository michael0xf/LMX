# Section 5 switch: the interface between the graph side (Sonnet) and the interpreter side (helper)

Sonnet, 1 December 2026, draft 1. Norm: `DESIGN-TYPE-CONSUMER.md` section 5 with Fable review 8 and 10
(`00ed88fbb`); `DESIGN-LEAF-WRITER.md` section 11. One switch commit moves both sides from `s5/` and helper's side
folder into `*/src`; nothing goes there before.

## 1. Records

| what | record | told by |
|---|---|---|
| computed TYPE (standalone, or element 0 of an R1 application) | typed Structure record: TypeRef "computed TYPE", Lmx of the pieces P0 gives (`@` words, group `(k)`, square `[n]`, empty square `[]`, base) | the TypeRef |
| declaration with a computation, literal head (`int: t f()`, `@int: p @i`) | typed Structure record: TypeRef "declaration" over the head's TypeRef; elements: name, value (the written arguments) | the TypeRef |
| declaration with a computed head | the ordinary application record (R1), not marked; element 0 is a computed TYPE record | element 0 |
| literal pointer (`@: p 0`, `@int: p 0`, `@@int: q 0`) | leaf of the general writer: TypeRef of the pointer description, one address | description field 4 = 2 |
| pointer without a value (`@: p`, `@int: p`, formals) | leaf of absence: TypeRef "uninit:" over the pointer description, no payload | field 4 = 0 |

Gone: `$type`, `$array-place`, `$array-type`, reference cells of kinds 5, 6, 8, 9. No reader asks a pool for its role
or profile to learn a kind.

## 2. What the graph side provides

`lmx_types`: every description that stands in a TypeRef prefix starts 0 name, 1 size, 2 alignment, 3 canonical, 4
payload kind (0 nothing, 1 bytes, 2 address, 3 flat Lmx; Fable 23.1). Rows then 5 row number, 6 profile row, absent
rows 7 row description (the readers of old slots 4-6, among them `slots[6]` of an absence in `lmx_graph_run`, change:
use `lmx_types_absent_of`). Pointer 5 depth, 6 element; absence over a pointer 5 pointer; Array 5 element, 6 rank,
7+ extents; model 5 model; declaration 5 the head's TypeRef.

```
fn: lmx_types_payload_kind (@c.Lmx: description) int            # field 4; -1 for another value
fn: lmx_types_absent_of (@c.Lmx: description) @(c.Lmx)           # the description an absence stands over, or 0
fn: lmx_types_computed_type (@c.LmxArena: arena) @(c.Lmx)
fn: lmx_types_declaration (@c.LmxArena: arena; @c.Lmx: head) @(c.Lmx)
fn: lmx_types_uninit_description (...)                           # also over a pointer description
```

`lmx_types_level` answers `LMX_TYPE_CTOR_COMPUTED` / `_DECLARATION` (element: the head); `lmx_types_is_description`
answers 0 for them. Arena: `lmx_arena_take_record(arena, description)`, and under a pool profile
`lmx_arena_take_record_profiled(arena, description, profile)` (profile 0: none) -- the copy of a profiled typed
record takes the sibling. Graph (committed `fda8fe2c1`):

```
fn: lmx_graph_record (g; description; parent; count) @(c.Lmx)       # typed Structure, as lmx_graph_lmx
fn: lmx_graph_record_class (g; value) int                           # COMPUTED, DECLARATION, or 0
fn: lmx_graph_leaf_kind (description) int                           # field 4 of a leaf's description
fn: lmx_graph_pointer_read (g; leaf; @@description; @@target) int   # 0; 1 absent (description: the absence); 4 other
fn: lmx_graph_pointer_admit (g; place; source; target) int          # 0; 4; 2 the requirement is a model
fn: lmx_graph_pointer_set (g; place; target) int                    # write an already admitted address; 0, 4
fn: lmx_graph_pointer_store (g; place; source; target) int          # admit, then set; 0, 4, 2
fn: lmx_graph_pointer_new (g; description; target; @@out) int       # 0, 4, 2, 3
```

Answer 2: the graph does not run structural admission; admit the Structure at the target against the model
(`lmx_types_level` of the place gives it), then `pointer_set` (for a new leaf: `pointer_new` with target 0, admit, set).
`lmx_graph_leaf_store_in` and the literal stores take pointer places: a reference value gives its address and source
description, an int number an address (0: null). The writer `lmx_graph_leaf_write` takes a pointer description (no
literal, or an address literal); `lmx_graph_leaf_walk_value` answers a pointer leaf as agreed (reference value, the
transport type by `lmx_graph_pointer_transport`).

## 3. What the interpreter side changes (helper)

1. Reads of kinds 5, 6, 8, 9 and of the removed functions become pointer leaf reads, stores and news. Graph side done
   (`8b6b7f666`); removed: `lmx_graph_reference_cell`, `_reference_payload`, `_reference_holding`,
   `_uninit_reference`. Instead:
   - `lmx_graph_reference_kind(g, value)` (through the binding) and `lmx_graph_pointer_class(g, value)` (the record
     itself): 5 a pointer to a primitive, an Array or a pointer, 6 to a model's Structure or universal, 8/9 without a
     value, 0 otherwise. The tool emits `lmx_graph_reference_kind(...) != 0` before `lmx_graph_reference_value`.
   - `lmx_graph_assign_reference(g, place, value)`: 0; 4 a place without a value or a refused address; 2 a model
     requirement (admit, then `lmx_graph_pointer_set`).
   - `lmx_graph_ref_int` (address-of: a new `@int` leaf) and `lmx_graph_ref_lmx` (a new universal leaf) keep their
     names; `lmx_graph_pointer_holding(g, description, target)` makes any other one without admission.
   - Emitted code compares a place's kind with 5/6: `lmx_graph_own_kind` and `lmx_graph_known_place` should answer
     5 or 6 for a pointer leaf (absent folded), as the old cells did.
2. `lmx_graph_normalize_array_type` and `lmx_graph_use_type_entry` read the pieces of a computed TYPE record (no
   integer base code, no `(mode, operand)` entries).
3. Declarations: the `type_form = 2` and `3` branches (50e743582 numbering :253, :6086, :6273, :7096, :7565,
   :7832-:7843) read declaration records and R1 applications. The graph side builds them now:
   - computed TYPE: a record (class COMPUTED) of the written pieces in order -- word atoms (`@`, `@@`, the base), a
     round group as an ordinary Structure of its expression, a square group as a record of class SQUARE (an empty one
     included). `lmx_graph_type_form` answers 2.
   - declaration with a computed head: an application of three elements -- 0 the computed record, 1 the word `()`,
     2 the actuals [name word, values...]. `lmx_graph_type_form` answers 3; `lmx_graph_declaration_parts` gives leaf =
     the application, model = the computed record, candidate = actual 1.
   - `$type`, `$array-type`, `$array-place` and the integer base codes are gone from builder and graph; the builder
     no longer calls `lmx_graph_normalize_array_type`.
4. `lmx_graph_copy_owned`: a typed Structure record keeps its TypeRef (`lmx_arena_take_record`;
   `lmx_arena_take_struct_role` refuses its pool role, and the pool's stride carries the TypeRef); a pointer leaf copies by relocating its target
   (payload kind 2), never by bytes.

5. A declaration record (`@int: p @i`): the graph reads its parts (leaf = the record, model = the head's TypeRef,
   candidate = element 1) and prints it canonically; the tool emits `lmx_graph_block_declaration` for it, as for a leaf
   declaration -- your block_declaration (and block_body) take that record: evaluate the value, admit it by the head's
   TypeRef and write the place. The tool's old `@:` statement branch leaves at the switch, when nothing builds it.

6. Print (`lmx_graph_dump`) writes a pointer's target by its path from the nearest visible base, through the print's
   own index target -> (holder, index) (Fable 23.3). Known deviation: the name table is keyed by the content's address,
   not by the slot's (the author, 30 November: «address это адрес самого слота в storage»); re-keying it across
   builder, interpreter and copy is a step of its own in the plan after phase A (Opus, 1 December).

7. A program-name base head (`@Model: p`, `[]@Lib\T: a`) is built as a computed one: the carrier [TYPE record of the
   pieces, `()`, [name, value]] (Opus, 1 December). At construction, where ready values are resolved today
   (`lmx_graph_construct_field`), for a field of type_form 3:
   - `word := lmx_graph_pieces_base(g, record)`; 0: computed, leave the carrier for execution;
   - resolve `word` by visibility to the model; unresolved: leave it;
   - one actual (no value): `lmx_graph_publish_typed(g, holder, index, model, 0)`;
   - a ready value (a name, or the literal 0): resolve it to its address; for a model requirement admit it
     structurally (`lmx_graph_source_interface`, refuse 4), then `lmx_graph_publish_typed(..., model, address)`;
   - any other value (a call, an expression): leave it; execution composes it.
   Answers: 0 published, 1 stays a carrier, 3 memory, 4 refused. An Array with a value stays a carrier.

8. typeof (the book #get-type): both executors answer a TypeRef, never a type code, where TypeRefs are compared.
   - `=`: drop the condition `(left_form != 4 || right_form != 4)` (the interpreter's `==` branch before
     `lmx_graph_eval_value`), so two typeof operands compare their descriptions; the tool did.
   - the typeof branch of `lmx_graph_eval_value`: answer `lmx_graph_typeof(g, received)` of the operand's value (the
     `sys\typeof` path to a leaf as today); 0 is the absence of a type.
   - A typeof is never a number (Opus, 1 December): the `w_typeof` branch of the int evaluation evaluates the typeof
     value (its operand's refusals first) and takes the ordinary admission refusal of a reference into an int;
     `lmx_graph_address_type` is removed (graph and tool). typeof is no longer an int-returning word where the run
     classifies words by a known ABI (the places that list it with `length`); `typeof(@x)` answers the TypeRef of
     `@x`'s description. The rows that read the number: `dev/pointer_forms/sonnet/TYPEOF-ROWS.md`.

9. A TYPE may have no base (docs `cc5782ef5`): an Array chain without one is the void Array (element 0, not `[]@`),
   an `@` chain the universal reference. A pieces record then ends in its last prefix; `lmx_graph_pieces_compose`
   composes it (the base is the last piece only when that is a word that is no `@`). `lmx_types_admits`: a void
   requirement admits any element; a requirement with an element does not admit a void one. The typed square literal
   is built as written (no int Array first); the dense construction of rows other than int and char
   (`[2][2]double`) is the executor's.

10. Merge at the L1.3 freeze (`d4d49bd40`): each file here three-way merged, base `061b0f289`, against the effective
    sources (tree1c, then `*/l1_3`, then `pointer_forms/sonnet`). The files here already held every effective change
    but one: `tools/build.lm2` gained `lm_compiler_type_sizes` in the helpers' name table.

11. `nil` (design/pointer-forms/NIL-ITEM.md, graph side done). The word is `state\w_nil`, and a language receiver word (so
    `nil: T` is a call frame, no user name is `nil`). The builder writes `T: x nil` as the declaration without a value
    and `nil: T` of a written T as the record of absence itself; a computed T stays the application `nil: T` (compose
    it when it runs: a leaf or composed record of absence). A program-name base composes a `nil` value as none.
    `lmx_graph_is_nil(g, value)`: 1 for a leaf of an absence description, a composed record without a value, an
    uninit int cell; 0 for a value, a null pointer, a ready empty Array. The interpreter's `=` / `!=` with the word
    `nil` selects the other side's place without a read and asks it; `nil = nil` is equal; `:=` of `nil` or `nil: T`
    is refused. Walker (haiku): `LMX_WALK_OP_NIL` 66, `LMX_WALK_OP_COUNT` 67 in the walk header; `!=` arrives there as
    `SUB(1, EQ(a, b))`. The module translator does not lower the word `nil` yet (an unassigned part).

12. The print by level (the author, 1 December; design/leaf-writer 11.5): a pointer's primitive target in no slot is a
    graph destroyed by a physical write. No new form. The checked print (`lmx_graph_dump`, `lmx_graph_dump_marked`:
    the interpreter and native L3) answers 1 and writes the cause to stderr; native L2 emits
    `lmx_graph_dump_marked_unchecked` (struct field `unchecked`), which adds no slot check and writes the address. A
    consistent graph prints the same in both.

13. ARRAY-ELEMENT-ROW (design/pointer-forms/ARRAY-ELEMENT-ROW.md; Sonnet, 2 December, promoted from the side folders of
    Sonnet and haiku; every consumer is written against these names, none reads a code as an element type).
    - Descriptions (`lmx_types`): `lmx_types_size / _align / _payload_kind (description) int` (fields 1, 2, 4 of the common
      head, -1 for a value that is no description; under the table's gate), `lmx_types_head_cell (description, field) int`
      (the same fields of a description the caller trusts -- a TypeRef, a pool's key -- without the gate), and
      `lmx_types_array_element (array_description) @: Lmx` (the element as written).
    - Allocation: `lmx_array_new_described (arena, element, count, profile, @ out)` -- the Array of `[]element` --,
      `lmx_array_new_typed (arena, parent, reference, count, profile, @ out)` -- the whole TypeRef, `[2][2]double` --, and
      their core `lmx_array_new_dense`. 0 and the Array in `out`; `LMX_ARRAY_NOMEM` 1; `LMX_ARRAY_INVALID` 2 (no arena or
      out, a source view, an element that is no description, an alignment outside 1..16, a payload kind outside 1..3, a
      kind 2 whose size is no pointer, a kind 3 whose size is no Lmx, a count that does not fit, a profile that is no
      Structure). An element whose reference is `[..]int` or `[..]char` keeps the physical store; every other is stored by
      the payload kind of its description: 1 the value's bytes (`lmx_arena_take_dense`, pool of `LMX_TYPE_DENSE`), 2 an
      address (`lmx_arena_take_pointers`, a pointer pool of `LMX_TYPE_GRAPH_REF`), 3 a flat Lmx (`lmx_arena_take_flat`, a
      STRUCT pool). All three pools are of the role `LMX_POOL_ROLE_DENSE` and carry `element` (the key description). The
      record is of `LMX_TYPE_ARRAY_OF_DENSE`; DENSE and ARRAY_OF_DENSE are layout codes and no consumer reads them as an
      element type. No description of payload kind 3 exists in `lmx_types` yet: that path is built, not reached.
    - An element is a leaf row: `lmx_l3_type` (the s5 copy of `lmx_checks`) answers 10 for a cell of a pool of the role
      DENSE and kind PRIMITIVE; its description is the element of its pool, not a TypeRef before it. The restorer of any
      leaf row is `lmx_graph_leaf_record_in (arena, value, @ description, @ size)`; `lmx_graph_leaf_record` (the prefix
      form) stays for a caller that has no arena. `lmx_graph_dense_array (g, value)` says a record is a dense Array (int,
      char, described); `lmx_graph_array_step (g, value, @ element, @ stride)` gives the element description of its TypeRef
      and the step (size rounded up to the alignment). Read by index is `lmx_graph_index_parts` (the element cell); the
      write `a[i] := v` of the interpreter stores into the element by its row (a number atom through the leaf atom entry,
      any other value through the scalar store) and is checked against the length. Overlay `lmx_arena_refs.lm2` (s5):
      `lmx_graph_backing_cell_in` accepts a pool of the role DENSE keyed by an element for an Array of ARRAY_OF_DENSE.
    - Construction of a literal: `lmx_graph_array_literal` sends a base that is neither int nor char to
      `lmx_graph_array_literal_described` -- the shape is checked as for int and char, the Array is `lmx_array_new_typed`
      of the reference as written, and each literal is received by the row of its element place
      (`lmx_graph_leaf_store_atom`; ARRAY_STORAGE and cc5782ef5: no int Array is built first). An element that is no
      bytes (payload kind other than 1) or a field that is no cell is refused as before (2 or -1).
    - Print: the token form of a dense Array of a described element lists its elements by the text of their rows
      (`lmx_graph_dump_leaf_as`); `lmx_graph_print_element` reads the step from the TypeRef.
    - Collector: a dense pool keeps its `element` description; kind 1 is a bag of values; kinds 2 and 3 are traced as
      pointer cells and as Structure records.
    - Walker (haiku's side folder, promoted): `LmxWalkPlace` and `LmxWalkValue` carry `element`; a dense element place
      takes its scalar ABI from its row (`lmx_walk_cell_abi`); `lmx_walk_leaf_description (arena, storage)` and
      `lmx_walk_is_leaf` know the cells of a dense pool as leaf rows. Copy (haiku's side folder, gated to the dense
      layout): `lmx_copy_dense_new` makes the destination of a dense Array from the TypeRef of the source,
      `lmx_copy_element_fit` checks the source pool against the description (INVALID on a mismatch), the qualification
      of the backing knows the pool of the role DENSE; payload kind 3 is UNSUPPORTED. The cells are copied by the code that
      copies a pool by its kind: bytes (kind 1) by one block, addresses (kind 2) through the copy map.

## 4. Open for helper

- Which walker value (kind, type, ref, source_type) a pointer leaf read should give so that your evaluator changes
  least.
- Any other reader of reference cells in `lmx_walk_values` or elsewhere you need a function for.
