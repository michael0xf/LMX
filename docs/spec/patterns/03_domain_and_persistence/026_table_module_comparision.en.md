# 026. Table Module

One module computes business logic over all the rows in a set.

## Shared scenario

The table contains rows quantity=2,price=10 and quantity=3,price=7. The module computes the order total.

**Expected observation:** The total is 41; the rows remain unchanged.

**Comparison boundary:** Scenario core. Tax, rounding, and overflow are excluded by the agreed range of integer inputs. SQL and DataTable are not required to demonstrate Table Module.

## LMX

```lmx
OrderTable:
    []@: rows
    return: int
    total:
        int: result 0
        int: i 0
        while: i < length(rows)
            @: row rows[i]
            result += row\quantity * row\price
            i += 1
        return: result
```

rows is an array of quantity/price structures. A single method serves the entire set without creating a domain object for every row.

[Standalone listing](examples/lmx/026_table_module.lm3)

## Python

```python
class OrderTable:
    def __init__(self, rows): self.rows = rows
    def total(self):
        result = 0
        for row in self.rows:
            result += row['quantity'] * row['price']
        return result
```

Tax, rounding, and overflow are excluded by the agreed range of integer inputs. SQL and DataTable are not required to demonstrate Table Module.

[Standalone listing](examples/python/026_table_module.py)

## C#

```csharp
using System.Collections.Generic;
public sealed record Row(int Quantity,int Price);
public sealed class OrderTable(IReadOnlyList<Row> rows) {
    public int Total() {
        int result=0;
        foreach (var row in rows) result += row.Quantity*row.Price;
        return result;
    }
}
```

Tax, rounding, and overflow are excluded by the agreed range of integer inputs. SQL and DataTable are not required to demonstrate Table Module.

[Standalone listing](examples/csharp/026_table_module.cs)

## LMX walkthrough

rows is an array of quantity/price structures. A single method serves the entire set without creating a domain object for every row.

## Comparison

LMX and Python iterate over the rows; C# uses a loop with the same multiplication and addition. What matters here is the unit in which the logic is organized, not the collection type.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 131 | 11 |
| Python | 142 | 7 |
| C# | 224 | 9 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

One module applies business logic to a complete row set.

**Scenario.** Rows (quantity=2,price=10) and (quantity=3,price=7) form an order.

**Expected observation.** Total is 41; input rows remain unchanged.

**LMX.** rows is an Array of quantity/price Structures. One module owns the operation over the table.

**Comparison.** All versions perform the same multiply-and-sum loop; organization, not collection syntax, defines the pattern.

**Scope and limitations.** Inputs are bounded integers without overflow. Tax and rounding are excluded. SQL and DataTable are not required to demonstrate a Table Module.

### Dependencies and execution boundaries

- **LMX:** rows is an Array of quantity/price Structures. One module owns the operation over the table.
- **Python:** Inputs are bounded integers without overflow. Tax and rounding are excluded. SQL and DataTable are not required to demonstrate a Table Module.
- **C#:** Inputs are bounded integers without overflow. Tax and rounding are excluded. SQL and DataTable are not required to demonstrate a Table Module.

## Sources

- [Martin Fowler — Table Module](https://martinfowler.com/eaaCatalog/tableModule.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
