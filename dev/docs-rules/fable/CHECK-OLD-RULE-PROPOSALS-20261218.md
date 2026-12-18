# Check of Haiku's proposals on the interpreter rule (fable_pc, 18 December 2026)

Checked: `dev/docs-rules/haiku/OLD-RULE-PROPOSALS-20261218.md` at Haiku's commit aa7355769, every row, against the
author's words and `docs/spec/CORE.md` `#interpreter-thread`. Only the rows I mark are listed. A row that is not
listed here I read and found right as proposed.

## 1. What the proposals are measured against

The author, 18 December 2026 (`LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md`):

- S1. «выбор интерпретировать или запускать native делается на endturn»
- S2. «интерпретатор это сам отдельный L3 Thread (даже если он запускает много своих независимых дублей для кажого
  интерпретуемого актора) то очевидно он не может одновременно с native использовать тот же граф»
- S3. «вызовы native вам _потом_ все равно придется делать для интерпретатора, _тем более он сам native_»
- S4. «интерпретатор это очевидно как минимум отдельный актор, если не набор акторов, и нативная откомпилированная
  часть не должна о нем ничего знать»; «нативная часть не должна как-то подстраиваться поод какие-то будущие
  расширения»

What follows for a sentence of the documents, and nothing more:

1. The unit of the choice is an actor's turn, not a call and not a method (S1).
2. Three directions of a call exist: native → native, interpreter → native, interpreter → interpreter. The fourth,
   native → interpreter, is gone (S4).
3. Inside an interpreted actor the interpreter itself executes a body or calls a native method. That is the
   interpreter's own work (S3), not the withdrawn rule.
4. So a new sentence must not say that no transition happens during a call, that an interpreted Thread runs graph
   bodies only, or that the mode follows from whether native code exists. The author said none of these.

## 2. Wordings I use below

| | English | Russian |
| --- | --- | --- |
| W1 | An L3 Thread runs a turn in one mode, native or interpreted; the mode is chosen at `endturn`, not for a call or a method. | L3 Thread выполняет ход в одном режиме, нативном или интерпретируемом; режим выбирается на `endturn`, а не для вызова или метода. |
| W2 | In a native Thread compiled methods call one another directly. In an interpreted Thread the interpreter executes the graph and calls the native implementation of a method where one exists. Native code never enters the interpreter. | В нативном Thread скомпилированные методы вызывают друг друга напрямую. В интерпретируемом Thread интерпретатор исполняет граф и вызывает нативную реализацию метода там, где она есть. Нативный код в интерпретатор не входит. |
| W3 | native → native, interpreter → native and interpreter → interpreter | native → native, интерпретатор → native и интерпретатор → интерпретатор |
| W4 | …, also when the interpreter calls a native method. | …, в том числе когда интерпретатор вызывает нативный метод. |
| W5 | It starts in the interpreter, which calls native methods where they exist; testing does not force every nested call to be interpreted. | Он запускается интерпретатором, который вызывает нативные методы там, где они есть; тестирование не заставляет интерпретировать каждый вложенный вызов. |
| W6 | In an interpreted Thread a call whose target has no native entry is interpreted. Nothing is compiled implicitly. | В интерпретируемом Thread вызов, у цели которого нет нативного входа, интерпретируется. Неявной компиляции нет. |

## 3. Marked rows

### A. Too little: the proposal drops native → native, which remains

Use W3 for the list of directions.

