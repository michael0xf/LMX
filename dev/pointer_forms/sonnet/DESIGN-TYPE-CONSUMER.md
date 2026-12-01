# One TYPE: a recursive description and one consumer

Sonnet, 1 December 2026 (FABLE-OPUS-POINTER-FORMS-20261201-01, phase A1/A2). Second text: Fable's review section 6
(`7712636f3`) and the anchor on plan §29.9 (`4b8c92736`) are taken in. No code is written.

## 1. The rule

The author, 1 December 2026: «у нас нет разницы между объявлением массива и указателя и описанием соотв типа, от
места это тоже не зависит».

Norm: TYPE_DECLARATION_FORMS sections 2, 6, 7 and 8; ARRAY_STORAGE `#type-descriptor`; CORE_SEQUENCES_REGEX
`#types-details` (:271, :304-313); the book `#get-type`, `#complete-source-graph`,
`#primitive-declaration-is-the-element`.

A prefix chain plus a base (or ending in `@`) is one TYPE. A declaration is that TYPE plus `: name [value]`. The role
of a written form -- a declaration name, a type description or an ordinary value -- is set by the consumer and the
written boundary before anything is evaluated (CORE_SEQUENCES_REGEX.ru.md:236-238): in TYPE `@type` describes the
address type, in VALUE the same spelling takes the address; `[5]type` describes a type, `type[5]` reads an index. The
reading starts after the role is set and is the same for every consumer.

## 2. Today (read in code, lw13n stage and the executors' L1.3 copies)

- The type table keys a composed requirement by `(base, depth, rank, axes)` with base NONE, INT or CHAR
  (`lmx_types.lm2` `lmx_types_composed_row`, `lmx_types_composed_base`): an Array over pointers over a base.
- Description layout (`lmx_types_composed_description`): pointer `["@", depth, element?]`; Array
  `["Array", element, rank, extent…]`, an unspecified extent being an empty slot. The element is already a pointer to a
  description; only the key and the builder cannot nest. So no TypeRef exists for a pointer to an Array, a second
  Array layer, `size_t` or a Structure.
- The builder re-parses the head text and reads leading squares, then `@` runs
  (`lm_graph_build_type_reference`); `@[]int` ends in the indexed-selector branch and the build refuses it.
- The module translator rewrites heads per place (`lm_p0_lower_types`).
- A live count builds invented-name records: `$type` with an integer base code, `$array-place`
  (`l2_graph_build.lm2:1134-1142`, `:1259-1266`), recognized by name together with `$array-type`, which only the
  readers know (`lmx_graph_type_form`, `lmx_graph_normalize_array_type`).
- The receiver takes `@` alone; the interpreter and the graph frontend test `head = w_at` (section 6).

## 3. The recursive TypeRef

A requirement is a **base** or **one constructor over an element**; the element is any complete description.

- `Pointer(depth, element)`: consecutive `@` are one constructor; the element is not a Pointer.
- `Array(extents…, element)`: consecutive Array prefixes are one constructor with all axes in written order; an
  unspecified axis, an exact size and an exact zero differ in the key; the element is not an Array.
- Interning key: `(constructor, depth or rank, extents, canonical element address)`. The element is interned first.
  The element of a key is the **canonical** description: an alias row or a `c.X` has its own description over a shared
  canonical one (field 3), so `@u8` and `@uint8` are one TypeRef.
- One dereference: with `@@int: p` the value `\p` has the type `@int` -- the same level with the depth less one, or the
  element at depth 1. It comes from the same composition and has the same address as a written `@int`.
- Bases:
  - a catalog row or `c.X` description (canonical);
  - "any", the base of a chain ending in `@`;
  - a Structure model: a **system description of kind "model"** chosen by the model's address. The model Structure is
    source data and its own address is not a type. The description leaves with the model's arena;
  - a grouped base `(…)`: the requirement the group writes. The group is a written description of a Structure whose
    elements are its members; the common normalizer (`#types-details` :271 and :304-313; the book
    `#signature-grouping`, `normalizeType`) builds it and interns it by its normalized content. `(Model)` has one
    member of the requirement `Model` and is not `Model`: `sys\descriptor(@(Model)) = sys\descriptor(@Model)` is 0 and
    `@(Model): p Model` is refused by admission.
