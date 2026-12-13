# 032. Value Object

Для объекта-значения важно содержимое. Два независимо созданных объекта равны, если совпадают все существенные поля.

**Отдельное сравнение реализации:** [096. Money value equality — implementation](096_money_value_equality_implementation_comparision.md)

## Пример

Сравнить отдельно созданные Money(100,840) и Money(100,840), затем Money(100,978). Currency — числовой код валюты.

**Результат** — первые два значения равны, третье отличается. demo кодирует эти две проверки как 10; идентичность объектов для равенства не требуется.

Сравниваются только cents и currency двух уже допустимых Money-значений. Компоненты неизменяемы; низкоуровневая замена графовых фрагментов не является API компонента. Арифметика валют, хеширование и округление не включены. Клиент и полная реализация учитываются раздельно; типы и правила хранения языков не приравниваются.

## LMX

```lmx
immutable: Money:
    int:
        cents := 100
        currency := 840

MoneyFields:
    @: value
    return: @
    select:
        return: (value\int\cents; value\int\currency)

Demo:
    return: int
    run:
        throws: copy(@FxThrows\predicate) FxRecordArity
        @:
            first := (copy(@Money))
            second := (copy(@Money))
            third := (immutable: (int: cents := 100, currency := 978))
        return: equals(first, second, @MoneyFields\select) * 10 + equals(first, third, @MoneyFields\select)
```

Два экземпляра получают одинаковые поля из `Money`. У третьего другой код валюты. Общий `equals` сравнивает пару, выбранную `MoneyFields\select`, поэтому вызов `Demo\run()` даёт 10.

[Отдельный листинг](examples/lmx/032_value_object.lm3)

## Python

```python
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Money:
    cents: int = 100
    currency: int = 840

def demo():
    first, second, third = Money(), Money(), Money(currency=978)
    return int(first == second) * 10 + int(first == third)
```

Реальный frozen dataclass и сгенерированное value equality; money.py не импортируется.

[Отдельный листинг](examples/python/032_value_object.py)

## C#

```csharp
public sealed record Money(int Cents = 100, int Currency = 840);
public static class Example {
    public static int Demo() {
        Money first = new(), second = new(), third = new(Currency: 978);
        return (first == second ? 10 : 0) + (first == third ? 1 : 0);
    }
}
```

Настоящий record class; оба поля и компонентное равенство сохранены.

[Отдельный листинг](examples/csharp/032_value_object.cs)

## Сопоставление

В обеих парах сумма одинакова. Стоит изменить валюту, и второе сравнение даёт другой ответ. Для равенства денежных величин существенны оба поля.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 368 | 18 |
| Python | 213 | 8 |
| C# | 203 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Python dataclasses](https://docs.python.org/3/library/dataclasses.html) — Официальный контракт; самостоятельные реализации написаны для указанной границы сравнения.
- [C# records](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records) — Официальный контракт; самостоятельные реализации написаны для указанной границы сравнения.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
