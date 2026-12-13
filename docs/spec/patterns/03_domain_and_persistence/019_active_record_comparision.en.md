# 019. Active Record

The row object contains its data, a domain operation, and persistence.

## Example

The account id=7,cents=100 performs debit(30), then save. A subsequent attempt to debit(80) is rejected.

**Result** — After the first debit the value is 70; save writes (7,70). The invalid debit neither changes 70 nor writes to the database.

Debit and save are separate calls. The example promises neither an automatic transaction, rollback of the local object, nor concurrency protection.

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

State is updated through node\cents. db is an explicitly specified upsert(id,cents) port. Debit and Save belong to the same actual DATA.

[Standalone listing](examples/lmx/019_active_record.lm3)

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

[Standalone listing](examples/python/019_active_record.py)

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

[Standalone listing](examples/csharp/019_active_record.cs)

## Comparison

Active Record combines debit rules and persistence in one object. Unlike Data Mapper, the object knows its storage port.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 176 | 13 |
| Python | 229 | 8 |
| C# | 300 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Active Record](https://martinfowler.com/eaaCatalog/activeRecord.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
