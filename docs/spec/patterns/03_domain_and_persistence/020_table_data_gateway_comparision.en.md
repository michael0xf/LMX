# 020. Table Data Gateway

A single gateway serves all rows in a table.

## Shared scenario

Read the balance of row 7, then update the balance of row 9 to 200. SQL and parameters are concentrated in the gateway.

**Expected observation:** SELECT with id=7 and UPDATE with cents=200,id=9 are called; data is not inserted into the SQL text.

**Comparison boundary:** Scenario core. The ? syntax in the instructional driver is a positional placeholder; the adapter translates it into the particular database's syntax. The caller defines the transaction.

## LMX

```lmx
Accounts:
    @: db
    int: id
    int: cents
    return: int
    balance:
        return: db\scalar("SELECT cents FROM account WHERE id = ?"; id)
    update:
        return: db\execute("UPDATE account SET cents = ? WHERE id = ?"; cents; id)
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

The ? syntax in the instructional driver is a positional placeholder; the adapter translates it into the particular database's syntax. The caller defines the transaction.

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

The ? syntax in the instructional driver is a positional placeholder; the adapter translates it into the particular database's syntax. The caller defines the transaction.

[Standalone listing](examples/csharp/020_table_data_gateway.cs)

## LMX walkthrough

db.scalar(sql,id) and db.execute(sql,cents,id) are an explicitly supplied driver for parameterized queries. The SQL text is identical in all three variants.

## Comparison

LMX groups the operations in a structure, while Python and C# use a class. This is a table gateway, not an object representing a single row.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 169 | 9 |
| Python | 214 | 6 |
| C# | 280 | 8 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

One gateway serves every row in a table.

**Scenario.** Read account 7; update account 9 to 200 cents. Keep SQL and parameters in the gateway.

**Expected observation.** Run a parameterized SELECT for 7 and UPDATE for (200,9); do not concatenate values into SQL.

**LMX.** db.scalar and db.execute are explicit parameterized-driver methods, with identical SQL in all listings.

**Comparison.** An LMX Structure or a Python/C# class groups table-wide operations; this is not one object per row.

**Scope and limitations.** The teaching driver uses positional ? placeholders and adapts them for its database. Transactions belong to the caller.

### Dependencies and execution boundaries

- **LMX:** db.scalar and db.execute are explicit parameterized-driver methods, with identical SQL in all listings.
- **Python:** The teaching driver uses positional ? placeholders and adapts them for its database. Transactions belong to the caller.
- **C#:** The teaching driver uses positional ? placeholders and adapts them for its database. Transactions belong to the caller.

## Sources

- [Martin Fowler — Table Data Gateway](https://martinfowler.com/eaaCatalog/tableDataGateway.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
