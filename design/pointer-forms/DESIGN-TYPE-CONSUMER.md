# One TYPE: a recursive description and one consumer

> **Редакция автора 2 декабря** (`docs/spec/REVISION_2026-12-02_ARRAYS.md`, обзор `design/astra/`). §5 п.1 (`[]int:
> values` в семействе отсутствия, `lmx_types_uninit_array`) заменён: Array из семейства отсутствия исключён,
> отсутствует только указатель на Array (Astra C02). Остаток R1/R2 в §5 и строки с группой-основой в §4.1 сняты ревью
> §12: группа после префикса — счётчик (Astra C09, C10).

Sonnet, 1 December 2026 (FABLE-OPUS-POINTER-FORMS-20261201-01, phase A1/A2). Fourth text: Fable's review sections 6
(`7712636f3`), 7 (`52ec2de2a`), 8 (`a29ef10e9`, the third text agreed) and 9 (`fbac494cd`) and the anchor on plan §29.9 (`4b8c92736`) are taken in. Code of sections 3 and 4 is
in `dev/pointer_forms/sonnet/src` and `tools` (graph side `e78ceae72`); the module translator part is open.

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
    source data and its own address is not a type. Its table row leaves with the model's arena; the description itself is never freed, neither with the model
    nor with any array of the type: it belongs to the canonicalization, one for every value of the type;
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
| `lm_p0_append_compact_atom_pieces` with `lm_p0_append_prefix_group` (9989b84b7, 93c219aba), `lm_p0_counter_after` | splits a chain into pieces: `@` atoms, Square structures, counted groups, the base; the terminal count of `[](2)@(3)` | a count and a grouped base are the same plain Structure node (the consumer must infer the role by adjacency); a Frame keeps its head as one text, so each consumer parses the text again |
| `lm_p0_type_base_follows` | one-byte test that a base or a further prefix follows | it says nothing of the base's kind (word, path, exact name, implicit address) or of where the chain ends |
| `lm_p0_counter_after` (4cb5afe83, 9989b84b7) | keeps a counter inside a head when a TYPE part follows it | returns only the offset after the counter, not the counter's role or content |
| `lmx_types_composed_row` (c4908699e) | one interned canonical description per requirement | base is a code NONE/INT/CHAR, the element is not in the key, no nesting |
| operand evaluation (a37c99a03, 28a57c6bf) | prefix operands are ordinary expressions, obtained once | the carrier is the invented `$type` / `$array-place` records (and a read-only `$array-type`) with integer base codes, and squares must precede `@` |

`lm_p0_lower_types` with `lm_p0_lower_types_slot` (`p0_parser.lm2:7951-7984`, steps 23.6-23.7, made for the postfix
notation) is removed by this step.

### 4.2 The reading

In `p0_parser.lm2`, no kernel dependency and no evaluation:

- `lm_p0_type_level(field, array_chain, ...)` reads one prefix level from the compact pieces: its kind (`@` with a
  literal depth, `[]`, `[](E)`, `[E]`), the operand region of a count or size, and the next field (0: the chain ends).
  A group right after `@` is its count and a group right after `[]` the rank or the axis sizes: there is no grouped
  base (the author, 1 December 2026, `LMX_blog/2026-12-01-type-prefix-forms.md`);
- `lm_p0_type_head(bytes)` makes the same pieces of a head in a TYPE role.

The builder calls both; the module translator will. No consumer re-parses a head or reads a chain of its own.

### 4.3 The composition

`lmx_types`: `pointer_of`, `array_of`, `model_description`, one-level reading, dereference,
interning by the key of section 3; `composed_base` stays as a wrapper with its former answers.

The builder resolves no names (kernel rules §3.5: words in heads, paths and expressions stay words in the source graph;
Fable 8.1). It composes a TypeRef at build when every level is literal and the base is a word of the language -- a
profile row, `c.X`, or no base after `@` (`lm_graph_literal_type`). A base
that is a program name (`Model`, `Lib\Model`) leaves the head as its written words; the
consumer composes the TypeRef -- for a declaration with a ready value where a ready pointer value is resolved today
(`lmx_graph_publish`), otherwise when execution reaches the declaration -- and refuses a name that does not resolve
under the visibility rule; the program is built all the same. The interpreter composes a computed TYPE when execution
reaches its declaration.

