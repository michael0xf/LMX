# 020. Table Data Gateway

A single gateway serves all rows in a table.

## Example

Read the balance of row 7, then update the balance of row 9 to 200. SQL and parameters are concentrated in the gateway.

**Result** — SELECT with id=7 and UPDATE with cents=200,id=9 are called; data is not inserted into the SQL text.

The ? syntax in the instructional driver is a positional placeholder; the adapter translates it into the particular database's syntax. The caller defines the transaction.

## LMX

```lmx
Accounts:
    @: db
    int: id
    int: cents
    return: int
    balance:
        return: db\scalar("SELECT cents FROM account WHERE id = ?" id)
    update:
        return: db\execute("UPDATE account SET cents = ? WHERE id = ?" cents id)
```

db.scalar(sql,id) and db.execute(sql,cents,id) are an explicitly supplied driver for parameterized queries. The SQL text is identical in all three variants.

[Standalone listing](examples/lmx/020_table_data_gateway.lm3)

## Python

```python
class Accounts:
    def __init__(self, db): self.db = db
    def balance(self, id):
        return self.db.scalar('SELECT cents FROM account WHERE id = ?', id)
    def update(self, id, cents):
        return self.db.execute('UPDATE account SET cents = ? WHERE id = ?', cents, id)
```

[Standalone listing](examples/python/020_table_data_gateway.py)

## C#

```csharp
public interface IDb {
    int Scalar(string sql,int id);
    int Execute(string sql,int cents,int id);
}
public sealed class Accounts(IDb db) {
    public int Balance(int id) => db.Scalar("SELECT cents FROM account WHERE id = ?",id);
    public int Update(int id,int cents) => db.Execute("UPDATE account SET cents = ? WHERE id = ?",cents,id);
}
```

[Standalone listing](examples/csharp/020_table_data_gateway.cs)

## Comparison

LMX groups the operations in a structure, while Python and C# use a class. This is a table gateway, not an object representing a single row.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 166 | 9 |
| Python | 214 | 6 |
| C# | 280 | 8 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Table Data Gateway](https://martinfowler.com/eaaCatalog/tableDataGateway.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
