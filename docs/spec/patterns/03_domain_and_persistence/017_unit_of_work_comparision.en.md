# 017. Unit of Work

Accumulate changes and write them in a single transaction.

## Shared scenario

Mark id=7 with the values 120, then 130, and id=9 with 200; run flush. Marking the same id again replaces the previous change.

**Expected observation:** There are no database writes before flush. A successful flush writes (7,130),(9,200) in a single transaction and clears dirty. On an exception, dirty is retained and the database is rolled back.

**Comparison boundary:** Scenario core. The map preserves the order of first insertion. The atomic port guarantees commit on normal return and rollback on an exception; nested transactions and change detection through setter interception are not shown.

## LMX

```lmx
Work:
    @: dirty
    @: db
    int: id
    int: cents
    mark:
        node\dirty\set(id; cents)
    writeAll:
        @: rows node\dirty\entries()
        int: i 0
        while: i < length(rows)
            @: row rows[i]
            node\db\upsert(row\id; row\cents)
            i += 1
    ---
    flush:
        node\db\atomic(body := writeAll)
        node\dirty\clear()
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

The map preserves the order of first insertion. The atomic port guarantees commit on normal return and rollback on an exception; nested transactions and change detection through setter interception are not shown.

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

The map preserves the order of first insertion. The atomic port guarantees commit on normal return and rollback on an exception; nested transactions and change detection through setter interception are not shown.

[Standalone listing](examples/csharp/017_unit_of_work.cs)

## LMX walkthrough

dirty is an explicitly supplied ordinary map with set/entries/clear; db is a port with upsert/atomic. atomic calls the callback once within a transaction; the adapter implements commit/rollback. node selects the state of this Unit of Work. The formal parameter names of these ports are fixed in the example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), consume(payload: @), according to the corresponding listing. Explicit `@Struct` supplies the address of the structure or method; a named actual selects an existing DATA location and follows that location's consumption contract.

## Comparison

Python uses dict, C# uses Dictionary, and LMX uses the supplied map. In all three versions, atomicity belongs to the same db.atomic contract.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 226 | 18 |
| Python | 233 | 11 |
| C# | 339 | 14 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Accumulate changes and flush them in one transaction.

**Scenario.** Mark account 7 as 120 then 130, mark account 9 as 200, then flush. Repeated IDs replace their pending value.

**Expected observation.** No writes before flush. A successful transaction writes (7,130),(9,200) and clears dirty; failure rolls back and retains dirty.

**LMX.** dirty is an explicitly supplied map with set/entries/clear; db supplies upsert/atomic. atomic invokes the callback once and owns commit/rollback. node selects this unit of work state. Relevant port formal names are fixed by this example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), and consume(payload: @), as applicable. Explicit `@Struct` supplies the address of a structure or method; a named actual selects an existing DATA place and follows its consumption contract.

**Comparison.** Python dict, C# Dictionary and an LMX map serve the same job. All three depend on the same transaction contract.

**Scope and limitations.** Insertion order is preserved. atomic commits normal completion and rolls back exceptions. Nested transactions and automatic setter tracking are outside scope.

### Dependencies and execution boundaries

- **LMX:** dirty is an explicitly supplied map with set/entries/clear; db supplies upsert/atomic. atomic invokes the callback once and owns commit/rollback. node selects this unit of work state. Relevant port formal names are fixed by this example: atomic(body: @), save(account: @), publish(event: @) or publish(ticket: @), and consume(payload: @), as applicable. Explicit `@Struct` supplies the address of a structure or method; a named actual selects an existing DATA place and follows its consumption contract.
- **Python:** Insertion order is preserved. atomic commits normal completion and rolls back exceptions. Nested transactions and automatic setter tracking are outside scope.
- **C#:** Insertion order is preserved. atomic commits normal completion and rolls back exceptions. Nested transactions and automatic setter tracking are outside scope.

## Sources

- [Martin Fowler — Unit of Work](https://martinfowler.com/eaaCatalog/unitOfWork.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
