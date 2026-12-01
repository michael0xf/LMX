# The step "withdrawn pointer and array forms leave the project": design

Opus, 1 Dec 2026, FABLE-OPUS-POINTER-FORMS-20261201-01. The author's order, through Fable.

Norm:
- L2 section 18 (L2_spec_ru.md:1030-1044) and section 2.2 (:118-123);
- docs/spec/TYPE_DECLARATION_FORMS.md sections 1, 2 and 6.

Evidence:
- `ACCEPTANCE-TABLE.md` in this folder: one program per form, on lw13n and pwc02;
- Sonnet's probes on both translators and on l1trans;
- the inventories: `dev/pointer_forms/helper/INVENTORY-A.*` for documents, plan, tools and dev, and haiku's
  `INVENTORY-B.*` for sources and tests.

## 1. What is accepted today

L2 module translator (p0 lowering, `lm_p0_lower_types`):
- accepted: `@T: name [v]` as locals, formals and casts, depth 1-3, `const: (@char: q 0)`;
- refused (findings, fixed before any replacement):
  - a function result `fn: f () @int` ("incompatible entry signature");
  - a type group `(@int)` ("unknown type");
  - `sizeof(@int)` ("no known storage contract");
  - `(cast: (const: @char) p)` ("unsupported cast contract");
  - `[N]T` locals ("a name glued to a value's index");
  - array locals ("unsupported body").

Clean graph (builder `l2_graph_build`, interpreter):
- accepted: `@int: name`, `@@int`, and the `[]`, `[N]`, `[](N)`, `@(N)` and `[]@` forms without a value; `@: p Model`;
- refused:
  - every `@Type: name value`, `@size_t:` and `@@:` answer 3: the head `@Type` is not a declaration, since
    `lmx_graph_declaration_receiver` (lmx_graph.lm2:2608-2617) takes `@` alone;
  - every `@[`… head is refused at build (2);
  - `@: p 0` at the root answers 4.

L1 translator:
- accepted: `@: T name`, `(cast: (@: T) x)`, result `@(T)`, `sizeof(@(T))`;
- refused: both `@T:` and `T@:`. L1 has its own spelling (section 3).

pwc02 answers the same on every program, so these are the state of the published kernel, not of L1.3.

## 2. Phase A: acceptance (before any source is converted)

The author, 1 Dec 2026, on an earlier wording of this section (per-slot and "machine body" items): «у нас нет разницы
между объявлением массива и указателя и описанием соотв типа, от места это тоже не зависит». So phase A is one rule,
not a list of places.
- A1, one TYPE consumer (Sonnet). A prefix chain (`@`, `@(N)`, `[]`, `[N]`, `[](N)`, `[](sizes)`, in any order and
  depth) followed by a base, or ending in `@`, is one TYPE.
  - The common parsing reads it, and one function consumes it.
  - A declaration is that TYPE followed by `: name [value]`. It is the same TYPE with a name and an optional value,
    nothing else.
  - The rule is the same wherever the TYPE is written: data, code, a formal, a result, a cast, sizeof, a const group,
    a field. Nothing depends on the place.
  - No place is recognised by a `fn:` head, and the graph carries no hidden mark for it.
- A1 fixes defects, it does not extend them. Today's position-dependent paths are the defects themselves:
  - the per-slot lowering in p0 (`lm_p0_lower_types_slot` :7951 and `lm_p0_lower_cast_pointer` :8021);
  - the graph receiver's test of a head equal to `@` alone (lmx_graph.lm2:2608-2617);
  - the interpreter's `head = state\w_at` tests;
  - the glued-index reading of `[4]int: a`.

  Each is replaced by the one consumer, not patched slot by slot.
- A2, the tools after the consumer (Sonnet with helper and haiku for their files). The module translator emits C from
  the consumed TYPE, and the clean graph builds its leaf from it. Neither re-reads the written head on its own.
- A3, storage. An Array place without a value allocates nothing (TYPE_DECLARATION_FORMS section 1).
  - An initializer creates a language Array, a graph object on the common Lmx basis, wherever the declaration
    stands. A raw C array never becomes one (L2 section 19).
  - The memory comes from the explicit contract of the running context. Where there is none, the refusal names that
    rule, not "unsupported body".
