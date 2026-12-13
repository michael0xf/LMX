# 017. Unit of Work

Accumulate changes and write them in a single transaction.

## Example

Mark id=7 with the values 120, then 130, and id=9 with 200; run flush. Marking the same id again replaces the previous change.

**Result** — There are no database writes before flush. A successful flush writes (7,130),(9,200) in a single transaction and clears dirty. On an exception, dirty is retained and the database is rolled back.

The map preserves the order of first insertion. The atomic port guarantees commit on normal return and rollback on an exception; nested transactions and change detection through setter interception are not shown.

## LMX

```lmx
Work:
    @: dirty
    @: db
    int: id
    int: cents
    mark:
        node\@\dirty\set(id cents)
    writeAll:
        @: rows := node\@\dirty\entries()
        int: i := 0
        while: i < length(rows)
            @: row := rows[i]
            node\@\db\upsert(row\int\id row\int\cents)
            i += 1
    ---
    flush:
        node\@\db\atomic(body := writeAll)
        node\@\dirty\clear()
```

dirty is an explicitly supplied ordinary map with set/entries/clear; db is a port with upsert/atomic. atomic calls the callback once within a transaction; the adapter implements commit/rollback. node selects the state of this Unit of Work. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract.

[Standalone listing](examples/lmx/017_unit_of_work.lm3)

## Python

```python
class UnitOfWork:
    def __init__(self, db):
        self.db, self.dirty = db, {}
    def mark(self, id, cents):
        self.dirty[id] = cents
    def flush(self):
        def write_all():
            for id, cents in self.dirty.items():
                self.db.upsert(id, cents)
        self.db.atomic(write_all)
        self.dirty.clear()
```

[Standalone listing](examples/python/017_unit_of_work.py)

## C#

```csharp
using System;
using System.Collections.Generic;
public interface IDb {
    void Upsert(int id, int cents);
    void Atomic(Action body);
}
public sealed class UnitOfWork(IDb db) {
    readonly Dictionary<int,int> dirty = new();
    public void Mark(int id, int cents) => dirty[id] = cents;
    public void Flush() {
        db.Atomic(() => { foreach (var row in dirty) db.Upsert(row.Key,row.Value); });
        dirty.Clear();
    }
}
```

[Standalone listing](examples/csharp/017_unit_of_work.cs)

## Comparison

Python uses dict, C# uses Dictionary, and LMX uses the supplied map. In all three versions, atomicity belongs to the same db.atomic contract.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 224 | 18 |
| Python | 233 | 11 |
| C# | 339 | 14 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Unit of Work](https://martinfowler.com/eaaCatalog/unitOfWork.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
