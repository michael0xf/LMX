# One TYPE: a recursive description and one consumer

Sonnet, 1 December 2026, for Fable's review (FABLE-OPUS-POINTER-FORMS-20261201-01, phase A1/A2). No code is written.

## 1. The rule

The author, 1 December 2026: «у нас нет разницы между объявлением массива и указателя и описанием соотв типа, от
места это тоже не зависит».

Norm: docs/spec/TYPE_DECLARATION_FORMS.md section 2 (the leftmost prefix is outermost; consecutive Array prefixes are
the axes of one flat Array; depth and rank are unbounded) and section 8 (every type is a TypeRef, the address of an
immutable canonical system Structure; equal normalized requirements are interned; never an integer code). Section 6:
`@(N)T`, `[](N)T`, `[](sizes)T`, each count obtained once in written order.

So a prefix chain plus a base (or ending in `@`) is one TYPE; a declaration is that TYPE plus `: name [value]`.

## 2. Today (read in code, lw13n stage and the executors' L1.3 copies)

- The type table keys a composed requirement by `(base, depth, rank, axes)` (`lmx_types.lm2` `lmx_types_composed_row`,
  `lmx_types_composed_base`); base is NONE, INT or CHAR. Meaning: an Array over `depth` pointers over the base.
- Description layout (`lmx_types_composed_description`): pointer `["@", depth, element?]`; Array
  `["Array", element, rank, extent…]` (an unspecified extent is an empty slot). The element is already a pointer to a
  description; only the key and the builder cannot nest.
- So no TypeRef exists for a pointer to an Array, a second Array layer, or a base such as `size_t` or a Structure.
- The builder reads leading square prefixes, then `@` runs (`l2_graph_build.lm2` `lm_graph_build_type_reference`); a
  head such as `@[]int` ends in the indexed-selector branch and the build refuses it.
- The module translator rewrites heads in P0 (`lm_p0_lower_types`, per place).
- The clean graph's receiver takes `@` alone (`lmx_graph_declaration_receiver`), and the interpreter and the graph
  frontend test `head = w_at` (section 6).
- A separate integer-code table (`lmx_types_intern(ctor, operand)`, `lmx_types_intern_model`) composes constructors
  recursively already, without extents. It is not a TypeRef (section 8) and stays outside this change.

## 3. The recursive TypeRef

A requirement is a **base** or a **constructor over an element**; the element is any complete description.

- Base: a catalog row description, a `c.X` description, a Structure model (question Q2), or "any" (a chain ending in
  `@`, the universal reference).
- `Pointer(depth, element)`: consecutive `@` are one constructor with their count; the element is not a Pointer.
- `Array(extents…, element)`: consecutive Array prefixes are one constructor with their axes in written order; the
  element is not an Array.
- Interning key: `(constructor, depth or rank, extents, element description address)`. The element is interned first,
  so equal requirements give one address at every depth.
- The descriptions keep today's layout; only the element becomes any description.

Mapping of today's flat answers (`base, depth, rank, axes` of `lmx_types_reference_details`):

| Description | flat answer |
|---|---|
| row `int` / `char` | base, 0, 0 |
| `Array(axes, int or char)` | base, 0, rank, axes |
| `Pointer(d, int, char or any)` | base, d, 0 |
| `Array(axes, Pointer(d, int, char or any))` | base, d, rank, axes |
| every other shape | no flat answer (0) |

Two new questions replace the other uses of that function: "is this a type description" (any depth), and "one level of
it" (constructor, count, extents, element). A reader that needs a deep shape walks the levels.

Lifetime: a composed description is imported into the consuming arena together with its element chain; a description
over a Structure model is removed with the model's arena, as the code table does for model rows
(`lmx_types_take_back`).

## 4. One consumer, called by all three

1. **The reading** (shared P0 level, used by the builder and the module translator): from the P0 fields of a TYPE it
   returns the chain of levels in written order — `@`, `@(E)`, `[]`, `[E]`, `[](E)` — and the base node (word, path,
   group, exact name, or none after a final `@`). No kernel dependency, no evaluation. It replaces
   `lm_p0_lower_types`, the builder's two loops and the glued-index reading of `[4]int`.
2. **The composition** (kernel, `lmx_types`): `compose(base description, levels with obtained counts)` normalizes and
   interns. The builder calls it for a literal chain; for live counts the builder writes the existing `$type` recipe,
   extended to hold the levels in written order, and the interpreter evaluates it once and calls the same composition
   (`lmx_graph_normalize_array_type`, `lmx_graph_use_type_entry`).
3. **The module translator** maps the same chain to its recursive `L2TypeContract` (it has Pointer and Array levels;
   it needs extents) and emits C from that. A cast, `sizeof`, a result, a formal and a local take the same contract.

Place does not enter any of the three: a formal, a result, a cast, `sizeof`, a `const:` group, DATA and CODE.

## 5. The declaration in the clean graph

A declaration with a prefixed TYPE — `@: name v` included, since `@` is a TYPE — builds one typed place: the name, the
TypeRef (or the recipe), the optional initializer. Without a value it is today's uninitialized record of that TypeRef;
with a recipe or a value it is today's `$array-place` shape, no longer special to Arrays. The interpreter has one path
for it; admission against the TypeRef follows TYPE_DECLARATION_FORMS section 1 and L2 section 18. `@(name)` in a
declaration Frame is `@: name` (the book #explicit-copy).

## 6. Readers to review

- "Is a type description": `l2_graph_build` :148; `l2_graph_tool` :316; `lmx_graph` `lmx_graph_type_form` and the two
  print paths; `lmx_reparent` :282; `lmx_types_uninit_composed` / `lmx_types_uninit_array` (outermost level).
- Flat shape: `lmx_array_owned` :133 and :146 (Array creation, char Array); `l2_graph_build` char literals;
  `l2_graph_tool` :257-280 (emits the construction — it must emit the element first);
  `lmx_graph_dump_type_head` (prints level by level); `lmx_graph_run` `lmx_graph_use_type_entry` (the sizes operand) and
  `lmx_graph_array_literal` (today rank > 0 and depth 0 only; storage is helper's A3).
- `head = w_at` that test a declaration or a result description go to the typed place or the TYPE: `lmx_graph` :2900,
  :3737, :3821, :4225; `l2_graph_build` :533, :746, :873; `l2_graph_tool` :637, :1484, :1598, :2326, :5127; helper's
  `lmx_graph_run` (commit 699c54b91) :260, :958, :1092, :3340, :3496, :4488, :4935, :5088, :5091, :5115, :5682,
  :5724-:5730, :6387, :6638, :7561, :8614, :8944, :9592; haiku's `l2_frontend_graph` :190, :321, :678, :825, :954.
- Operator uses of `@` stay: the address operator in expressions and the word list.

## 7. Questions

- Q1. Is the normal form of section 3 (one Pointer with a depth, one Array with its axes, element interned first)
  right?
- Q2. A Structure as base: is the element the model Structure's address, or a system description of kind "model" keyed
  by that address, so that `typeof` returns a canonical system Structure?
- Q3. Section 2 says the group in `@(Model)` and `[](Model)` "is not silently erased". Is a grouped base a requirement
  of its own, different from the bare base? If yes, what is its description?
- Q4. The graph prints a TYPE head from its TypeRef, so `@@int` prints as `@(2)int` today. Is the canonical spelling
  acceptable for a declaration, or must the written head survive in the clean graph?
