# 027. Service Layer

The same application operation is available to different interfaces through a single boundary.

## Shared scenario

The CLI and the HTTP handler call checkout(accountId=7,amount=30). The service loads a fresh domain copy, performs debit, and saves it in a transaction.

**Expected observation:** Both entry points perform the same load → debit → save sequence. When funds are insufficient, save is not called and the transaction rolls back.

**Comparison boundary:** Scenario core. The listing shows the service, not the router and SQL backend. The transaction does not roll back external notifications; those require an outbox.

## LMX

```lmx
Checkout:
    @: db
    @: repository
    int: accountId
    int: amount
    body:
        @: account repository\load(accountId)
        account\debit(amount := amount)
        repository\save(account := account)
    execute:
        throws: copy(@partial\throws)
        db\atomic(body := partial(@body; (db; repository; accountId; amount)))
```

db.atomic, repository.load/save, and the domain operation account.debit are specified as ports. load provides a fresh copy; a failed request therefore does not corrupt the shared identity map. HTTP uses the existing profile and Message intake before the service. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract.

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

The listing shows the service, not the router and SQL backend. The transaction does not roll back external notifications; those require an outbox.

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

The listing shows the service, not the router and SQL backend. The transaction does not roll back external notifications; those require an outbox.

[Standalone listing](examples/csharp/027_service_layer.cs)

## LMX walkthrough

db.atomic, repository.load/save, and the domain operation account.debit are specified as ports. load provides a fresh copy; a failed request therefore does not corrupt the shared identity map. HTTP uses the existing profile and Message intake before the service. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract.

## Comparison

The transport interfaces are thin; the service coordinates the domain and infrastructure. Unlike Transaction Script, the debit business rule is placed in a domain object.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 250 | 12 |
| Python | 150 | 6 |
| C# | 387 | 16 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Expose the same application operation to multiple interfaces.

**Scenario.** CLI and HTTP both invoke checkout(7,30). Load a fresh domain copy, debit it, then save in one transaction.

**Expected observation.** Both entrances use load → debit → save. Insufficient funds skip save and roll back the database.

**LMX.** db.atomic, repository and account.debit are explicit ports. load returns a fresh copy. LMX HTTP uses its documented profile and Message intake before the service. Relevant port formal names are fixed by this example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), and consume(payload: @), as applicable. Explicit `@Struct` supplies the address of a structure or method; a named actual selects an existing DATA place and follows its consumption contract.

**Comparison.** Transport adapters stay thin. The service coordinates the domain and infrastructure; unlike Transaction Script, debit rules live in the domain object.

**Scope and limitations.** The listing excludes HTTP routing and the SQL backend. External notifications require an outbox rather than assuming transaction rollback covers them.

### Dependencies and execution boundaries

- **LMX:** db.atomic, repository and account.debit are explicit ports. load returns a fresh copy. LMX HTTP uses its documented profile and Message intake before the service. Relevant port formal names are fixed by this example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), and consume(payload: @), as applicable. Explicit `@Struct` supplies the address of a structure or method; a named actual selects an existing DATA place and follows its consumption contract.
- **Python:** The listing excludes HTTP routing and the SQL backend. External notifications require an outbox rather than assuming transaction rollback covers them.
- **C#:** The listing excludes HTTP routing and the SQL backend. External notifications require an outbox rather than assuming transaction rollback covers them.

## Sources

- [Martin Fowler — Service Layer](https://martinfowler.com/eaaCatalog/serviceLayer.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
