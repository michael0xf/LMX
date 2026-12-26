# Lingvamyxa — current specification and examples

The current repair is described in the [repair map](../../lmx-dev/redesign/astra/02-LMX-repair-map.ru.md)
and [author's decisions](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md).
The archive under `lmx-dev/old/` preserves the previous development tree.
Corrected tools return to the active tree as they are adapted; archived code is
not evidence that the new syntax has been implemented.

<a id="subjects"></a>
## Language documents

| Subject | Specification | Reader edition |
| --- | --- | --- |
| Grammar | [English](LMX_grammar.en.md) · [Russian](LMX_grammar.ru.md) | [English](../../html/LMX_grammar.en.md) · [Russian](../../html/LMX_grammar.ru.md) |
| Semantics | [English](LMX_semantics.en.md) · [Russian](LMX_semantics.ru.md) | [English](../../html/LMX_semantics.en.md) · [Russian](../../html/LMX_semantics.ru.md) |
| Worked semantics | [English](LMX_semantics_guide.en.md) · [Russian](LMX_semantics_guide.ru.md) | [English](../../html/LMX_semantics_guide.en.md) · [Russian](../../html/LMX_semantics_guide.ru.md) |
| Concise reference | [Grammar, semantics and kernel](../short/README.md) | [The LMX language](../../html/language.en.md) |
| Operators | [Expression algorithm](EXPRESSION_ALGORITHM.md) | [Operator reference](../../html/operators.en.md) |

The canonical grammar source is `provenance/grammar.json` and the canonical full
semantics source is `provenance/semantics-book.md`. Their generators update the
specification editions. Reader chapters have their own explanatory prose and
must be checked against the same decisions.

Those generators read only files in this repository. Historical excerpts marked
in the book are taken from `provenance/semantics-sources/l1.txt` and
`older.txt`, the copies already stored here. A `Lingvamyxa_spec.txt` outside
the repository is not an input. The generators must not open it, compare
against it, or refuse to write because it differs.

## Current forms

A single declaration is `a :int 5`; a published field is addressed as `S\a`.
An existing group of several variables remains `int: a := 1, b := 2`, a dense
`[2]int` whose fields use `S\int\a`. Ordinary user Structures do not declare
variables of their own type. Computed types can come from `T :lmx` and retain
their written expression; concrete descriptors are local to each evaluating frame.

Unary operations adjoin their operand, binary operations have spaces on both
sides. `@x` takes an address, `p@` dereferences, and leading `\` selects lexical
scope. To address a complete path, write `@(S\field)`. A whole transition is one
Structure headed by `\` with ready pointers and computed pointer steps.

An [included file](LMX_grammar.en.md#paths) is a Structure named after the file
without its directory or extension. After `include: "parts.lm2"` its fields are
available as `parts.limit`, `parts.const\size` and `parts.Parser\read`. Kernel
packages use the same first dot and subsequent `\`, as in `math.cephes\sqrt`,
`sys.c\layout` and `crypto.monocypher\crypto_aead_lock`. Use `import: math.*`
to bring eligible names into scope. Ordinary user Structures keep their own
paths, including a local `net\layers`. Any identifier root may use the first dot,
as in `library.member\child` and `import: library.*`; the parser does not need
a known package name. Name existence and meaning are resolved later.

`case` marks its direct children as branches. `choose` selects the first admitted
case branch, `switch` selects by name, and `dispatch(methods, code, args)` returns
the selected call's result. A computed path step is written, for example,
`light\(choose(type(pixel)))\white()`.

User operators are registered in `sys.operators`. A registration has `operation`
and `template` references. The template's `left/right` flags are 0/1 for prefix,
1/0 for suffix and 1/1 for binary. Forms use ordinary call binding and the highest
user-expression priority. Generic type supply and explicit depth do not add
operand sides. A compatible ordinary method needs no duplicate implementation
merely to register it.

Modifier membership is stored in arena address sets with true entries only.
`const` and `case` apply to immediate children. Where the translator
knows the Structure, native L2 performs no runtime name lookup; a step by name
through a place whose Structure becomes known only at runtime finds the field
once, by comparing the addresses of the names, and then uses the address it
found. Native L2 does no modifier reading or graph-access tracking.

## Types, calls and storage

[Type declarations](TYPE_DECLARATION_FORMS.md), [type references](TYPE_REFERENCES.md),
[array storage](ARRAY_STORAGE.en.md), [tensor expressions](TENSOR_EXPRESSIONS.md)
and [square regions](BRACKET_SUBPARSER.en.md) explain the common representation.

The [DATA-frame rule](LMX_semantics.en.md#retained-data-frame) distinguishes
per-call formals from free lexical access to an outer place. An actual argument
suppresses the default. `required` checks explicit supply; ordinary assignment
to a frame does not publish it into the graph.

[Import, copy and merge](LMX_semantics.en.md#composition) retain their ordinary
argument contracts. Import and copy preserve existing parents. Merge builds
consistent copies of the used graph. [Explicit compilation](LMX_semantics.en.md#explicit-compilation)
prepares entry points; updates take effect at `endturn`.

## Examples and libraries

- [Design-pattern comparisons](patterns/README.md).
- [Code examples](../../html/examples.en.md) and [DATA-frame cases](examples/data_frames/README.md).
- [Full comparison projects](comparision/README.md).
- [Functional library catalogue](patterns/LMX_Fn_Receivers/CATALOG.md).
- [Generic operations](GENERIC_OPERATIONS.md) and [core functions](CORE_FUNCTIONS.md).
- [Sequences and patterns](CORE_SEQUENCES_REGEX.en.md).
- [Core catalogue](../core_catalog/README.ru.md).

Single declarations are used for published storage. Other existing groups of
two or more variables remain grouped. The examples keep their algorithms,
argument order and ownership while adopting the new forms. Statistical tables
count the resulting complete sources, including declarations and explicit paths.

## Implementation and verification

[Core architecture](CORE.md), [L1](L1_spec_en.md), [L2](L2_spec_en.md),
[interpreter/native integration](INTERPRETER_AND_NATIVE.md) and
[kernel implementation](kernel-implementation.en.md) state the target contracts.
[Implementation notes](implementation-notes.en.md) distinguish current obligations
from historical build receipts.

The restored [JS source parser](../../lmx-dev/js-parser/README.md) and
[Astra MCP](../../tools/astra_mcp/README.md) check supported source structure and
retrieve exact current specification sections. They do not prove runtime admission
or execution. Remaining implementation differences and verification scope belong
in the repair map.

## Historical revisions

Earlier [1 December](REVISION_2026-12-01_LMX.md), [2 December array](REVISION_2026-12-02_ARRAYS.md),
[draft-review](REVISION_2026-12-02_DRAFT_REVIEW_V5.md), [24 November](REVISION_2026-11-24.md)
and [22 November](REVISION_2026-11-22.md) reports preserve provenance.
Their obsolete pointer, declaration and operator rules are superseded by the
current chapters. An old PASS, build name or commit identifier remains evidence
only for the version and scope named in its receipt.
