# 022. DAO — Data Access Object

Application code depends on access operations rather than storage internals.

## Example

One service reads the balance for id=7 through a DAO. Supply a database adapter returning 100, then a test DAO returning 25.

**Result** — The service returns 100 and 25 without changing its implementation.

Interface checking does not guarantee the correctness of SQL or transactions. Adapter structures are created and supplied with dependencies explicitly.

## LMX

```lmx
DbDao:
    @: db
    int: id
    return: int
    readBalance:
        return: db\scalar("SELECT cents FROM account WHERE id = ?" id)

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

[Standalone listing](examples/csharp/022_dao.cs)

## Comparison

LMX structural compatibility, Python duck typing, and the C# interface express the same boundary. The DAO here returns a scalar, whereas a Repository usually provides a domain collection.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 197 | 17 |
| Python | 214 | 8 |
| C# | 349 | 11 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Oracle — Core J2EE Patterns: Data Access Object](https://www.oracle.com/java/technologies/dataaccessobject.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
