# Section 5: the physical records, for review before the code

Sonnet, 1 December 2026 (FABLE-OPUS-POINTER-FORMS-20261201-01). The design (`DESIGN-TYPE-CONSUMER.md` section 5, agreed
in Fable 8) fixes the shape of the records; it does not fix how the kernel tells their kind or stores a typed address.
Both change what `lmx_graph_run` (helper), `lmx_graph`, the builder and the graph tool read.

## 1. Today

| Written | Record today | Told by |
|---|---|---|
| `int: t f()` | Structure named `int`: name, value | the head word |
| `@: p`, `@: p 0` | a typed pointer cell (uninit wrapper, or null cell), named `p` | the cell's pool type |
| `@: p Model` | Structure named `@`: name, value; resolved at publish | the head word |
| `@int: p`, `[]int: v` | uninitialized record of a composed TypeRef (`LMX_TYPE_UNINIT_COMPOSED`) | pool type |
| `[]int: v [1 2]` | Array with its TypeRef | pool type |
| a computed TYPE | `$type` Structure: integer base code, `(mode, operand)` entries | the invented name |
| a computed declaration | `$array-place` Structure: name word, `$type`, initializer | the invented name |

## 2. Proposed

**A. A computed TYPE** (a standalone TYPE, and element 0 of R1): a Structure of the written pieces in written order,
nothing else -- `@` runs as words, each followed by its count group when written; a size as the words `[` and `]`
around its expression; an open level as the word `[]`, followed by its rank group when written; then the base (a word,
a path, or a group), absent under a chain ending in `@`. `[](sizes)int` is `[]`, (`sizes`), `int`; `[n]@(k)T` is
`[`, `n`, `]`, `@`, (`k`), `T`. Its kind is told by the pool role of the Structure, `LMX_POOL_ROLE_TYPE` (new; the
precedent is `LMX_POOL_ROLE_FN`), which copy and merge keep. Printing concatenates the pieces.

**B. A declaration with a computation.** `int: t f()` and `@int: p @i`: the Structure named by its head, elements the
written arguments (name, value), in a Structure pool of role `LMX_POOL_ROLE_DECLARATION` (new) whose pool profile is
the TypeRef of a literal head (the "description made for it" that carries the TypeRef). R1 for a computed head: the
application form `{pieces, "()", arguments}` in the same role, profile 0. No kernel path asks a name.

**C. A literal record of a pointer value** (`@@int: q 0`, `@int: p 0`, `@: p 0`): `{TypeRef, address}`. Today only the
two depth-one cells exist (int, Structure), without a TypeRef. Proposed: one pool of address cells per TypeRef, the
TypeRef as the pool's `type_ref` (as the leaf pools), read by `lmx_types_record_reference`, traced by the collector as
the address cells are. This needs `lmx_arena` (the pool) and `lmx_gc_graph` (the trace), and the walker's reads.

**D. Order.** A and B first (they remove `$type` and `$array-place`), with the interpreter side by helper:
`lmx_graph_normalize_array_type` and `lmx_graph_use_type_entry` read pieces; the `type_form = 2` and `3` branches of
`lmx_graph_run` (50e743582 numbering :253, :6086, :6273, :7096, :7565, :7832-:7843) read the roles. C after it.

## 3. Questions

1. Is a pool role (A, B) the kind mark you mean by "a description made for it", with the TypeRef as the declaration
   pool's profile? The alternative is a type description per kind stored in a TypeRef prefix, which Structures do not
   have today.
2. Is C part of this step, or does `@@int: q 0` stay today's refusal until the pointer leaves (the leaf plan keeps
   references as cells in L1.3)?
