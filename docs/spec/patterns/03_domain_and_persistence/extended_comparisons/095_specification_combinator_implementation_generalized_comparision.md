# 095. AllOf — predicate conjunction implementation: общий договор

Действующие общие определения извлечены из единого ядра. Эта отдельная пара сохраняет свой договор; её размер не подменяет размер клиентского вызова.

## Договор

Сохранить снимок ссылок callable и построить predicate, который вызывает их по порядку до false; пустой набор истинен.

Для исходных проверок: -1→false,50→true,100→false. После false/отказа последующие predicate не вызываются. Пустой набор истинен при известной сигнатуре.

При построении predicate не исполняются; ссылки должны оставаться живыми. Это conjunction, не purity/SQL/новый overload resolver. LMX использует input policy первого predicate либо явного contract.

## LMX

```lmx
FxAllOfTypeToken:
    integer:
        int: value

FxAllOfState:
    @: predicates := 0

FxAllOfEngine:
    @: state frame
    return: @
    run:
        throws: FxCallFailure FxKernelFailure FxPredicate FxRecordArity FxTypeToken ReceiverIndex
        @: activeState := state, activeFrame := frame
        int: i := 0
        while: i < length(activeState\@\predicates)
            @:
                predicate := \activeState\@\predicates[i]
                flag := FxApplyPlaces\apply(predicate activeFrame)
            if: FxSeqPredicate\truth(flag) = 0
                return: (0 FxRecordOperands\record)
            i += 1
        return: (1 FxRecordOperands\record)

FxAllOf:
    @:
        predicates
        contract := 0
    return: @
    allOf:
        throws: copy(@FxThrows\adapter)
        @:
            values := FxSeqRecords\make(source := predicates)
            selected := contract
            integerType := FxKernel\normalizeType(FxAllOfTypeToken\integer[0])
            policy := 0
        if: selected = 0
            if: length(values) = 0
                throw: FxArity()
            @: first := \values[0], info := FxKernel\signature(first)
            selected := FxSignatures\make(info\inputTypes integerType)
            policy := FxFullPolicy\make(first)
        else:
            policy := FxOwnPolicy\make(selected)
        @: shape := FxKernel\signature(selected)
        if: shape\hasResult = 0
            throw: FxTypeToken()
        if: \shape\resultType != \integerType
            throw: FxTypeToken()
        @: failures := (copy(()))
        int: i := 0
        while: i < length(values)
            @: operation := \values[i], info := FxKernel\signature(operation)
            if: info\hasResult = 0 || length(info\inputTypes) != length(shape\inputTypes)
                throw: FxTypeToken()
            if: \info\resultType != \integerType
                throw: FxTypeToken()
            int: position := 0
            while: position < length(shape\inputTypes)
                if: \info\inputTypes[position] != \shape\inputTypes[position]
                    throw: FxTypeToken()
                position += 1
            failures := FxFailures\union(failures info\throws)
            i += 1
        @: state := (merge(@FxAllOfState, ()))
        state\@\predicates := values
        return: FxWrap\make(selected, @FxAllOfEngine\run, state, failures, policy)
```

[Исходник](source/lmx/095_specification_combinator_implementation_generalized.lm3)

Точные общие определения FxAllOfTypeToken, FxAllOfState, FxAllOfEngine, FxAllOf из текущего ядра. Общий договор сохраняет явно указанные типы, контекст вызова и отказы. Копия обновляется из единственного исходника; runtime LMX — NOT_RUN.

## Python

```python
def all_of(predicates):
    checks = tuple(predicates)
    for predicate in checks:
        if not callable(predicate): raise TypeError("predicate must be callable")
    def accepts(*args, **kwargs):
        for predicate in checks:
            if not predicate(*args, **kwargs): return False
        return True
    return accepts
```

[Исходник](source/python/095_specification_combinator_implementation_generalized.py)

Произвольное число predicates и аргументов; пустой набор возвращает True. Исходная коллекция снимается один раз.

## C#

```csharp
using System;
using System.Collections.Generic;
public static class PredicateSet {
    public static Func<T,bool> AllOf<T>(IEnumerable<Func<T,bool>> predicates) {
        ArgumentNullException.ThrowIfNull(predicates);
        var checks = new List<Func<T,bool>>();
        foreach (var predicate in predicates) {
            ArgumentNullException.ThrowIfNull(predicate);
            checks.Add(predicate);
        }
        return value => {
            foreach (var predicate in checks) if (!predicate(value)) return false;
            return true;
        };
    }
}
```

[Исходник](source/csharp/095_specification_combinator_implementation_generalized.cs)

Любой T, в том числе tuple/product аргументов; пустой список корректен, поскольку T задан статически. Никакого LINQ All внутри реализации.

## Измерение отдельной реализации

| Язык | Непробельные символы |
| --- | ---: |
| LMX | 1599 |
| Python | 246 |
| C# | 417 |

Полный текст каждого листинга включает все объявления, заголовки Throws, аргументы и ссылки; исключений из подсчёта нет.

[Основная пара](../095_specification_combinator_implementation_comparision.md). [Единые формы](../../UNIFIED_OPERATIONS.md).

Результаты языкового выполнения изменённых исходников не заявлены.
