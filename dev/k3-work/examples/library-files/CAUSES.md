# CAUSES — две описи по LMX_Fn_Receivers (mac-finder, 27.12.2026)

Основа: `origin/main` (`afedf3d30`), библиотека `docs/spec/patterns/LMX_Fn_Receivers`: `src/**/*.lmx` и `LMX_Receivers.lmx`. Только чтение; ничего не менено, не коммитено.

Пути ниже — от корня библиотеки (`src/...`, `LMX_Receivers.lmx`), если не сказано иначе.

## 1. `FxKernel`

**Объявления нет.** Ни в библиотеке (`src/`, `LMX_Receivers.lmx`), ни в `lmx-dev/kernel-3`, ни в `lmx-dev/old`, ни в `docs/spec`, `docs/core_catalog` нет заголовка `FxKernel:` или другого объявления этого имени. Есть только комментарии (`LMX_Receivers.lmx:5`; `docs/spec/patterns/LMX_Fn_Receivers/tools/assemble.py:67`), упоминания в документах и цели моста.

Цели моста `docs/core_catalog/core/kernel_bridges.lmx`: 20 записей `target :[]char "FxKernel\\…"`, все 20 с `status :[]char "REQUIRED_KERNEL_INTERFACE_NOT_IMPLEMENTED"`. Это то, что ядро должно дать, а не объявленная группа.

**Под другим именем в старом ядре — не нашёл.** В `lmx-dev/old` и `lmx-dev/kernel-3` нет ни одного `FxKernel`. Слово `signature` встречается в `lmx-dev/old/kernel-2/tests/parser-set-reference.txt:2293` и `:2371` только как имя головы фрейма парсера, это не интерфейс ядра. Список членов ниже — то, что библиотека пишет.

Всего вызовов `FxKernel\X` в `.lmx` библиотеки: 238, членов: 18. Таблица по членам (число вызовов, сколько в `src/`, сколько в `LMX_Receivers.lmx`, одна строка вызова из `src/`):

| член | вызовов | в src/ | в LMX_Receivers.lmx | в examples/tests/tools | строка вызова (файл:строка) |
|---|---:|---:|---:|---:|---|
| `FxKernel\signature` | 128 | 54 | 64 | 10 | `src/adapter_frames.lmx:38` |
| `FxKernel\arrayWrite` | 30 | 15 | 15 | 0 | `src/collections.lmx:90` |
| `FxKernel\normalizeType` | 24 | 12 | 12 | 0 | `src/coreComparisonGroups.lmx:85` |
| `FxKernel\frameSlot` | 10 | 5 | 5 | 0 | `src/adapter_frames.lmx:194` |
| `FxKernel\signatureData` | 8 | 4 | 4 | 0 | `src/coreStandardLisp.lmx:289` |
| `FxKernel\acceptsRequirement` | 8 | 4 | 4 | 0 | `src/generic_runtime.lmx:157` |
| `FxKernel\enter` | 4 | 2 | 2 | 0 | `src/adapter_frames.lmx:202` |
| `FxKernel\callable` | 4 | 2 | 2 | 0 | `src/generic_functions.lmx:23` |
| `FxKernel\attemptAccepted` | 4 | 2 | 2 | 0 | `src/coreComparisonExamples.lmx:29` |
| `FxKernel\prepare` | 2 | 1 | 1 | 0 | `src/adapter_frames.lmx:222` |
| `FxKernel\releaseCall` | 2 | 1 | 1 | 0 | `src/adapter_frames.lmx:224` |
| `FxKernel\attempt` | 2 | 1 | 1 | 0 | `src/generic_runtime.lmx:113` |
| `FxKernel\fieldNames` | 2 | 1 | 1 | 0 | `src/reflection_bridges.lmx:22` |
| `FxKernel\renameFields` | 2 | 1 | 1 | 0 | `src/reflection_bridges.lmx:47` |
| `FxKernel\arrayInfo` | 2 | 1 | 1 | 0 | `src/sequences_core.lmx:18` |
| `FxKernel\arrayRead` | 2 | 1 | 1 | 0 | `src/sequences_core.lmx:26` |
| `FxKernel\arrayAdmit` | 2 | 1 | 1 | 0 | `src/sequences_core.lmx:87` |
| `FxKernel\operandDepthContext` | 2 | 1 | 1 | 0 | `src/coreStandardLisp.lmx:268` |

Итого: src/ 109, LMX_Receivers.lmx 119, examples/tests/tools/validation 10. Таблица строк вызова ниже — все.

<details><summary>Все вызовы (238 строк)</summary>

