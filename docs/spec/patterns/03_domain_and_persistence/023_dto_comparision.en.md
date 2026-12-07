# 023. DTO — Data Transfer Object

Collect the permitted fields into a single transferable value.

## Shared scenario

The domain record has id=7, cents=1250, and a secret token field. The export projection selects only id and cents.

**Expected observation:** The result contains exactly id=7 and cents=1250; neither token nor the domain object's methods enter the DTO.

**Comparison boundary:** Scenario core. The listing does not execute a network round trip. The transport profile specifies encoding, versioning, and admission; the absence of methods alone does not make a DTO a Value Object.

## LMX

```lmx
independent: AccountDto:
    int: id 0
    int: cents 0

Export:
    @: account
    return: @
    dto:
        return: (merge(@AccountDto, (int: id account\id; int: cents account\cents)))
```

AccountDto is an independent template of two ready-made primitive fields. dto copies it, explicitly writes the computed values into the slots, and returns the completed DTO. The LMX HTTP profile already carries application/lmx; projection precedes serialization and Message intake. 23-Nov simplification: One merge initializes both independent DTO fields; the source account is not returned.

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

The listing does not execute a network round trip. The transport profile specifies encoding, versioning, and admission; the absence of methods alone does not make a DTO a Value Object.

[Standalone listing](examples/python/023_dto.py)

## C#

```csharp
public sealed record AccountDto(int Id,int Cents);
public sealed record Account(int Id,int Cents,string Token);
public static class Export {
    public static AccountDto Dto(Account account) => new(account.Id,account.Cents);
}
```

The listing does not execute a network round trip. The transport profile specifies encoding, versioning, and admission; the absence of methods alone does not make a DTO a Value Object.

[Standalone listing](examples/csharp/023_dto.cs)

## LMX walkthrough

AccountDto is an independent template of two ready-made primitive fields. dto copies it, explicitly writes the computed values into the slots, and returns the completed DTO. The LMX HTTP profile already carries application/lmx; projection precedes serialization and Message intake. 23-Nov simplification: One merge initializes both independent DTO fields; the source account is not returned.

## Comparison

Projection is explicit in all three variants. The mere presence of a serializer does not make an automatic export of the entire domain graph an appropriate DTO.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 137 | 8 |
| Python | 145 | 7 |
| C# | 197 | 5 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Project allowed fields into one transport value.

**Scenario.** Account 7 has 1250 cents and a secret token. Export only id and cents.

**Expected observation.** The result contains exactly id=7 and cents=1250; neither token nor domain methods is included.

**LMX.** AccountDto is an independent template of two ready primitive fields. dto copies it, explicitly writes computed values to the result slots and returns the formed DTO. LMX HTTP already supports application/lmx; projection precedes serialization and Message intake.

**Comparison.** All three projections are explicit. A serializer does not make whole-domain-graph export an appropriate DTO.

**Scope and limitations.** The listing performs no network round trip. The transport profile defines encoding, versioning and admission; DTO and Value Object are distinct roles.

### Dependencies and execution boundaries

- **LMX:** AccountDto is an independent template of two ready primitive fields. dto copies it, explicitly writes computed values to the result slots and returns the formed DTO. LMX HTTP already supports application/lmx; projection precedes serialization and Message intake.
- **Python:** The listing performs no network round trip. The transport profile defines encoding, versioning and admission; DTO and Value Object are distinct roles.
- **C#:** The listing performs no network round trip. The transport profile defines encoding, versioning and admission; DTO and Value Object are distinct roles.

## Sources

- [Martin Fowler — Data Transfer Object](https://martinfowler.com/eaaCatalog/dataTransferObject.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
