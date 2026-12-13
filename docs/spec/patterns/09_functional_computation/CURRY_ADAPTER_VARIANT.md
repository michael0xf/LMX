# Curry: общая реализация функционального клиента085
Процедурный клиент полностью показывает сохранённые окружения; функциональный строит две независимые ветви общего curry. Оба клиента считаются полностью и сравниваются с короткими Haskell/Scala программами того же договора. Одно ядро обслуживает функциональную форму; второй реализации curry ради стиля нет.
## Полные клиенты
| Стиль | Символы | Строки |
| --- | ---: | ---: |
| [procedural](examples/lmx/procedural/085_currying.lm3) | 505 | 29 |
| [functional](examples/lmx/085_currying.lm3) | 206 | 11 |

Все объявления и Throws входят в размер. В функциональной форме add5 сохраняется для двух вызовов, а одноразовая ветвь записана add(100)(1). Неиспользуемый saved удалён из функционального LMX и контрольных Haskell/Scala. Процедурная форма сохраняет свой saved как явную проверку независимости захваченного окружения. Ожидаемый результат обеих форм — 6101006.

Дополнительный [вариант с partial](examples/lmx/variants/085_currying_core.lm3) сохранён отдельно. Он не заменяет ни одну из двух сравниваемых форм и не входит в их размеры.

## Полные общие тела
Общие policy, builder, capture и runtime указаны в [реестре](IMPLEMENTATION_DEPENDENCIES.md). Ниже извлечены точные тела того же ядра.

### FxCurryState

[Источник](../LMX_Fn_Receivers/src/generic_functions.lmx)

```lmx
FxCurryState:
    @:
        target := 0
        info := 0
        prefix := 0
        stageBuilder := 0
```

### FxLambdaMiddleEngine

[Источник](../LMX_Fn_Receivers/src/generic_functions.lmx)

```lmx
FxLambdaMiddleEngine:
    @: state frame
    return: @
    run:
        throws: copy(@FxThrows\retry)
        @: activeState := state, activeFrame := frame
        int: k := length(activeState\@\prefix)
        @:
            value := FxFrameRead\read(activeFrame 0)
            captured := FxCaptureOne\capture(activeState\@\info\inputTypes[k], value)
            next := FxAppend\append(activeState\@\prefix, FxOne\make(captured))
        return: activeState\@\stageBuilder(operation := activeState\@\target, info := activeState\@\info, prefix := next)
```

### FxLambdaStages

[Источник](../LMX_Fn_Receivers/src/generic_functions.lmx)

```lmx
FxLambdaStages:
    @: operation info prefix
    return: @
    build:
        throws: copy(@FxThrows\adapter)
        @: inputs := info\inputTypes
        int: n := length(inputs), k := length(prefix)
        if: k > n
            throw: FxArity()
        int: count := 0
        if: k < n
            count := 1
        @:
            ownInputs := FxSlice\slice(inputs k count)
            ownResult := info\resultType
            engine := @FxForwardEngine\run
            failures := info\throws
        if: k + 1 < n
            ownResult := FxKernel\normalizeType(token := FxTypeTokens\reference[0])
            engine := @FxLambdaMiddleEngine\run
            failures := FxFailures\union(failures, FxStageFailures\names())
        @:
            contract := FxSignatures\make(ownInputs ownResult)
            state := (merge(@FxCurryState, ()))
        state\@\target := operation
        state\@\info := info
        state\@\prefix := prefix
        state\@\stageBuilder := @FxLambdaStages\build
        @: policy := FxSourcePolicy\make(operation, FxIndices\make(k count), FxIndices\make(0 k), prefix, FxIndices\make(k + count, n - k - count))
        return: FxWrap\make(contract engine state failures policy)
```

### FxLambda

[Источник](../LMX_Fn_Receivers/src/generic_functions.lmx)

```lmx
FxLambda:
    @: operation
    return: @
    lambda:
        throws: copy(@FxThrows\adapter)
        @: info := FxKernel\signature(subject := operation), emptyPrefix := ()
        return: FxLambdaStages\build(operation info emptyPrefix)
```

## Полная стоимость зависимостей

Уникальное транзитивное множество curry: **15163** символов. Дополнительно к partial из099: **1770** символов. Общие определения считаются один раз; стоимость native FxKernel и runtime не объявляется нулевой.

| Дополнительное определение | Источник | Символы | Строки |
| --- | --- | ---: | ---: |
| `FxCurryState` | [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx) | 55 | 6 |
| `FxFrameRead` | [src/adapter_frames.lmx](../LMX_Fn_Receivers/src/adapter_frames.lmx) | 160 | 8 |
| `FxLambda` | [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx) | 180 | 7 |
| `FxLambdaMiddleEngine` | [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx) | 424 | 12 |
| `FxLambdaStages` | [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx) | 839 | 30 |
| `FxOne` | [src/generic_runtime.lmx](../LMX_Fn_Receivers/src/generic_runtime.lmx) | 82 | 8 |
| `FxTypeTokens` | [src/generic_functions.lmx](../LMX_Fn_Receivers/src/generic_functions.lmx) | 30 | 3 |

## Проверка

Это проверка наличия исходников и их полного размера. Runtime LMX: NOT_RUN. [Машинный реестр](curry_dependencies.json).
