# 019. Active Record

Объект соответствует строке таблицы. Он хранит её поля, меняет их по правилам приложения и умеет сохранять изменения.

## Пример

Счёт id=7,cents=100 выполняет debit(30), затем save. Попытка debit(80) после этого отвергается.

**Результат** — после первого debit значение 70, save пишет (7,70). Неверное списание не меняет 70 и не пишет БД.

Списание и save — отдельные вызовы. Пример не обещает автоматическую транзакцию, rollback локального объекта или конкурентную защиту.

## LMX

```lmx
Account:
    int:
        id := 7
        cents := 100
    @: db
    int: amount
    debit:
        throws: Funds
        if: amount < 0 || amount > node\int\cents
            throw: Funds()
        node\int\cents -= amount
    save:
        node\@\db\upsert(node\int\id node\int\cents)
```

Состояние обновляется через node\cents. db — явно заданный порт upsert(id,cents). Debit и Save принадлежат одному фактическому DATA.

[Отдельный листинг](examples/lmx/019_active_record.lm3)

## Python

```python
class Account:
    def __init__(self, db, id=7, cents=100):
        self.db, self.id, self.cents = db, id, cents
    def debit(self, amount):
        if amount < 0 or amount > self.cents: raise ValueError('funds')
        self.cents -= amount
    def save(self):
        self.db.upsert(self.id, self.cents)
```

[Отдельный листинг](examples/python/019_active_record.py)

## C#

```csharp
using System;
public interface IDb { void Upsert(int id,int cents); }
public sealed class Account(IDb db,int id=7,int cents=100) {
    public int Cents { get; private set; } = cents;
    public void Debit(int amount) {
        if (amount < 0 || amount > Cents) throw new InvalidOperationException("funds");
        Cents -= amount;
    }
    public void Save() => db.Upsert(id,Cents);
}
```

[Отдельный листинг](examples/csharp/019_active_record.cs)

## Сопоставление

Active Record соединяет правила списания и сохранение в одном объекте. В отличие от Data Mapper, объект знает свой порт хранения.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 176 | 13 |
| Python | 229 | 8 |
| C# | 300 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Active Record](https://martinfowler.com/eaaCatalog/activeRecord.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
