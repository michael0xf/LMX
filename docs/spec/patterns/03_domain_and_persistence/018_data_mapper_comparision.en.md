# 018. Data Mapper

Conversion between a row schema and an independent domain representation.

## Shared scenario

The database contains the row [7,1250]; the domain object has named fields id and cents. Load it, then save cents=1300.

**Expected observation:** After load: id=7,cents=1250. After save, rowStore contains the row [7,1300]. The domain object contains no database reference.

**Comparison boundary:** Scenario core. An example with one table and two integer columns. Nullability, schema migrations, relationships, and the SQL driver require a separate adapter.

## LMX

```lmx
independent: AccountData:
    int: id 0
    int: cents 0

Mapper:
    @: rowStore
    int: id
    @: account
    return: @
    load:
        @: row rowStore\read(id)
        @: result (int: id 0; int: cents 0)
        result\id := row[0]
        result\cents := row[1]
        return: result
    save:
        rowStore\write(account\id; account\cents)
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

An example with one table and two integer columns. Nullability, schema migrations, relationships, and the SQL driver require a separate adapter.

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

An example with one table and two integer columns. Nullability, schema migrations, relationships, and the SQL driver require a separate adapter.

[Standalone listing](examples/csharp/018_data_mapper.cs)

## LMX walkthrough

rowStore.read(id) returns an array of two int values; write(id,cents) stores such a row. AccountData is an independent template of ready-made primitive fields. load copies it and explicitly writes id/cents into the result slots; the domain object does not contain rowStore.

## Comparison

Mapping resides in a separate component in every language. Creating a record/dataclass in the reference implementations corresponds to creating an ordinary LMX Structure.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 245 | 17 |
| Python | 260 | 13 |
| C# | 302 | 15 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Map stored rows to a persistence-independent domain representation.

**Scenario.** Load row [7,1250], then save a domain account with cents=1300.

**Expected observation.** load yields id=7,cents=1250; save writes [7,1300]. The domain object holds no database reference.

**LMX.** rowStore.read(id) returns two ints; write(id,cents) persists the row. AccountData is an independent template of ready primitive fields. load copies it and explicitly replaces result slots with id/cents; the domain object has no rowStore reference.

**Comparison.** Every version separates mapping from the domain object. Records/dataclasses correspond to the ordinary LMX Structure.

**Scope and limitations.** One table and two integer columns only. Nulls, schema changes, relationships and the SQL driver need an adapter.

### Dependencies and execution boundaries

- **LMX:** rowStore.read(id) returns two ints; write(id,cents) persists the row. AccountData is an independent template of ready primitive fields. load copies it and explicitly replaces result slots with id/cents; the domain object has no rowStore reference.
- **Python:** One table and two integer columns only. Nulls, schema changes, relationships and the SQL driver need an adapter.
- **C#:** One table and two integer columns only. Nulls, schema changes, relationships and the SQL driver need an adapter.

## Sources

- [Martin Fowler — Data Mapper](https://martinfowler.com/eaaCatalog/dataMapper.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
