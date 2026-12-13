# 095. Specification combinator — implementation

Операция `allOf` собирает несколько проверок в одну. Как только очередное условие не выполняется, дальнейшие проверки не нужны.

**Примеры использования:** [031. Specification](031_specification_comparision.md)

## Пример

Сохранить две callable-ссылки и вернуть новый int-предикат. При каждом вызове проверить левую часть; правую вызывать только после true.

**Результат** — nonnegative both below100 даёт false,true,false для -1,50,100. При false слева счётчик правых вызовов не растёт. Повторный вызов использует сохранённые ссылки.

LMX показывает общий алгоритм с фактическими типами и исходным контекстом. Контрольные реализации сохраняют явно указанный прикладной профиль. Сравнение одного профиля не означает одинакового охвата библиотек или скорости; для полной стоимости прибавляются общие зависимости и runtime каждого языка.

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

Точное текущее определение FxAllOfTypeToken, FxAllOfState, FxAllOfEngine, FxAllOf извлечено из общего ядра. Клиенты используют его каноническое имя и явные доменные аргументы; второго алгоритма в локальном модуле нет. Общие зависимости перечислены и считаются один раз в [реестре](../COMMON_OPERATION_DEPENDENCIES.md).

[Отдельный листинг](examples/lmx/095_specification_combinator_implementation.lm3)

## Python

```python
def both(left, right):
    def accepts(value):
        return left(value) and right(value)
    return accepts
```

Полный specification.py; обычная closure сохраняет две ссылки, and реализует короткое замыкание.

[Отдельный листинг](examples/python/095_specification_combinator_implementation.py)

## C#

```csharp
using System;
namespace ExampleLib {
    public static class Specification {
        public static Func<int,bool> Both(Func<int,bool> left, Func<int,bool> right) {
            return value => left(value) && right(value);
        }
    }
}
```

Полный компонент ExampleLib.Specification; Func — только тип callable, Both реализован здесь.

[Отдельный листинг](examples/csharp/095_specification_combinator_implementation.cs)

## Сопоставление

LMX явно строит сохраняемый граф и выбирает владельца; Python closure и C# lambda сохраняют ссылки средствами языка. Все три тела показывают собственный AND через &&/and и не вызывают готовый both. Ни SQL-expression builder, ни скрытый AST evaluator не используется. Обобщённая версия сохранена [отдельно](extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md); она не подменяет эту узкую задачу.

## Более общий случай

[Расширенный пример](extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md). Его размер посчитан отдельно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 1599 | 63 |
| Python | 83 | 4 |
| C# | 176 | 8 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Eric Evans and Martin Fowler — Specifications](https://martinfowler.com/apsupp/spec.pdf) — Определение и границы паттерна.
- [Python — Boolean operations](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not) — Правый операнд and вызывается по необходимости.
- [Microsoft — conditional logical operators](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/boolean-logical-operators) — Короткое замыкание встроенного &&.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
