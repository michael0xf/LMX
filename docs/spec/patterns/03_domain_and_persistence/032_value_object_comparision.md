# 032. Value Object

Для объекта-значения важно содержимое. Два независимо созданных объекта равны, если совпадают все существенные поля.

**Отдельное сравнение реализации:** [096. Money value equality — implementation](096_money_value_equality_implementation_comparision.md)

## Пример

Сравнить отдельно созданные Money(100,840) и Money(100,840), затем Money(100,978). Currency — числовой код валюты.

**Результат** — первые два значения равны, третье отличается. demo кодирует эти две проверки как 10; идентичность объектов для равенства не требуется.

Сравниваются только cents и currency двух уже допустимых Money-значений. Компоненты неизменяемы; низкоуровневая замена графовых фрагментов не является API компонента. Арифметика валют, хеширование и округление не включены. Клиент и полная реализация учитываются раздельно; типы и правила хранения языков не приравниваются.

## LMX

```lmx
MoneyLibrary:
    immutable: Money:
        int: cents := 100
        int: currency := 840
    Equality:
        copy: FxPreparedOperands
        return: int
        equals:
            throws: OperandArity
            @: a := \left
            @: b := \right
            return: a\int\cents = b\int\cents && a\int\currency = b\int\currency

MoneyFields:
    @: value
    return: @
    select:
        return: (value\int\cents; value\int\currency)

Demo:
    return: int
    run:
        throws: copy(@FxThrows\predicate) FxRecordArity
        @: money := MoneyLibrary\immutable\Money
        @: first := (copy(money))
        @: second := (copy(money))
        @: third := (merge(money; immutable: (int: currency := 978)))
        return: equals(first, second, @MoneyFields\select) * 10 + equals(first, third, @MoneyFields\select)
```

equals использует единственный общий выбор равенства и явно переданную проекцию MoneyFields. Проекция выбирает только cents/currency, вычисляется один раз для каждого достигнутого значения и возвращает целые поля. Общее equalFields не применяется ко всей Money-структуре вместо предметного отношения. run возвращает 10, как раньше; copy/merge копируют хранимые адреса; независимые изменяемые поля должны создаваться явно, а неизменяемые значения можно разделять. Профиль Money является частью клиента, алгоритм равенства — частью ядра.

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
| LMX | 569 | 27 |
| Python | 213 | 8 |
| C# | 203 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Python dataclasses](https://docs.python.org/3/library/dataclasses.html) — Официальный контракт; самостоятельные реализации написаны для указанной границы сравнения.
- [C# records](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records) — Официальный контракт; самостоятельные реализации написаны для указанной границы сравнения.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
