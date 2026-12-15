# Полная стоимость общих зависимостей функциональных примеров
Клиенты082–085 имеют две стилевые записи. Каждая общая реализация091/092/098/099 сохраняет одно точное LMX-тело. Здесь подсчитаны полные транзитивные определения ядра; объявления и Throws не исключаются.
| ID | Основное тело | Общие зависимости | Полная сумма компонента |
| --- | ---: | ---: | ---: |
| 091 | 405 | 8671 | 9076 |
| 092 | 575 | 8126 | 8701 |
| 098 | 399 | 3791 | 4190 |
| 099 | 501 | 14057 | 14558 |
| 085 | 1498 | 13665 | 15163 |

Все уникальные необходимые определения: **19458** символов / **959** непустых строк. Между компонентами зависимости пересекаются: их нельзя повторно суммировать как разные реализации.

## Публичная публикация

- [src/public.lmx](../LMX_Fn_Receivers/src/public.lmx): 6273 символов. Общая таблица экспортов считается один раз.

## Реальная граница ядра

[KERNEL_REQUIREMENTS](../LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md) и [контракты](../LMX_Fn_Receivers/src/kernel_contracts.lmx) описывают отражение сигнатур, построение обычного DATA/CODE, подготовку вызова и выбранных мест без eager capture, lifetime результата и передачу failures. Native реализация этих мостов не объявляется работающей или бесплатной.
Структуры используются непосредственно как последовательности ссылок на фактические типизированные записи. Плотный Array<T> читается через настоящий typed access и не переинтерпретируется как массив указателей. Служебные int для индексов/длин/флагов не ограничивают тип полезных данных.
В099 все реализации поддерживают произвольный типизированный префикс, включая пустой/полный и void/Unit. Haskell использует Args/Callable, Scala — Tuple/Callable. LMX дополнительно сохраняет DATA/defaults и действующий binding-контекст; полная эквивалентность разных систем типов не заявляется.
Функциональный клиент085 использует curry. [Его дополнительные тела](CURRY_ADAPTER_VARIANT.md) и зависимости явно подсчитаны один раз; процедурный клиент полностью показывает собственное окружение.

## Точные источники

