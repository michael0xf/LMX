# 030. Query Object

Represent a query as data and translate it centrally into parameterized SQL.

## Example

A range object with min=100,max=200 selects rows whose cents fall within the inclusive bounds.

**Result** — The driver receives SQL with two placeholders and the parameters (100,200); the data 99,100,200,201 yields two matching rows.

Only the range grammar for a single column is specified; this is not a universal SQL AST. The min<=max check is performed in all three variants.

## LMX

```lmx
RangeQuery:
    int: minimum
    int: maximum
    @: db
    return: @
    execute:
        throws: Range
        if: minimum > maximum
            throw: Range()
        return: db\query("SELECT id,cents FROM account WHERE cents BETWEEN ? AND ?" minimum maximum)
```

The query fields are ordinary data; execute interprets them. db.query(sql,min,max) is an explicit adapter; the result is an array of rows.

[Standalone listing](examples/lmx/030_query_object.lm3)

## Python

```python
from dataclasses import dataclass
@dataclass(frozen=True)
class RangeQuery:
    minimum: int
    maximum: int
    def execute(self, db):
        if self.minimum > self.maximum: raise ValueError('range')
        return db.query('SELECT id,cents FROM account WHERE cents BETWEEN ? AND ?', self.minimum, self.maximum)
```

[Standalone listing](examples/python/030_query_object.py)

## C#

```csharp
using System;
public interface IDb { object Query(string sql,int minimum,int maximum); }
public sealed record RangeQuery(int Minimum,int Maximum) {
    public object Execute(IDb db) {
        if (Minimum>Maximum) throw new ArgumentException("range");
        return db.Query("SELECT id,cents FROM account WHERE cents BETWEEN ? AND ?",Minimum,Maximum);
    }
}
```

[Standalone listing](examples/csharp/030_query_object.cs)

## Comparison

A query object need not build a string through concatenation. All implementations keep values separate from SQL.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 176 | 10 |
| Python | 254 | 8 |
| C# | 294 | 8 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Query Object](https://martinfowler.com/eaaCatalog/queryObject.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
