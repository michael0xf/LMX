# 033. Optimistic Offline Lock

When saving, check the version that was read and increment it atomically.

## Shared scenario

Two sessions have read id=7,version=4. The first saves 120; the second tries to save 150 with the old version=4.

**Expected observation:** The first UPDATE changes one row and advances the version to 5. The second changes zero rows and reports Conflict; 120 is retained.

**Comparison boundary:** Scenario core. A long-running user session does not hold a database lock. Retries, conflict merging, and atomicity across multiple aggregates are specified separately.

## LMX

```lmx
Save:
    @: db
    int: id
    int: version
    int: cents
    execute:
        throws: Conflict
        if: db\compareAndSet(id; version; cents) != 1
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

A long-running user session does not hold a database lock. Retries, conflict merging, and atomicity across multiple aggregates are specified separately.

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

A long-running user session does not hold a database lock. Retries, conflict merging, and atomicity across multiple aggregates are specified separately.

[Standalone listing](examples/csharp/033_optimistic_offline_lock.cs)

## LMX walkthrough

db.compareAndSet(id,expected,cents) is a single atomic UPDATE with WHERE id/version and version=version+1; it returns the row count. It is not separate read/check/write operations.

## Comparison

In every language, correctness is ensured by the same database operation; a local version check before an ordinary UPDATE would be a race.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 114 | 9 |
| Python | 100 | 3 |
| C# | 242 | 7 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Atomically check the observed version and increment it when saving.

**Scenario.** Two sessions read account 7 at version 4. Save 120, then try 150 with the stale version.

**Expected observation.** The first update affects one row and sets version 5; the second affects zero rows and raises Conflict. 120 remains.

**LMX.** compareAndSet is one atomic UPDATE with id/version predicate and version increment, returning affected rows; it is not read/check/write.

**Comparison.** The same database primitive provides correctness in every language. A local check before an unguarded UPDATE would race.

**Scope and limitations.** No database lock spans user think time. Retry, conflict merging and multi-aggregate atomicity need separate policy.

### Dependencies and execution boundaries

- **LMX:** compareAndSet is one atomic UPDATE with id/version predicate and version increment, returning affected rows; it is not read/check/write.
- **Python:** No database lock spans user think time. Retry, conflict merging and multi-aggregate atomicity need separate policy.
- **C#:** No database lock spans user think time. Retry, conflict merging and multi-aggregate atomicity need separate policy.

## Sources

- [Martin Fowler — Optimistic Offline Lock](https://martinfowler.com/eaaCatalog/optimisticOfflineLock.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