The module translator takes the same levels through one consumer (`lm_compiler_type_read`, `_head_read`) into its
recursive `L2TypeContract` (Pointer and Array levels, extents added) for every position of a TYPE. A constant count
(number literals and machine operations over them, `@(1 + 1)int`) is obtained once at translation, the same value as at
execution (Fable section 9). A count that reads the execution state is composed by the emitted code where the
declaration is reached, the place being a typed record; until that is built the form stays an open finding under plan
29.9 and the translator's message names its own gap, never a rule.

The integer-code type table (`lmx_types_intern`, `lmx_types_intern_model`) is not called by the consumer: codes are not
types (section 8). It goes with the TypeRef migration of plan §29.8, `projects/kernel-runtime.md#type-layout`, which
lists the int-code consumers.

## 5. The declaration in the clean graph

1. A chain of literal levels with no value, or a value that is neither a call nor an expression: the record `{type}`
   or `{type value}` with the composed TypeRef; the name is in the address-to-name table. `@int: p`, `@@int: q 0`,
   `@Model: p myModel`, `[]int: values`, `@: p 0`. No wrapper record.
2. A declaration with a computation (a value that is a call or an expression, `int: t f()`, `@int: p @i`) has one shape
   whatever its head: a Structure whose elements from zero are the written arguments, the name and the value. Its name
   in the name table is its head and serves printing; its type, the system description made for that kind of record,
   tells the kind at execution, and for a literal chain carries its TypeRef. A one-word head is a chain with no prefix:
   `int: t f()` and `@int: p @i` both have length 2, element 0 the name. The interpreter consumes the head once, when
   it reaches the declaration.
3. `$type`, `$array-place` and `$array-type` are removed; nothing is inserted into a Structure of the source.
4. A base is never a code: in a record it is part of the TypeRef; a program name stays a written word of the head until
   the consumer composes the TypeRef (4.3).

How a TYPE lies, wherever it is written: with every count and size a number literal, its TypeRef composed at build;
with a computed one, its written pieces as the Structures the source wrote (below).

**A square group** (Fable review 11). A piece written in square brackets is a Structure record whose TypeRef is the one
description of the kind "written in square brackets", name `[]`, canonical (field 3) the requirement of a written
Structure, `lmx` (the author's revision of 1 December, `docs/spec/REVISION_2026-12-01_LMX.md` §1: a Structure made from
the source is of type `lmx`, a pointer to an LMX Structure; `[]@` is an Array of void addresses, and `lmx` is admitted
into `[]@`, not the reverse). An empty `[]` is an empty record of it. A round group gets no mark, since
every unmarked written Structure prints round. The one description is for a square group at any place; no second mark is
added later. How the other square groups lie today:

| written | lies today as | prints |
|---|---|---|
| a square group among other fields or arguments | an ordinary Structure (`lm_graph_build_sequence`) | round: its form is lost until it takes this mark |
| an initializer after a typed head | built into the Array it initializes | by the Array |
| an index `a[i]` | an operation record with the word `[]` | `a[i]` |
| a square piece of a computed TYPE | `$type` / `$array-type` records (this step replaces them) | |
| the sizes literal of `[]([2 3])T` | nothing: composed into the TypeRef at build | the canonical `[2][3]T` |

**Admission** (the author 1 December; `ARRAY_STORAGE` `#array-admission`, `16eabaca8`): a more general requirement
admits a more specific type, no type changes, the reverse is not admitted; what the two types do not establish is
refused, never decided by a value's current length. `lmx_types_admits(want, have)` decides it: a universal pointer
admits pointers of its depth (at depth 1, any); a pointer, its depth with an admitted element; one open axis, any axes
of an admitted element; one fixed axis, axes of that known product; more axes, the same rank with each open or equal.

