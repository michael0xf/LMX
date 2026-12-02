# The `nil` item (plan `#typed-nil-plan`; after the L1.3 freeze)

> **Редакция автора 2 декабря** (`docs/spec/REVISION_2026-12-02_ARRAYS.md`, обзор `design/astra/`). Примеры `[]int: a
> nil` и "запись Array без значения" как отсутствие не соответствуют норме: Array без значения не бывает; `nil`
> указателя и пустой Array различаются (Astra C03).

Sonnet, 1 December 2026; approved by Opus the same day with the refusal of an assignment of `nil`. Three owners, one
switch; coding at the L1.3 freeze.

## Norm

- A declaration without a value writes a typed absence: the record's TypeRef is `uninit:T`, no payload (L2 §3-3.1,
  `L2_spec_ru.md:275-277`, `#uninit-record-control`).
- The absence is written `nil: T`, or `nil` where T is known (the author, 17 November, `LMX_blog/2026-11-17.md#typed-nil`);
  `int: x nil` is the place `int: x`.
- A variable may be compared with `nil`; there is no `nil` number (`#nil-comparison`). A null pointer stays `0`; a
  pointer without a value uses the same `nil`.
- A path write into a field without a value is refused (30 November; already in `s5`, DESIGN-LEAF-WRITER 11.3).
- `nil` differs from `0`, from truth and from selecting a `required` input (`L2_spec_ru.md:277`; semantics
  `#explicit-copy` reading rule 4).
- The norm gives `nil` three places: a declaration value (`int: x nil` = `int: x`), `nil: T` as a typed absence value
  (it may fill a formal explicitly), and a comparison. It defines no assignment of `nil`: `a := nil` and
  `S\f := nil` would make a present place absent -- in a graph field an absence record with storage, which never
  exists in the graph -- so such an assignment is refused, as every ambiguity is (Opus, 1 December).

## 1. Sonnet: the word and the builder (graph side)

1. `nil` becomes a word of the language (`lmx_graph_language_receiver`): no user name is `nil`.
2. Builder, where T is written: a declaration value `nil` builds the absence record of the declared TypeRef, exactly as
   no value (`int: x nil`, `@int: p nil`, `[]int: a nil`; a program-name base: publish composes the TypeRef, then the
   same). `nil: T` in a value position builds an absence record of T when T is literal; a computed T stays its
   application, composed at execution. A bare `nil` elsewhere (a comparison) stays the word: the receiver knows the
   type.
3. `lmx_graph_is_nil(g, value)`: 1 for a record of absence -- a leaf of an `uninit:` description, a pointer without a
   value, an Array record without a value (`LMX_TYPE_UNINIT_COMPOSED`) --; 0 for a value, a null pointer and a ready
   empty Array included. Used by both executors and the walker.
4. Print: a declaration without a value prints `T: x`; an absence record outside a declaration prints `nil: T`.
5. The graph tool: `x = nil`, `x != nil` emit the operand's place (no value read) and `lmx_graph_is_nil`; a `:=` with
   `nil` or `nil: T` on its right side emits the refusal.

## 2. Helper: the interpreter

1. `=` / `!=` with the word `nil` on a side: select the other side's place without reading a value (a read of an
   absence refuses today), answer `lmx_graph_is_nil`; `!=` the negation. The word `nil` on both sides: equal.
2. An assignment of `nil` or `nil: T` by `:=`, a call's local and a path write alike, is refused as an ambiguous
   admission; the place keeps its value.
3. `required` asks what the comparison with `nil` asks (plan point 6).

## 3. Haiku: the walker (`lmx_walk_values`)

A walker value without presence (`present` 0) compared with `nil` answers by presence: `x = nil` true when absent,
without a read of the absent bytes; the same for the values a walker passes to a receiver that compares with `nil`.

## Rows it moves

- Declaration-form controls (`dev/pointer_forms/sonnet/controls`), the 35 programs with `nil`: C01-C12 `_absent`,
  C04_address, C13_absent, C14_absent, D08_absent, L01_null, L03_null, L05-L08 `_absent` and `_null`, P2_published_absent,
  Q01/Q02 `_absent`, S1_empty, S1_null, T01-T04 `_absent`, Z01_absent, Z02-Z04 `_empty`. Their expectations stand as
  written before the pf02 run. They also need the pointer leaves, the TypeRef consumer and the Array admission of s5.
- The 665 graph-set rows write no `nil`.
- The old-rule pins named by the plan (point 5: `typeof`, `struct_index`, `uninit_reference_*`) move by `typeof`
  (`TYPEOF-ROWS.md`) and by the pointer leaves, not by this item; their rewrite is the same switch.
