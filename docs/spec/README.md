# Lingvamyxa — current specification and examples

**The author's documents.** The author maintains the English edition under [`html/`](../../html/) himself: the
[introduction](../../html/introduction.en.md), the [grammar](../../html/LMX_grammar.en.md), the
[semantics](../../html/LMX_semantics.en.md), the
[semantics through examples](../../html/LMX_semantics_guide.en.md), the
[operators](../../html/operators.en.md), the [pattern comparisons](../../html/patterns.en.md) and the
[source code examples](../../html/examples.en.md). The information of `docs/spec` is duplicated there. A statement of
`docs/spec` that differs from them is reported with both places. The kernel is written from scratch by the
design of 6 December 2026: [architecture](CORE.md#kernel-from-scratch) ·
[coding instruction](L2_L3_CODING_INSTRUCTION.md#from-c-scheme).

**3 December 2026.** An untyped `[]` uses one C byte per element. A visible Structure under `const:` keeps its physical parent for calls. The revised books also cover the harvest separator, names by address and moving a field. [Grammar](LMX_grammar.en.md) · [Semantics](LMX_semantics.en.md) · [Worked call examples](LMX_semantics_guide.en.md#data-name-and-explicit-path)

**Archive v5 review — 2 December 2026:** [drafts, test migration, shared Array descriptors, matrix operations and verification scope](REVISION_2026-12-02_DRAFT_REVIEW_V5.md). The platform-dependent graph address-slot size is `LMX_POINTER_SIZE`, defined as `sizeof(TypeRef)` in the C projection; `size_t` remains the size/length type.

**Array revision — 2 December 2026:** [Array storage assignment, declaration and fixed/dynamic lifetime, shared TYPE descriptions, transparent pointer assignment and the distinct lmx-link type](REVISION_2026-12-02_ARRAYS.md). In particular, @link returns the target Structure address, not a pointer to the link record. The [1 December revision](REVISION_2026-12-01_LMX.md) remains provenance for the grouping review, operator templates, DATA filling and shallow copy versus deep merge; current grouping and pointer contracts are specified in the linked normative chapters. Runtime receipts from earlier revisions remain historical.


**Concise reference:** [grammar and semantics separately](../short/README.md). The [DATA-frame rule](LMX_semantics.en.md#retained-data-frame) distinguishes per-call formals from direct lexical access to an outer place; [written graph versus execution](LMX_semantics.en.md#pure-graph-and-execution) states the raw-graph and primitive-arena rules. [Runnable-source witness and declared validation scope](examples/data_frames/README.md#own-and-retained-outer).

**Working contracts.** [Grammar](LMX_grammar.en.md), [semantics](LMX_semantics.en.md) and the [L2 specification](L2_spec_en.md) define the language. [Identifier and string-key bytes](reference/field-name-keys.md) gives byte examples for field access, tables and serialization. [Source to graph](LMX_semantics.en.md#from-lmx-contract) covers source files and messages before translation.

**A more specific type always satisfies a more general type. The converse does not hold.** A `[2][3]int` supplies the flat `[]int` required by a formal. [Type admission](LMX_semantics.en.md#admission) · [Array examples](ARRAY_STORAGE.en.md#array-admission).

[Prefix type forms](TYPE_DECLARATION_FORMS.md), [TypeRef and typed-record layout](TYPE_REFERENCES.md) and [Array storage](ARRAY_STORAGE.en.md) define types, instance capacity, View geometry and initializer admission. [Tensor expressions](TENSOR_EXPRESSIONS.md) includes the 529-operation catalogue. [Square regions](BRACKET_SUBPARSER.en.md), [Expression notation](LMX_grammar.en.md#expression-notation) and [grouping](EXPRESSION_ALGORITHM.md) specify how the same source becomes one graph. [Matrix backend profiles](../core_catalog/matrix/README.ru.md) state the conditions for each library entry.

[Interpreter and native execution](INTERPRETER_AND_NATIVE.md) describes the common operations and execution ABI. The [implementation plans](../../projects/README.md) track delivery and acceptance. [Array and matrix verification records](validation/array-matrix-receipts.md) identify the snapshot, inputs and scope of each published result.

[P0, Cursor and MIX](../com.mtk.map/p0/README.md#p0-mix-parser-contract) defines the source and continuation boundary. [Platform profiles and Python](../../include_languages/README.md) and the [four Message protocols](patterns/06_async_and_messages/MESSAGE_PROTOCOLS_2026-11-28.md) include implementation drafts and their verification status.

**Current core:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

**Previous revision: 2026-11-24.** The [revision report](REVISION_2026-11-24.md)
records the `->` signature name, shortened examples, refreshed comparisons and
the author's final Expression grouping rules. See the [clean-graph grouping
chapter](EXPRESSION_GROUPING.md) and [detailed algorithm with reference code](EXPRESSION_ALGORITHM.md).
A user operator has a leading `lmx` input and at most one operand on each side of `operatorPriority`. The occurrence determines the form. An explicit `depth := val` comes last. Each declared side is one argument. An lmx Array used as a value keeps its group boundary, including after computation. Every named or anonymous group is an LMX Array/Structure. The separate application adapter retains its explicitly declared group contract.

This is the documentation layout of the current uploaded archive. Historical notes
inside individual files can refer to the author's wider repository; those paths do
not change the layout or the source of this edition. The earlier naming work is summarized
in the [revision report](REVISION_2026-11-22.md), including the [naming decisions](NAMING_2026-11-22.md).

**Integrated baseline: 2026-11-23.** The uploaded `spec` documentation and its
parser-checked examples are the base of this edition. Canonical names,
generalized library contracts, adaptive constructors and both operation forms
are incorporated into the permanent chapters and current examples. Historical
restoration records remain provenance; they do not replace the current source.

**Answers to Fable are included in this archive:**
[FABLE_CLARIFICATIONS.md](FABLE_CLARIFICATIONS.md) answers every item in the supplied findings,
states the concrete corrections and includes the author's resolution of the R0 question.
The rules are also corrected in their permanent chapters. See the
[integration and verification report](INTEGRATION_REPORT.md) for the completed scope and execution limits.

**Current implementation work:** [direct core functions](CORE_FUNCTIONS.md) and
[library-use and implementation comparisons](patterns/CORE_COMPARISONS_2026-11-23.md). Control-language clients
use real language/library facilities; their separately authored implementations
remain comparison material. LMX clients use the corresponding direct kernel
functions. Functional comparisons publish both a complete procedural LMX client and
a complete functional LMX client for the same observable contract; shared library
implementations remain single canonical bodies.

The [standard-operation review](patterns/LMX_Fn_Receivers/CORE_STANDARD_REVIEW_20261123.md)
and [current catalog](patterns/LMX_Fn_Receivers/CATALOG.md) describe one core.
The [Common Lisp/SBCL comparison](patterns/examples/SBCL_comparison/README.md)
is included in full. PDF/XLSX comparisons count each complete procedural and
functional LMX source independently, including every written declaration and
`copy(@target\throws)` reference. Green cells mark the actual minimum full count
in each comparable row. There is no statistical reduction of Throws.

**Pointer and Array declarations.** `@: ptr := @myModel` declares a void pointer directly to the Structure referenced by the lmx-link `myModel`. `@Model: ptr := @myModel` declares `ptr` with that same target and requires it to satisfy `Model`. The explicit @ does not add a pointer level to a link.
The forms `@Model: p` and `@int: left` omit the pointer value. Typed arrays place `[]T` before the colon. Both named and
anonymous square initialization are valid, including `[]Model: arr := [Model Model]`,
`[]Model: [Model Model]`, `[]int: values := [1 2 3]`, and `[]int: [1 2 3]`.
The [eight positive forms and composition checks](TYPE_DECLARATION_FORMS.md)
cover these declarations without rewriting genuine universal-reference initializers.

**Author clarification — declaration arguments:** a supplied declaration is a DATA Structure,
not an automatically executed call. Its internal name never selects an input. Unnamed actuals
use ordinary positions; only an outer `name := value` names a destination. See the
[merge note and complete numbers/cycles example](LMX_semantics.en.md#declaration-arguments).

The final naming revision restores `replaceRange` for target-returning range replacement and adds removed-returning `splice`, plus `hasPrefix`/`hasSuffix`. Current examples and preserved algorithms use `@Struct: ptr` and `[]type: array`. See the [application review](patterns/APPLICATION_REVIEW.md) for explicit source coverage and remaining runtime acceptance.

This edition integrates the requested
receiver rename, general functional library, containers and signature interchangeability.
The existing relationship of named signatures with call is preserved. Earlier repository
build receipts remain historical; the new source package requires its specified
kernel integration before runtime acceptance.

Read the specification and examples in this archive as delivered. Some references
to the author's wider implementation repository are absent from the packet;
the current review records inherited missing targets separately from new links.
Those absent files do not override the working contracts in the supplied chapters.

The primary documents hold the whole norm: every change requirement and every
accepted supplement of the author is carried into them. Among the latest rules:
**import, copy, and merge always use ordinary CODE arguments**,
wherever their receiver records occur. An anonymous Structure is not itself a
call, but its contents can contain calls and initializers with their ordinary
contracts.

Expression uses one semantic grouper. It selects occurrences without execution; operations consume values, places or retained expressions under their own contracts. A user operator has a leading `lmx` input and at most one operand on each side of `operatorPriority`. The occurrence determines the form. An explicit `depth := val` comes last. An lmx Array used as a value retains its group boundary, including computed results without replaying effects. When S1 and S2 are data, the space between them in `1 + 2 + S1 S2 + 4` separates two expressions whose results occupy two elements of the same LMX group. For `S1: 3` and `S2: 5`, that group is `(6 9)`. C-counterpart operations preserve C's exact relative precedence and associativity; additional operations extend the table. `linear` evaluates left to right without priority comparisons. [Current grouping](EXPRESSION_GROUPING.md) · [revision](REVISION_2026-12-02_ARRAYS.md).

The clean graph is the complete literal source representation, including terminal
primitive leaves as `{type value}` at addresses referenced by Structure cells.
All receivers, including `for`, `if`, `merge`, `copy`, and `import`, remain as written.
Computation and semantic transformation occur in namespace; results do not implicitly
replace those source records. Ordinary explicit graph assignment can replace these
fragments. Executable changes use the existing explicit compilation/endturn restart
mechanism when recompilation is needed.

The rules of [zero-payload `uninit` and graph assignment](LMX_semantics.en.md#uninit-zero-payload)
have priority over contrary earlier physical descriptions: `uninit:T` has only its
TypeRef and zero payload; frame writes leave source unchanged; graph writes replace
fragments. P01 is resolved, with no reserved T cell or raw payload-address promise.

The program has only the complete graph and a binary of compiled native methods.
R0 is an ordinary C method with a local pointer to its graph; interpreter execution
also uses this binary R0. `parent` and `length` follow logically from source shape,
and the other contents are represented by the Lmx pointer array and referenced
records. Ordinary runtime bookkeeping remains; a working/expanded/callable graph,
static DATA replica, or namespace-shaped program copy does not.

**Root startup clarification:** execution always starts at the root as an ordinary L3 Thread, without DATA or user actuals. CODE locals and calls use the common mechanisms. A parent stub with arguments may send an ordinary Message to the root; it does not select Main as an alternate entry. See [the startup contract and observations](LMX_semantics.en.md#source-entry-profiles).

## Reading order

The subject chapters are self-contained normative documentation:

| Chapter | Contract and implementation design |
| --- | --- |
| [Operation forms](OPERATION_FORMS.md) | All receiver/operand classes, exact names, roles, shared lowering and forms of use |
| [Generic operations](GENERIC_OPERATIONS.md) | Unified names, publication, type/->, common comparison, Pattern sources and explicit profiles |
| [Generic equality](GENERIC_EQUALITY.md) | Default equality, unique, equalFields, identity, errors and one range traversal |
| [Monadic operations](MONADIC_OPERATIONS.md) | Adaptive whole-value constructors, exact result types and one bind chain |

These chapters are part of the specification, alongside the English grammar,
semantics and implementation chapters. Source-only and reference-model checks
are identified separately from LMX runtime execution.

| Document | Purpose |
| --- | --- |
| [Core-function inventory](CORE_FUNCTIONS.md) | Complete public function list, new comparison helpers, implementation paths and integration duties |
| [Kernel integration of the receivers](kernel-implementation.en.md#receiver-kernel-integration) | satisfies rename, direct receivers, generic containers, signature equivalence and source links |
| [Receiver guide](patterns/RECEIVERS.md) | Complete catalog and value-record/callable distinction |
| [Receiver sources and API](patterns/LMX_Fn_Receivers/README.md) | Transferred and generalized source package |
| [CORE.md](CORE.md) | Architecture map and the relationships among the contracts |
| [LMX_grammar.en.md](LMX_grammar.en.md) | Structural parsing, levels, Frames, grouping, and source boundaries |
| [LMX_semantics.en.md](LMX_semantics.en.md) | Normative language semantics |
| [LMX_semantics_guide.en.md](LMX_semantics_guide.en.md) | Worked examples and execution explanations |
| [L2_spec_en.md](L2_spec_en.md) | Physical memory, machine-side operations, runtime interfaces and ABI |
| [kernel-implementation.en.md](kernel-implementation.en.md) | Shared implementation algorithms and physical/runtime contracts |
| [L2_L3_CODING_INSTRUCTION.md](L2_L3_CODING_INSTRUCTION.md) | Developer integration and focused acceptance instructions |
| [implementation-notes.en.md](implementation-notes.en.md) | Implementation distinctions, derived review cases, the resolved P01 author decision, and historical provenance |
| [source-comparison.en.md](source-comparison.en.md) | Comparison of source forms and their roles |

[REVIEW_NOTES.md](REVIEW_NOTES.md) records the applied changes, verification scope,
and derivation of inherited review cases from the current rules. P01 records the
author's completed zero-payload and graph-assignment decision. A genuine
contradiction between applicable current requirements must be presented to the
author with both clauses; superseded wording and routine derivations do not create
an additional approval gate.

<a id="subjects"></a>
## Where each subject is specified

The author's change requirements and accepted supplements are carried into the
primary documents in full; the primary documents alone are the norm. The table
names the place of each subject.

| Subject | Where it is specified |
| --- | --- |
| New generic receivers, containers and direct names | [receiver chapter](LMX_semantics.en.md#functional-receivers), [kernel integration](kernel-implementation.en.md#receiver-kernel-integration) |
| Interchangeable signature forms, preserved named-signature/call behavior | [equivalence](LMX_semantics.en.md#fn-forms-equivalent) |
| Complete program graph, binary of compiled methods, zero-payload `uninit`, graph assignment | [program representation](LMX_semantics.en.md#program-representation), [`uninit`](LMX_semantics.en.md#uninit-zero-payload), [graph assignment](LMX_semantics.en.md#graph-fragment-assignment), [required observations](LMX_semantics.en.md#regression-obligations) |
| Callable Structures, actual parent as DATA, named `Name :: DATA` signatures, selection, binding places, receiving `dynamic` with typed or computed-type declarations | [binding places](LMX_semantics.en.md#binding-places), [decisions R01–R19](LMX_semantics.en.md#binding-decisions), observations [B01–B27](LMX_semantics.en.md#binding-observations) and [C01–C36](LMX_semantics.en.md#callable-observations) |
| Declaration arguments and `import` | [declaration arguments](LMX_semantics.en.md#declaration-arguments), [`import`](LMX_semantics.en.md#import-receiver), [required observations](LMX_semantics.en.md#declaration-observations) |
| Blank-line block termination | [blank physical line and its observations](LMX_grammar.en.md#levels), [guide](LMX_semantics_guide.en.md#blank-line-blocks) |
| Operand methods, prepared and raw modes, `sys` helpers, priorities | [operands](LMX_semantics.en.md#operand-receiver), [observations O01–F10](LMX_semantics.en.md#operand-observations) |
| `import`, `copy` and `merge` field streams | [composition](LMX_semantics.en.md#composition), [observations G01–N01](LMX_semantics.en.md#field-stream-observations) |
| Writable places, assignment and structural declaration | [writing a known place](LMX_semantics.en.md#assign-known) |
| Local declarations and initialization | [declaration levels](LMX_semantics.en.md#shadowing-levels) |
| Call frame without load-dirty publication | [call frame](LMX_semantics.en.md#call-frame-20261115) |
| Application interface of inspection, insertion, copying and stepping | [chapter 36](LMX_semantics.en.md#edit-api) |
| Thread/Message transport: `post`, reply waits, `send` and `receive` | [chapter 28](LMX_semantics.en.md#thread-message-api), [observations T01–T26](LMX_semantics.en.md#thread-message-observations) |

The field-stream rules supersede the earlier DATA-argument variants of `import`,
`copy` and `merge`. Signature declarations still inspect the complete DATA template supplied as one
right argument of the ordinary `Name :: DATA` operand; modifier DATA contracts are
unchanged. Earlier wording quoted to explain a migration does not establish an
alternative current syntax.

`L2_L3_CODING_INSTRUCTION.md` was supplied in Russian and is English in this
packet. The current uploaded `LMX_grammar.en.md` is retained and updated together with the semantics. A complete new Russian translation of the primary documents is outside this pass.

## Scope and precedence

The operative documents reflect the latest author requirements. Accepted
supplements retain their contracts where those requirements do not replace them.
Historical implementation receipts are labeled as historical and do not determine
current language behavior.

The architecture and examples are intended for acceptance of the model. This
document rewrite does not assert that a compiler, interpreter, bootstrap, or
runtime conformance suite was executed. Existing code must be compared against
the accepted model when Fable performs implementation acceptance.

Internal Markdown links refer to files and anchors in this archive. External
language-standard references, where retained in a source requirement, are
background sources rather than repository build dependencies.

## Archive contents

This directory contains the current specifications, reading guides, revision reports,
implementation contracts, and the complete patterns/example package. Source code for
the proposed core receivers, publication tools, and scoped verification reports are
provided under `patterns/`; an executable LMX kernel is not included.

### Dynamic-объявления — 2026-11-29

[Нормативный договор RU](LMX_semantics.ru.md#dynamic-binding), [EN](LMX_semantics.en.md#dynamic-binding) и [семь полных LMX-исходников](examples/dynamic_binding/README.md) описывают явный opt-in получателя, обычный caller без модификаторов для чтения/заполнения и единое объявление `dynamic: x` с вычисляемым типом. В DATA/parent это формальный вход, в CODE собственный локал; отдельного нединамического аналога такого объявления нет. Одиннадцать наблюдений сохраняют NOT_RUN до реального прогона ядра. Простая передача scale/bias показана явными аргументами в [fused_update](examples/array_expressions/fused_update.lm3).

Прямую динамическую запись в выбранное место вызывающего разрешает dynamic исходного поля по обычным лексическим условиям. Заполнение собственного формала/локали не создаёт алиаса. Это изменение модификаторной политики, без изменения выбора вызова, namespace/кадра и общего resolver; [полный договор записи](LMX_semantics.ru.md#dynamic-write-permission).
