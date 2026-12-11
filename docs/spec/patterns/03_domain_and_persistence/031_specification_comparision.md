# 031. Specification

Спецификация описывает условие отбора. Несколько простых условий можно собрать в одно и применять его к разным объектам.

**Отдельное сравнение реализации:** [095. Specification combinator — implementation](095_specification_combinator_implementation_comparision.md)

## Пример

Соединить nonnegative и below100 через AND; проверить -1,50,100.

**Результат** — результаты false,true,false. Правый предикат не вызывается, если левый дал false.

Показаны только int-предикаты без объявленных failure при проверке значения. build не выполняет проверки заранее. Генерация SQL, сериализация и subsumption не включены. Это исполняемая Specification, не satisfies. Короткий клиент и полный код combinator измеряются отдельно.

## LMX

```lmx
Predicates:
    int: value
    return: int
    nonnegative:
        return: value >= 0
    below100:
        return: value < 100

SpecificationExample:
    return: @
    build:
        throws: copy(@FxThrows\adapter)
        return: allOf(predicates := (Predicates\nonnegative; @Predicates\below100))
```

allOf строит общий callable с фактической сигнатурой предикатов и коротким замыканием. Обход, проверка сигнатур и построение узла находятся в ядре; локального both нет. В примере используются два int-предиката, но построитель допускает произвольное конечное число совместимых предикатов. Пустому набору требуется явно переданный контракт. build не исполняет тела предикатов.

[Отдельный листинг](examples/lmx/031_specification.lm3)

## Python

```python
def nonnegative(value): return value >= 0
def below100(value): return value < 100

def build():
    return lambda value: all(p(value) for p in (nonnegative, below100))
```

Настоящий builtin all с ленивым generator; specification.py не подключается.

[Отдельный листинг](examples/python/031_specification.py)

## C#

```csharp
using System;
using System.Linq;
public static class Specifications {
    public static bool Nonnegative(int value) => value >= 0;
    public static bool Below100(int value) => value < 100;
    public static Func<int,bool> Build() {
        Func<int,bool>[] checks = [Nonnegative, Below100];
        return value => checks.All(p => p(value));
    }
}
```

Настоящий Enumerable.All сохраняет short-circuit.

[Отдельный листинг](examples/csharp/031_specification.cs)

## Сопоставление

Для −1 достаточно первой проверки. Число 50 удовлетворяет обоим условиям, а 100 не проходит вторую проверку. Вместе два условия задают промежуток от 0 включительно до 100 исключительно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 218 | 12 |
| Python | 140 | 4 |
| C# | 274 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Python all](https://docs.python.org/3/library/functions.html#all) — Официальный контракт; самостоятельные реализации написаны для указанной границы сравнения.
- [LINQ All](https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.all) — Официальный контракт; самостоятельные реализации написаны для указанной границы сравнения.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
