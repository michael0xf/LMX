# 018. Data Mapper

Conversion between a row schema and an independent domain representation.

## Example

The database contains the row [7,1250]; the domain object has named fields id and cents. Load it, then save cents=1300.

**Result** — After load: id=7,cents=1250. After save, rowStore contains the row [7,1300]. The domain object contains no database reference.

An example with one table and two integer columns. Nullability, schema migrations, relationships, and the SQL driver require a separate adapter.

## LMX

```lmx
independent: AccountData:
    int: id := 0
    int: cents := 0

Mapper:
    @: rowStore
    int: id
    @: account
    return: @
    load:
        @: row := rowStore\read(id)
        @: result := (int: id := 0; int: cents := 0)
        result\int\id := row[0]
        result\int\cents := row[1]
        return: result
    save:
        rowStore\write(account\int\id account\int\cents)
        return: account
```

rowStore.read(id) returns an array of two int values; write(id,cents) stores such a row. AccountData is an independent template of ready-made primitive fields. load copies it and explicitly writes id/cents into the result slots; the domain object does not contain rowStore.

[Standalone listing](examples/lmx/018_data_mapper.lm3)

## Python

```python
from dataclasses import dataclass
@dataclass
class Account:
    id: int
    cents: int
class Mapper:
    def __init__(self, rows): self.rows = rows
    def load(self, id):
        row = self.rows.read(id)
        return Account(row[0], row[1])
    def save(self, account):
        self.rows.write(account.id, account.cents)
        return account
```

[Standalone listing](examples/python/018_data_mapper.py)

## C#

```csharp
public sealed record Account(int Id, int Cents);
public interface IRows {
    int[] Read(int id);
    void Write(int id, int cents);
}
public sealed class Mapper(IRows rows) {
    public Account Load(int id) {
        int[] row = rows.Read(id);
        return new Account(row[0],row[1]);
    }
    public Account Save(Account value) {
        rows.Write(value.Id,value.Cents);
        return value;
    }
}
```

[Standalone listing](examples/csharp/018_data_mapper.cs)

## Comparison

Mapping resides in a separate component in every language. Creating a record/dataclass in the reference implementations corresponds to creating an ordinary LMX Structure.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 244 | 17 |
| Python | 260 | 13 |
| C# | 302 | 15 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Data Mapper](https://martinfowler.com/eaaCatalog/dataMapper.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
