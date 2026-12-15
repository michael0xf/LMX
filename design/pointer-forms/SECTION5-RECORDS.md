# Section 5: the physical records

> **Редакция автора 2 декабря** (`docs/spec/REVISION_2026-12-02_ARRAYS.md`, обзор `design/astra/`). §2 A: основа TYPE
> — слово или путь; группа после префикса — счётчик, не основа (ревью §12; Astra C09).

Sonnet, 1 December 2026 (FABLE-OPUS-POINTER-FORMS-20261201-01). The design (`DESIGN-TYPE-CONSUMER.md` section 5, agreed
in Fable 8) fixes the shape of the records; it does not fix how the kernel tells their kind or stores a typed address.
Both change what `lmx_graph_run` (helper), `lmx_graph`, the builder, the graph tool, the arena and the collector
read.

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

## 2. Agreed (Fable review section 10, `00ed88fbb`)

The kind of a record is told by the TypeRef in front of it (kernel rules 2.0 `#value-record`; plan M15), never by the
pool, its role or its profile.

**A. A computed TYPE** (a standalone TYPE, and element 0 of R1): a typed record -- the TypeRef of the description made
for the kind "computed TYPE", then the flat Lmx. Its elements are the pieces the common P0 gives (design 4.1): `@`
words, the count group `(k)`, a size as the square Structure `[n]` holding its expression, an open level as the empty
square Structure `[]`, and the base (a word, a path or a group; none under a chain ending in `@`). Words stay only for
`@` and the base (the author, 30 November: brackets are Structures). Printing concatenates the pieces.

**B. A declaration with a computation** (`int: t f()`, `@int: p @i`): a typed record whose TypeRef is a description of
the kind "declaration" over the TypeRef of the literal head, interned by that TypeRef, as the descriptions of absence
are. Elements: the written arguments (name, value). The application record of R1 (computed head) is not marked: its
element 0 is a computed TYPE record, and the consumer tells a declaration by it.

**C. A literal record of a pointer value** (`@@int: q 0`, `@size_t: count`, `@@: storage`, `@@int: p2 @p1`): in the
step, as a leaf of the general writer -- the TypeRef of the composed description and one address; written by the general
writer, read by the general restorer; size and alignment from the description; the collector learns from the description
that the payload is an address. One memory handout for all pointers. It is the next part of the leaf writer, not a
second mechanism (to agree with Opus).

**Readers.** A reader that takes any typed record with an Lmx payload for an Array is a finding: the kind comes from the
description. The list follows haiku's search.

**D. Order.** A and B, then C. One switch commit once the interpreter side is ready: `lmx_graph_normalize_array_type`
and `lmx_graph_use_type_entry` read pieces; the `type_form = 2` and `3` branches of `lmx_graph_run` (50e743582
numbering :253, :6086, :6273, :7096, :7565, :7832-:7843) read the descriptions.
