# Срез SequenceStep в `FxSeqSlice\slice` и круг вызывающих

Дата: 27 декабря 2026. Запрос: mac-opus (`WALK-NOTES-20261222.md` раздел 71, пункт 4). Только чтение: ни один файл ядра и библиотеки не менялся.

Срез: `docs/spec/patterns/LMX_Fn_Receivers/src/**/*.lmx` (46 файлов: 38 в `src/` и 8 в `src/regex/`) и `examples/*.lmx` (9 файлов). Всего 1026 методов с `return:` или `throws:` в срезе. База: `main` на момент проверки.

## Итог

- Методов в круге (с целью): **72**.
- Должны измениться (включая цель `FxSeqSlice\slice`): **65** (цель + 64 вызывающих, у которых нет `SequenceStep` ни напрямую, ни через `copy`).
- Уже объявляют `SequenceStep` (напрямую или через список): **7**. Их вызывающие уже обязаны его поймать или объявить, поэтому дальше круг не растёт.
- Строка `throws:` целевого метода сейчас: `copy(@(FxThrows\sequence))`. Список `FxThrows\sequence` (`src/failures.lmx`) — `FxKernelFailure`, `FxTypeToken`, `ReceiverIndex`, `SequenceSize`. `SequenceStep` в нём нет. Значит, цель получает новое имя через дописывание в строку `throws:`.
- `catch: SequenceStep` вокруг вызовов в круге не найден ни в одном месте (проверка по своему блоку и внешним блокам метода). Значит, ни один вызов не покрыт, и все вызывающие попадают в круг.

## Цель

| файл | строка | метод | throws сейчас |
|---|---|---|---|
| src/sequences.lmx | 47 | FxSeqSlice\slice | `throws: copy(@(FxThrows\sequence))` |

## Таблица круга

Столбцы: файл и строка заголовка метода; метод; статус; строка `throws:` дословно; вызовы из круга внутри метода (строка вызова → вызываемый метод).

