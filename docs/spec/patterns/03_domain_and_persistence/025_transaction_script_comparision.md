# 025. Transaction Script

Одна процедура обслуживает запрос от начала до конца. В ней виден порядок чтения, расчёта и записи.

## Пример

Перевести 30 из счёта 1 со 100 единицами на счёт 2 с 20 единицами; повторить в отдельной транзакции недопустимый перевод 200.

**Результат** — первый запрос атомарно даёт 70 и 50. Второй не меняет остатки и сообщает Funds.

Одинаковый контракт атомарности и блокировок задан для всех вариантов. Исключения откатывают БД, но не произвольные внешние эффекты.

## LMX

```lmx
Transfer:
    @: db
    int: fromId
    int: toId
    int: amount
    body:
        throws: Funds
        int: a := db\readLocked(fromId)
        int: b := db\readLocked(toId)
        if: amount < 0 || fromId = toId || a < amount
            throw: Funds()
        db\write(fromId, a - amount)
        db\write(toId, b + amount)
    execute:
        throws: copy(@partial\throws)
        db\atomic(body := partial(@body, (db; fromId; toId; amount)))
```

db.atomic вызывает body синхронно; readLocked блокирует нужную строку до конца транзакции. В сценарии fromId < toId; для общего случая нужен единый порядок захвата. Все db-методы — порт адаптера. Имена формалов этих портов закреплены в примере: atomic(body: @), save(account: @), publish(event: @) или publish(ticket: @), consume(payload: @) по соответствующему листингу. Явное `@Struct` сохраняет структуру или метод целиком; именованный actual выбирает уже определённое место DATA и не меняет правило раскрытия `lmx`.

[Отдельный листинг](examples/lmx/025_transaction_script.lm3)

## Python

```python
def transfer(db, from_id, to_id, amount):
    def body():
        a, b = db.read_locked(from_id), db.read_locked(to_id)
        if amount < 0 or from_id == to_id or a < amount:
            raise ValueError('funds')
        db.write(from_id, a - amount)
        db.write(to_id, b + amount)
    db.atomic(body)
```

[Отдельный листинг](examples/python/025_transaction_script.py)

## C#

```csharp
using System;
public interface IDb {
    int ReadLocked(int id);
    void Write(int id,int value);
    void Atomic(Action body);
}
public static class Transfers {
    public static void Transfer(IDb db,int fromId,int toId,int amount) {
        db.Atomic(() => {
            int a=db.ReadLocked(fromId), b=db.ReadLocked(toId);
            if (amount<0 || fromId==toId || a<amount) throw new InvalidOperationException("funds");
            db.Write(fromId,a-amount);
            db.Write(toId,b+amount);
        });
    }
}
```

[Отдельный листинг](examples/csharp/025_transaction_script.cs)

## Сопоставление

Правило и последовательность работы с БД находятся в одной процедуре каждого языка. Объекты доменной модели не обязательны для этого паттерна.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 294 | 16 |
| Python | 222 | 8 |
| C# | 387 | 16 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Transaction Script](https://martinfowler.com/eaaCatalog/transactionScript.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
