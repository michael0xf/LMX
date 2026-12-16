# Designs of plan v3, by step

The author, 1 Dec 2026: design files are kept here, one folder per step. Opus writes the designs; there is no separate
review step now (Fable's reviews of earlier steps are kept beside the designs they reviewed). Working files of the
executors (code copies, controls, counters, inventories, OUTCOMES) stay under `dev/<topic>/<agent>/`.

| Step | Folder | Documents |
|---|---|---|
| Structural call (S1, S2, S3) | [structural-call](structural-call/) | the design, Sonnet's design input, Fable's reviews |
| Names in DATA, P1.2 | [names-p1-2](names-p1-2/) | the design rev2, Fable's review |
| Physical write | [physical-write](physical-write/) | the design and its second part, Fable's review |
| Path step | [path-step](path-step/) | the design, Fable's review |
| General leaf writer (L1) | [leaf-writer](leaf-writer/) | the design (section 11: the pointer leaf), the plan of L1, SPEC-L1-1b, -2, -3, -4, Fable's review |
| Dynamic object | [dynamic-object](dynamic-object/) | Fable's design |
| Pointer and array forms (plan 29.9) | [pointer-forms](pointer-forms/) | the step design, the one TYPE consumer, the records of section 5, the nil item, the pointer-leaf draft, the accessors of pf04 step 1, the dense Array of any row, the switch criterion and its acceptance (`pf07o`), Fable's review |
| Test migration | [test-migration](test-migration/) | Sonnet's plan |
| Explicit compilation, step 404 (plan M14, item 8) | [explicit-compilation](explicit-compilation/) | coder: [the place_spec design of the selected variant](explicit-compilation/DESIGN-PLACE-SPEC.md) (4 Dec) |
| The first task of the plan: strings and repeatable delimiters 3–80 (D-96) | [strings-delimiters](strings-delimiters/) | coder: [the design](strings-delimiters/DESIGN-STRINGS-DELIMITERS.md) (4 Dec) |
| `cast` bugfix D-97 (one form `cast: T value`) | [cast-form](cast-form/) | coder: [the design](cast-form/DESIGN-CAST-FORM.md) (4 Dec); helper's inventory is in dev/pointer_forms/helper/p2911 |
| Signature constructors `::` and `->` (the grammar step of plan 28.2, 28.3) | [signature-constructors](signature-constructors/) | coder: [the design](signature-constructors/DESIGN-SIGNATURE-CONSTRUCTORS.md) (4 Dec); helper's inventory SIGNATURE-CONSTRUCTOR-INVENTORY.md is in dev/pointer_forms/helper/p2911 |
| The literal identity of a name: all bytes of the token in the clean graph (plan 26.3, the names slice) | [names-identity](names-identity/) | coder: [the design](names-identity/DESIGN-NAMES-IDENTITY.md) (4 Dec); helper's inventory NAMES-KEYS-A…I is in dev/pointer_forms/helper/p2911; the earlier design of P1.2 stays in names-p1-2 |
| Square brackets (упразднено 8 декабря: подпарсера нет, общий парсер читает скобки, построитель их разрешает; история плана #square-bracket-receiver-20261128) | [square-subparser](square-subparser/) | coder: [the design](square-subparser/DESIGN-SQUARE-SUBPARSER.md) (4 Dec); helper's inventory SQUARE-INVENTORY.md is in dev/pointer_forms/helper/p2911 |
| The text cycle: the printer of the clean graph, fromLmx, graph comparison, the carrier of comments (the last step of the grammar stage) | [text-cycle](text-cycle/) | coder: [the design](text-cycle/DESIGN-TEXT-CYCLE.md) (4 Dec); helper's inventory TEXT-CYCLE-INVENTORY.md is in dev/pointer_forms/helper/p2911 |
| The rest of grouping: one operator table for every consumer, data groups stay data, a call result is an operand (plan item 3 of the grammar stage) | [grouping-rest](grouping-rest/) | coder: [the design](grouping-rest/DESIGN-GROUPING-REST.md) (4 Dec); helper's inventory GROUPING-REMAINDERS.md is in dev/pointer_forms/helper/p2911 |
| The author's revision of 1 Dec (plan 29.11) | [revision-20261201](revision-20261201/) | the set rows whose expectation the revision changes; step 1 (redeclaration refused) |
| The author's revision of 2 Dec (plan 29.12) | [revision-20261202](revision-20261202/) | step 2 (Array instance at declaration), step 3 (assignment into existing storage), step 4 (pointer assignment by the RHS obtained), [step 5 (lmx-link and the target Structure address)](revision-20261202/STEP5-LMX-LINK.md) |
| The fixed point of the self-build: the unit identifier of the generated C from the unit's path inside the stage (build order step 4, decision K22 rule 3) | [leaf-writer](leaf-writer/) | coder: [the design](leaf-writer/DESIGN-UNIT-IDENTIFIER.md) (5 Dec); helper's inventory is in dev/pointer_forms/helper/p2911 |
| The hand-written L1 headers of the kernel: what is removed, what moves to L2 now, what waits for the kernel stage (the author's rule of 5 Dec, K31) | [l1-to-l2](l1-to-l2/) | coder: [the design](l1-to-l2/DESIGN-L1-TO-L2.md) (5 Dec); helper's census, the shape of the 49 headers and the form probes are in dev/pointer_forms/helper/p2911; the open question is in LMX_blog/q/current |
| The kernel written from scratch (the author's order of 6 Dec): the decision, the map of what is carried over, the bootstrap of the first build, what waits for the author | [design/](.) | Fable: [the redesign project](redesign.md); the rules are in [CORE.md](../docs/spec/CORE.md#kernel-from-scratch) and the [coding instruction](../docs/spec/L2_L3_CODING_INSTRUCTION.md#from-c-scheme); the order is the [work plan](../work_plan.md#stages). Astra: an independent [project](astra/redesign.md), [plan](astra/work_plan.md) and [comparison](astra/comparison.md); [Fable's reply](astra/to_astra_from_fable_about_redesign.md). The [bootstrap probe](../lmx-dev/redesign/fable/bootstrap-probe/REPORT.md) of 6 Dec closed the route through the former interpreter. Kernel 2.0 (13 Dec): the base redesign by [Astra](../lmx-dev/redesign/astra/00-LMX-START.ru.md) and [Fable's version](../lmx-dev/redesign/fable/README.md) with its differences, the order of work and the check of the lmx-dev service |
| New tools of the lmx-dev service: one-call document check, stale-server flag, SQLite catalogue of sources with read-only queries, document example check, structural diff (the author's order of 6 Dec; Astra implements in Python, we check) | [lmx-dev-tools](lmx-dev-tools/) | Opus: [the design](lmx-dev-tools/README.md) |
| The first item of the work plan, part Б: no locks in arenas (the author, 6 Dec; the only synchronization is the delivery of a message to a mailbox), the `os` branches of the platform as in the former kernel, an empty graph for the Message of the canonical arena, no work of the collector inside `independent: immutable` branches | [plan-first-item](plan-first-item/) | Opus: [the decisions](plan-first-item/CONTRACTS-B.md) (6 Dec); [the bootstrap and the draft by the general rules of analysis](plan-first-item/GENERAL-FORM-BOOTSTRAP.md) (6 Dec, from Haiku's audit); [group names and nested helpers](plan-first-item/GROUP-NAMES.md) (6 Dec, rules 0.2 and 0.3, from Haiku's part Г review); [part Г: rulings on the classes without a norm](plan-first-item/RECONCILIATION-RULINGS.md) (7 Dec); Fable: [the fix project after the reviews of 7 Dec](plan-first-item/REVIEW-FIXES.md) (the author's five principles); sonnet: [record or tree of a declaration value](plan-first-item/RECORD-OR-TREE.md) (7 Dec, the author's rule of 29 Nov; changed by the author 12 December 2026 — the graph builder computes a declaration value of numbers joined by built-in operators, [TYPE-TEMPLATE-STRUCTURE, section 2a](stage-3-translator/TYPE-TEMPLATE-STRUCTURE.md#type-template-general-and-concrete)); the item is [work_plan.md#first-item-draft-final](../work_plan.md#first-item-draft-final) |
| Compilation as the separate action `sys.compile([@S])`, with one Array formal of entrypoint addresses, over the call tree from S and its data requirements; one path for the AOT translator and SLJIT (the author, 8 Dec) | [compile](compile/) | Opus: [the design](compile/PIPELINE.md) |
| Stage 2 of the new plan: porting the former lm2 P0 parser with the 6 Dec trailer rule; P0 builds the clean graph directly | [stage-2-parser](stage-2-parser/) | Opus: [the design](stage-2-parser/PORT.md) (7 Dec, draft; the representation of each written form follows Haiku's H24); Sonnet: [signs and conditions](stage-2-parser/SIGNS.md) and [the parser in its own Thread](stage-2-parser/PARSER-THREAD.md) (8 Dec, awaiting Opus) |
| Stage 0 of the new plan: the freeze commit, the module ledger with destinations, the form gate in L2, the check sources and the first-build closure inventory | [stage-0](stage-0/) | Opus: [the plan](stage-0/PLAN.md) (7 Dec; starts after the first item is accepted) |
| Matrix operators: cards for the choice of new names; the eight bracket operations of TENSOR 7.6, `[max: 1:] M`, a note on `[>: ()]` (Opus's order of 8 Dec) | [matrix-operators](matrix-operators/) | Haiku: [the cards](matrix-operators/TEMPLATES.md) (8 Dec, draft; the norms are unchanged; the author chooses the names) |

| The speed of the full acceptance of the kernel draft: where the two hours go, and the project to bring it under 15 minutes with the same checks (the author's order of 10 Dec) | [acceptance-speed](acceptance-speed/) | Opus: [the stages](acceptance-speed/STAGES.md), [the project](acceptance-speed/PROJECT.md) |

New designs go into the folder of their step; a new step gets a new folder and a row here.

## Current rules: 15 December 2026

The [current rules and withdrawals](../lmx-dev/redesign/astra/01-LMX-rules.ru.md) govern the active targets of these
designs. Single declarations use `name :TYPE value`; computed TYPE forms retain their complete written structure
and obtain concrete descriptions in the evaluating frame. Array values follow ordinary argument/default filling.
A leading `\` denotes lexical scope, postfix `@` dereferences, paths adjoin without spaces, and `(i)name` selects
an occurrence. Every kernel package uses one dot at the first field boundary and backslashes thereafter:
`math.cephes\sqrt`, `sys.c\layout`. Import a package with `import: math.*`. Ordinary user Structures keep
their own paths, including a local `net\layers`. The first dot is syntactically accepted with any identifier root,
including `library.member`; name existence is checked during name resolution. User operator forms are explicitly registered in `sys.operators`. Actual implementation and native
acceptance are reported separately in the [migration status](../lmx-dev/redesign/astra/04-MIGRATION-STATUS.ru.md).

The dated revisions and receipts below keep their original scope. Earlier syntax and intermediate design decisions
are historical evidence wherever the current rules replace them.

## Historical author clarification: 2 December 2026

The current [Array, pointer and lmx-link revision](../docs/spec/REVISION_2026-12-02_ARRAYS.md)
supersedes conflicting rules in the earlier designs and reviews below:

- Array assignment copies elements into the existing destination storage and preserves its descriptor;
- every Array declaration creates an instance descriptor in value; there is no uninit Array;
- fully specified axes allocate fixed storage immediately, without capacity or resizing; otherwise the Array is dynamic;
- mentioning an Array TYPE, including only as a pointer target, materializes its shared TYPE descriptor;
- ordinary pointers support target operations transparently; numeric and pointer-valued addresses use the existing conversion table and address-based `satisfies`. Bare `@` admits numeric addresses, typed pointers check their target requirement, and `0` passes that same check. Array target assignment copies elements into existing storage;
- lmx is the distinct **lmx-link** type. `@link` returns the target Structure address, not the link-record address or a double pointer.
  Link and pointer have the same value (the target address), but different types and translation rules.

[Astra's review](astra/README.md) covers every design family, records the remaining conflicts and proposes
implementation and acceptance steps. The original design/review documents remain historical inputs;
their own later corrections and the current author clarification take precedence over earlier paragraphs.

Opus, 2 December: the kernel work is plan item 29.12 (`work_plan.md`, `#revision-20261202`), six steps
(TYPE apart from the instance, the Array instance at declaration, Array assignment into the existing storage, pointer
assignment by the RHS obtained, lmx-link, P1.2 rewritten). Astra's conflicts are marked where they stand: a note at
the top of `pointer-forms/DESIGN-POINTER-FORMS.md`, `DESIGN-TYPE-CONSUMER.md`, `NIL-ITEM.md`, `DRAFT-POINTER-LEAF.md`,
`SECTION5-RECORDS.md`, `path-step/DESIGN-PATH-STEP.md`, `physical-write/DESIGN-PHYSICAL-WRITE-2.md`,
`names-p1-2/DESIGN-P1-2-rev2.md`, `structural-call/DESIGN-STRUCTURAL-CALL.md`, `dynamic-object/DESIGN-DYNAMIC-OBJECT.md`;
corrected in the text of `leaf-writer/DESIGN-LEAF-WRITER.md` (11.1, 11.2, 11.3) and
`pointer-forms/ARRAY-ELEMENT-ROW.md` (answer (c)). The designs written after Astra's base
(`pointer-forms/S5-SWITCH-ACCEPTANCE.md`, `revision-20261201/STEP1-REDECLARATION.md`) agree with both revisions.

## The author's revision of 1 December (lmx, expressions, arguments, copy/merge)

The map is `docs/spec/REVISION_2026-12-01_LMX.md`; the kernel work is plan item 29.11 (`work_plan.md`,
`#revision-20261201`). Where a design here states a rule the revision replaces, the revision wins, subject to later author decisions:
- the 1 December prohibition on repeated variable declarations was superseded by ASTRA-OCC-1213: declarations of any kind may repeat at one level. If the relevant set has multiple declarations with the same name, a reference selects an occurrence explicitly with `(i)`; see [P3 binding](stage-3-translator/P3-BINDING.md). Earlier design notes and receipts describe their own revisions;
- a written Structure mention has type `lmx` (now precisely **lmx-link**, distinct from an ordinary pointer); `[]@` is an Array of void addresses:
  corrected in `pointer-forms/DESIGN-TYPE-CONSUMER.md`;
- `copy` copies the address stored in a slot; only `merge` deep-copies through the source-to-clone map:
  corrected in `leaf-writer/DESIGN-LEAF-WRITER.md`;
- actuals are one array; a link to data preserves the boundary of its target group; a whole Structure is passed as `@Struct`;
  the old expansion of a single Structure argument is removed. `structural-call/DESIGN-STRUCTURAL-CALL.md` and
  `path-step/DESIGN-PATH-STEP.md` describe the old grouping and expansion of arguments; their argument rules are
  replaced by REVISION §2 and §4 and are reconciled in item 29.11, step 5. The reviews beside the designs are records
  of their time and are not edited.
