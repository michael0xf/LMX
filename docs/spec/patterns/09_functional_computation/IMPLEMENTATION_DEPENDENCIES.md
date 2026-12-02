# Полная стоимость общих зависимостей функциональных примеров
Клиенты082–085 имеют две стилевые записи. Каждая общая реализация091/092/098/099 сохраняет одно точное LMX-тело. Здесь подсчитаны полные транзитивные определения ядра; объявления и Throws не исключаются.
| ID | Основное тело | Общие зависимости | Полная сумма компонента |
| --- | ---: | ---: | ---: |
| 091 | 421 | 8621 | 9042 |
| 092 | 574 | 8007 | 8581 |
| 098 | 404 | 3848 | 4252 |
| 099 | 482 | 15250 | 15732 |
| 085 | 1475 | 14748 | 16223 |

Все уникальные необходимые определения: **19441** символов / **996** непустых строк. Между компонентами зависимости пересекаются: их нельзя повторно суммировать как разные реализации.

## Публичная публикация

- [src/public.lmx](../LMX_Fn_Receivers/src/public.lmx): 6244 символов. Общая таблица экспортов считается один раз.

## Реальная граница ядра

[KERNEL_REQUIREMENTS](../LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md) и [контракты](../LMX_Fn_Receivers/src/kernel_contracts.lmx) описывают отражение сигнатур, построение обычного DATA/CODE, подготовку вызова и выбранных мест без eager capture, lifetime результата и передачу failures. Native реализация этих мостов не объявляется работающей или бесплатной.
Структуры используются непосредственно как последовательности ссылок на фактические типизированные записи. Плотный Array<T> читается через настоящий typed access и не переинтерпретируется как массив указателей. Служебные int для индексов/длин/флагов не ограничивают тип полезных данных.
В099 все реализации поддерживают произвольный типизированный префикс, включая пустой/полный и void/Unit. Haskell использует Args/Callable, Scala — Tuple/Callable. LMX дополнительно сохраняет DATA/defaults и действующий binding-контекст; полная эквивалентность разных систем типов не заявляется.
Функциональный клиент085 использует curry. [Его дополнительные тела](CURRY_ADAPTER_VARIANT.md) и зависимости явно подсчитаны один раз; процедурный клиент полностью показывает собственное окружение.

## Точные источники