- Today's flat answers of `lmx_types_reference_details` stay for the shapes it names:

| Description | flat answer (base, depth, rank, axes) |
|---|---|
| row `int` / `char` | base, 0, 0 |
| `Array(axes, int or char)` | base, 0, rank, axes |
| `Pointer(d, int, char or any)` | base, d, 0 |
| `Array(axes, Pointer(d, int, char or any))` | base, d, rank, axes |
| every other shape | no flat answer (0) |

Two new questions replace its other uses: "is this a type description" (any depth, rows, `c.X` and absence included)
and "one level of it" (constructor, count, extents, element). A composed description is imported into the consuming
arena with its whole element chain.

## 4. One consumer

The step is plan §29.9 and builds on the coder's prefix work. A second reader beside it would be a second parser.

### 4.1 What is in main, and what each lacks

| Function (commit) | Does | Lacks |
|---|---|---|
| `lm_p0_append_compact_atom_pieces` with `lm_p0_append_prefix_group` (9989b84b7, 93c219aba), `lm_p0_counter_after` | splits a chain into pieces: `@` atoms, Square structures, counted and base groups, the base; the terminal count of `[](2)@(3)` | a count and a grouped base are the same plain Structure node (the consumer must infer the role by adjacency); a Frame keeps its head as one text, so each consumer parses the text again |
| `lm_p0_type_base_follows` | one-byte test that a base or a further prefix follows | it says nothing of the base's kind (word, path, group, exact name, implicit address) or of where the chain ends |
| `lm_p0_counter_after` (4cb5afe83, 9989b84b7) | keeps a counter inside a head when a TYPE part follows it | returns only the offset after the counter, not the counter's role or content |
| `lmx_types_composed_row` (c4908699e) | one interned canonical description per requirement | base is a code NONE/INT/CHAR, the element is not in the key, no nesting |
| operand evaluation (a37c99a03, 28a57c6bf) | prefix operands are ordinary expressions, obtained once | the carrier is the invented `$type` / `$array-place` records (and a read-only `$array-type`) with integer base codes, and squares must precede `@` |

`lm_p0_lower_types` with `lm_p0_lower_types_slot` (`p0_parser.lm2:7951-7984`, steps 23.6-23.7, made for the postfix
notation) is removed by this step.

### 4.2 The reading

One P0 function over the pieces above returns, for a head or a TYPE field, the ordered levels -- `@`, `@(E)`, `[]`,
`[E]`, `[](E)`, each with its operand node -- and the base piece with its kind. The roles (count, size, grouped base)
are recorded there, once. No kernel dependency, no evaluation. The builder and the module translator call it; no
consumer re-parses a head or reads a chain of its own.

### 4.3 The composition

`lmx_types`: `compose(canonical element, level with its obtained count)`, interning by the key of section 3. The
builder composes a literal chain at build. The interpreter composes a chain with an expression when execution reaches
its declaration. The module translator maps the same levels to its recursive `L2TypeContract` (Pointer and Array
levels; extents added) and emits C from it. A formal, a result, a cast, `sizeof`, a local and a `const:` group take
the same reading and composition.

The integer-code type table (`lmx_types_intern`, `lmx_types_intern_model`) is not called by the consumer: codes are not
types (section 8). It goes with the TypeRef migration of plan §29.8, `projects/kernel-runtime.md#type-layout`, which
lists the int-code consumers.

## 5. The declaration in the clean graph

1. A chain of literal levels with no value, or a value that is neither a call nor an expression: the record `{type}`
   or `{type value}` with the composed TypeRef; the name is in the address-to-name table. `@int: p`, `@@int: q 0`,
   `@Model: p myModel`, `[]int: values`, `@: p 0`. No wrapper record.
2. Otherwise (a count or size that is not a number literal, or a value that is a call or an expression, `@int: p @i`):
   the Structure written in the source, with all its content. Its fields are the written parts in written order: the
   head TYPE, the name, and the value Structure when written. The interpreter consumes the head with the same
   consumer, once, when it reaches the declaration.