**The head with an expression** (`[](sizes)int: a`, `@(getDepth())int: p`) is the general question of a Frame whose head
holds an expression, not one of declarations. The documents say that a composed head keeps its complete written
structure (kernel rules §3.5) and is not forced into a canonical word cell (book :4821); they do not fix where its pieces
lie. The two representations went to the author; until the answer the step follows R1 (Fable 8.2), the existing form of
every Frame with an expression head, element 0 being the written pieces. The length of a declaration with a literal head
(rule 2, 2) and of one with an expression head (R1, 3) differ as a Frame with a word head and one with an expression head
differ today; R2, if chosen, changes all Frames with an expression head at once, separately.

- R1, today's form of every Frame with an expression head (`lm_graph_build_application`, calls included): a Structure
  of three elements -- 0 the head (the written pieces as one Structure), 1 the application word `()`, 2 the Structure
  of the written arguments.
- R2, the shape of rule 2: the elements are the written arguments (name, value); the record's type, the description made
  for it, holds a reference to the Structure of the written head pieces. Found from the record through its type, never
  by a name. Applied to calls too if it is the general rule.

The program that tells them apart (print identical, length different):

```lmx
Case:
    int: seen 0
    S:
        []int: sizes [2 3]
        [](sizes)int: a
    run:
        data\seen := length(S\[1])
```

R1: `seen` 3. R2 (the uninitialized declaration has the one argument `a`): `seen` 1.

**The path step** (agreed, Fable 8.3). A Structure answers its head when the head is a word (path-step review 2.1):
`S\int` selects the record of `int: t f()`. A composed head is no path word; such a record is selected by its element
index `S\[N]`.

**Printing** (`sys\toLmx`; the row `[]@Lib\Model: refs` shows the record once the consumer has
resolved the name): a TypeRef prints its canonical spelling, one prefix per level (`@@int`, `[2][5]int`,
`[]@@@`); an alias base prints the canonical name; a computed TYPE prints its pieces, with no space between a prefix and
what follows it. A model base is printed by the path the print builds, since a `{type}` record keeps no path: the bare
name when the model is visible from the declaration by the visibility rule, otherwise the path from the nearest visible
base; the path resolves from the declaration to the same model. A longer written path prints shorter (formatting). The
model's name comes from the second table, Structure address to slot address.

| Source | Record | Printed |
|---|---|---|
| `@int: p` | literal record, TypeRef of `@int` | `@int: p` |
| `@(2)int: q` | literal record, TypeRef of `@@int` | `@@int: q` |
| `@(2)int: q f()` | declaration record (TypeRef `@@int`), `q`, `f()` | `@@int: q f()` |
| `@int: p @i` | declaration record (TypeRef `@int`), `p`, `@i` | `@int: p @i` |
| `@uint8: p` | literal record, `@` over the canonical `u8` | `@u8: p` |
| `[]@Lib\Model: refs` | head words until resolved, then a record, Array of `@` over `Lib\Model` | `[]@Model: refs` where `Model` is visible, else `[]@Lib\Model: refs` |
| `@(getDepth())int: p` | computed head [`@`, (`getDepth()`), `int`] (R1 or R2), `p` | `@(getDepth())int: p` |
| `[](sizes)int: a` | computed head [`[]`, (`sizes`), `int`] (R1 or R2), `a` | `[](sizes)int: a` |

"Obtained once": an explicit path reads a declaration record and executes nothing (the book, `#receiver-args-only`
:722), so a TYPE with an expression is consumed only when execution reaches the declaration. One written declaration
reached again (in a loop or a new call) is not a duplicate: it uses its place again, its TYPE is consumed again, once per
reach, and the composed TypeRef is checked against the type of the place. Two DISTINCT declarations of the same variable
name on one level are forbidden in DATA and CODE (the author's revision of 1 December, which replaces the rule of 30
November about a repeated declaration on the former place; `docs/spec/kernel-implementation.ru.md#named-field-lookup`).
The Structure of a computed TYPE in the graph is never replaced by the obtained TypeRef: execution does not change the
source record.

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

1. `lmx_types`: the recursive key, the model description, one-level reading, import of chains.
2. P0: the reading over the existing pieces; `lm_p0_lower_types` removed with the old forms it served (phase B must
   have converted the sources first, or the removal waits for phase C).
3. Builder, interpreter, printer: rules 1-4 of section 5 and the readers of section 6.
4. Module translator: levels to `L2TypeContract`.