| файл:строка | метод | статус | строка `throws:` | вызовы внутри (строка → вызываемый) |
|---|---|---|---|---|
| examples/fn_equivalence.lmx:15 | `FxFnEquivalenceExamples\run` | должен объявить | `throws: copy(@(FxThrows\capture))` | 25 → src/generic_functions.lmx:263 FxPartial\partial; 41 → src/generic_functions.lmx:263 FxPartial\partial; 52 → src/generic_functions.lmx:263 FxPartial\partial |
| examples/generic_callable_examples.lmx:70 | `FxGenericExamples\run` | должен объявить | `throws:` | 82 → src/generic_functions.lmx:337 FxLambda\lambda; 95 → src/generic_functions.lmx:263 FxPartial\partial; 97 → src/generic_functions.lmx:345 FxFlip\flip; 104 → src/generic_functions.lmx:263 FxPartial\partial; 111 → src/generic_functions.lmx:263 FxPartial\partial; 115 → src/generic_functions.lmx:337 FxLambda\lambda; …ещё 3 |
| examples/run_all.lmx:4 | `FxAllExamples\run` | должен объявить | `throws:` | 24 → examples/generic_callable_examples.lmx:70 FxGenericExamples\run; 26 → examples/fn_equivalence.lmx:15 FxFnEquivalenceExamples\run; 27 → examples/value_generic_examples.lmx:29 FxValueGenericExamples\run; 28 → examples/sequence_examples.lmx:450 FxSequenceExamples\run |
| examples/sequence_examples.lmx:79 | `FxSeqProbeNumeric\run` | уже объявляет | `throws: copy(@(FxThrows\sequencefixture))` | 96 → src/sequences.lmx:47 FxSeqSlice\slice |
| examples/sequence_examples.lmx:206 | `FxSeqProbeSpliceDense\run` | должен объявить | `throws: copy(@(FxThrows\mutationfixture))` | 209 → src/sequences_mutation.lmx:75 FxSeqSplice\splice; 222 → src/sequences_mutation.lmx:75 FxSeqSplice\splice; 227 → src/sequences_mutation.lmx:75 FxSeqSplice\splice |
| examples/sequence_examples.lmx:240 | `FxSeqProbeSpliceReferences\run` | должен объявить | `throws: copy(@(FxThrows\mutationfixture))` | 248 → src/sequences_mutation.lmx:75 FxSeqSplice\splice; 262 → src/sequences_mutation.lmx:75 FxSeqSplice\splice |
| examples/sequence_examples.lmx:271 | `FxSeqProbeSpliceTypedReferences\run` | должен объявить | `throws: copy(@(FxThrows\mutationfixture))` | 284 → src/sequences_mutation.lmx:75 FxSeqSplice\splice |
| examples/sequence_examples.lmx:296 | `FxSeqProbeSpliceEmpty\run` | должен объявить | `throws: copy(@(FxThrows\mutationfixture))` | 299 → src/sequences_mutation.lmx:75 FxSeqSplice\splice; 307 → src/sequences_mutation.lmx:75 FxSeqSplice\splice; 310 → src/sequences_mutation.lmx:75 FxSeqSplice\splice |
| examples/sequence_examples.lmx:318 | `FxSeqProbeSpliceBadInsert\run` | должен объявить | `throws: copy(@(FxThrows\mutationfixture))` | 323 → src/sequences_mutation.lmx:75 FxSeqSplice\splice |
| examples/sequence_examples.lmx:336 | `FxSeqProbeSpliceBadBounds\run` | должен объявить | `throws: copy(@(FxThrows\mutationfixture))` | 340 → src/sequences_mutation.lmx:75 FxSeqSplice\splice |
| examples/sequence_examples.lmx:450 | `FxSequenceExamples\run` | уже объявляет | `throws: copy(@(FxThrows\sequencefixture))` | 452 → examples/sequence_examples.lmx:79 FxSeqProbeNumeric\run; 457 → examples/sequence_examples.lmx:206 FxSeqProbeSpliceDense\run; 458 → examples/sequence_examples.lmx:240 FxSeqProbeSpliceReferences\run; 459 → examples/sequence_examples.lmx:271 FxSeqProbeSpliceTypedReferences\run; 460 → examples/sequence_examples.lmx:296 FxSeqProbeSpliceEmpty\run; 461 → examples/sequence_examples.lmx:318 FxSeqProbeSpliceBadInsert\run; …ещё 3 |
| examples/value_generic_examples.lmx:29 | `FxValueGenericExamples\run` | должен объявить | `throws:` | 56 → src/generic_wrappers.lmx:53 FxLazy\lazy |
| src/adapter_frames.lmx:58 | `FxSourcePolicy\make` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 91 → src/generic_functions.lmx:142 FxSlice\slice; 92 → src/generic_functions.lmx:142 FxSlice\slice; 93 → src/generic_functions.lmx:142 FxSlice\slice; 94 → src/generic_functions.lmx:142 FxSlice\slice |
| src/adapter_frames.lmx:101 | `FxFullPolicy\make` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 104 → src/adapter_frames.lmx:58 FxSourcePolicy\make |
| src/adapter_frames.lmx:109 | `FxPrefixPolicy\make` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 115 → src/adapter_frames.lmx:58 FxSourcePolicy\make |
| src/coreComparisonGroups.lmx:80 | `FxAllOf\allOf` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 92 → src/adapter_frames.lmx:101 FxFullPolicy\make |
| src/corePerlExamples.lmx:14 | `FxSort\sort` | должен объявить | `throws: FxCallFailure FxKernelFailure FxTypeToken ReceiverIndex SequenceElement SequenceSize` | 18 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardFunctional.lmx:35 | `FxStdCut\take` | должен объявить | `throws: copy(@(FxThrows\sequence))` | 37 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardFunctional.lmx:38 | `FxStdCut\drop` | должен объявить | `throws: copy(@(FxThrows\sequence))` | 40 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardFunctional.lmx:41 | `FxStdCut\splitAt` | должен объявить | `throws: copy(@(FxThrows\sequence))` | 43 → src/coreStandardFunctional.lmx:35 FxStdCut\take; 43 → src/coreStandardFunctional.lmx:38 FxStdCut\drop |
| src/coreStandardFunctional.lmx:69 | `FxStdPrefix\takeWhile` | должен объявить | `throws: copy(@(FxThrows\predicate)) SequenceSize` | 72 → src/coreStandardFunctional.lmx:35 FxStdCut\take |
| src/coreStandardFunctional.lmx:73 | `FxStdPrefix\dropWhile` | должен объявить | `throws: copy(@(FxThrows\predicate)) SequenceSize` | 76 → src/coreStandardFunctional.lmx:38 FxStdCut\drop |
| src/coreStandardFunctional.lmx:77 | `FxStdPrefix\span` | должен объявить | `throws: copy(@(FxThrows\predicate)) SequenceSize` | 80 → src/coreStandardFunctional.lmx:41 FxStdCut\splitAt |
| src/coreStandardFunctional.lmx:135 | `FxStdWindows\windows` | уже объявляет | `throws: copy(@(FxThrows\mutation)) SequenceStep` | 148 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardFunctional.lmx:171 | `FxStdIntersperse\intersperse` | должен объявить | `throws: copy(@(FxThrows\mutation))` | 179 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardFunctional.lmx:196 | `FxStdJoin\join` | должен объявить | `throws: copy(@(FxThrows\mutation))` | 202 → src/coreStandardFunctional.lmx:171 FxStdIntersperse\intersperse |
| src/coreStandardFunctional.lmx:227 | `FxStdRightFold\foldr` | уже объявляет | `throws: copy(@(FxThrows\sequencefixture))` | 229 → src/generic_functions.lmx:345 FxFlip\flip |
| src/coreStandardFunctional.lmx:230 | `FxStdRightFold\scanr` | уже объявляет | `throws: copy(@(FxThrows\sequencefixture))` | 232 → src/generic_functions.lmx:345 FxFlip\flip |
| src/coreStandardFunctional.lmx:320 | `FxStdGroupAdjacent\groupAdjacent` | уже объявляет | `throws: copy(@(FxThrows\sequencefixture))` | 339 → src/sequences.lmx:47 FxSeqSlice\slice; 348 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardFunctional.lmx:459 | `FxStdAdjoin\adjoin` | уже объявляет | `throws: copy(@(FxThrows\sequencefixture))` | 463 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardText.lmx:117 | `FxSequenceTrim\trim` | должен объявить | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` | 134 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardText.lmx:146 | `FxTrim\trim` | должен объявить | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` | 148 → src/coreStandardText.lmx:117 FxSequenceTrim\trim |
| src/coreStandardText.lmx:152 | `FxTrimStart\trim` | должен объявить | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` | 154 → src/coreStandardText.lmx:117 FxSequenceTrim\trim |
| src/coreStandardText.lmx:158 | `FxTrimEnd\trim` | должен объявить | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` | 160 → src/coreStandardText.lmx:117 FxSequenceTrim\trim |
| src/coreStandardText.lmx:168 | `FxSequencePad\pad` | должен объявить | `throws: copy(@(FxThrows\sequence))` | 173 → src/sequences.lmx:47 FxSeqSlice\slice; 180 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardText.lmx:194 | `FxPadLeft\pad` | должен объявить | `throws: copy(@(FxThrows\sequence))` | 196 → src/coreStandardText.lmx:168 FxSequencePad\pad |
| src/coreStandardText.lmx:200 | `FxPadRight\pad` | должен объявить | `throws: copy(@(FxThrows\sequence))` | 202 → src/coreStandardText.lmx:168 FxSequencePad\pad |
| src/coreStandardText.lmx:207 | `FxTranslate\translate` | должен объявить | `throws: copy(@(FxThrows\predicate)) FxShape SequenceElement SequenceSize` | 214 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardText.lmx:228 | `FxRemoveAffix\remove` | должен объявить | `throws: copy(@(FxThrows\predicate)) SequenceSize` | 245 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/coreStandardText.lmx:253 | `FxRemovePrefix\remove` | должен объявить | `throws: copy(@(FxThrows\predicate)) SequenceSize` | 255 → src/coreStandardText.lmx:228 FxRemoveAffix\remove |
| src/coreStandardText.lmx:259 | `FxRemoveSuffix\remove` | должен объявить | `throws: copy(@(FxThrows\predicate)) SequenceSize` | 261 → src/coreStandardText.lmx:228 FxRemoveAffix\remove |
| src/fn_operand.lmx:27 | `None\FxToTokens` | должен объявить | `(нет строки throws)` | 35 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/generic_combinators.lmx:23 | `FxCompose\compose` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 36 → src/adapter_frames.lmx:101 FxFullPolicy\make |
| src/generic_combinators.lmx:59 | `FxPermute\permute` | должен объявить | `throws: copy(@(FxThrows\permutation))` | 70 → src/adapter_frames.lmx:58 FxSourcePolicy\make |
| src/generic_combinators.lmx:114 | `FxMemo\memo` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 129 → src/adapter_frames.lmx:101 FxFullPolicy\make |
| src/generic_combinators.lmx:147 | `FxFix\fix` | должен объявить | `throws: copy(@(FxThrows\capture))` | 153 → src/generic_functions.lmx:142 FxSlice\slice; 159 → src/adapter_frames.lmx:58 FxSourcePolicy\make |
| src/generic_combinators.lmx:193 | `FxAdapter\adapter` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 204 → src/adapter_frames.lmx:101 FxFullPolicy\make |
| src/generic_combinators.lmx:224 | `FxPredicate\predicate` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 232 → src/adapter_frames.lmx:101 FxFullPolicy\make |
| src/generic_combinators.lmx:268 | `FxContract\contract` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 284 → src/adapter_frames.lmx:101 FxFullPolicy\make |
| src/generic_combinators.lmx:289 | `FxGuard\guard` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 291 → src/generic_combinators.lmx:268 FxContract\contract |
| src/generic_combinators.lmx:326 | `FxOverload\overload` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 341 → src/generic_functions.lmx:142 FxSlice\slice; 342 → src/generic_functions.lmx:142 FxSlice\slice |
| src/generic_functions.lmx:142 | `FxSlice\slice` | должен объявить | `throws: copy(@(FxThrows\selection))` | 148 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/generic_functions.lmx:263 | `FxPartial\partial` | должен объявить | `throws: copy(@(FxThrows\capture))` | 271 → src/generic_functions.lmx:142 FxSlice\slice; 273 → src/adapter_frames.lmx:109 FxPrefixPolicy\make |
| src/generic_functions.lmx:302 | `FxLambdaStages\build` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 312 → src/generic_functions.lmx:142 FxSlice\slice; 327 → src/adapter_frames.lmx:58 FxSourcePolicy\make |
| src/generic_functions.lmx:337 | `FxLambda\lambda` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 340 → src/generic_functions.lmx:302 FxLambdaStages\build |
| src/generic_functions.lmx:345 | `FxFlip\flip` | должен объявить | `throws: copy(@(FxThrows\permutation))` | 354 → src/generic_combinators.lmx:59 FxPermute\permute |
| src/generic_wrappers.lmx:39 | `FxOnce\once` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 47 → src/adapter_frames.lmx:101 FxFullPolicy\make |
| src/generic_wrappers.lmx:53 | `FxLazy\lazy` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 58 → src/generic_wrappers.lmx:39 FxOnce\once |
| src/generic_wrappers.lmx:192 | `FxRecover\recover` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 201 → src/adapter_frames.lmx:101 FxFullPolicy\make |
| src/generic_wrappers.lmx:252 | `FxTrace\trace` | должен объявить | `throws: copy(@(FxThrows\adapter))` | 262 → src/adapter_frames.lmx:101 FxFullPolicy\make |
| src/last.lmx:5 | `FxSeqLast\last` | должен объявить | `throws: copy(@(FxStdCut\drop\throws))` | 10 → src/coreStandardFunctional.lmx:38 FxStdCut\drop |
| src/regex/source.lmx:120 | `RxArraySourceSlice\copyValue` | должен объявить | `throws: copy(@(FxThrows\pattern))` | 122 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/regex/source.lmx:128 | `RxTextSourceSlice\copyValue` | должен объявить | `throws: copy(@(FxThrows\pattern))` | 133 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/regex/text.lmx:136 | `RxTextSlice\copyText` | должен объявить | `throws: copy(@(FxThrows\pattern))` | 140 → src/sequences.lmx:47 FxSeqSlice\slice |
| src/sequence_profiles.lmx:58 | `FxTextTrim\trim` | должен объявить | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` | 60 → src/coreStandardText.lmx:117 FxSequenceTrim\trim |
| src/sequence_profiles.lmx:61 | `FxTextTrim\trimStart` | должен объявить | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` | 63 → src/coreStandardText.lmx:117 FxSequenceTrim\trim |
| src/sequence_profiles.lmx:64 | `FxTextTrim\trimEnd` | должен объявить | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` | 66 → src/coreStandardText.lmx:117 FxSequenceTrim\trim |
| src/sequence_profiles.lmx:73 | `FxTextPad\padLeft` | должен объявить | `throws: copy(@(FxThrows\sequence))` | 75 → src/coreStandardText.lmx:168 FxSequencePad\pad |
| src/sequence_profiles.lmx:76 | `FxTextPad\padRight` | должен объявить | `throws: copy(@(FxThrows\sequence))` | 78 → src/coreStandardText.lmx:168 FxSequencePad\pad |
| src/sequence_profiles.lmx:84 | `FxTextJoin\join` | должен объявить | `throws: copy(@(FxThrows\mutation))` | 86 → src/coreStandardFunctional.lmx:196 FxStdJoin\join |
| src/sequences.lmx:47 | `FxSeqSlice\slice` | цель | `throws: copy(@(FxThrows\sequence))` |  |
| src/sequences_mutation.lmx:75 | `FxSeqSplice\splice` | должен объявить | `throws: copy(@(FxThrows\mutation))` | 80 → src/sequences.lmx:47 FxSeqSlice\slice |

## Копии (тот же текст `sequences.lmx`)

| путь | строка с `FxSeqSlice:` | throws сейчас | кем создаётся |
|---|---|---|---|
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | в сборке | `copy(@(FxThrows\sequence))` | `tools/assemble.py` (список `PARTS`, `src/sequences.lmx`) |
| docs/spec/comparision/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx | 464 | `copy(@(FxThrows\sequence))` | не найден скрипт; есть в `tests/doc_examples/merge_receipt.json` |
| docs/spec/comparision/perl_comparison/library_comparisons/source/lmx/PI02.lmx | в файле | `copy(@(FxThrows\sequence))` | то же |
| docs/spec/comparision/julia_comparison/library_comparisons/JI02.lmx | в файле | `copy(@(FxThrows\sequence))` | то же |
| tests/doc_examples/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v12.lmx | в файле | — | сгенерирован |
| tests/doc_examples/src/examples__perl_comparison__library_comparisons__PI02_comparision.b10.lm3 | в файле | — | сгенерирован |
| tests/doc_examples/src/examples__julia_comparison__library_comparisons__JI02_comparision.b08.lm3 | в файле | — | сгенерирован |
| docs/core_catalog/core/publication.lmx | 1159 — только ссылка `@(FxSeqSlice\slice)` | — | не определение |
| docs/spec/comparision/**/shared_dependencies.lmx (SBCL, julia, perl) | копии сигнатур | — | то же |
| dev/k3-work/mac-haiku/path-group-227/… LMX_Receivers.lmx | копия рабочей папки | — | ручная копия, не обновлять |
| dev/k3-work/examples/hidden-callee/crash/lh/lh.lm2 | упоминание | — | не разобрано |

Библиотека, которую читает инструмент ядра (`src/kernel/tool/tool.lm2`, функция `arena_root_library_to_int`, строки 1108–1125): папка `<sources>/<name>/public.lmx`. Пакет `lmx_library` (`dev/k3-work/examples/library/pkg/lmx_library/lmx_library.lm2`) не содержит `FxSeqSlice` (проверено grep). Значит, инструмент читает исходники из `src/` через `public.lmx`, а не отдельную копию. Это не проверено по запуску.

## Ссылки, не вызовы

- `src/public.lmx:65` — `slice :@ @(FxSeqSlice\slice)`.
- `src/public.lmx:284` — `seq.slice :@ @(FxSeqSlice\slice)`.
- `src/public_families.lmx:313` — `call :@ @(FxSeqSlice\slice)`.
- `src/public_operands.lmx:61` — `slice :@ FxAsOperand\asOperand(@(FxSeqSlice\slice), …)`: здесь `@(...)` ссылка передаётся в вызов, сама не вызывается.
- `docs/core_catalog/core/publication.lmx:1159` — ссылка в копии каталога.

## Не разобрано

- `src/regex/source.lmx:141–142` — `slice :@ source\domain\slice` и `return: slice(source := …)`: вызов по полю, не по имени метода. Не считал в круг.
- `FxSlice\slice` (`src/generic_functions.lmx:142`) — другая функция, но её тело (строка 148) вызывает `FxSeqSlice\slice`, поэтому в круге. Строку 148 ещё раз проверить на смысл: `FxSeqSlice\slice(source := values, begin := start, end := start + count)`.
- `FxSeqLast\last` (`src/last.lmx:5–6`) — `throws: copy(@(FxStdCut\drop\throws))`: копирует список метода. Если `FxStdCut\drop` получит `SequenceStep`, эта строка получит его сама, править текст не нужно. В круге как «должен объявить» по тексту; проверить, что это не двойной учёт.
- Строки `throws: copy(@(FxSeqInfo\get\throws)) copy(@(FxSeqStore\write\throws))` (`src/fill.lmx:5`) и `src/lowerBound.lmx:5` — копии методов, в круг не попали; их списки не содержат цель, значит не меняются.
- `catch:` с `SequenceStep` в `examples/sequence_examples.lmx:390` — не вокруг вызова цели. Не разбирал.
- Проверка по интерпретатору и по ядру не делалась: только текст.

## Скрипт

`/private/tmp/claude-501/s/794817755843/scratchpad/slicegraph.py --graph` и `write_report.py`. Обход: вызовы `Qual\name(` и `name(`; для голых имён выбирается метод того же владельца, иначе единственный кандидат.
