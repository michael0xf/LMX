# 022. DAO — Data Access Object

Application code depends on access operations rather than storage internals.

## Shared scenario

One service reads the balance for id=7 through a DAO. Supply a database adapter returning 100, then a test DAO returning 25.

**Expected observation:** The service returns 100 and 25 without changing its implementation.

**Comparison boundary:** Scenario core. Interface checking does not guarantee the correctness of SQL or transactions. Adapter structures are created and supplied with dependencies explicitly.

## LMX

```lmx
DbDao:
    @: db
    int: id
    return: int
    readBalance:
        return: db\scalar("SELECT cents FROM account WHERE id = ?"; id)

FixedDao:
    int: id
    return: int
    readBalance:
        return: 25

Service:
    @: dao
    int: id
    return: int
    read:
        return: dao\readBalance(id)
```

The balance DAO is an ordinary supplied structure with a readBalance method. The DbDao implementation stores an explicitly specified db; FixedDao is intended for testing.

[Standalone listing](examples/lmx/022_dao.lm3)

## Python

```python
class DbDao:
    def __init__(self, db): self.db = db
    def read_balance(self, id):
        return self.db.scalar('SELECT cents FROM account WHERE id = ?', id)
class FixedDao:
    def read_balance(self, id): return 25
def read(dao, id):
    return dao.read_balance(id)
```

Interface checking does not guarantee the correctness of SQL or transactions. Adapter structures are created and supplied with dependencies explicitly.

[Standalone listing](examples/python/022_dao.py)

## C#

```csharp
public interface IDao { int ReadBalance(int id); }
public interface IDb { int Scalar(string sql,int id); }
public sealed class DbDao(IDb db) : IDao {
    public int ReadBalance(int id) => db.Scalar("SELECT cents FROM account WHERE id = ?",id);
}
public sealed class FixedDao : IDao {
    public int ReadBalance(int id) => 25;
}
public static class Service {
    public static int Read(IDao dao,int id) => dao.ReadBalance(id);
}
```

Interface checking does not guarantee the correctness of SQL or transactions. Adapter structures are created and supplied with dependencies explicitly.

[Standalone listing](examples/csharp/022_dao.cs)

## LMX walkthrough

The balance DAO is an ordinary supplied structure with a readBalance method. The DbDao implementation stores an explicitly specified db; FixedDao is intended for testing.

## Comparison

LMX structural compatibility, Python duck typing, and the C# interface express the same boundary. The DAO here returns a scalar, whereas a Repository usually provides a domain collection.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 198 | 17 |
| Python | 214 | 8 |
| C# | 349 | 11 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Application code depends on access operations rather than storage details.

**Scenario.** Call the same service with a database DAO returning 100 and a test DAO returning 25.

**Expected observation.** The service returns 100 and 25 without modification.

**LMX.** The DAO is an explicitly passed Structure with readBalance. DbDao has an explicit database dependency; FixedDao is a test adapter.

**Comparison.** LMX structural compatibility, Python duck typing and a C# interface express the boundary. This scalar DAO differs from a domain collection Repository.

**Scope and limitations.** Interface admission does not establish SQL correctness or transaction guarantees; adapters and dependencies are supplied explicitly.

### Dependencies and execution boundaries

- **LMX:** The DAO is an explicitly passed Structure with readBalance. DbDao has an explicit database dependency; FixedDao is a test adapter.
- **Python:** Interface admission does not establish SQL correctness or transaction guarantees; adapters and dependencies are supplied explicitly.
- **C#:** Interface admission does not establish SQL correctness or transaction guarantees; adapters and dependencies are supplied explicitly.

## Sources

- [Oracle — Core J2EE Patterns: Data Access Object](https://www.oracle.com/java/technologies/dataaccessobject.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
