# 016. Repository

The domain collection interface hides how objects are retrieved.

**Separate implementation comparison:** [094. FindById — implementation](094_find_by_id_implementation_comparision.en.md)

## Example

The repository receives two already materialized records: id=7, cents=100 and id=9, cents=250. Find id=9, then the missing id=10.

**Result** — The first lookup returns the original object with id=9; the second returns absence. The search itself does not create a new instance.

An in-memory sequence, matching a single integer id and choosing the first record for duplicates. The original object is returned, not a snapshot. This is not a general LINQ engine, an ORM, or a database index. The client's dataclass/record describes the Account fields; the search algorithm is implemented separately and in full.

LMX uses existing core facilities or an explicitly named compact group defined in the linked implementation comparison. Clients in other languages use actual language facilities or an installed library.

## LMX

```lmx
Repository:
    []@: rows
    int: id
    return: @
    Match:
        int: id
        @: row
        return: int
        accepts:
            return: row\int\id = id
    ---
    find:
        throws: copy(@FxThrows\predicate) copy(@partial\throws)
        @: found := findFirst(rows, partial(@Match\accepts, (id)))
        if: found\present != 0
            return: \found\value
        @: missing := 0
        return: missing
```

findFirst performs the single shared search; the local Match defines only domain-specific id equality. id is the explicit first input of Match; partial binds it before passing the unary predicate to findFirst. The shared search is not restricted by the key type. Maybe is explicitly converted to the client's previous contract: the original reference on success and a null reference on absence. The traversal body is not repeated in the client.

[Standalone listing](examples/lmx/016_repository.lm3)

## Python

```python
from dataclasses import dataclass

@dataclass
class Account:
    id: int
    cents: int

class Repository:
    def __init__(self, rows): self.rows = rows
    def find(self, id): return next((row for row in self.rows if row.id == id), None)
```

Actual dataclass and next(generator, default) are used. Implementation 094 is not imported.

[Standalone listing](examples/python/016_repository.py)

## C#

```csharp
#nullable enable
using System.Collections.Generic;
using System.Linq;
public sealed record Account(int Id, int Cents);
public sealed class Repository(IReadOnlyList<Account> rows) {
    public Account? Find(int id) => rows.FirstOrDefault(row => row.Id == id);
}
```

Actual LINQ FirstOrDefault; Account retains the Id and Cents fields.

[Standalone listing](examples/csharp/016_repository.cs)

## Comparison

The client supplies an account number. The repository chooses how to look it up and returns the object it finds. Switching from a scan to an index leaves the client call unchanged.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 258 | 18 |
| Python | 189 | 8 |
| C# | 227 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Python next](https://docs.python.org/3/library/functions.html#next) — Official contract; independent implementations were written for the stated comparison boundary.
- [LINQ FirstOrDefault](https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.firstordefault) — Official contract; independent implementations were written for the stated comparison boundary.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