### 091
- `FxAppend` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 141 символов / 7 строк.
- `FxApply` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 190 символов / 9 строк.
- `FxBind` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 200 символов / 11 строк.
- `FxBindChain` — [src/monadic_forms.lmx](../LMX_Fn_Receivers/src/monadic_forms.lmx), 254 символов / 16 строк.
- `FxBindOperandTail` — [src/monadic_forms.lmx](../LMX_Fn_Receivers/src/monadic_forms.lmx), 63 символов / 4 строк.
- `FxBuild` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 352 символов / 14 строк.
- `FxCaptureFailures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 123 символов / 7 строк.
- `FxCaptureOne` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 193 символов / 7 строк.
- `FxCaptureValue` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 96 символов / 7 строк.
- `FxConcat` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 137 символов / 7 строк.
- `FxDecimal` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 129 символов / 8 строк.
- `FxFailures` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 167 символов / 7 строк.
- `FxFormat` — [src/coreStandardText.lmx](../LMX_Fn_Receivers/src/coreStandardText.lmx), 589 символов / 28 строк.
- `FxIndices` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 199 символов / 14 строк.
- `FxInputPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 106 символов / 8 строк.
- `FxLabels` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 236 символов / 14 строк.
- `FxMaybe` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 32 символов / 3 строк.
- `FxMaybeActive` — [src/monadic_forms.lmx](../LMX_Fn_Receivers/src/monadic_forms.lmx), 69 символов / 5 строк.
- `FxMaybeBindOperand` — [src/monadic_forms.lmx](../LMX_Fn_Receivers/src/monadic_forms.lmx), 159 символов / 8 строк.
- `FxNone` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 54 символов / 4 строк.
- `FxOne` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 82 символов / 8 строк.
- `FxOwnPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 424 символов / 16 строк.
- `FxRecordAdapter` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 977 символов / 35 строк.
- `FxRecordAdapterState` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 67 символов / 3 строк.
- `FxRecordConstructor` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 39 символов / 1 строк.
- `FxRecordOperands` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 87 символов / 8 строк.
- `FxSeqAllocate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 247 символов / 13 строк.
- `FxSeqConcat` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 939 символов / 43 строк.
- `FxSeqInfo` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 100 символов / 6 строк.
- `FxSeqRead` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 140 символов / 7 строк.
- `FxSeqReverse` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 302 символов / 14 строк.
- `FxSeqSize` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 167 символов / 10 строк.
- `FxSome` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 119 символов / 8 строк.
- `FxThrows` — [src/failures.lmx](../LMX_Fn_Receivers/src/failures.lmx), 1706 символов / 147 строк.
- `FxTry` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 161 символов / 7 строк.
- `FxTypeTokens` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 30 символов / 3 строк.
Внешние границы и имена failures: `FxArity`, `FxCallFailure`, `FxIndex`, `FxKernel`, `FxKernelFailure`, `FxLazyCycle`, `FxRecordArity`, `FxShape`, `FxTypeToken`.
### 092
- `FxAppend` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 141 символов / 7 строк.
- `FxApply` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 190 символов / 9 строк.
- `FxBounce` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 37 символов / 5 строк.
- `FxBuild` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 352 символов / 14 строк.
- `FxCaptureFailures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 123 символов / 7 строк.
- `FxCaptureOne` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 193 символов / 7 строк.
- `FxCaptureValue` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 96 символов / 7 строк.
- `FxConcat` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 137 символов / 7 строк.
- `FxDecimal` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 129 символов / 8 строк.
- `FxDone` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 118 символов / 8 строк.
- `FxFailures` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 167 символов / 7 строк.
- `FxFormat` — [src/coreStandardText.lmx](../LMX_Fn_Receivers/src/coreStandardText.lmx), 589 символов / 28 строк.
- `FxIndices` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 199 символов / 14 строк.
- `FxInputPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 106 символов / 8 строк.
- `FxLabels` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 236 символов / 14 строк.
- `FxMore` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 219 символов / 11 строк.
- `FxOne` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 82 символов / 8 строк.
- `FxOwnPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 424 символов / 16 строк.
- `FxRecordAdapter` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 977 символов / 35 строк.
- `FxRecordAdapterState` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 67 символов / 3 строк.
- `FxRecordConstructor` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 39 символов / 1 строк.
- `FxRecordOperands` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 87 символов / 8 строк.
- `FxSeqAllocate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 247 символов / 13 строк.
- `FxSeqConcat` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 939 символов / 43 строк.
- `FxSeqInfo` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 100 символов / 6 строк.
- `FxSeqRead` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 140 символов / 7 строк.
- `FxSeqReverse` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 302 символов / 14 строк.
- `FxSeqSize` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 167 символов / 10 строк.
- `FxThrows` — [src/failures.lmx](../LMX_Fn_Receivers/src/failures.lmx), 1706 символов / 147 строк.
- `FxTrampoline` — [src/containers.lmx](../LMX_Fn_Receivers/src/containers.lmx), 201 символов / 10 строк.
- `FxTry` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 161 символов / 7 строк.
- `FxTypeTokens` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 30 символов / 3 строк.
Внешние границы и имена failures: `FxArity`, `FxCallFailure`, `FxIndex`, `FxKernel`, `FxKernelFailure`, `FxLazyCycle`, `FxRecordArity`, `FxShape`, `FxTypeToken`.
### 098
- `FxAppend` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 141 символов / 7 строк.
- `FxApply` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 190 символов / 9 строк.
- `FxAround` — [src/generic_wrappers.lmx](../LMX_Fn_Receivers/src/generic_wrappers.lmx), 399 символов / 16 строк.
- `FxSeqAllocate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 247 символов / 13 строк.
- `FxSeqConcat` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 939 символов / 43 строк.
- `FxSeqInfo` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 100 символов / 6 строк.
- `FxSeqRead` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 140 символов / 7 строк.
- `FxSeqSize` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 167 символов / 10 строк.
- `FxThrows` — [src/failures.lmx](../LMX_Fn_Receivers/src/failures.lmx), 1706 символов / 147 строк.
- `FxTry` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 161 символов / 7 строк.
Внешние границы и имена failures: `FxArity`, `FxCallFailure`, `FxIndex`, `FxKernel`, `FxKernelFailure`, `FxLazyCycle`, `FxRecordArity`, `FxShape`, `FxTypeToken`.
### 099
- `FxAppend` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 141 символов / 7 строк.
- `FxApply` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 190 символов / 9 строк.
- `FxBooleanToken` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 24 символов / 2 строк.
- `FxBuild` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 352 символов / 14 строк.
- `FxCaptureOne` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 193 символов / 7 строк.
- `FxCapturePrefix` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 381 символов / 15 строк.
- `FxCaptureValue` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 96 символов / 7 строк.
- `FxConcat` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 137 символов / 7 строк.
- `FxDecimal` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 129 символов / 8 строк.
- `FxEngineState` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 35 символов / 4 строк.
- `FxEqualFields` — [src/coreComparisonGroups.lmx](../LMX_Fn_Receivers/src/coreComparisonGroups.lmx), 264 символов / 15 строк.
- `FxEqualityTypes` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 30 символов / 3 строк.
- `FxFailureFilter` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 262 символов / 16 строк.
- `FxFailures` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 167 символов / 7 строк.
- `FxFormat` — [src/coreStandardText.lmx](../LMX_Fn_Receivers/src/coreStandardText.lmx), 589 символов / 28 строк.
- `FxForwardEngine` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 99 символов / 6 строк.
- `FxFrameApply` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 170 символов / 9 строк.
- `FxFrameAttempt` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 109 символов / 6 строк.
- `FxFullPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 219 символов / 7 строк.
- `FxIndices` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 199 символов / 14 строк.
- `FxInputPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 106 символов / 8 строк.
- `FxLabels` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 236 символов / 14 строк.
- `FxOwnPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 424 символов / 16 строк.
- `FxPartial` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 501 символов / 16 строк.
- `FxPredicate` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 395 символов / 12 строк.
- `FxPredicateEngine` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 170 символов / 8 строк.
- `FxPredicateState` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 31 символов / 2 строк.
- `FxPrefixPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 283 символов / 10 строк.
- `FxRecordOperands` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 87 символов / 8 строк.
- `FxSeqAllocate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 247 символов / 13 строк.
- `FxSeqBounds` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 193 символов / 10 строк.
- `FxSeqConcat` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 939 символов / 43 строк.
- `FxSeqInfo` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 100 символов / 6 строк.
- `FxSeqPredicate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 147 символов / 10 строк.
- `FxSeqRead` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 140 символов / 7 строк.
- `FxSeqReverse` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 302 символов / 14 строк.
- `FxSeqSize` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 167 символов / 10 строк.
- `FxSeqSlice` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 325 символов / 16 строк.
- `FxSequenceDifference` — [src/coreStandardLisp.lmx](../LMX_Fn_Receivers/src/coreStandardLisp.lmx), 764 символов / 35 строк.
- `FxSignatures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 211 символов / 10 строк.
- `FxSlice` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 247 символов / 11 строк.
- `FxSourcePolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 1045 символов / 42 строк.
- `FxStageFailures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 301 символов / 11 строк.
- `FxThrows` — [src/failures.lmx](../LMX_Fn_Receivers/src/failures.lmx), 1706 символов / 147 строк.
- `FxTry` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 161 символов / 7 строк.
- `FxTwo` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 102 символов / 9 строк.
- `FxValueSame` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 477 символов / 20 строк.
- `FxWrap` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 965 символов / 24 строк.
Внешние границы и имена failures: `FxArity`, `FxCallFailure`, `FxIndex`, `FxKernel`, `FxKernelFailure`, `FxLazyCycle`, `FxRecordArity`, `FxShape`, `FxTypeToken`.
### 085
- `FxAppend` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 141 символов / 7 строк.
- `FxApply` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 190 символов / 9 строк.
- `FxBooleanToken` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 24 символов / 2 строк.
- `FxBuild` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 352 символов / 14 строк.
- `FxCaptureOne` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 193 символов / 7 строк.
- `FxCaptureValue` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 96 символов / 7 строк.
- `FxConcat` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 137 символов / 7 строк.
- `FxCurryState` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 55 символов / 6 строк.
- `FxDecimal` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 129 символов / 8 строк.
- `FxEngineState` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 35 символов / 4 строк.
- `FxEqualFields` — [src/coreComparisonGroups.lmx](../LMX_Fn_Receivers/src/coreComparisonGroups.lmx), 264 символов / 15 строк.
- `FxEqualityTypes` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 30 символов / 3 строк.
- `FxFailureFilter` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 262 символов / 16 строк.
- `FxFailures` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 167 символов / 7 строк.
- `FxFormat` — [src/coreStandardText.lmx](../LMX_Fn_Receivers/src/coreStandardText.lmx), 589 символов / 28 строк.
- `FxForwardEngine` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 99 символов / 6 строк.
- `FxFrameApply` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 170 символов / 9 строк.
- `FxFrameAttempt` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 109 символов / 6 строк.
- `FxFrameRead` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 160 символов / 8 строк.
- `FxFullPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 219 символов / 7 строк.
- `FxIndices` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 199 символов / 14 строк.
- `FxInputPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 106 символов / 8 строк.
- `FxLabels` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 236 символов / 14 строк.
- `FxLambda` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 180 символов / 7 строк.
- `FxLambdaMiddleEngine` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 424 символов / 12 строк.
- `FxLambdaStages` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 839 символов / 30 строк.
- `FxOne` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 82 символов / 8 строк.
- `FxOwnPolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 424 символов / 16 строк.
- `FxPredicate` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 395 символов / 12 строк.
- `FxPredicateEngine` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 170 символов / 8 строк.
- `FxPredicateState` — [src/generic_combinators.lmx](../LMX_Fn_Receivers/src/generic_combinators.lmx), 31 символов / 2 строк.
- `FxRecordOperands` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 87 символов / 8 строк.
- `FxSeqAllocate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 247 символов / 13 строк.
- `FxSeqBounds` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 193 символов / 10 строк.
- `FxSeqConcat` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 939 символов / 43 строк.
- `FxSeqInfo` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 100 символов / 6 строк.
- `FxSeqPredicate` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 147 символов / 10 строк.
- `FxSeqRead` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 140 символов / 7 строк.
- `FxSeqReverse` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 302 символов / 14 строк.
- `FxSeqSize` — [src/sequences_core.lmx](../LMX_Fn_Receivers/src/sequences_core.lmx), 167 символов / 10 строк.
- `FxSeqSlice` — [src/sequences.lmx](../LMX_Fn_Receivers/src/sequences.lmx), 325 символов / 16 строк.
- `FxSequenceDifference` — [src/coreStandardLisp.lmx](../LMX_Fn_Receivers/src/coreStandardLisp.lmx), 764 символов / 35 строк.
- `FxSignatures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 211 символов / 10 строк.
- `FxSlice` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 247 символов / 11 строк.
- `FxSourcePolicy` — [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx), 1045 символов / 42 строк.
- `FxStageFailures` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 301 символов / 11 строк.
- `FxThrows` — [src/failures.lmx](../LMX_Fn_Receivers/src/failures.lmx), 1706 символов / 147 строк.
- `FxTry` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 161 символов / 7 строк.
- `FxTwo` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 102 символов / 9 строк.
- `FxTypeTokens` — [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx), 30 символов / 3 строк.
- `FxValueSame` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 477 символов / 20 строк.
- `FxWrap` — [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx), 965 символов / 24 строк.
Внешние границы и имена failures: `FxArity`, `FxCallFailure`, `FxIndex`, `FxKernel`, `FxKernelFailure`, `FxLazyCycle`, `FxRecordArity`, `FxShape`, `FxTypeToken`.

## Воспроизведение

`python3 tools/sync_receiver_bodies.py` извлекает точные тела; `select_shortest.py` сохраняет обе клиентские формы, `regenerate_publication.py` обновляет публикацию. [Машинный реестр](implementation_dependencies.json). LMX runtime: NOT_RUN.
