# 033. Optimistic Offline Lock

When saving, check the version that was read and increment it atomically.

## Example

Two sessions have read id=7,version=4. The first saves 120; the second tries to save 150 with the old version=4.

**Result** — The first UPDATE changes one row and advances the version to 5. The second changes zero rows and reports Conflict; 120 is retained.

A long-running user session does not hold a database lock. Retries, conflict merging, and atomicity across multiple aggregates are specified separately.

## LMX

```lmx
Save:
    @: db
    int: id
    int: version
    int: cents
    execute:
        throws: Conflict
        if: db\compareAndSet(id version cents) != 1
            throw: Conflict()
```

db.compareAndSet(id,expected,cents) is a single atomic UPDATE with WHERE id/version and version=version+1; it returns the row count. It is not separate read/check/write operations.

[Standalone listing](examples/lmx/033_optimistic_offline_lock.lm3)

## Python

```python
def save(db, id, version, cents):
    if db.compare_and_set(id, version, cents) != 1:
        raise RuntimeError('conflict')
```

[Standalone listing](examples/python/033_optimistic_offline_lock.py)

## C#

```csharp
using System;
public interface IDb { int CompareAndSet(int id,int version,int cents); }
public static class Saves {
    public static void Save(IDb db,int id,int version,int cents) {
        if (db.CompareAndSet(id,version,cents)!=1) throw new InvalidOperationException("conflict");
    }
}
```

[Standalone listing](examples/csharp/033_optimistic_offline_lock.cs)

## Comparison

In every language, correctness is ensured by the same database operation; a local version check before an ordinary UPDATE would be a race.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 112 | 9 |
| Python | 100 | 3 |
| C# | 242 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Optimistic Offline Lock](https://martinfowler.com/eaaCatalog/optimisticOfflineLock.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
