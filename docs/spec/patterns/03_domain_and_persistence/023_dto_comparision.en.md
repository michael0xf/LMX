# 023. DTO — Data Transfer Object

Collect the permitted fields into a single transferable value.

## Example

The domain record has id=7, cents=1250, and a secret token field. The export projection selects only id and cents.

**Result** — The result contains exactly id=7 and cents=1250; neither token nor the domain object's methods enter the DTO.

The listing does not execute a network round trip. The transport profile specifies encoding, versioning, and admission; the absence of methods alone does not make a DTO a Value Object.

## LMX

```lmx
independent: AccountDto:
    int: id := 0
    int: cents := 0

Export:
    @: account
    return: @
    dto:
        return: (merge(@AccountDto, (int: id := account\int\id; int: cents := account\int\cents)))
```

AccountDto is an independent template of two ready-made primitive fields. dto copies it, explicitly writes the computed values into the slots, and returns the completed DTO. The LMX HTTP profile already carries application/lmx; projection precedes serialization and Message intake. simplification: One merge initializes both independent DTO fields; the source account is not returned.

[Standalone listing](examples/lmx/023_dto.lm3)

## Python

```python
from dataclasses import dataclass
@dataclass(frozen=True)
class AccountDto:
    id: int
    cents: int
def export(account):
    return AccountDto(account.id, account.cents)
```

[Standalone listing](examples/python/023_dto.py)

## C#

```csharp
public sealed record AccountDto(int Id,int Cents);
public sealed record Account(int Id,int Cents,string Token);
public static class Export {
    public static AccountDto Dto(Account account) => new(account.Id,account.Cents);
}
```

[Standalone listing](examples/csharp/023_dto.cs)

## Comparison

Projection is explicit in all three variants. The mere presence of a serializer does not make an automatic export of the entire domain graph an appropriate DTO.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 137 | 8 |
| Python | 145 | 7 |
| C# | 197 | 5 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Data Transfer Object](https://martinfowler.com/eaaCatalog/dataTransferObject.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
