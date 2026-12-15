# 025. Transaction Script

One procedure organizes one application request.

## Example

Transfer 30 from account 1, which has 100 units, to account 2, which has 20 units; then attempt an invalid transfer of 200 in a separate transaction.

**Result** — The first request atomically produces 70 and 50. The second leaves the balances unchanged and reports Funds.

The same atomicity and locking contract is specified for all variants. Exceptions roll back the database, but not arbitrary external effects.

## LMX

```lmx
Transfer:
    db :@
    int: fromId toId amount
    body:
        throws: Funds
        int: a := db\readLocked(fromId), b := db\readLocked(toId)
        if: amount < 0 || fromId = toId || a < amount
            throw: Funds()
        db\write(fromId, a - amount)
        db\write(toId, b + amount)
    execute:
        throws: Funds
        db\atomic(@body)
```

`atomic` calls `body()` synchronously. Omitted inputs take their values from the active `execute` frame with the same header. `readLocked` holds the locks until the transaction ends. This case assumes `fromId < toId`. General transfers need a consistent locking order.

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

[Standalone listing](examples/csharp/025_transaction_script.cs)

## Comparison

The rule and the sequence of database operations reside in a single procedure in each language. Domain model objects are not required for this pattern.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 232 | 13 |
| Python | 222 | 8 |
| C# | 387 | 16 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Transaction Script](https://martinfowler.com/eaaCatalog/transactionScript.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
