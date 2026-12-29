# Fable review notes — English documentation revision

**Historical review receipts, with current links:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

Date of the original review: 2026-11-22. The receipts and quoted parser-debt cases below retain their original dates. Current array/operator rules are [TENSOR_EXPRESSIONS](TENSOR_EXPRESSIONS.md) and [OPERATOR_DEPTH](OPERATOR_DEPTH.en.md); their edits do not inherit an old execution PASS. Group assignment is now `:=`; `.:` is slice-broadcast assignment, and historical `.op` spellings are not current aliases.

## 1. Review surface

The package contains nine primary documents. The author's change requirements,
the accepted supplements and the latest author clarification added during this
review are carried into them in full; the table of subjects in the
[index](README.md#subjects) names the place of each subject. The English primary
documents are the current review edition. The Russian grammar accidentally
included in the upload has been excluded at the author's request.

The developer instruction has been translated into English while being reconciled with
the current rules. The accepted supplements have been integrated into the primary
documents as part of the documentation, not treated as unapplied work.

Repository build diaries and historical execution receipts no longer serve as
current normative statements. Where detailed receipts are preserved, they are
clearly separated in [implementation-notes.en.md](implementation-notes.en.md).
The packet is reviewed through its local files and anchors.

## 2. Author corrections applied during this review

### 2.1 One argument contract for import, copy, and merge

The author removed the proposed DATA-argument variants.

**All three receivers use standard CODE arguments in every placement.** This
includes their records inside a surrounding DATA Structure. The same general translator/evaluator argument mechanism applies. The target is selected first; one actual sequence fills its known DATA places. Alternative W/E readings do not select targets.

A named whole Structure source is explicitly supplied as `@Struct`; an existing pointer variable is supplied by value. Nonoperator lmx values preserve their group boundaries, including computed results, without implicitly calling the referenced Structure. Every anonymous group is an LMX Array/Structure; the selected consumer determines whether to obtain its value or read its fields. An anonymous Structure can nevertheless contain calls or computed
declarations. Their normal contracts determine when they execute. Grouping is
neither a universal quotation nor a request to execute every initializer early.

The [field-stream observations](LMX_semantics.en.md#field-stream-observations)
state this contract. Old tables and cases claiming that a source
Producer() cannot call merely because merge/import was written in DATA have
been replaced.

### 2.2 Graph preservation and namespace

The clean graph is the complete literal source, including terminal primitive
declarations in their direct `{type value}` representation. Receiver records,
including `for`, `if`, `merge`, `copy`, and `import`, remain as written. Finished built-in constant expressions are folded by the graph builder. Frame-dependent computation remains in the source graph and produces local values when reached.

This rule now constrains the descriptions of argument replacement, expression
evaluation, source copying, stream reception, and import. A result can contain
newly allocated values under the existing memory contract; its source receiver
is not replaced by that result.

A receiving DATA context is not an implicit source/model of merge. Overlay occurs
only among the sources of one merge invocation. Separate streams are accepted
through normal namespace/declaration behavior.

### 2.3 Blank lines

The blank-line rule is treated as clarification and verification of the
common structural-boundary algorithm. It does not introduce an independent
parser or establish that an existing conforming parser needs a rewrite.

The documentation describes the complete root/block boundary and retains the
rules for protected text, paired delimiters, nested documents, and EOF. Source
examples have been checked for decorative blank lines that would accidentally
terminate an intended vertical block.

### 2.4 Author answer: zero-payload uninit and complete replaceable source graph

The author resolved P01 during this review. `uninit:T` contains only a canonical TypeRef to its absence description:
`sizeof(value) = 0`, with no reserved T cell and no inner T record. Assignment in
an execution frame changes its selected local place, leaving the clean graph
unchanged. A write into the clean graph into such a record is impossible
(`struct\novalue := 5`); the author withdrew the fragment replacement on 2026-11-30. The former stable raw
payload-address and in-place retagging claims are withdrawn.

The author's further clarification confirms that primitive leaves are part of
the complete source graph, not an exception to its completeness. Every receiver
structure remains available as written and can be replaced through ordinary graph
assignment; this includes executable `for`/`if` and `merge`/`copy`/`import` forms.
When executable edits require recompilation, the existing compile/endturn restart
boundary applies. No second executable representation or special restricted
graph-editing protocol is introduced. The rules on [zero-payload `uninit`](LMX_semantics.en.md#uninit-zero-payload)
and [graph assignment](LMX_semantics.en.md#graph-fragment-assignment) record these decisions and override contrary earlier wording.

### 2.5 The complete program is the graph and compiled methods

The author's next clarification removes any interpretation that admits a working
graph under another name. Program material is the full Lmx graph plus a binary
containing compiled native methods. `parent` and `length` are logically determined
from source relationships; the other contents lie in the Lmx pointer array and
referenced records. R0 is an ordinary C method with a local pointer to the R0
graph, and interpreter execution also uses that binary R0.

The revised CORE, kernel, coding instruction, guide, and current implementation
notes prohibit hidden static DATA replicas, materialized namespace/program graphs,
copied executable bodies, and persistent expanded/callable graphs. This is a
representation rule, not a rename of a second graph. Ordinary local values,
operation-scoped bindings, runtime tables, arenas, and scheduling remain their
existing mechanisms. The clarification does not remove physically stored header
fields or require recalculating them from source text at each access.

The receiving `context` control is explicit and typed. Translation reads its ordinary declaration and address mark in the same graph; generated methods reflect receiving opt-in, computed-type formal positions and unmarked lexical controls. Native L2 does not reread modifier names or marks automatically at runtime. The caller requires no modifier for dynamic reading or own-place filling; direct dynamic writes to its selected place require `context` on that source declaration and the ordinary lexical write rules. Do not add a second
binary graph marked with binding permission, initialization, or other node flags. Historical
working-copy receipts are labeled obsolete provenance, not permission to restore
that representation under an alternative name.

## 3. Integrated changes

Current rule reconciliation: [14 December repair](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md); the [1 December edition](REVISION_2026-12-01_LMX.md) is historical. The following contract table is updated; dated execution receipts elsewhere on this page remain historical.

| Area | Resulting contract | Principal files |
| --- | --- | --- |
| Callable structure | Ordinary C executes with its actual parent as DATA; call has code or args/code; R0 has no DATA/user actuals | Semantics, L2, kernel, CORE, guide |
| Result | return in DATA is a result description; return in CODE returns a value; no synthesized return | Semantics, L2, guide |
| Named signature | name :: data consumes a declaration identifier and the complete right-hand DATA; it creates a constant positional signature description | Semantics, grammar, L2, guide |
| Structural versus signature matching | A structural template checks its required tree; positional signature matching checks ordered input types/count and result contract | Semantics, L2, kernel, CORE |
| Selection | Explicit target first, known ordered DATA places, one actual sequence; computed lmx resumes the common processor without replaying effects | Semantics, L2, guide |
| Binding | Explicit actual, active lexical source, own default and permitted contextual fallback fill distinct call places; a free lexical name addresses its found outer place | Semantics, L2, kernel, CORE |
| Admission stages | The clean graph stores the written declarations. Call compilation checks statically known candidates. Required build tests run after L1/C generation and before machine compilation. Reached interpreted calls apply `satisfies`, native calls use their prepared contract, and either path can call `satisfies` explicitly. [Admission](LMX_semantics.en.md#admission) | Semantics, guide, kernel, CORE |
| Receiving `context` | Only the receiver permits caller lookup; plain receivers remain lexical, computed-type DATA declarations retain formal positions, and explicit passing remains ordinary | Semantics, guide, kernel |
| Declaration actuals | The receiving contract preserves the declaration as DATA without executing its initializer during supply | Semantics, guide, kernel |
| Iterate behavior | Step repeatedly executes the retained declaration; body uses the same receiving item and its original live demo.total place without an extra initializer call | Guide, semantics, coding instruction |
| Operands | Explicit sys.operators registrations carry operation/template; left/right flags select prefix, suffix or binary attachment. T and explicit depth are not operand sides. Ordinary and registered uses can share one method address; each side consumes one occurrence. | Semantics, grammar, L2, guide |
| Raw expression arguments | Original occurrence/context, explicit sys eval, no hidden evaluation by dereference, no permanent graph cache | Semantics, guide, kernel |
| Expression order | Unary operators adjoin; binary operators use spaces. User operators have the highest expression-precedence class. Address-taking binds above postfix dereference, then path transitions. Other established built-in precedence and effect dependencies remain | Semantics, grammar, coding instruction |
| Sys name/priority | Written identifier spelling is retained; known names resolve to addresses before native execution. Built-in priority queries do not replace user-operator registration | Semantics, L2, guide |
| Import | Root const declarations, including intrinsically constant user Structures; preserved source identity/parent; multiple sources | Semantics, guide |
| Copy and merge | Copy transfers stored slot addresses and keeps original targets/parents. Merge deeply copies its used graph with one shared reference/parent map; first source supplies model slots | Semantics, L2, kernel, guide |
| Stream input and result | Common CODE source consumption; input source count separate from output count; whole named sources use @Struct; no implicit destination model | All affected contracts and the field-stream observations |
| Arrays and physical types | Static shared descriptions and frame-local computed descriptions retain the source requirement; modifiers use true-only address sets. Instance creation follows ordinary place filling. The record prefix references the declared type; ownership intervals do not determine it | L2, kernel, CORE |
| Uninitialized graph leaves and graph assignment | `uninit:T` is code only with zero payload; no graph write into it; frame assignment leaves source unchanged; P01 resolved by the author | Semantics, L2, kernel, guide |
| Native/editing | Explicit compilation/update boundary; no restoration of old load-dirty or automatic invalidation mechanisms | Semantics, L2, kernel |
| Complete program and R0 | Full graph plus compiled-method binary; R0 C method with a local graph pointer; interpreter also uses binary R0; no disguised working graph | CORE, kernel, coding instruction, semantics, L2, guide |
| Mail and ownership | One transport and source/donor ownership path; supervision parent distinct from lexical parent | Semantics (Thread/Message chapters), L2, kernel |

Physical record layout, alignment, scalar ABI, arena ownership, native bridging,
copy correspondence, serialization, exceptions, and Thread/Message contracts
remain in the detailed documents. This revision does not substitute a general
summary for those contracts.

## 4. Files and links

All primary documents have been processed; the accepted supplements and the
author's requirements are carried into them. The latest author clarification takes
priority where it revises earlier physical or graph-assignment wording. Links that
formerly opened older exported documents now refer to the corresponding primary
documents.

Historical references to repository journals, plans, scripts, or receipts are
either replaced by an included normative reference or retained as plain provenance
rather than a broken link. This does not fabricate the contents of omitted
repository material.

The complete L1 specification and a source repository were not supplied.
The included L2/materialization contracts are used for the present packet;
no absent L1 document is presented as if it were bundled.

<a id="open-questions"></a>
## 5. Derived review cases and the resolved physical-layout decision

The current rules decide D1 and D2 below without another author decision. P01 was
resolved by the author's explicit answer recorded below. Ask only if applicable current requirements explicitly conflict;
identify both clauses and a minimal case with different observable outcomes.
Superseded prose or an unspecified fixture receiving context does not establish such
a conflict.

### D1. A no-RHS local in an inline nested scope

The [negative control](LMX_semantics.en.md#inline-declaration-control) has no available source named `missing`. Its new no-RHS local keeps the distinct `uninit:int` type, so ordinary int admission rejects its consumption. Initializing `missing` with 9 permits the use and leaves outer x unchanged. This does not assert that an empty graph declaration cancels lexical binding: the [frame-value control](examples/dynamic_binding/008_frame_value_binding.lm3) uses an initialized active lexical DATA place whose source graph still has `uninit:int`.

### D2. Classification of unit-root source forms

The [R0 entry rule](LMX_semantics.en.md#root-entry) has the stub parent start
an actor that runs the launched text. The text is a Message to the interpreter and no actor; its
root executes once as CODE from the beginning.
R0 has no DATA or user actuals. The common activation skips only the absent input
pass and retains CODE-local declarations, ordinary references, arbitrary calls,
dispatch, and exits. Reached records follow their ordinary CODE head contracts;
DATA-consuming arguments retain their ordinary receiving contracts, and
import/copy/merge always consume CODE arguments. No artificial DATA, implicit
self-call, or source-role registry is needed.

A named comparison case or test body is an ordinary call after root startup;
it never replaces R0 as the entry. A harness must describe the ordinary call and
its receiving context, without converting a listing into an alternative
DATA-loaded program or selecting a `Main`/service function at startup. The
parameters of the launch come in the [first Message](kernel-implementation.en.md#launch-and-exit). Internal graph/Thread launch parameters remain runtime concerns,
not user actuals. The [common activation sketch](kernel-implementation.en.md#root-activation)
states the implementation boundary without inventing a new kernel operation.

### P01. Resolved: code-only uninit and graph-fragment replacement

The author's answer supersedes both previous physical alternatives. `uninit:T`
contains only its code, with zero payload; a graph-field assignment into it is
impossible (the author, 2026-11-30): `struct\novalue := 5` is rejected instead
of initializing or retagging a reserved cell. A field declared with a value takes
the value into its record. Assignment in an activation changes only
the corresponding execution place. Absence and ordinary nil/required behavior
remain distinct from zero.

The [resolved record](implementation-notes.en.md#uninit-layout-conflict) retains
the old anchor for links. Structure-descriptor stability and Array-element
descriptor/index references are separate contracts. P01 requires no further
author question, and its implementation oracle now follows the
[zero-payload `uninit` rule](LMX_semantics.en.md#uninit-zero-payload) and the [graph-assignment rule](LMX_semantics.en.md#graph-fragment-assignment).

## 6. Validation scope

Documentation validation checks local link targets and anchors, Markdown
structure, preservation of useful explicit anchors, current normative wording,
and consistency of the worked examples with the stated rules.

No runtime source repository was part of this task. Language execution,
interpreter/native equivalence, or self-build results are not claimed from
editing these files. The detailed acceptance cases remain obligations for the
implementation review.

### Current documentation review record

The companion review read the primary contracts, including the carried author
requirements, the author clarification and the integrated supplements.
The always-CODE source roles, const-root
import identity, stream arities/grouping, shallow-copy identity, independent merge graph maps, native-update
boundary, local place behavior, test scheduling, and Message/Thread boundary were
checked against those current rules. Derived inline-local and entry-role
cases are recorded in §5; P01 records the author's completed answer and the
corresponding correction of storage, assignment and source-completeness wording.

The earlier packet's numerical link/fence counts are not evidence for this edited
edition. Reproducible file inventory, link/anchor, fence, and source-example checks
for the delivered revision belong to the accompanying current review report.
Edited documentation files are intentionally changed; the supplied archive is
the comparison baseline, not a claim that those edited files remain byte-identical.

Markdown/example checks validate document structure and internal consistency.
They are not parser execution, native/interpreter conformance, transport results,
or a new compiler bootstrap. Historical receipts remain historical; none is
reported as a newly executed test.

## Receiver and statistics revision, 22 November 2026

The new revision renames the LMX receiver to satisfies in primary specifications,
active examples and links. Foreign-language keywords and ordinary English verbs
remain unchanged. The exact receiver semantics is retained.

All new receivers and containers are documented in the primary semantics and
their linked API. Their code lives in patterns/LMX_Fn_Receivers; their requirements are
in the receiver chapter of the semantics book and the kernel integration section. General implementations accept typed records and use Structures
directly as Array<@>. Service int counters/typecodes are distinguished from
payload specializations.

Both signature-description forms share the existing positional signature rule; the author
explicitly preserves the current named-signature/call relationship. No new parser,
recursive Structure spreading or native global program fields are introduced.

Changed functional listings keep their procedural predecessors inline. Current
statistics exclude those archives and count shared library dependencies
separately. The receiver sources have static checks and prepared runtime
acceptance cases; target-kernel execution is not claimed.

<a id="unified-20261122"></a>
## Review of the uploaded edition

The root type/sequence/Pattern specifications have been applied to the uploaded documents, including their present adapter semantics. Earlier delivery trees were not used to restore examples. The source syntax migration, new algorithms, preserved variants, shared dependency costs, refreshed publication artifacts, and pending runtime checks are recorded in [the edition report](REVISION_2026-11-22.md).

<a id="author-review-20261124"></a>
## Author's remarks to the uploaded specification, 24 November 2026

Текст автора от 2026-11-24 к загруженной спецификации, как выдан (по-русски, без перевода и пересказа). Относительные ссылки приведены к раскладке проекта (пути от `docs/spec`); уровни заголовков снижены на один.

Проверенная основа: **`spec.tar(2).gz`**, SHA-256 `d88d7732d511ebb5679cc045cd5764fc1d02b25f8242c46d4eb728edc147ed00`.

Пути ниже заданы относительно корня комплекта, рядом с `spec/`. Замечания относятся к этой загрузке. Перенос Haskell-раздела в новом дополнении отдельно меняет пути, но сохраняет проверенные тексты LMX.

### Найденные замечания

#### 1. Repository: JSON-источник генерации исправлен в этом дополнении

В `patterns/03_domain_and_persistence/patterns.json` у записи **016 Repository**, в `listings[0].code`, не хватает разделителя `---` между `Match\accepts` и `find`. В физическом исходнике и Markdown разделитель уже есть:

- [Исходник](patterns/03_domain_and_persistence/examples/lmx/016_repository.lm3).
- [Страница сравнения](patterns/03_domain_and_persistence/016_repository_comparision.md).

Правильный фрагмент:

```lmx
        accepts:
            return: row\id = id
    ---
    find:
```

Это расхождение **кода**, а не отложенного счётчика. `patterns/tools/refresh_group_publication.py` записывает `listings[].code` обратно в исходники: запуск по старому JSON может вернуть ошибку, уже устранённую после проверки парсером. Перед текущим пересчётом в JSON скопирован точный проверенный текст `.lm3`. Исходник не изменён; исправлено отставшее зеркало. Метрики после этого рассчитаны заново.

Сверка исходной загрузки дала два расхождения одного и того же текста: JSON против `.lm3` и JSON против Markdown. Остальные 2015 проверок зеркал совпали.

#### 2. Уточнить два старых предложения о голом `S`

В разделах **«Роли data и code»** / **“DATA and CODE roles”** осталась слишком широкая формулировка:

- `LMX_semantics.ru.md`: «Голое `S` — это ссылка, и оно не вызывает её».
- `LMX_semantics.en.md`: `Bare S is a reference and does not call it.`

В таком виде она не оговаривает принимающую роль. В той же спецификации и в нормативном случае **E31** (`validation/expression_grouping_cases_20261124.json`) именованная Structure с фактическим `parent`, равным текущему лексическому владельцу обхода CODE/Expression, обрабатывается как обычное применение ресивера/вызов. Именованная Structure становится группой при другом `parent`; безымянная Structure обрабатывается как группа. Получение ссылки и последующее потребление её цели — разные действия.

Здесь достаточно согласовать старое предложение с уже принятой нормой. Менять правило группировщика, переназначать `parent` или добавлять исключение для `S` не требуется.

Предлагаемый русский текст:

> Само получение ссылки на `S` не исполняет её. Structure, принимаемая как целое VALUE, TYPE или DATA-описание, сохраняет этот договор. Если обходчик достигает соответствующего узла в CODE/Expression, действует общая проверка имени и фактического `parent`.

Предлагаемый английский текст:

> Merely obtaining a reference to `S` does not execute it. A Structure consumed as a whole VALUE, TYPE or DATA description retains that contract. When traversal reaches the node in CODE/Expression, the common name/actual-parent guard applies.

### Что замечанием не является

**Пересчёт был намеренно отложен по указанию автора.** Прежние размеры после вставок `---`, сравнительные сводки, PDF/XLSX и численные сводки предыдущего прохода проверки не считаются дефектом этой загрузки. После последующего указания автора в текущем дополнении выполнен новый пересчёт по окончательным исходникам и регенерированы все сравнительные Markdown/CSV/PDF/XLSX. Оба LMX-стиля считаются полностью, с Throws и общими пользовательскими зависимостями; минимальные сопоставимые значения подчёркиваются зелёным.

Два случая `parser-debt:21.12` в приложенном каталоге тоже не означают, что согласованные примеры нужно переписать обратно:

- `LMX_Fn_Receivers__API.b07`: `(a b c) .: copy(d)`.
- `LMX_examples_and_analogies.ru.b17`: `(a b) .: copy(Pair)`.

Это исторически записанный долг парсера для группового присваивания в указанной редакции. В текущем синтаксисе пример с именованной структурой записывается `(a b) := (copy(@Pair))`: группировщик передаёт одну левую и одну правую группу, а `:=` потребляет их по своему договору. Если d уже является переменной указателя, используется `(a b c) := (copy(d))`. Старая запись в цитате не сохраняется как алиас; прежняя эквивалентность с неогруппированным потоком не переносится автоматически. Результаты P0 прочитаны из предоставленного индекса; новый запуск настоящего парсера здесь не производился.

### Что подтверждено на исходной загрузке

| Проверка | Результат |
| --- | --- |
| Уникальные тестовые тексты в `doc_examples` | 432 |
| Все места этих текстов в документации и исходниках | 839 из 839 совпадают |
| Обратная сверка полноты каталога | Пропусков и лишних мест нет |
| Три последние правки `---` | Сохранены во всех семи местах Markdown/исходников |
| Проверки Python-модели группировщика | 49 пройдены |
| Статусы P0 из приложенного индекса | 430 успешных; два `parser-debt:21.12` |
| Проверка настоящего LMX runtime в этом аудите | NOT_RUN |

Короткий функциональный **085 Currying** сохранён в физическом исходнике, Markdown и JSON; длинная прежняя реализация не вернулась. Новые правила группировки работают с чистым графом и временным планом в памяти, сохраняют многокомпонентные подгруппы и не переносят первый элемент `right` в `left` до входа в сам метод операнда.

Этот файл фиксирует замечания отдельно от расширения примеров. Два указанных предложения о голом S оставлены здесь как замечание к нормативному тексту. Repository JSON исправлен, поскольку это необходимо для безопасной повторной генерации. Новые примеры слиты в doc_examples по его существующему TSV/src-формату; прежние P0-результаты сохраняются лишь для совпадающего кода.