| член | файл:строка | текст строки |
|---|---|---|
| `signature` | `LMX_Receivers.lmx:400` | `@: info := FxKernel\signature(contract), out := (merge(@FxInputPolicy, ()))` |
| `signature` | `LMX_Receivers.lmx:422` | `info :@ FxKernel\signature(operation)` |
| `signature` | `LMX_Receivers.lmx:465` | `@: info := FxKernel\signature(operation), empty := (copy(()))` |
| `signature` | `LMX_Receivers.lmx:473` | `info :@ FxKernel\signature(operation)` |
| `frameSlot` | `LMX_Receivers.lmx:556` | `slot :@ FxKernel\frameSlot(frame, index, demand := 1)` |
| `enter` | `LMX_Receivers.lmx:564` | `return: FxKernel\enter(frame frame\failures)` |
| `prepare` | `LMX_Receivers.lmx:584` | `@: callFailures := failures, prepared := FxKernel\prepare(operation entries)` |
| `releaseCall` | `LMX_Receivers.lmx:586` | `FxKernel\releaseCall(prepared)` |
| `enter` | `LMX_Receivers.lmx:587` | `return: FxKernel\enter(prepared callFailures)` |
| `signature` | `LMX_Receivers.lmx:595` | `info := FxKernel\signature(operation)` |
| `frameSlot` | `LMX_Receivers.lmx:649` | `slot := FxKernel\frameSlot(frame, i, demand := 0)` |
| `signature` | `LMX_Receivers.lmx:693` | `# Схема FxKernel\signature(subject): inputTypes, resultType, hasResult, names,` |
| `callable` | `LMX_Receivers.lmx:696` | `# FxKernel\callable(contract; labels; bodyGraph; state; failures; policy) формирует` |
| `signatureData` | `LMX_Receivers.lmx:834` | `data := FxKernel\signatureData(inputs := inputs, result := result, labels := labels)` |
| `signature` | `LMX_Receivers.lmx:846` | `shape := FxKernel\signature(subject := contract)` |
| `callable` | `LMX_Receivers.lmx:851` | `return: FxKernel\callable(contract shape\names bodyGraph state failures selectedPolicy)` |
| `normalizeType` | `LMX_Receivers.lmx:868` | `inputType := FxKernel\normalizeType(typeToken)` |
| `normalizeType` | `LMX_Receivers.lmx:869` | `noResult := FxKernel\normalizeType(void)` |
| `signatureData` | `LMX_Receivers.lmx:870` | `inputs := FxKernel\signatureData(` |
| `normalizeType` | `LMX_Receivers.lmx:878` | `resultType := FxKernel\normalizeType(FxTypeTokens\reference[0])` |
| `signature` | `LMX_Receivers.lmx:886` | `shape :@ FxKernel\signature(constructor)` |
| `signatureData` | `LMX_Receivers.lmx:890` | `outputs :@ FxKernel\signatureData((), resultType, ())` |
| `normalizeType` | `LMX_Receivers.lmx:911` | `T :lmx FxKernel\normalizeType(token := requirement)` |
| `signature` | `LMX_Receivers.lmx:938` | `@: target := operation, info := FxKernel\signature(subject := target)` |
| `normalizeType` | `LMX_Receivers.lmx:990` | `ownResult := FxKernel\normalizeType(token := FxTypeTokens\reference[0])` |
| `signature` | `LMX_Receivers.lmx:1012` | `@: info := FxKernel\signature(subject := operation), emptyPrefix := ()` |
| `signature` | `LMX_Receivers.lmx:1020` | `info :@ FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:1050` | `stageInfo :@ FxKernel\signature(current)` |
| `frameSlot` | `LMX_Receivers.lmx:1062` | `supplied :@ FxKernel\frameSlot(activeFrame, i, demand := 0)` |
| `signature` | `LMX_Receivers.lmx:1086` | `info := FxKernel\signature(subject := contract)` |
| `normalizeType` | `LMX_Receivers.lmx:1147` | `resultType :@ FxKernel\normalizeType(token := result)` |
| `normalizeType` | `LMX_Receivers.lmx:1152` | `inputTypes[i] := FxKernel\normalizeType(token := inputs[i])` |
| `signature` | `LMX_Receivers.lmx:1312` | `info :@ FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:1340` | `info := FxKernel\signature(subject := contract)` |
| `signature` | `LMX_Receivers.lmx:1353` | `engineInfo := FxKernel\signature(subject := engine)` |
| `signature` | `LMX_Receivers.lmx:1370` | `info :@ FxKernel\signature(subject := operation)` |
| `attempt` | `LMX_Receivers.lmx:1371` | `return: FxKernel\attempt(operation args info\throws)` |
| `acceptsRequirement` | `LMX_Receivers.lmx:1415` | `firstArray :int FxKernel\acceptsRequirement(` |
| `acceptsRequirement` | `LMX_Receivers.lmx:1419` | `secondArray :int FxKernel\acceptsRequirement(` |
| `signature` | `LMX_Receivers.lmx:1435` | `shape :@ FxKernel\signature(operation)` |
| `normalizeType` | `LMX_Receivers.lmx:1440` | `integerType :@ FxKernel\normalizeType(` |
| `signature` | `LMX_Receivers.lmx:1457` | `info :@ FxKernel\signature(subject := operation)` |
| `fieldNames` | `LMX_Receivers.lmx:1469` | `return: FxKernel\fieldNames(source := source)` |
| `renameFields` | `LMX_Receivers.lmx:1494` | `FxKernel\renameFields(target := result, indices := indices, labels := labels)` |
| `signature` | `LMX_Receivers.lmx:1618` | `shape :@ FxKernel\signature(subject := thunk)` |
| `arrayInfo` | `LMX_Receivers.lmx:1713` | `return: FxKernel\arrayInfo(source := source)` |
| `arrayRead` | `LMX_Receivers.lmx:1721` | `return: FxKernel\arrayRead(source := source, index := index)` |
| `arrayAdmit` | `LMX_Receivers.lmx:1782` | `return: FxKernel\arrayAdmit(target := target, value := value)` |
| `arrayWrite` | `LMX_Receivers.lmx:1791` | `FxKernel\arrayWrite(target := target, index := index, value := ready)` |
| `arrayWrite` | `LMX_Receivers.lmx:1803` | `FxKernel\arrayWrite(target := target, index := oldSize, value := ready)` |
| `arrayWrite` | `LMX_Receivers.lmx:2262` | `FxKernel\arrayWrite(target := out, index := i, value := value)` |
| `arrayWrite` | `LMX_Receivers.lmx:2296` | `FxKernel\arrayWrite(target := out, index := used, value := value)` |
| `arrayWrite` | `LMX_Receivers.lmx:2431` | `FxKernel\arrayWrite(target := out, index := i, value := value)` |
| `arrayWrite` | `LMX_Receivers.lmx:2446` | `FxKernel\arrayWrite(target := out, index := i, value := value)` |
| `arrayWrite` | `LMX_Receivers.lmx:2488` | `FxKernel\arrayWrite(target := out, index := at, value := value)` |
| `arrayWrite` | `LMX_Receivers.lmx:2520` | `FxKernel\arrayWrite(target := out, index := written, value := value)` |
| `arrayWrite` | `LMX_Receivers.lmx:2641` | `FxKernel\arrayWrite(target := stage, index := i, value := ready)` |
| `arrayWrite` | `LMX_Receivers.lmx:2657` | `FxKernel\arrayWrite(target := target, index := i + shift, value := value)` |
| `arrayWrite` | `LMX_Receivers.lmx:2666` | `FxKernel\arrayWrite(target := target, index := destination, value := value)` |
| `arrayWrite` | `LMX_Receivers.lmx:2675` | `FxKernel\arrayWrite(target := target, index := begin + i, value := value)` |
| `arrayWrite` | `LMX_Receivers.lmx:2862` | `FxKernel\arrayWrite(target := result, index := used, value := item)` |
| `signature` | `LMX_Receivers.lmx:3284` | `a := FxKernel\signature(subject := outer)` |
| `signature` | `LMX_Receivers.lmx:3285` | `b := FxKernel\signature(subject := inner)` |
| `signature` | `LMX_Receivers.lmx:3320` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:3375` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:3385` | `equality :@ FxKernel\signature(subject := sameKey)` |
| `signature` | `LMX_Receivers.lmx:3407` | `info :@ FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:3439` | `info := FxKernel\signature(subject := activeState\operation)` |
| `signature` | `LMX_Receivers.lmx:3454` | `a := FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:3455` | `b := FxKernel\signature(subject := before)` |
| `signature` | `LMX_Receivers.lmx:3456` | `c := FxKernel\signature(subject := after)` |
| `signature` | `LMX_Receivers.lmx:3485` | `info := FxKernel\signature(subject := operation)` |
| `normalizeType` | `LMX_Receivers.lmx:3486` | `booleanType := FxKernel\normalizeType(token := FxBooleanToken[0])` |
| `signature` | `LMX_Receivers.lmx:3512` | `info := FxKernel\signature(subject := activeState\operation)` |
| `signature` | `LMX_Receivers.lmx:3529` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:3532` | `preInfo :@ FxKernel\signature(subject := pre)` |
| `signature` | `LMX_Receivers.lmx:3535` | `postInfo :@ FxKernel\signature(subject := post)` |
| `signature` | `LMX_Receivers.lmx:3594` | `a := FxKernel\signature(subject := candidate)` |
| `signature` | `LMX_Receivers.lmx:3595` | `b := FxKernel\signature(subject := test)` |
| `signature` | `LMX_Receivers.lmx:3645` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:3658` | `info :@ FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:3798` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:3799` | `handlerInfo := FxKernel\signature(subject := handler)` |
| `signature` | `LMX_Receivers.lmx:3845` | `info := FxKernel\signature(subject := activeState\operation)` |
| `signature` | `LMX_Receivers.lmx:3858` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `LMX_Receivers.lmx:3859` | `sinkInfo := FxKernel\signature(subject := sink)` |
| `signature` | `LMX_Receivers.lmx:3909` | `@: stage := (FxSeqRead\read(heldStages i))@, shape := FxKernel\signature(stage)` |
| `frameSlot` | `LMX_Receivers.lmx:3929` | `slot := FxKernel\frameSlot(heldFrame 0 1)` |
| `normalizeType` | `LMX_Receivers.lmx:3937` | `@: resultType := FxKernel\normalizeType(inputType), failures := (copy(()))` |
| `signature` | `LMX_Receivers.lmx:3942` | `shape := FxKernel\signature(operation)` |
| `normalizeType` | `LMX_Receivers.lmx:3949` | `input := FxKernel\normalizeType(inputType)` |
| `signature` | `LMX_Receivers.lmx:4015` | `shape :@ FxKernel\signature(operation)` |
| `signature` | `LMX_Receivers.lmx:4018` | `selected :@ FxKernel\signature(retryOn)` |
| `signature` | `LMX_Receivers.lmx:4023` | `delayShape :@ FxKernel\signature(delay)` |
| `normalizeType` | `LMX_Receivers.lmx:4122` | `integerType := FxKernel\normalizeType(FxAllOfTypeToken\integer[0])` |
| `signature` | `LMX_Receivers.lmx:4127` | `@: first := values[0]@, info := FxKernel\signature(first)` |
| `signature` | `LMX_Receivers.lmx:4132` | `shape :@ FxKernel\signature(selected)` |
| `signature` | `LMX_Receivers.lmx:4140` | `@: operation := values[i]@, info := FxKernel\signature(operation)` |
| `attemptAccepted` | `LMX_Receivers.lmx:4515` | `step :@ FxKernel\attemptAccepted(heldIteration)` |
| `attemptAccepted` | `LMX_Receivers.lmx:4520` | `result :@ FxKernel\attemptAccepted(heldBody)` |
| `acceptsRequirement` | `LMX_Receivers.lmx:4792` | `return: FxKernel\acceptsRequirement(candidate := value, requirement := Pattern)` |
| `signature` | `LMX_Receivers.lmx:5166` | `shape :@ FxKernel\signature(operation)` |
| `acceptsRequirement` | `LMX_Receivers.lmx:6005` | `if: FxKernel\acceptsRequirement(candidate := maximum, requirement := @RxUnbounded) = 0` |
| `arrayWrite` | `LMX_Receivers.lmx:6835` | `FxKernel\arrayWrite(target := out, index := at, value := ready)` |
| `arrayWrite` | `LMX_Receivers.lmx:6837` | `FxKernel\arrayWrite(target := out, index := at, value := FxSeqRead\read(items i))` |
| `frameSlot` | `LMX_Receivers.lmx:7630` | `depthSlot :@ FxKernel\frameSlot(heldFrame, depthIndex, demand := 0)` |
| `operandDepthContext` | `LMX_Receivers.lmx:7634` | `context :@ FxKernel\operandDepthContext(heldFrame args)` |
| `signature` | `LMX_Receivers.lmx:7644` | `source :@ FxKernel\signature(operation)` |
| `signatureData` | `LMX_Receivers.lmx:7655` | `output :@ FxKernel\signatureData((), source\resultType, ())` |
| `signature` | `LMX_Receivers.lmx:9956` | `mixedInfo := FxKernel\signature(subject := @(FxMixedTarget\evaluate))` |
| `signature` | `LMX_Receivers.lmx:10116` | `info := FxKernel\signature(subject := made)` |
| `signature` | `LMX_Receivers.lmx:10144` | `info := FxKernel\signature(subject := made)` |
| `signature` | `LMX_Receivers.lmx:10172` | `original :@ FxKernel\signature(subject := @(FxFnProcedureTarget\run))` |
| `signature` | `LMX_Receivers.lmx:10177` | `info := FxKernel\signature(subject := made)` |
| `signature` | `LMX_Receivers.lmx:10272` | `originalInfo := FxKernel\signature(subject := @(FxMixedTarget\evaluate))` |
| `signature` | `LMX_Receivers.lmx:10283` | `legacyInfo := FxKernel\signature(subject := FxLegacyMixedContract)` |
| `signature` | `LMX_Receivers.lmx:10284` | `tokenInfo := FxKernel\signature(subject := tokenContract)` |
| `signature` | `LMX_Receivers.lmx:10291` | `procedureInfo := FxKernel\signature(subject := @(FxProcedureTarget\run))` |
| `signature` | `LMX_Receivers.lmx:10302` | `nullaryInfo := FxKernel\signature(subject := @(FxNullaryTarget\value))` |
| `signature` | `examples/fn_and_assignment.lmx:50` | `info := FxKernel\signature(subject := made)` |
| `signature` | `examples/fn_and_assignment.lmx:78` | `info := FxKernel\signature(subject := made)` |
| `signature` | `examples/fn_and_assignment.lmx:106` | `original :@ FxKernel\signature(subject := @(FxFnProcedureTarget\run))` |
| `signature` | `examples/fn_and_assignment.lmx:111` | `info := FxKernel\signature(subject := made)` |
| `signature` | `examples/fn_equivalence.lmx:19` | `originalInfo := FxKernel\signature(subject := @(FxMixedTarget\evaluate))` |
| `signature` | `examples/fn_equivalence.lmx:30` | `legacyInfo := FxKernel\signature(subject := FxLegacyMixedContract)` |
| `signature` | `examples/fn_equivalence.lmx:31` | `tokenInfo := FxKernel\signature(subject := tokenContract)` |
| `signature` | `examples/fn_equivalence.lmx:38` | `procedureInfo := FxKernel\signature(subject := @(FxProcedureTarget\run))` |
| `signature` | `examples/fn_equivalence.lmx:49` | `nullaryInfo := FxKernel\signature(subject := @(FxNullaryTarget\value))` |
| `signature` | `examples/generic_callable_examples.lmx:100` | `mixedInfo := FxKernel\signature(subject := @(FxMixedTarget\evaluate))` |
| `signature` | `src/adapter_frames.lmx:38` | `@: info := FxKernel\signature(contract), out := (merge(@FxInputPolicy, ()))` |
| `signature` | `src/adapter_frames.lmx:60` | `info :@ FxKernel\signature(operation)` |
| `signature` | `src/adapter_frames.lmx:103` | `@: info := FxKernel\signature(operation), empty := (copy(()))` |
| `signature` | `src/adapter_frames.lmx:111` | `info :@ FxKernel\signature(operation)` |
| `frameSlot` | `src/adapter_frames.lmx:194` | `slot :@ FxKernel\frameSlot(frame, index, demand := 1)` |
| `enter` | `src/adapter_frames.lmx:202` | `return: FxKernel\enter(frame frame\failures)` |
| `prepare` | `src/adapter_frames.lmx:222` | `@: callFailures := failures, prepared := FxKernel\prepare(operation entries)` |
| `releaseCall` | `src/adapter_frames.lmx:224` | `FxKernel\releaseCall(prepared)` |
| `enter` | `src/adapter_frames.lmx:225` | `return: FxKernel\enter(prepared callFailures)` |
| `signature` | `src/adapter_frames.lmx:233` | `info := FxKernel\signature(operation)` |
| `frameSlot` | `src/adapter_frames.lmx:287` | `slot := FxKernel\frameSlot(frame, i, demand := 0)` |
| `arrayWrite` | `src/collections.lmx:90` | `FxKernel\arrayWrite(target := result, index := used, value := item)` |
| `signature` | `src/containers.lmx:121` | `shape :@ FxKernel\signature(subject := thunk)` |
| `attemptAccepted` | `src/coreComparisonExamples.lmx:29` | `step :@ FxKernel\attemptAccepted(heldIteration)` |
| `attemptAccepted` | `src/coreComparisonExamples.lmx:34` | `result :@ FxKernel\attemptAccepted(heldBody)` |
| `normalizeType` | `src/coreComparisonGroups.lmx:85` | `integerType := FxKernel\normalizeType(FxAllOfTypeToken\integer[0])` |
| `signature` | `src/coreComparisonGroups.lmx:90` | `@: first := values[0]@, info := FxKernel\signature(first)` |
| `signature` | `src/coreComparisonGroups.lmx:95` | `shape :@ FxKernel\signature(selected)` |
| `signature` | `src/coreComparisonGroups.lmx:103` | `@: operation := values[i]@, info := FxKernel\signature(operation)` |
| `signature` | `src/coreGenericOperations.lmx:42` | `@: stage := (FxSeqRead\read(heldStages i))@, shape := FxKernel\signature(stage)` |
| `frameSlot` | `src/coreGenericOperations.lmx:62` | `slot := FxKernel\frameSlot(heldFrame 0 1)` |
| `normalizeType` | `src/coreGenericOperations.lmx:70` | `@: resultType := FxKernel\normalizeType(inputType), failures := (copy(()))` |
| `signature` | `src/coreGenericOperations.lmx:75` | `shape := FxKernel\signature(operation)` |
| `normalizeType` | `src/coreGenericOperations.lmx:82` | `input := FxKernel\normalizeType(inputType)` |
| `signature` | `src/coreGenericOperations.lmx:148` | `shape :@ FxKernel\signature(operation)` |
| `signature` | `src/coreGenericOperations.lmx:151` | `selected :@ FxKernel\signature(retryOn)` |
| `signature` | `src/coreGenericOperations.lmx:156` | `delayShape :@ FxKernel\signature(delay)` |
| `arrayWrite` | `src/coreStandardFunctional.lmx:186` | `FxKernel\arrayWrite(target := out, index := at, value := ready)` |
| `arrayWrite` | `src/coreStandardFunctional.lmx:188` | `FxKernel\arrayWrite(target := out, index := at, value := FxSeqRead\read(items i))` |
| `frameSlot` | `src/coreStandardLisp.lmx:264` | `depthSlot :@ FxKernel\frameSlot(heldFrame, depthIndex, demand := 0)` |
| `operandDepthContext` | `src/coreStandardLisp.lmx:268` | `context :@ FxKernel\operandDepthContext(heldFrame args)` |
| `signature` | `src/coreStandardLisp.lmx:278` | `source :@ FxKernel\signature(operation)` |
| `signatureData` | `src/coreStandardLisp.lmx:289` | `output :@ FxKernel\signatureData((), source\resultType, ())` |
| `normalizeType` | `src/fn_operand.lmx:10` | `resultType :@ FxKernel\normalizeType(token := result)` |
| `normalizeType` | `src/fn_operand.lmx:15` | `inputTypes[i] := FxKernel\normalizeType(token := inputs[i])` |
| `signature` | `src/generic_combinators.lmx:26` | `a := FxKernel\signature(subject := outer)` |
| `signature` | `src/generic_combinators.lmx:27` | `b := FxKernel\signature(subject := inner)` |
| `signature` | `src/generic_combinators.lmx:62` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_combinators.lmx:117` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_combinators.lmx:127` | `equality :@ FxKernel\signature(subject := sameKey)` |
| `signature` | `src/generic_combinators.lmx:149` | `info :@ FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_combinators.lmx:181` | `info := FxKernel\signature(subject := activeState\operation)` |
| `signature` | `src/generic_combinators.lmx:196` | `a := FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_combinators.lmx:197` | `b := FxKernel\signature(subject := before)` |
| `signature` | `src/generic_combinators.lmx:198` | `c := FxKernel\signature(subject := after)` |
| `signature` | `src/generic_combinators.lmx:227` | `info := FxKernel\signature(subject := operation)` |
| `normalizeType` | `src/generic_combinators.lmx:228` | `booleanType := FxKernel\normalizeType(token := FxBooleanToken[0])` |
| `signature` | `src/generic_combinators.lmx:254` | `info := FxKernel\signature(subject := activeState\operation)` |
| `signature` | `src/generic_combinators.lmx:271` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_combinators.lmx:274` | `preInfo :@ FxKernel\signature(subject := pre)` |
| `signature` | `src/generic_combinators.lmx:277` | `postInfo :@ FxKernel\signature(subject := post)` |
| `signature` | `src/generic_combinators.lmx:336` | `a := FxKernel\signature(subject := candidate)` |
| `signature` | `src/generic_combinators.lmx:337` | `b := FxKernel\signature(subject := test)` |
| `signature` | `src/generic_functions.lmx:20` | `# Схема FxKernel\signature(subject): inputTypes, resultType, hasResult, names,` |
| `callable` | `src/generic_functions.lmx:23` | `# FxKernel\callable(contract; labels; bodyGraph; state; failures; policy) формирует` |
| `signatureData` | `src/generic_functions.lmx:161` | `data := FxKernel\signatureData(inputs := inputs, result := result, labels := labels)` |
| `signature` | `src/generic_functions.lmx:173` | `shape := FxKernel\signature(subject := contract)` |
| `callable` | `src/generic_functions.lmx:178` | `return: FxKernel\callable(contract shape\names bodyGraph state failures selectedPolicy)` |
| `normalizeType` | `src/generic_functions.lmx:195` | `inputType := FxKernel\normalizeType(typeToken)` |
| `normalizeType` | `src/generic_functions.lmx:196` | `noResult := FxKernel\normalizeType(void)` |
| `signatureData` | `src/generic_functions.lmx:197` | `inputs := FxKernel\signatureData(` |
| `normalizeType` | `src/generic_functions.lmx:205` | `resultType := FxKernel\normalizeType(FxTypeTokens\reference[0])` |
| `signature` | `src/generic_functions.lmx:213` | `shape :@ FxKernel\signature(constructor)` |
| `signatureData` | `src/generic_functions.lmx:217` | `outputs :@ FxKernel\signatureData((), resultType, ())` |
| `normalizeType` | `src/generic_functions.lmx:238` | `T :lmx FxKernel\normalizeType(token := requirement)` |
| `signature` | `src/generic_functions.lmx:265` | `@: target := operation, info := FxKernel\signature(subject := target)` |
| `normalizeType` | `src/generic_functions.lmx:317` | `ownResult := FxKernel\normalizeType(token := FxTypeTokens\reference[0])` |
| `signature` | `src/generic_functions.lmx:339` | `@: info := FxKernel\signature(subject := operation), emptyPrefix := ()` |
| `signature` | `src/generic_functions.lmx:347` | `info :@ FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_functions.lmx:377` | `stageInfo :@ FxKernel\signature(current)` |
| `frameSlot` | `src/generic_functions.lmx:389` | `supplied :@ FxKernel\frameSlot(activeFrame, i, demand := 0)` |
| `signature` | `src/generic_functions.lmx:413` | `info := FxKernel\signature(subject := contract)` |
| `signature` | `src/generic_runtime.lmx:54` | `info :@ FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_runtime.lmx:82` | `info := FxKernel\signature(subject := contract)` |
| `signature` | `src/generic_runtime.lmx:95` | `engineInfo := FxKernel\signature(subject := engine)` |
| `signature` | `src/generic_runtime.lmx:112` | `info :@ FxKernel\signature(subject := operation)` |
| `attempt` | `src/generic_runtime.lmx:113` | `return: FxKernel\attempt(operation args info\throws)` |
| `acceptsRequirement` | `src/generic_runtime.lmx:157` | `firstArray :int FxKernel\acceptsRequirement(` |
| `acceptsRequirement` | `src/generic_runtime.lmx:161` | `secondArray :int FxKernel\acceptsRequirement(` |
| `signature` | `src/generic_runtime.lmx:177` | `shape :@ FxKernel\signature(operation)` |
| `normalizeType` | `src/generic_runtime.lmx:182` | `integerType :@ FxKernel\normalizeType(` |
| `signature` | `src/generic_wrappers.lmx:42` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_wrappers.lmx:55` | `info :@ FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_wrappers.lmx:195` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_wrappers.lmx:196` | `handlerInfo := FxKernel\signature(subject := handler)` |
| `signature` | `src/generic_wrappers.lmx:242` | `info := FxKernel\signature(subject := activeState\operation)` |
| `signature` | `src/generic_wrappers.lmx:255` | `info := FxKernel\signature(subject := operation)` |
| `signature` | `src/generic_wrappers.lmx:256` | `sinkInfo := FxKernel\signature(subject := sink)` |
| `signature` | `src/reflection_bridges.lmx:10` | `info :@ FxKernel\signature(subject := operation)` |
| `fieldNames` | `src/reflection_bridges.lmx:22` | `return: FxKernel\fieldNames(source := source)` |
| `renameFields` | `src/reflection_bridges.lmx:47` | `FxKernel\renameFields(target := result, indices := indices, labels := labels)` |
| `acceptsRequirement` | `src/regex/combinators.lmx:173` | `if: FxKernel\acceptsRequirement(candidate := maximum, requirement := @RxUnbounded) = 0` |
| `signature` | `src/regex/source.lmx:182` | `shape :@ FxKernel\signature(operation)` |
| `acceptsRequirement` | `src/regex/support.lmx:168` | `return: FxKernel\acceptsRequirement(candidate := value, requirement := Pattern)` |
| `arrayWrite` | `src/sequences.lmx:56` | `FxKernel\arrayWrite(target := out, index := i, value := value)` |
| `arrayWrite` | `src/sequences.lmx:71` | `FxKernel\arrayWrite(target := out, index := i, value := value)` |
| `arrayWrite` | `src/sequences.lmx:113` | `FxKernel\arrayWrite(target := out, index := at, value := value)` |
| `arrayWrite` | `src/sequences.lmx:145` | `FxKernel\arrayWrite(target := out, index := written, value := value)` |
| `arrayInfo` | `src/sequences_core.lmx:18` | `return: FxKernel\arrayInfo(source := source)` |
| `arrayRead` | `src/sequences_core.lmx:26` | `return: FxKernel\arrayRead(source := source, index := index)` |
| `arrayAdmit` | `src/sequences_core.lmx:87` | `return: FxKernel\arrayAdmit(target := target, value := value)` |
| `arrayWrite` | `src/sequences_core.lmx:96` | `FxKernel\arrayWrite(target := target, index := index, value := ready)` |
| `arrayWrite` | `src/sequences_core.lmx:108` | `FxKernel\arrayWrite(target := target, index := oldSize, value := ready)` |
| `arrayWrite` | `src/sequences_mutation.lmx:32` | `FxKernel\arrayWrite(target := stage, index := i, value := ready)` |
| `arrayWrite` | `src/sequences_mutation.lmx:48` | `FxKernel\arrayWrite(target := target, index := i + shift, value := value)` |
| `arrayWrite` | `src/sequences_mutation.lmx:57` | `FxKernel\arrayWrite(target := target, index := destination, value := value)` |
| `arrayWrite` | `src/sequences_mutation.lmx:66` | `FxKernel\arrayWrite(target := target, index := begin + i, value := value)` |
| `arrayWrite` | `src/sequences_selection.lmx:38` | `FxKernel\arrayWrite(target := out, index := i, value := value)` |
| `arrayWrite` | `src/sequences_selection.lmx:72` | `FxKernel\arrayWrite(target := out, index := used, value := value)` |

