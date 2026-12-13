# 027. Service Layer

Слой служб предоставляет одну и ту же прикладную операцию разным интерфейсам. Каждый интерфейс решает только, как принять запрос и показать ответ.

## Пример

CLI и HTTP-обработчик вызывают checkout(accountId=7,amount=30). Сервис загружает свежую доменную копию, выполняет debit и сохраняет её в транзакции.

**Результат** — оба входа выполняют одинаковую цепочку load → debit → save. При недостатке средств save не вызывается и транзакция откатывается.

Листинг показывает сервис, а не маршрутизатор и SQL backend. Транзакция не откатывает внешние уведомления; для них нужен outbox.

## LMX

```lmx
Checkout:
    @: db
    @: repository
    int: accountId
    int: amount
    body:
        @: account := repository\load(accountId)
        account\debit(amount := amount)
        repository\save(account := account)
    execute:
        throws: copy(@partial\throws)
        db\atomic(body := partial(@body, (db; repository; accountId; amount)))
```

db.atomic, repository.load/save и доменный account.debit заданы портами. load даёт свежую копию; поэтому неуспешный запрос не портит общий identity map. Для HTTP используются существующий профиль и Message intake перед сервисом. Имена формалов этих портов закреплены в примере: atomic(body: @), save(account: @), publish(event: @) или publish(ticket: @), consume(payload: @) по соответствующему листингу. Явное `@Struct` сохраняет структуру или метод целиком; именованный actual выбирает уже определённое место DATA и не меняет правило раскрытия `lmx`.

[Отдельный листинг](examples/lmx/027_service_layer.lm3)

## Python

```python
def checkout(db, repository, account_id, amount):
    def body():
        account = repository.load(account_id)
        account.debit(amount)
        repository.save(account)
    db.atomic(body)
```

[Отдельный листинг](examples/python/027_service_layer.py)

## C#

```csharp
using System;
public interface IAccount { void Debit(int amount); }
public interface IRepository {
    IAccount Load(int id);
    void Save(IAccount account);
}
public interface IDb { void Atomic(Action body); }
public static class Checkout {
    public static void Execute(IDb db,IRepository repository,int accountId,int amount) {
        db.Atomic(() => {
            IAccount account=repository.Load(accountId);
            account.Debit(amount);
            repository.Save(account);
        });
    }
}
```

[Отдельный листинг](examples/csharp/027_service_layer.cs)

## Сопоставление

Транспортные интерфейсы тонкие; сервис координирует домен и инфраструктуру. В отличие от Transaction Script, бизнес-правило debit вынесено в доменный объект.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 250 | 12 |
| Python | 150 | 6 |
| C# | 387 | 16 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Service Layer](https://martinfowler.com/eaaCatalog/serviceLayer.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
