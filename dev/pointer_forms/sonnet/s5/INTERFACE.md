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

`lmx_types` (every leaf description starts: 0 name, 1 size, 2 alignment, 3 canonical, 4 payload kind -- 0 absent,
1 bytes, 2 address; rows then 5 row number, 6 profile row, absent rows 7 row description; pointer 5 depth,
6 element; absent pointer 5 pointer description):

```
fn: lmx_types_payload_kind (@c.Lmx: description) int            # 0, 1, 2; -1 not a leaf description
fn: lmx_types_computed_type (@c.LmxArena: arena) @(c.Lmx)        # the one description "computed TYPE"
fn: lmx_types_declaration (@c.LmxArena: arena; @c.Lmx: type_ref) @(c.Lmx)   # interned over type_ref
fn: lmx_types_uninit_description (...)                           # also over a pointer description
```

`lmx_types_level(arena, description, @ctor, ...)` answers `LMX_TYPE_CTOR_COMPUTED` and `LMX_TYPE_CTOR_DECLARATION`
(element: the head's TypeRef) beside today's constructors; the two kind descriptions are prefixes only, never TYPE
values (`lmx_types_is_description` answers 0 for them).

Arena: `fn: lmx_arena_take_record (@c.LmxArena: arena; @c.Lmx: description) @(c.Lmx)` -- a Structure record whose
TypeRef stands before the Lmx (`lmx_types_record_reference` reads it; the collector keeps it). Graph:

```
fn: lmx_graph_record (@c.LmxGraph: g; @c.Lmx: description; @c.Lmx: parent; size_t: n) @(c.Lmx)   # as lmx_graph_lmx
fn: lmx_graph_record_class (@c.LmxGraph: g; @: value) int      # 0 no record; the TypeRef's ctor
fn: lmx_graph_pointer_read (@c.LmxGraph: g; @: leaf; @@c.Lmx: description; @@: target) int   # 0; 4 not a pointer leaf; 1 absent (description answered)
fn: lmx_graph_pointer_store (@c.LmxGraph: g; @: place; @c.Lmx: source; @: target) int   # admission by source's requirement, then the address; 4 absent place or refused
fn: lmx_graph_pointer_new (@c.LmxGraph: g; @c.Lmx: description; @: target; @@: out) int      # a new pointer leaf; admission
```

The writer `lmx_graph_leaf_write(g, description, literal, out)` takes a pointer description (literal 0 or none); the
restorer `lmx_graph_leaf_read` is unchanged; `lmx_graph_leaf_walk_value` answers a pointer leaf as the walker's
reference value (say what fields you need: this is the point to settle first).

## 3. What the interpreter side changes (helper)

1. Reads of kinds 5, 6, 8, 9 and `lmx_graph_reference_cell`/`_payload`/`_holding`/`uninit_reference` become pointer
   leaf reads, stores and news.
2. `lmx_graph_normalize_array_type` and `lmx_graph_use_type_entry` read the pieces of a computed TYPE record (no
   integer base code, no `(mode, operand)` entries).
3. Declarations: the `type_form = 2` and `3` branches (50e743582 numbering :253, :6086, :6273, :7096, :7565,
   :7832-:7843) read declaration records and R1 applications.
4. `lmx_graph_copy_owned`: a typed Structure record keeps its TypeRef; a pointer leaf copies by relocating its target
   (payload kind 2), never by bytes.

## 4. Open for helper

- Which walker value (kind, type, ref, source_type) a pointer leaf read should give so that your evaluator changes
  least.
- Any other reader of reference cells in `lmx_walk_values` or elsewhere you need a function for.
