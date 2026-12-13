# 027. Service Layer

The same application operation is available to different interfaces through a single boundary.

## Example

The CLI and the HTTP handler call checkout(accountId=7,amount=30). The service loads a fresh domain copy, performs debit, and saves it in a transaction.

**Result** — Both entry points perform the same load → debit → save sequence. When funds are insufficient, save is not called and the transaction rolls back.

The listing shows the service, not the router and SQL backend. The transaction does not roll back external notifications; those require an outbox.

## LMX

```lmx
Checkout:
    @: db repository
    int: accountId amount
    body:
        @: account := repository\load(accountId)
        account\debit(amount := amount)
        repository\save(account := account)
    execute:
        db\atomic(@body)
```

`atomic` accepts the address of `body` and calls it before `execute` returns. The common header supplies the active call’s input values. `load` gives a fresh account copy. `debit` checks the amount before `save` stores the result.

[Standalone listing](examples/lmx/027_service_layer.lm3)

## Python

```python
def checkout(db, repository, account_id, amount):
    def body():
        account = repository.load(account_id)
        account.debit(amount)
        repository.save(account)
    db.atomic(body)
```

[Standalone listing](examples/python/027_service_layer.py)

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

[Standalone listing](examples/csharp/027_service_layer.cs)

## Comparison

The transport interfaces are thin; the service coordinates the domain and infrastructure. Unlike Transaction Script, the debit business rule is placed in a domain object.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 170 | 9 |
| Python | 150 | 6 |
| C# | 387 | 16 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Service Layer](https://martinfowler.com/eaaCatalog/serviceLayer.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
