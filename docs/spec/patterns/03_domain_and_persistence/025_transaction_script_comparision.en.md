# 025. Transaction Script

One procedure organizes one application request.

## Shared scenario

Transfer 30 from account 1, which has 100 units, to account 2, which has 20 units; then attempt an invalid transfer of 200 in a separate transaction.

**Expected observation:** The first request atomically produces 70 and 50. The second leaves the balances unchanged and reports Funds.

**Comparison boundary:** Scenario core. The same atomicity and locking contract is specified for all variants. Exceptions roll back the database, but not arbitrary external effects.

## LMX

```lmx
Transfer:
    @: db
    int: fromId
    int: toId
    int: amount
    body:
        throws: Funds
        int: a db\readLocked(fromId)
        int: b db\readLocked(toId)
        if: amount < 0 || fromId = toId || a < amount
            throw: Funds()
        db\write(fromId; a - amount)
        db\write(toId; b + amount)
    execute:
        throws: copy(@partial\throws)
        db\atomic(body := partial(@body; (db; fromId; toId; amount)))
```

db.atomic calls body synchronously; readLocked locks the required row until the transaction ends. In the scenario, fromId < toId; the general case requires a consistent acquisition order. All db methods form an adapter port. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract.

[Standalone listing](examples/lmx/025_transaction_script.lm3)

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

The same atomicity and locking contract is specified for all variants. Exceptions roll back the database, but not arbitrary external effects.

[Standalone listing](examples/python/025_transaction_script.py)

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

The same atomicity and locking contract is specified for all variants. Exceptions roll back the database, but not arbitrary external effects.

[Standalone listing](examples/csharp/025_transaction_script.cs)

## LMX walkthrough

db.atomic calls body synchronously; readLocked locks the required row until the transaction ends. In the scenario, fromId < toId; the general case requires a consistent acquisition order. All db methods form an adapter port. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract.

## Comparison

The rule and the sequence of database operations reside in a single procedure in each language. Domain model objects are not required for this pattern.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 294 | 16 |
| Python | 222 | 8 |
| C# | 387 | 16 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

One procedure handles one application request.

**Scenario.** Transfer 30 from account 1 (100) to account 2 (20), then attempt 200 in a separate transaction.

**Expected observation.** The first request atomically produces 70 and 50; the second raises Funds and changes neither balance.

**LMX.** db.atomic runs body synchronously; readLocked holds each row lock to transaction end. This scenario uses fromId < toId; a general API needs consistent lock ordering. These are adapter methods. Relevant port formal names are fixed by this example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), and consume(payload: @), as applicable. Explicit `@Struct` supplies the address of a structure or method; a named actual selects an existing DATA place and follows its consumption contract.

**Comparison.** Each language places the request rule and database sequence in one procedure; a rich domain object hierarchy is unnecessary.

**Scope and limitations.** All versions use the same atomicity and locking contract. Rollback covers database changes, not arbitrary external effects.

### Dependencies and execution boundaries

- **LMX:** db.atomic runs body synchronously; readLocked holds each row lock to transaction end. This scenario uses fromId < toId; a general API needs consistent lock ordering. These are adapter methods. Relevant port formal names are fixed by this example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), and consume(payload: @), as applicable. Explicit `@Struct` supplies the address of a structure or method; a named actual selects an existing DATA place and follows its consumption contract.
- **Python:** All versions use the same atomicity and locking contract. Rollback covers database changes, not arbitrary external effects.
- **C#:** All versions use the same atomicity and locking contract. Rollback covers database changes, not arbitrary external effects.

## Sources

- [Martin Fowler — Transaction Script](https://martinfowler.com/eaaCatalog/transactionScript.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
