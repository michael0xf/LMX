# 021. Row Data Gateway

A single-row gateway stores its key and values, but not domain rules.

## Example

The gateway for row id=7 receives the new value cents=150 and calls update.

**Result** — UPDATE receives the parameters (150,7). The gateway contains no available-balance or debit rule.

A separate finder and retrieval of the SQL result are not shown. A concurrent update without a version may overwrite someone else's change.

## LMX

```lmx
Row:
    @: db
    int:
        id := 7
        cents := 150
    return: int
    update:
        return: node\@\db\execute("UPDATE account SET cents = ? WHERE id = ?" node\int\cents node\int\id)
```

node selects the gateway's stored id/cents. External code can change a field through explicit assignment before update.

[Standalone listing](examples/lmx/021_row_data_gateway.lm3)

## Python

```python
class RowGateway:
    def __init__(self, db, id, cents):
        self.db, self.id, self.cents = db, id, cents
    def update(self):
        return self.db.execute('UPDATE account SET cents = ? WHERE id = ?', self.cents, self.id)
```

[Standalone listing](examples/python/021_row_data_gateway.py)

## C#

```csharp
public interface IDb { int Execute(string sql,int cents,int id); }
public sealed class RowGateway(IDb db,int id,int cents) {
    public int Cents { get; set; } = cents;
    public int Update() => db.Execute("UPDATE account SET cents = ? WHERE id = ?",Cents,id);
}
```

[Standalone listing](examples/csharp/021_row_data_gateway.cs)

## Comparison

One instance per row distinguishes this variant from Table Data Gateway; the absence of a domain debit distinguishes it from Active Record.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 129 | 8 |
| Python | 176 | 5 |
| C# | 214 | 5 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Row Data Gateway](https://martinfowler.com/eaaCatalog/rowDataGateway.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