| Row | My wording |
| --- | --- |
| `html/LMX_semantics.en.md:1277`, `.ru.md:1277`: "Across interpreter→interpreter and interpreter→native calls, compare…" | "Across native → native, interpreter → native and interpreter → interpreter calls, compare the actual value, type and write target." |
| `html/LMX_semantics.en.md:2628`, `.ru.md:2628` | "The same observable behavior applies across native → native, interpreter → native and interpreter → interpreter calls." |
| `html/LMX_semantics.en.md:3731`, `.ru.md:3732`, the heading | Leave the heading as it is: "Preserving places across native and interpreted calls" is still true. |
| `docs/spec/INTERPRETER_AND_NATIVE.md:5` | «В трёх направлениях вызова — native → native, интерпретатор → native и интерпретатор → интерпретатор — сохраняются владелец, тождество места и факт подачи для текущего вызова.» |
| `docs/spec/INTERPRETER_AND_NATIVE.md:23` | «Матрица приёмки охватывает три сочетания caller/callee: нативный → нативный, интерпретируемый → нативный и интерпретируемый → интерпретируемый, прямой вызов известного тела, отказы и очистку.» |
| `work_plan.md:4882-4883`; `docs/spec/comparision/SBCL_comparison/STANDARD_LISP_AND_EXPRESSION.md:45` and its TZ twin; `docs/spec/patterns/APPLICATION_REVIEW.md:39` and its TZ twin; `docs/spec/patterns/LMX_Fn_Receivers/CORE_STANDARD_OBJECTS.md:115`; `…/examples/array_storage_revision.expectations.json:3` | The same three directions, W3, in place of the two that are proposed. |
| `docs/spec/BRACKET_SUBPARSER.en.md:191`, `.ru.md:191`: "of the interpreter and of the native code it calls" | "Compare target, result, effect order and cause of failure in interpreted and in native execution." / «Сравните цель, результат, порядок эффектов и причину отказа при интерпретации и при нативном исполнении.» Native code also runs without the interpreter. |

### B. Too much: the proposal says that no transition happens during a call

The interpreter calls native methods (S3), and that is a transition during a call. Use W4.

| Row | My wording |
| --- | --- |
| `provenance/semantics-book.md:4796` (en), `:4339` (ru) | "Inputs and CODE locals belong to the invocation, also when the interpreter calls a native method." / «Собственные места входов и локальные переменные CODE принадлежат вызову, в том числе когда интерпретатор вызывает нативный метод.» |
| `provenance/semantics-book.md:8331` (en), `:7611` (ru) | "These properties hold under interpretation, native execution and calls from the interpreter into native code." / «Эти свойства сохраняются при интерпретации, нативном исполнении и вызовах интерпретатора в нативный код.» |
| `provenance/semantics-book.md:8384` (en), `:7664` (ru) | "Adapter rules are the same for the interpreter, explicitly compiled methods and calls from the interpreter into them." / «Правила адаптеров одинаковы для интерпретатора, явно скомпилированных методов и вызовов интерпретатора в них.» |
| `html/LMX_semantics.en.md:2712`, `.ru.md:2713` | "…; calls from the interpreter into native code and later graph edits use ordinary entry validity." / «…; вызовы интерпретатора в нативный код и дальнейшие изменения графа используют обычную действительность входов.» |
| `provenance/semantics-book.md:8371` (en), `:7651` (ru), row B11: "a change of Thread mode at `endturn`" | "a call from the interpreter into native code" / «вызов интерпретатора в нативный код». The case is a stage that outlives a crossing, and one crossing remains. |
| `docs/spec/kernel-implementation.en.md:1420` | "The interpreter, the native code and calls from the interpreter into it must pass the same acceptance cases." |
| `work_plan.md:1932-1933`: «каждом в своём Thread» | «…в интерпретаторе, в нативном коде и при вызовах интерпретатора в нативный код.» |
| `docs/spec/FABLE_CLARIFICATIONS.md:179`; `docs/spec/validation/EXPRESSION_DOCS_REVIEW_2026-12-03.md:105` | Keep the crossing that remains: «…и вызовов интерпретатора в нативный код» in place of «выбора режима Thread при `endturn`». The old sentences speak of running a crossing, not of choosing a mode. |

### C. Wrong or too little: "the interpreter calls…" where the sentence speaks of every call, or the mode is derived from native code

Use W1 for the choice and W2 for what each mode does.

