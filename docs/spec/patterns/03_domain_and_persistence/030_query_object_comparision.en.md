# 030. Query Object

Represent a query as data and translate it centrally into parameterized SQL.

## Shared scenario

A range object with min=100,max=200 selects rows whose cents fall within the inclusive bounds.

**Expected observation:** The driver receives SQL with two placeholders and the parameters (100,200); the data 99,100,200,201 yields two matching rows.

**Comparison boundary:** Scenario core. Only the range grammar for a single column is specified; this is not a universal SQL AST. The min<=max check is performed in all three variants.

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
        return: db\query("SELECT id,cents FROM account WHERE cents BETWEEN ? AND ?"; minimum; maximum)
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

Only the range grammar for a single column is specified; this is not a universal SQL AST. The min<=max check is performed in all three variants.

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

Only the range grammar for a single column is specified; this is not a universal SQL AST. The min<=max check is performed in all three variants.

[Standalone listing](examples/csharp/030_query_object.cs)

## LMX walkthrough

The query fields are ordinary data; execute interprets them. db.query(sql,min,max) is an explicit adapter; the result is an array of rows.

## Comparison

A query object need not build a string through concatenation. All implementations keep values separate from SQL.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 178 | 10 |
| Python | 254 | 8 |
| C# | 294 | 8 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Represent a query as data and translate it to parameterized SQL.

**Scenario.** A range query [100,200] filters balances inclusively.

**Expected observation.** The driver receives two placeholders and parameters (100,200); values 99,100,200,201 yield two rows.

**LMX.** Query fields are data; execute interprets them. db.query is an explicitly supplied adapter returning rows.

**Comparison.** Every implementation keeps parameters separate from SQL text.

**Scope and limitations.** Only a one-column range grammar is provided, not a universal SQL AST. Every version rejects minimum>maximum.

### Dependencies and execution boundaries

- **LMX:** Query fields are data; execute interprets them. db.query is an explicitly supplied adapter returning rows.
- **Python:** Only a one-column range grammar is provided, not a universal SQL AST. Every version rejects minimum>maximum.
- **C#:** Only a one-column range grammar is provided, not a universal SQL AST. Every version rejects minimum>maximum.

## Sources

- [Martin Fowler — Query Object](https://martinfowler.com/eaaCatalog/queryObject.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