- `@: p 0` at the root answering 4 is a form of L2 section 18, so it is a finding inside the criterion.
- A4, controls (Sonnet). Every documented form gets a control with its expectation written from the document before a
  run; the set has none for most of them. That includes `@Model:` with a requirement written the way the norm says. If
  a program written by the document does not build, that is a finding; the program is not changed until it passes.
- Criterion: the table of section 1 has no refusal left, except those the norm itself defines.

## 3. Phase B: the mass replacement (helper and haiku, a script)

Rules, applied to the L2/LMX text only: .lm2 and .lm3 sources, tests, tools, and documents that are not HISTORY.

| Withdrawn | Norm |
|---|---|
| `T@: name v`, `T@@: name v` (postfix declaration) | `@T: name v`, `@@T: name v` |
| `(cast: (T@) x)`, `(cast: (T@@) x)` | `(cast: (@T) x)`, `(cast: (@@T) x)` |
| `sizeof(T@)` | `sizeof(@T)` (after A1) |
| result `T@` / `T@@` | `@T` / `@@T` (after A1) |
| `@: name T v` where T is a concrete type | `@T: name v` |
| `@: name T` (T a concrete type, no value) | `@T: name` |
| formal `(@: p int)` | `(@int: p)` |
| result `@: T` | `@T` |
| `@: name void v` | `@: name v` |

- Kept: `@: name Role` and `@: name value`. In these the second word supplies the target, the universal reference of
  TYPE_DECLARATION_FORMS section 3, so they are not withdrawn.
- The script tells a concrete type from a role by a list: the profile rows, `c.*` door types, and the kernel's C struct
  names. A word not on the list is flagged for a person, never guessed.
- The script is written out with its rules. It first runs on a dry copy, which is built in the window. Its outputs must
  equal today's, byte for byte, for the kernel's generated C and for the set's prints.
- Documents are converted through their sources (Fable 4): the book through provenance/ and its render, the
  specification examples through their registrars, the listings of docs/spec/patterns through their sources.
  - Derived files are not fitted.
  - The files on which a statistic, a PDF or an XLS depends are listed apart, and the author decides on them.
- The `c.array` blocks of the kernel sources are an inventory line of their own (Fable 3; L2 section 19: L2 introduces
  no entity `c.array`). Their fate is decided after the inventory.
- Not converted: HISTORY lines. dev/docs_pointer_wording/haiku/CATALOG.md, a former catalogue that holds 5,515 of the
  9,733 rows of inventory A, is HISTORY.

## 4. Phase C: removal and check

- The withdrawn forms leave the parser: `lm_p0_lower_types` no longer lowers `T@:` or `@: name T v`, and they are
  refused with a message naming the norm's form. They also leave the grammar and the documents.
- The inventory script runs again and finds no withdrawn form outside HISTORY.

## 4a. Phase D: L1 (Fable 1)

L1 section 19 (docs/spec/L1_spec_ru.md:391-403) gives the same unified spelling: its lowering table reads `@int: p` and
`@@char: pp`. Today the L1 translator accepts only `@: T name` and refuses `@T:`, a finding of the same kind. After
phases B and C:
- the L1 translator accepts the unified spelling;
- the L2 translator emits it in the generated .lm1;
- the hand-written l1src is converted by the same script;
- the old order leaves the L1 parser.

The seed of the self-build is kept by the usual two steps:
- first a translator that accepts both orders is built from today's seed;
- then the sources are converted and the next build uses that translator;
- only then the old order is removed, and a further build proves that the seed rebuilds itself from the converted
  sources.

## 5. Order

- A starts now, in parallel with the last L1.3 fixes. Its files (p0_parser, l2_graph_build, lmx_graph's receiver) are
  separate code paths from the leaf work.
- B and C follow on the published L1 tree (L1.2 + L1.3). Converting about 18.8k casts while the executors' L1.3 copies
  are open would conflict with every one of them.
- If the author wants B before L1 is published, B runs on the L1.3 tree and the copies are re-based once.
