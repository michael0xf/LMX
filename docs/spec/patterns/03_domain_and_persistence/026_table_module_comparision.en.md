# 026. Table Module

One module computes business logic over all the rows in a set.

## Example

The table contains rows quantity=2,price=10 and quantity=3,price=7. The module computes the order total.

**Result** — The total is 41; the rows remain unchanged.

Tax, rounding, and overflow are excluded by the agreed range of integer inputs. SQL and DataTable are not required to demonstrate Table Module.

## LMX

```lmx
OrderTable:
    []@: rows
    return: int
    total:
        int: result := 0
        int: i := 0
        while: i < length(rows)
            @: row := rows[i]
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

[Standalone listing](examples/csharp/026_table_module.cs)

## Comparison

LMX and Python iterate over the rows; C# uses a loop with the same multiplication and addition. What matters here is the unit in which the logic is organized, not the collection type.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 131 | 11 |
| Python | 142 | 7 |
| C# | 224 | 9 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Table Module](https://martinfowler.com/eaaCatalog/tableModule.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