</details>

## 2. Шаг через голый `@` (52 строки таблицы)

Виды проверены по исходнику методов из колонки «in». «Голое место» — имя, объявленное `name :@` или присвоенное результатом вызова (`name := F\m(…)`), как в `FxApply\apply`: `outcome :@ FxTry\attempt(…)`. Шаг — первый шаг через такое место в теле метода. Строки взяты из `NAMES-225.tsv` (колонка «слова»).

**Итоги по видам** (число имён = число строк таблицы):

| вид | имён | пример (метод, файл:строка) |
|---|---:|---|
| шаг к полю `p\f` | 51 | `FxApply\apply` — `src/generic_runtime.lmx:65` |
| вызов через поле `p\f(…)` | 0 | — |
| `p@` как Array | 0 | — |
| другое: цепочка `p\f\g` | 0 (внутри field-шагов есть цепочки) | — |
| другое: индекс, затем поле `p[i]\f` | 1 | `RxCaptureValues\captureValues` — `src/regex/operations.lmx:255` `span := spans[i]`, `:256` `span\prepared` |

Итог по видам: шаг к полю — 51, вызов через поле — 0, `p@` как Array — 0, индекс-шаг — 1 (`captureValues`). Цепочки `p\f\g` в списке ниже: `RxFindNext\step` (строка 77 `heldState\source\units`) и остальные field-шаги в тех же методах.