| Row | Fault | My wording |
| --- | --- | --- |
| `html/LMX_semantics.en.md:86`, `.ru.md:86`, both sentences | The first proposal makes every call an interpreter's call. The second says "which Thread runs it is decided at `endturn`"; what is decided is the mode, not which Thread. | Replace the two sentences by W1 and W2. |
| `html/LMX_semantics.en.md:491`, `.ru.md:491` | The same: a native Thread is left out. | "A native Thread enters the native body; an interpreted Thread lets the interpreter run the retained graph or call that native body." / «Нативный Thread входит в нативное тело; в интерпретируемом Thread интерпретатор исполняет сохранённый граф или вызывает это нативное тело.» |
| `html/LMX_semantics.en.md:2854`, `.ru.md:2855`, second sentence: "an interpreted Thread runs the graph body in the interpreter" | Reads as if the interpreter never called native code. | W2. |
| `html/LMX_semantics.en.md:3347`, `.ru.md:3348`, first sentence: "The interpreter calls the native implementation of each method" | "of each method" is false: a method may have none. | W2. |
| the same lines, third sentence; `provenance/semantics-book.md:151` (en), `:50` (ru), third sentence: the addition "; the mode of the Thread decides which code runs" | The sentence about a body that only fills fields is not about the choice. | Leave it unchanged. |
| `html/LMX_semantics.en.md:3791`, `.ru.md:3792`: "a Thread without native code is interpreted" | Derives the mode from the presence of native code. The author: the mode is chosen at `endturn`. | "A dynamic call in a native Thread uses a registered variant of its target. In an interpreted Thread the interpreter executes the body or calls that variant." / «Динамический вызов в нативном Thread использует зарегистрированный вариант цели. В интерпретируемом Thread интерпретатор исполняет тело или вызывает этот вариант.» |
| `provenance/semantics-book.md:2262` (en), `:1503` (ru), Batch | In an interpreted Thread the interpreter may call the native Batch as well. | "In a native Thread the native implementation of Batch runs. In an interpreted Thread the interpreter calls it where it exists, or walks its retained body in the admissible profile." Keep the second half of the Russian sentence («отсутствие нативной реализации не делает дерево потерянным…»). |
| `docs/spec/kernel-implementation.en.md:1013`, `.ru.md:943`: "Missing native code is not chosen per call" | Garbled: missing code is not something to choose. | W6. |
| `html/LMX_semantics.en.md:3366`, `.ru.md:3367`; the table row C18 at `provenance/semantics-book.md:3940` (en), `:3351` (ru); `docs/spec/patterns/LMX_Fn_Receivers/tests/uploaded_spec_acceptance.json:1236`: "the admissible path of its Thread's mode" | Says nothing definite. | W6. |
| `provenance/semantics-book.md:6284` (en), `:6262` (ru) | The English keeps "-- L2 code with the same checks as L3 code" hanging on the wrong noun; the Russian drops it. | "An L3 Thread has an execution mode, native or interpreted, chosen at `endturn`. The interpreter is a separate L3 Thread: it executes the op tree of the graph and calls native methods. Interpreted L2 code has the same checks as L3 code ([§1](#scope))." / «У L3 Thread есть режим исполнения, нативный или интерпретируемый; он выбирается на `endturn`. Интерпретатор — отдельный L3 Thread: он исполняет op-дерево графа и вызывает нативные методы. Интерпретируемый код L2 получает те же проверки, что и код L3 ([§1](#scope)).» |

### D. Not about the choice of a mode: leave the sentence unchanged

The proposal changes another rule, or adds the new rule where the sentence does not touch it.

| Row | Why it stays |
| --- | --- |
| `html/LMX_semantics.en.md:3364`; `provenance/semantics-book.md:3860` (en), `:3271` (ru): "a dynamic call selects a suitable existing variant" | The variants are the prepared signature variants of ONE target (`kernel-implementation.en.md` §7: "prepared signature variants"; "Dynamic selection uses the existing tables and the actual selected contract, including hidden place modes"). Nothing here chooses the interpreter. |
| `provenance/semantics-book.md:3893` (en), `:3304` (ru); `docs/spec/LMX_semantics_guide.en.md:716`, `.ru.md:721`; `html/LMX_semantics_guide.ru.md:514`; `html/LMX_semantics.en.md:1123`, `.ru.md:1123` | "Native variants … are not alternative language overloads" and "belong to the selected target": the rule that variants take no part in choosing a target. |
| `docs/spec/kernel-implementation.en.md:1010-1012`, `.ru.md:941-942`: "is suitable" → "is the entry of the target" | Suitability is about hidden place modes, the subject of that very sentence. |
| `docs/spec/kernel-implementation.ru.md:974`; `docs/spec/L2_spec_ru.md:755`: «видна через оба пути» → «в обоих Thread» | «Оба пути» are the two slots that hold one address after a copy through `[]@`. No Thread is meant; the proposal makes the sentence false. |
| `docs/spec/CORE.md:284-285`, `:312-313`, `:547`; `docs/spec/L1_spec_en.md:222`; `docs/spec/L2_L3_CODING_INSTRUCTION.md:713` | True as they stand ("Native and interpreted execution must preserve these same choices"; a machine-only L2 operation; prepared native dispatch). None chooses a mode. |
| `docs/spec/kernel-implementation.en.md:24`, first sentence, and `.ru.md:25`, first sentence; `docs/spec/INTERPRETER_AND_NATIVE.md:27` (both sentences), `:31`, `:55`, `:170-172`, `:261-262` (class d?) | These speak of the interpreter and the code GENERATOR working from one graph with common operations. That is base contract 1 of CORE ("The interpreter and the translator read that graph"). The author's sentence S4 is about compiled native code knowing nothing of the interpreter; a generator that shares the graph with the interpreter shapes nothing in native code. Adding «нативная часть не получает предусмотрений» to five sentences repeats the rule where it is not at issue, and line 31 as proposed would deny contract 1. |
| `docs/spec/kernel-implementation.en.md:735`; `docs/spec/L2_spec_en.md:547`; `docs/spec/LMX_semantics_guide.en.md:779` ("native bridge locals"); `html/LMX_semantics_guide.en.md:1364` ("suitable native code") | Not about the choice; the change of a word buys nothing. |

### E. A call has no mode

"does not change the mode of nested calls" contradicts W1: the mode belongs to a Thread. Use W5.

| Row | My wording |
| --- | --- |
| `provenance/semantics-book.md:958` (en), `:900` (ru) | "The checking expression and the candidate/helper calls it makes use ordinary dispatch: the interpreter calls native methods where they exist; interpreter-led testing does not force every nested call to be interpreted." |
| `provenance/semantics-book.md:6378` (en), `:6368` (ru) | "Interpreter-led validation does not force every checking-expression, candidate or helper call to be interpreted: the interpreter calls native methods where they exist, and each reached call keeps the same binding, reception and failure contracts." |
| `docs/spec/patterns/LMX_regression_examples.to_fable.en.md:1718` | "…so a build-test entry through the interpreter does not force every candidate/dependency call to be interpreted." |

### F. One program in two modes, not two Threads side by side

| Row | My wording |
| --- | --- |
| `docs/spec/kernel-implementation.en.md:129`: "across the interpreter and native Threads" | "…must agree between interpreted and native execution." |
| `docs/spec/CORE.md:857-858`: "the interpreter and native Threads" | "…copying, calling, and interpreted and native execution." |

## 4. Missing rows (too little)

Found by one search of eight English files for "walker", "native/…", "four combinations" and the like; the list
has no row for them. A full sweep for their Russian twins is Haiku's.

| Place | Old sentence |
| --- | --- |
| `html/LMX_semantics.en.md:1443` (the Russian twin is in the list) | "It starts in the interpreter; nested calls choose native execution or interpretation normally." → W5. |
| `html/LMX_semantics_guide.en.md:1494` (the Russian twin is in the list, with 1496 and 1498) | "### 9.1 One call model across execution paths" and the two sentences after it. |
| `docs/spec/kernel-implementation.en.md:1297` | "All four native/walker crossings preserve selected places and types" → the three directions, W3. |
| `docs/spec/L2_spec_en.md:639-659` | The section "Native code, the walker and the bridge": "The four combinations -- native to native, native to walker, walker to native, walker to walker"; "Explicit compilation, the existing native/walker choice and the endturn boundary are kept; the absence of a suitable…". |
| `docs/spec/L1_spec_en.md:283-303` | The same section, repeated. |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md:877`, `:893` | "Native/walker … across the applicable four combinations"; "actual native/walker". |

## 5. A note on the word "walker"

Renaming "walker" to "interpreter" is right only where the word means the executor of the graph. In `CORE.md:149`
and `:307`, `kernel-implementation.en.md:750` and `L2_L3_CODING_INSTRUCTION.md:725-726` it means the walk that
resolves names; Haiku rightly left those alone, and they should stay.
