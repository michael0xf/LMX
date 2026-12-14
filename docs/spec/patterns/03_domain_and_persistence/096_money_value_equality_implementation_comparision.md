# 096. Money value equality — implementation

Операция `equals` сначала выбирает из объектов существенные для сравнения значения, затем проверяет их равенство.

**Примеры использования:** [032. Value Object](032_value_object_comparision.md)

## Пример

Хранить read-only cents/currency и сравнить обе компоненты в указанном порядке. Defaults 100/840, альтернативная currency 978.

**Результат** — два независимо созданных Money(100,840) дают true; Money(100,978) даёт false. Прямая запись в компоненты не входит в разрешённый API.

LMX показывает общий алгоритм с фактическими типами и исходным контекстом. Контрольные реализации сохраняют явно указанный прикладной профиль. Сравнение одного профиля не означает одинакового охвата библиотек или скорости; для полной стоимости прибавляются общие зависимости и runtime каждого языка.

## LMX

```lmx
FxEquals:
    @:
        first
        second
        projection := 0
        same := 0
    return: int
    equals:
        throws: copy(@(FxThrows\predicate))
        @:
            heldFirst := first
            heldSecond := second
            heldProjection := projection
            heldSame := same
            a := FxProjectValue\get(heldFirst heldProjection)
            b := FxProjectValue\get(heldSecond heldProjection)
        return: FxValueSame\test(a b heldSame)
```

Точное текущее определение FxEquals извлечено из общего ядра. Клиенты используют его каноническое имя и явные доменные аргументы; второго алгоритма в локальном модуле нет. Общие зависимости перечислены и считаются один раз в [реестре](../COMMON_OPERATION_DEPENDENCIES.md).

[Отдельный листинг](examples/lmx/096_money_value_equality_implementation.lm3)

## Python

```python
class Money(tuple):
    __slots__ = ()
    def __new__(cls, cents=100, currency=840):
        return tuple.__new__(cls, (cents, currency))
    @property
    def cents(self): return self[0]
    @property
    def currency(self): return self[1]

def same(left, right):
    return left.cents == right.cents and left.currency == right.currency
```

Полный money.py; только базовый tuple и собственное сравнение двух полей.

[Отдельный листинг](examples/python/096_money_value_equality_implementation.py)

## C#

```csharp
namespace ExampleLib {
    public readonly struct Money {
        public int Cents { get; }
        public int Currency { get; }
        public Money(int cents, int currency) { Cents = cents; Currency = currency; }
        public static Money Create(int cents = 100, int currency = 840) => new Money(cents, currency);
        public static bool Same(Money left, Money right) =>
            left.Cents == right.Cents && left.Currency == right.Currency;
    }
}
```

Полный ExampleLib.Money; readonly-компоненты и собственный Same, без record-generated equality.

[Отдельный листинг](examples/csharp/096_money_value_equality_implementation.cs)

## Сопоставление

Python использует базовый immutable tuple, запрещает instance dictionary через __slots__ и предоставляет read-only properties; same написан вручную. C# использует readonly struct/get-only properties и ручной Same. LMX использует готовые immutable primitive records и ручной оператор. Вспомогательная библиотека равенства не импортируется собственной реализацией; dataclass/record equality не подменяют показанный алгоритм. Обобщённая версия сохранена [отдельно](extended_comparisons/096_money_value_equality_implementation_generalized_comparision.md); она не подменяет эту узкую задачу.

## Более общий случай

[Расширенный пример](extended_comparisons/096_money_value_equality_implementation_generalized_comparision.md). Его размер посчитан отдельно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 297 | 17 |
| Python | 268 | 10 |
| C# | 335 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Value Object](https://martinfowler.com/eaaCatalog/valueObject.html) — Определение и границы паттерна.
- [Python — immutable tuples](https://docs.python.org/3/library/stdtypes.html#tuples) — Базовое immutable-представление двух компонент.
- [Python — data model and slots](https://docs.python.org/3/reference/datamodel.html#slots) — Конструирование tuple subclass и отсутствие instance dictionary.
- [Microsoft — readonly struct](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/struct#readonly-struct) — Read-only поля и свойства структуры.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