| имя | путь | метод («in») | исходник метода | первый шаг через голое место (файл:строка) | вид | шагов в методе |
|---|---|---|---|---|---|---:|
| `apply` | `FxApply\apply` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `bind` | `FxBind\bind` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `select` | `RxSelect\select` | `FxSeqSelection\copySelected` | `src/sequences_selection.lmx:30` | `src/sequences_selection.lmx:34` — `info\arrayType` | field-step p\f | 1 |
| `project` | `RxProject\project` | `FxSeqSelection\copySelected` | `src/sequences_selection.lmx:30` | `src/sequences_selection.lmx:34` — `info\arrayType` | field-step p\f | 1 |
| `force` | `FxForce\force` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `repeat` | `FxRepeat\repeat` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `runUntil` | `FxUntil\runUntil` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `overload` | `FxOverload\overload` | `FxSeqSlice\slice` | `src/sequences.lmx:47` | `src/sequences.lmx:52` — `info\arrayType` | field-step p\f | 1 |
| `trampoline` | `FxTrampoline\trampoline` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `slice` | `FxSeqSlice\slice` | `FxSeqSlice\slice` | `src/sequences.lmx:47` | `src/sequences.lmx:52` — `info\arrayType` | field-step p\f | 1 |
| `reverse` | `FxSeqReverse\reverse` | `FxSeqReverse\reverse` | `src/sequences.lmx:63` | `src/sequences.lmx:67` — `info\arrayType` | field-step p\f | 1 |
| `replaceRange` | `FxSeqReplaceRange\replaceRange` | `FxSeqReplaceRange\replaceRange` | `src/sequences_mutation.lmx:12` | `src/sequences_mutation.lmx:21` — `info\maxLength` | field-step p\f | 2 |
| `splice` | `FxSeqSplice\splice` | `FxSeqSlice\slice` | `src/sequences.lmx:47` | `src/sequences.lmx:52` — `info\arrayType` | field-step p\f | 1 |
| `insert` | `FxSeqInsert\insert` | `FxSeqReplaceRange\replaceRange` | `src/sequences_mutation.lmx:12` | `src/sequences_mutation.lmx:21` — `info\maxLength` | field-step p\f | 2 |
| `deleteAt` | `FxSeqDeleteAt\deleteAt` | `FxSeqReplaceRange\replaceRange` | `src/sequences_mutation.lmx:12` | `src/sequences_mutation.lmx:21` — `info\maxLength` | field-step p\f | 2 |
| `find` | `RxFind\find` | `RxFindNext\step` | `src/regex/operations.lmx:73` | `src/regex/operations.lmx:75` — `heldState\finished` | field-step p\f | 22 |
| `contains` | `RxContains\contains` | `RxContains\contains` | `src/regex/operations.lmx:141` | `src/regex/operations.lmx:144` — `found\present` | field-step p\f | 1 |
| `hasPrefix` | `RxHasPrefix\hasPrefix` | `RxHasPrefix\hasPrefix` | `src/regex/operations.lmx:149` | `src/regex/operations.lmx:152` — `found\present` | field-step p\f | 1 |
| `hasSuffix` | `RxHasSuffix\hasSuffix` | `RxHasSuffix\hasSuffix` | `src/regex/operations.lmx:157` | `src/regex/operations.lmx:162` — `prepared\units` | field-step p\f | 2 |
| `matches` | `RxMatches\matches` | `RxMatches\matches` | `src/regex/operations.lmx:177` | `src/regex/operations.lmx:180` — `found\present` | field-step p\f | 1 |
| `captureSpans` | `RxCaptureSpans\captureSpans` | `RxCaptureSpans\captureSpans` | `src/regex/operations.lmx:199` | `src/regex/operations.lmx:204` — `cursor\name` | field-step p\f | 6 |
| `lastCapture` | `RxLastCapture\lastCapture` | `RxLastCapture\lastCapture` | `src/regex/operations.lmx:221` | `src/regex/operations.lmx:224` — `latest\present` | field-step p\f | 4 |
| `captureValue` | `RxCaptureValue\captureValue` | `RxCaptureValue\captureValue` | `src/regex/operations.lmx:233` | `src/regex/operations.lmx:236` — `latest\present` | field-step p\f | 2 |
| `captureValues` | `RxCaptureValues\captureValues` | `RxCaptureValues\captureValues` | `src/regex/operations.lmx:247` | `src/regex/operations.lmx:255` — `span := spans[i] ; span\prepared (256)` | other (index then field) | 1 |
| `replaceFirst` | `RxReplaceFirst\replaceFirst` | `RxReplaceFirst\replaceFirst` | `src/regex/operations.lmx:265` | `src/regex/operations.lmx:273` — `selected\present` | field-step p\f | 4 |
| `replace` | `RxReplace\replace` | `RxFindNext\step` | `src/regex/operations.lmx:73` | `src/regex/operations.lmx:75` — `heldState\finished` | field-step p\f | 22 |
| `split` | `RxSplit\split` | `RxSplit\split` | `src/regex/operations.lmx:313` | `src/regex/operations.lmx:322` — `selected\present` | field-step p\f | 3 |
| `sort` | `FxSort\sort` | `FxSort\sort` | `src/corePerlExamples.lmx:14` | `src/corePerlExamples.lmx:21` — `info\arrayType` | field-step p\f | 1 |
| `take` | `FxStdCut\take` | `FxSeqSlice\slice` | `src/sequences.lmx:47` | `src/sequences.lmx:52` — `info\arrayType` | field-step p\f | 1 |
| `drop` | `FxStdCut\drop` | `FxSeqSlice\slice` | `src/sequences.lmx:47` | `src/sequences.lmx:52` — `info\arrayType` | field-step p\f | 1 |
| `splitAt` | `FxStdCut\splitAt` | `FxSeqSlice\slice` | `src/sequences.lmx:47` | `src/sequences.lmx:52` — `info\arrayType` | field-step p\f | 1 |
| `takeWhile` | `FxStdPrefix\takeWhile` | `FxSeqSlice\slice` | `src/sequences.lmx:47` | `src/sequences.lmx:52` — `info\arrayType` | field-step p\f | 1 |
| `dropWhile` | `FxStdPrefix\dropWhile` | `FxSeqSlice\slice` | `src/sequences.lmx:47` | `src/sequences.lmx:52` — `info\arrayType` | field-step p\f | 1 |
| `partition` | `FxStdPartition\partition` | `FxSeqPush\append` | `src/sequences_core.lmx:101` | `src/sequences_core.lmx:106` — `info\maxLength` | field-step p\f | 1 |
| `intersperse` | `FxStdIntersperse\intersperse` | `FxStdIntersperse\intersperse` | `src/coreStandardFunctional.lmx:171` | `src/coreStandardFunctional.lmx:175` — `info\arrayType` | field-step p\f | 2 |
| `foldr` | `FxStdRightFold\foldr` | `FxSeqReverse\reverse` | `src/sequences.lmx:63` | `src/sequences.lmx:67` — `info\arrayType` | field-step p\f | 1 |
| `scanr` | `FxStdRightFold\scanr` | `FxSeqReverse\reverse` | `src/sequences.lmx:63` | `src/sequences.lmx:67` — `info\arrayType` | field-step p\f | 1 |
| `adjoin` | `FxStdAdjoin\adjoin` | `FxSeqSlice\slice` | `src/sequences.lmx:47` | `src/sequences.lmx:52` — `info\arrayType` | field-step p\f | 1 |
| `mapOption` | `FxMapOption\mapOption` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `filterOption` | `FxFilterOption\filterOption` | `FxFilterOption\filterOption` | `src/coreStandardObjects.lmx:22` | `src/coreStandardObjects.lmx:25` — `heldInput\present` | field-step p\f | 2 |
| `orElseGet` | `FxOrElseGet\orElseGet` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `orElseOption` | `FxOrElseOption\orElseOption` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `foldOption` | `FxFoldOption\foldOption` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `mapResult` | `FxMapResult\mapResult` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `mapErr` | `FxMapErr\mapErr` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `orElseResult` | `FxOrElseResult\orElseResult` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `foldResult` | `FxFoldResult\foldResult` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `tap` | `FxTap\tap` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |
| `setProperty` | `FxSetProperty\setProperty` | `FxSeqReplaceRange\replaceRange` | `src/sequences_mutation.lmx:12` | `src/sequences_mutation.lmx:21` — `info\maxLength` | field-step p\f | 2 |
| `removeProperty` | `FxRemoveProperty\removeProperty` | `FxSeqReplaceRange\replaceRange` | `src/sequences_mutation.lmx:12` | `src/sequences_mutation.lmx:21` — `info\maxLength` | field-step p\f | 2 |
| `compare` | `FxCompare\compare` | `FxCompare\compare` | `src/coreStandardText.lmx:83` | `src/coreStandardText.lmx:89` — `a\elementType` | field-step p\f | 2 |
| `retry` | `FxRetryValue\retry` | `FxApply\apply` | `src/generic_runtime.lmx:62` | `src/generic_runtime.lmx:65` — `outcome\ok` | field-step p\f | 2 |

