# 024. Domain Model

Объект предметной области одновременно хранит данные и следит за тем, чтобы после изменения выполнялись обязательные условия.

## Пример

Счёт с 100 единицами принимает debit(30), затем debit(80). Только неотрицательная сумма в пределах остатка разрешена.

**Результат** — первая операция оставляет 70; вторая завершается Funds/исключением и оставляет 70.

Целые единицы исключают округление. Одновременный доступ требует владельца Message либо выбранного механизма синхронизации; пример однопоточный.

## LMX

```lmx
Account:
    int:
        balance := 100
        amount
    return: int
    debit:
        throws: Funds
        if: amount < 0 || amount > node\int\balance
            throw: Funds()
        node\int\balance -= amount
        return: node\int\balance
```

node\balance — явное доменное состояние выбранного экземпляра. Обычное balance := ... изменяло бы локальное место вызова.

[Отдельный листинг](examples/lmx/024_domain_model.lm3)

## Python

```python
class Account:
    def __init__(self, balance=100): self.balance = balance
    def debit(self, amount):
        if amount < 0 or amount > self.balance: raise ValueError('funds')
        self.balance -= amount
        return self.balance
```

[Отдельный листинг](examples/python/024_domain_model.py)

## C#

```csharp
using System;
public sealed class Account(int balance=100) {
    public int Balance { get; private set; } = balance;
    public int Debit(int amount) {
        if (amount < 0 || amount > Balance) throw new InvalidOperationException("funds");
        Balance -= amount;
        return Balance;
    }
}
```

[Отдельный листинг](examples/csharp/024_domain_model.cs)

## Сопоставление

Данные и правило принадлежат одному доменному компоненту во всех языках; зависимости от БД нет.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 154 | 11 |
| Python | 179 | 6 |
| C# | 224 | 9 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Domain Model](https://martinfowler.com/eaaCatalog/domainModel.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
