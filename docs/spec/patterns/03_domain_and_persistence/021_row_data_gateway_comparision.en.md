# 021. Row Data Gateway

A single-row gateway stores its key and values, but not domain rules.

## Shared scenario

The gateway for row id=7 receives the new value cents=150 and calls update.

**Expected observation:** UPDATE receives the parameters (150,7). The gateway contains no available-balance or debit rule.

**Comparison boundary:** Scenario core. A separate finder and retrieval of the SQL result are not shown. A concurrent update without a version may overwrite someone else's change.

## LMX

```lmx
Row:
    @: db
    int: id 7
    int: cents 150
    return: int
    update:
        return: node\db\execute("UPDATE account SET cents = ? WHERE id = ?"; node\cents; node\id)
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

A separate finder and retrieval of the SQL result are not shown. A concurrent update without a version may overwrite someone else's change.

[Standalone listing](examples/python/021_row_data_gateway.py)

## C#

```csharp
public interface IDb { int Execute(string sql,int cents,int id); }
public sealed class RowGateway(IDb db,int id,int cents) {
    public int Cents { get; set; } = cents;
    public int Update() => db.Execute("UPDATE account SET cents = ? WHERE id = ?",Cents,id);
}
```

A separate finder and retrieval of the SQL result are not shown. A concurrent update without a version may overwrite someone else's change.

[Standalone listing](examples/csharp/021_row_data_gateway.cs)

## LMX walkthrough

node selects the gateway's stored id/cents. External code can change a field through explicit assignment before update.

## Comparison

One instance per row distinguishes this variant from Table Data Gateway; the absence of a domain debit distinguishes it from Active Record.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 121 | 7 |
| Python | 176 | 5 |
| C# | 214 | 5 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A gateway for one row stores its key and values, without domain rules.

**Scenario.** For row 7, set cents to 150 and call update.

**Expected observation.** UPDATE receives (150,7); there is no balance validation or debit rule.

**LMX.** node selects the stored row fields. Client code explicitly edits cents before update.

**Comparison.** One gateway per row distinguishes this from Table Data Gateway; the absence of business operations distinguishes it from Active Record.

**Scope and limitations.** Finder construction and query results are omitted. Without a version check, concurrent updates can overwrite each other.

### Dependencies and execution boundaries

- **LMX:** node selects the stored row fields. Client code explicitly edits cents before update.
- **Python:** Finder construction and query results are omitted. Without a version check, concurrent updates can overwrite each other.
- **C#:** Finder construction and query results are omitted. Without a version check, concurrent updates can overwrite each other.

## Sources

- [Martin Fowler — Row Data Gateway](https://martinfowler.com/eaaCatalog/rowDataGateway.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