Замечание: 16 строк приходятся на один метод `FxApply\apply` (`src/generic_runtime.lmx:62`); у них один и тот же первый шаг `outcome\ok` (`src/generic_runtime.lmx:65`). Различаются только имена, которые он обслуживает.

## Ограничения

- Виды подобраны эвристикой по тексту, компилятор не запускался. Если диагностика указывает на другой шаг того же метода, колонка «первый шаг» может не совпасть с ней.
- Голые места, которые не объявлены `:@` и не присвоены вызовом (например, элементы из цикла), не учтены; поэтому строка `captureValues` записана вручную.
- Ничего не коммитил, по просьбе не делился через `k3_share`.


## 3. Формы

Поиск в `docs/spec` (`.md`). Книги (`book-main`) в этой копии репозитория нет; в `html/textbook` формы `sys.*`, `satisfies`, `catch:`, `retry`, `types(` не встречаются, `length(` и `merge(` — есть (2 и 4 файла). Цитаты — на языке файла; одна на форму. Числа строк проверены по файлам в этом снимке.

| форма | файл:строка | цитата-образец |
|---|---|---|
| `length(a)` | `docs/spec/LMX_semantics.en.md:278`; образец вызова с Array: `:2899` | `length(S)` counts everything retained immediately in S … as a field does. / `[][length(row)]int` uses a call. |
| чтение `a[i]` | `docs/spec/LMX_semantics.en.md:401` | Indexing `a[i]` selects an array element; successive LMX transitions may traverse ragged nested arrays and named fields. |
| запись `a[i] := v` | `docs/spec/L1_spec_en.md:453` (`a[i] := value` → `a[i] = value`); L2: `docs/spec/LMX_semantics.en.md:1009` (`type[n] := value`) | `a[i] := value` \| `a[i] = value` |
| запись `struct[5] := @x` | `docs/spec/LMX_semantics.en.md:440` | The assignment `struct[5] := @newField` replaces a reference in an existing slot. |
| `+=` (и прочие составные) | `docs/spec/LMX_semantics.en.md:1422` | `a += b` has the same result as `a := (a + b)`. |
| `type(x)` | `docs/spec/LMX_semantics.en.md:301`; примеры `:306`, `:308` | `type(var)` returns the `lmx` reference from the type field of the `{type value}` record. |
| `types(...)` | `docs/spec/CORE_FUNCTIONS.md:52` (строка таблицы; реализация `src/reflection.lmx`) | `types(source)` \| Field types in physical order as `[]lmx` |
| `sys.name` | `docs/spec/LMX_semantics.en.md:1299` (раздел), текст в `:1301` | `sys.name(identificator)` consumes one written identifier and returns every byte of its token as an ordinary variable-length LMX `[]char`. |
| `sys.descriptor` | `docs/spec/LMX_semantics.en.md:291`; упоминание в таблице `:228` | `sys.descriptor(S)` and `sys.descriptor: S`, with S supplied as an ordinary Array/Structure value, select that value. |
| `sys.indexof` | `docs/spec/LMX_semantics.en.md:242`; таблица `:228` | `sys.indexof(field parent)` returns the physical index of the unique occurrence of `field` among … |
| `sys.changeParent` | `docs/spec/LMX_semantics.en.md:258` | `sys.changeParent(@Struct, @Parent)` stores `Parent` into the `parent` header field of the Structure `Struct`. |
| прочие `sys.*` про графы | `docs/spec/LMX_semantics.en.md:228` (таблица «Read and change structure»), `:231` («Work with expressions») | `sys.storage`, `sys.descriptor`, `type`, `sys.indexof`, `sys.changeParent`; detailed below. |
| `satisfies` | `docs/spec/LMX_semantics.en.md:178`, `:183` | Existing conversion-table and `satisfies` contracts determine admission; … `satisfies` checks the address against the receiving … |
| `catch:` | `docs/spec/LMX_semantics.en.md:2755`; примеры `:1955`, `:2789` | `catch` is an ordinary data Structure for its named CODE children. |
| `throws:` | `docs/spec/LMX_semantics.en.md:2728`; `:1965` | A finite failure list may be written once and reused with `throws: copy(@SharedFailures)`. |
| повтор `retry` | `docs/spec/LMX_semantics.en.md:2671`, таблица `:2665` | Without a label, `break`, `continue` and `redo` select the nearest active loop, while `retry` selects the nearest active `retryable` block. |
| чтение графа метода как Structure (входы и `return:` в графе) | `docs/spec/LMX_semantics.en.md:142`; `:133`; `:499` | Modifiers, calls and the remaining parts of expressions, including those inside `[]`, stay in the graph. |
| `merge` | `docs/spec/LMX_semantics.en.md:3155` (правило «at least two»); пример `:3210` | `copy` accepts one structural source, `merge` accepts at least two … `merge(@Model @Values)`. |
| присваивание имён полям (переименование) | `docs/spec/LMX_semantics.en.md:440` (имя читается из нового адреса); `:1394` (правка графа через `[]@`); `:545` (`S\x := value`) | The name is read from the new value address, and the target keeps its `parent`. |

Счётчики вхождений в `docs/spec/*.md` (по файлам, `grep -F`): `length(` 162 файла; `merge(` 101; `satisfies` 63; `retry` 57; `catch:` 25; `sys.indexof` 15; `sys.descriptor` 29; `sys.name` 19; `types(` 5.