### 091
- `FxAppend` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 141 символов / 8 строк.
- `FxApply` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 184 символов / 10 строк.
- `FxBind` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 208 символов / 12 строк.
- `FxBindChain` — [src/monadic_forms.lmx](../LMX_Fn_Receivers/src/monadic_forms.lmx), 285 символов / 18 строк.
- `FxBindOperandTail` — [src/monadic_forms.lmx](../LMX_Fn_Receivers/src/monadic_forms.lmx), 83 символов / 5 строк.
- `FxBuild` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 357 символов / 15 строк.
- `FxCaptureFailures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 122 символов / 7 строк.
- `FxCaptureOne` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 178 символов / 8 строк.
- `FxConcat` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 142 символов / 8 строк.
- `FxDecimal` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 129 символов / 8 строк.
- `FxFailures` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 170 символов / 8 строк.
- `FxFormat` — [src/coreStandardText.lmx](../LMX_Fn_Receivers/src/coreStandardText.lmx), 570 символов / 29 строк.
- `FxIndices` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 200 символов / 15 строк.
- `FxLabels` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 233 символов / 14 строк.
- `FxMaybe` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 28 символов / 3 строк.
- `FxMaybeActive` — [src/monadic_forms.lmx](../LMX_Fn_Receivers/src/monadic_forms.lmx), 79 символов / 6 строк.
- `FxMaybeBindOperand` — [src/monadic_forms.lmx](../LMX_Fn_Receivers/src/monadic_forms.lmx), 167 символов / 8 строк.
- `FxNone` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 57 символов / 4 строк.
- `FxOne` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 81 символов / 8 строк.
- `FxOwnPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 478 символов / 16 строк.
- `FxRecordAdapter` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 957 символов / 34 строк.
- `FxRecordAdapterState` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 63 символов / 3 строк.
- `FxRecordConstructor` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 39 символов / 1 строк.
- `FxRecordOperands` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 106 символов / 8 строк.
- `FxSeqAllocate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 262 символов / 15 строк.
- `FxSeqConcat` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 919 символов / 47 строк.
- `FxSeqInfo` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 115 символов / 7 строк.
- `FxSeqRead` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 160 символов / 8 строк.
- `FxSeqReverse` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 304 символов / 15 строк.
- `FxSeqSize` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 198 символов / 13 строк.
- `FxSome` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 128 символов / 9 строк.
- `FxThrows` — [src/failures.lmx](../LMX_Fn_Receivers/src/failures.lmx), 1706 символов / 147 строк.
- `FxTry` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 163 символов / 8 строк.
- `FxTypeTokens` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 30 символов / 3 строк.
Внешние границы и имена failures: `FxArity`, `FxCallFailure`, `FxIndex`, `FxKernel`, `FxKernelFailure`, `FxLazyCycle`, `FxRecordArity`, `FxShape`, `FxTypeToken`.
### 092
- `FxAppend` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 141 символов / 8 строк.
- `FxApply` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 184 символов / 10 строк.
- `FxBounce` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 33 символов / 4 строк.
- `FxBuild` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 357 символов / 15 строк.
- `FxCaptureFailures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 122 символов / 7 строк.
- `FxCaptureOne` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 178 символов / 8 строк.
- `FxConcat` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 142 символов / 8 строк.
- `FxDecimal` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 129 символов / 8 строк.
- `FxDone` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 131 символов / 9 строк.
- `FxFailures` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 170 символов / 8 строк.
- `FxFormat` — [src/coreStandardText.lmx](../LMX_Fn_Receivers/src/coreStandardText.lmx), 570 символов / 29 строк.
- `FxIndices` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 200 символов / 15 строк.
- `FxLabels` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 233 символов / 14 строк.
- `FxMore` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 220 символов / 11 строк.
- `FxOne` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 81 символов / 8 строк.
- `FxOwnPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 478 символов / 16 строк.
- `FxRecordAdapter` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 957 символов / 34 строк.
- `FxRecordAdapterState` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 63 символов / 3 строк.
- `FxRecordConstructor` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 39 символов / 1 строк.
- `FxRecordOperands` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 106 символов / 8 строк.
- `FxSeqAllocate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 262 символов / 15 строк.
- `FxSeqConcat` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 919 символов / 47 строк.
- `FxSeqInfo` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 115 символов / 7 строк.
- `FxSeqRead` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 160 символов / 8 строк.
- `FxSeqReverse` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 304 символов / 15 строк.
- `FxSeqSize` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 198 символов / 13 строк.
- `FxThrows` — [src/failures.lmx](../LMX_Fn_Receivers/src/failures.lmx), 1706 символов / 147 строк.
- `FxTrampoline` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 190 символов / 10 строк.
- `FxTry` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 163 символов / 8 строк.
- `FxTypeTokens` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 30 символов / 3 строк.
Внешние границы и имена failures: `FxArity`, `FxCallFailure`, `FxIndex`, `FxKernel`, `FxKernelFailure`, `FxLazyCycle`, `FxRecordArity`, `FxShape`, `FxTypeToken`.
### 098
- `FxAppend` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 141 символов / 8 строк.
- `FxApply` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 184 символов / 10 строк.
- `FxAround` — [src/generic_wrappers.lmx](../LMX_Fn_Receivers/src/generic_wrappers.lmx), 404 символов / 18 строк.
- `FxSeqAllocate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 262 символов / 15 строк.
- `FxSeqConcat` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 919 символов / 47 строк.
- `FxSeqInfo` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 115 символов / 7 строк.
- `FxSeqRead` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 160 символов / 8 строк.
- `FxSeqSize` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 198 символов / 13 строк.
- `FxThrows` — [src/failures.lmx](../LMX_Fn_Receivers/src/failures.lmx), 1706 символов / 147 строк.
- `FxTry` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 163 символов / 8 строк.
Внешние границы и имена failures: `FxArity`, `FxCallFailure`, `FxIndex`, `FxKernel`, `FxKernelFailure`, `FxLazyCycle`, `FxRecordArity`, `FxShape`, `FxTypeToken`.
### 099
- `FxAppend` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 141 символов / 8 строк.
- `FxApply` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 184 символов / 10 строк.
- `FxBooleanToken` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 24 символов / 2 строк.
- `FxBuild` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 357 символов / 15 строк.
- `FxCaptureFailures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 122 символов / 7 строк.
- `FxCaptureOne` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 178 символов / 8 строк.
- `FxCapturePrefix` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 377 символов / 17 строк.
- `FxConcat` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 142 символов / 8 строк.
- `FxDecimal` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 129 символов / 8 строк.
- `FxEqualFields` — [src/coreComparisonGroups.lmx](../LMX_Fn_Receivers/src/coreComparisonGroups.lmx), 286 символов / 18 строк.
- `FxEqualityTypes` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 30 символов / 3 строк.
- `FxFailureFilter` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 259 символов / 17 строк.
- `FxFailures` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 170 символов / 8 строк.
- `FxFormat` — [src/coreStandardText.lmx](../LMX_Fn_Receivers/src/coreStandardText.lmx), 570 символов / 29 строк.
- `FxForwardEngine` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 101 символов / 7 строк.
- `FxFrameApply` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 162 символов / 9 строк.
- `FxFrameAttempt` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 110 символов / 6 строк.
- `FxFullPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 216 символов / 8 строк.
- `FxIndices` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 200 символов / 15 строк.
- `FxLabels` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 233 символов / 14 строк.
- `FxOne` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 81 символов / 8 строк.
- `FxOwnPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 478 символов / 16 строк.
- `FxPartial` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 482 символов / 17 строк.
- `FxPredicate` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 377 символов / 11 строк.
- `FxPredicateEngine` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 168 символов / 9 строк.
- `FxPrefixPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 283 символов / 12 строк.
- `FxRecordAdapter` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 957 символов / 34 строк.
- `FxRecordConstructor` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 39 символов / 1 строк.
- `FxRecordOperands` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 106 символов / 8 строк.
- `FxSeqAllocate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 262 символов / 15 строк.
- `FxSeqBounds` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 220 символов / 12 строк.
- `FxSeqConcat` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 919 символов / 47 строк.
- `FxSeqInfo` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 115 символов / 7 строк.
- `FxSeqPredicate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 169 символов / 11 строк.
- `FxSeqRead` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 160 символов / 8 строк.
- `FxSeqReverse` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 304 символов / 15 строк.
- `FxSeqSize` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 198 символов / 13 строк.
- `FxSeqSlice` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 343 символов / 17 строк.
- `FxSequenceDifference` — [src/coreStandardLisp.lmx](../LMX_Fn_Receivers/src/coreStandardLisp.lmx), 790 символов / 37 строк.
- `FxSignatures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 211 символов / 10 строк.
- `FxSlice` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 251 символов / 12 строк.
- `FxSourcePolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 1089 символов / 46 строк.
- `FxStageFailures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 300 символов / 11 строк.
- `FxThrows` — [src/failures.lmx](../LMX_Fn_Receivers/src/failures.lmx), 1706 символов / 147 строк.
- `FxTry` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 163 символов / 8 строк.
- `FxTwo` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 103 символов / 10 строк.
- `FxTypeTokens` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 30 символов / 3 строк.
- `FxValueSame` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 497 символов / 23 строк.
- `FxWrap` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 940 символов / 27 строк.
Внешние границы и имена failures: `FxArity`, `FxCallFailure`, `FxIndex`, `FxKernel`, `FxKernelFailure`, `FxLazyCycle`, `FxRecordArity`, `FxShape`, `FxTypeToken`.
### 085
- `FxAppend` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 141 символов / 8 строк.
- `FxApply` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 184 символов / 10 строк.
- `FxBooleanToken` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 24 символов / 2 строк.
- `FxBuild` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 357 символов / 15 строк.
- `FxCaptureFailures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 122 символов / 7 строк.
- `FxCaptureOne` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 178 символов / 8 строк.
- `FxConcat` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 142 символов / 8 строк.
- `FxCurryState` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 53 символов / 5 строк.
- `FxDecimal` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 129 символов / 8 строк.
- `FxEqualFields` — [src/coreComparisonGroups.lmx](../LMX_Fn_Receivers/src/coreComparisonGroups.lmx), 286 символов / 18 строк.
- `FxEqualityTypes` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 30 символов / 3 строк.
- `FxFailureFilter` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 259 символов / 17 строк.
- `FxFailures` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 170 символов / 8 строк.
- `FxFormat` — [src/coreStandardText.lmx](../LMX_Fn_Receivers/src/coreStandardText.lmx), 570 символов / 29 строк.
- `FxForwardEngine` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 101 символов / 7 строк.
- `FxFrameApply` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 162 символов / 9 строк.
- `FxFrameAttempt` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 110 символов / 6 строк.
- `FxFrameRead` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 158 символов / 8 строк.
- `FxFullPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 216 символов / 8 строк.
- `FxIndices` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 200 символов / 15 строк.
- `FxLabels` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 233 символов / 14 строк.
- `FxLambda` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 163 символов / 7 строк.
- `FxLambdaMiddleEngine` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 408 символов / 13 строк.
- `FxLambdaStages` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 851 символов / 31 строк.
- `FxOne` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 81 символов / 8 строк.
- `FxOwnPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 478 символов / 16 строк.
- `FxPredicate` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 377 символов / 11 строк.
- `FxPredicateEngine` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 168 символов / 9 строк.
- `FxRecordAdapter` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 957 символов / 34 строк.
- `FxRecordConstructor` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 39 символов / 1 строк.
- `FxRecordOperands` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 106 символов / 8 строк.
- `FxSeqAllocate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 262 символов / 15 строк.
- `FxSeqBounds` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 220 символов / 12 строк.
- `FxSeqConcat` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 919 символов / 47 строк.
- `FxSeqInfo` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 115 символов / 7 строк.
- `FxSeqPredicate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 169 символов / 11 строк.
- `FxSeqRead` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 160 символов / 8 строк.
- `FxSeqReverse` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 304 символов / 15 строк.
- `FxSeqSize` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 198 символов / 13 строк.
- `FxSeqSlice` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 343 символов / 17 строк.
- `FxSequenceDifference` — [src/coreStandardLisp.lmx](../LMX_Fn_Receivers/src/coreStandardLisp.lmx), 790 символов / 37 строк.
- `FxSignatures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 211 символов / 10 строк.
- `FxSlice` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 251 символов / 12 строк.
- `FxSourcePolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 1089 символов / 46 строк.
- `FxStageFailures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 300 символов / 11 строк.
- `FxThrows` — [src/failures.lmx](../LMX_Fn_Receivers/src/failures.lmx), 1706 символов / 147 строк.
- `FxTry` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 163 символов / 8 строк.
- `FxTwo` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 103 символов / 10 строк.
- `FxTypeTokens` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 30 символов / 3 строк.
- `FxValueSame` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 497 символов / 23 строк.
- `FxWrap` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 940 символов / 27 строк.
Внешние границы и имена failures: `FxArity`, `FxCallFailure`, `FxIndex`, `FxKernel`, `FxKernelFailure`, `FxLazyCycle`, `FxRecordArity`, `FxShape`, `FxTypeToken`.

## Воспроизведение

`python3 tools/sync_receiver_bodies.py` извлекает точные тела; `select_shortest.py` сохраняет обе клиентские формы, `regenerate_publication.py` обновляет публикацию. [Машинный реестр](implementation_dependencies.json). LMX runtime: NOT_RUN.
