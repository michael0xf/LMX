# 019. Active Record

The row object contains its data, a domain operation, and persistence.

## Shared scenario

The account id=7,cents=100 performs debit(30), then save. A subsequent attempt to debit(80) is rejected.

**Expected observation:** After the first debit the value is 70; save writes (7,70). The invalid debit neither changes 70 nor writes to the database.

**Comparison boundary:** Scenario core. Debit and save are separate calls. The example promises neither an automatic transaction, rollback of the local object, nor concurrency protection.

## LMX

```lmx
Account:
    int: id 7
    int: cents 100
    @: db
    int: amount
    debit:
        throws: Funds
        if: amount < 0 || amount > node\cents
            throw: Funds()
        node\cents -= amount
    save:
        node\db\upsert(node\id; node\cents)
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

Debit and save are separate calls. The example promises neither an automatic transaction, rollback of the local object, nor concurrency protection.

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

Debit and save are separate calls. The example promises neither an automatic transaction, rollback of the local object, nor concurrency protection.

[Standalone listing](examples/csharp/019_active_record.cs)

## LMX walkthrough

State is updated through node\cents. db is an explicitly specified upsert(id,cents) port. Debit and Save belong to the same actual DATA.

## Comparison

Active Record combines debit rules and persistence in one object. Unlike Data Mapper, the object knows its storage port.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 159 | 12 |
| Python | 229 | 8 |
| C# | 300 | 10 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A row object owns data, domain behavior and persistence.

**Scenario.** Account 7 starts with 100 cents: debit 30, save, then try to debit 80.

**Expected observation.** 70 is persisted; the invalid second debit leaves 70 unchanged and performs no write.

**LMX.** Persistent object state is updated through node. db explicitly supplies upsert. Debit and Save belong to the same actual DATA.

**Comparison.** Unlike Data Mapper, the domain object knows its storage port.

**Scope and limitations.** Debit and save are separate operations; no implicit transaction, in-memory rollback or concurrency protection is promised.

### Dependencies and execution boundaries

- **LMX:** Persistent object state is updated through node. db explicitly supplies upsert. Debit and Save belong to the same actual DATA.
- **Python:** Debit and save are separate operations; no implicit transaction, in-memory rollback or concurrency protection is promised.
- **C#:** Debit and save are separate operations; no implicit transaction, in-memory rollback or concurrency protection is promised.

## Sources

- [Martin Fowler — Active Record](https://martinfowler.com/eaaCatalog/activeRecord.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