3. The record of case 2 is told by its type, a system description made for it, not by an invented name; nothing is
   inserted into a Structure of the source. `$type`, `$array-place` and `$array-type` are removed.
4. A base in a written TYPE is the address of a description (a Structure model: the path as written), never a code.

How a TYPE lies, wherever it is written (a head here, or a standalone TYPE in an expression):

- every count and size a number literal: its TypeRef, composed at build;
- a computed count or size: one Structure whose type is the system description of a computed TYPE and whose fields are
  the written pieces in written order -- each `@`, each Square or count group as the Structure the source wrote, and
  the base.

A head that is one word (`int: t f()`) keeps today's record, the Structure named by the head word; this step does not
change it.

Printing (`sys\toLmx`): a TypeRef prints its canonical spelling, one prefix per level (`@@int`, `[2][5]int`,
`[]@@@`), so `@(2)int` prints `@@int`; an alias base prints the canonical name; a model base prints the model's path.
A computed TYPE prints its pieces, with no space between a prefix and what follows it. A record of case 2 prints the
head, `: `, the name and the value:

| Source | Record | Printed |
|---|---|---|
| `@int: p` | literal record, TypeRef of `@int` | `@int: p` |
| `@(2)int: q` | literal record, TypeRef of `@@int` | `@@int: q` |
| `@int: p @i` | declaration record: TypeRef of `@int`, `p`, `@i` | `@int: p @i` |
| `@(getDepth())int: p` | declaration record: computed TYPE [`@`, (`getDepth()`), `int`], `p` | `@(getDepth())int: p` |
| `[](sizes)int: a` | declaration record: computed TYPE [`[]`, (`sizes`), `int`], `a` | `[](sizes)int: a` |

"Obtained once" holds under rule 2: an explicit path reads a declaration record and executes nothing (the book,
`#receiver-args-only` :722), so a TYPE with an expression is consumed only when execution reaches the declaration;
the obtained TypeRef belongs to that activation's place, and no reader consumes the same reach again. A repeated
declaration reached later is a new consumption of its own written TYPE.

## 6. Readers to review

- "Is a type description": `l2_graph_build` :148; `l2_graph_tool` :316; `lmx_graph` type_form and the two print paths;
  `lmx_reparent` :282; `lmx_types_uninit_composed` / `lmx_types_uninit_array` (outermost level).
- Flat shape: `lmx_array_owned` :133, :146; `l2_graph_build` char literals; `l2_graph_tool` :257-280 (emit the element
  first); `lmx_graph_dump_type_head` (level by level); `lmx_graph_run` the sizes operand and `lmx_graph_array_literal`
  (rank > 0, depth 0 today; storage is helper's A3).
- `typeof` (in phase A, Opus): `lmx_graph_type_form` takes every row, `c.X` and absence description;
  `lmx_graph_array_typeof` resolves a bare name as a binding; two `typeof` operands compare as TypeRefs
  (`lmx_graph_eval_number`). `typeof(@x)` keeps its code route until the rows that expect codes migrate.
- `head = w_at` that test a declaration or a result description go to the typed record or the TYPE: `lmx_graph`
  :2900, :3737, :3821, :4225; `l2_graph_build` :533, :746, :873; `l2_graph_tool` :637, :1484, :1598, :2326, :5127;
  helper's `lmx_graph_run` (18b143a78) :260, :958, :1092, :3359, :3515, :4507, :4954, :5107, :5110, :5134, :5701,
  :5743-:5749, :6406, :6657, :7580, :8633, :8963, :9611; haiku's
  `dev/leaf_writer/haiku/l1_3/src/l2src/l2_frontend_graph.lm2` (a379d87ad) :190, :321, :678, :825, :954.
- Operator uses of `@` stay: the address operator in expressions and the language-word list (helper's :3784, :9556).

## 7. Order of the code

1. `lmx_types`: the recursive key, the model and group descriptions, one-level reading, import of chains.
2. P0: the reading over the existing pieces; `lm_p0_lower_types` removed with the old forms it served (phase B must
   have converted the sources first, or the removal waits for phase C).
3. Builder, interpreter, printer: rules 1-4 of section 5 and the readers of section 6.
4. Module translator: levels to `L2TypeContract`.
