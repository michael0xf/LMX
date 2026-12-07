# 032. Value Object

Equality is determined by value, not by the instance's address.

**Separate implementation comparison:** [096. Money value equality — implementation](096_money_value_equality_implementation_comparision.en.md)

## Shared scenario

Compare separately created Money(100,840) and Money(100,840), then Money(100,978). Currency is a numeric currency code.

**Expected observation:** The first two values are equal; the third differs. demo encodes these two checks as 10; object identity is not required for equality.

**Comparison boundary:** Library usage. Only cents and currency of two already valid Money values are compared. The components are immutable; low-level replacement of graph fragments is not part of the component's API. Currency arithmetic, hashing, and rounding are excluded. The client and the complete implementation are counted separately; the languages' types and storage rules are not equated.

LMX uses existing core facilities or an explicitly named compact group defined in the linked implementation comparison. Clients in other languages use actual language facilities or an installed library.

## LMX

```lmx
MoneyLibrary:
    immutable: Money:
        int: cents 100
        int: currency 840
    Equality:
        copy: FxPreparedOperands
        const: int: PRIORITY sys\priority("+")
        return: int
        equals:
            throws: OperandArity
            @: a \left
            @: b \right
            return: a\cents = b\cents && a\currency = b\currency

MoneyFields:
    @: value
    return: @
    select:
        return: (value\cents; value\currency)

Demo:
    return: int
    run:
        throws: copy(@FxThrows\predicate) FxRecordArity
        @: money MoneyLibrary\immutable\Money
        @: first (copy(money))
        @: second (copy(money))
        @: third (merge(money; immutable: (int: currency 978)))
        return: equals(first, second, @MoneyFields\select) * 10 + equals(first, third, @MoneyFields\select)
```

equals uses the single shared equality selection and an explicitly supplied MoneyFields projection. The projection selects only cents/currency, is evaluated once for each reached value, and returns integer fields. The shared equalFields is not applied to the entire Money structure in place of the domain relation. run returns 10 as before; copy/merge copy stored addresses; independent mutable fields must be created explicitly, while immutable values can be shared. The Money profile belongs to the client; the equality algorithm belongs to the core.

[Standalone listing](examples/lmx/032_value_object.lm3)

## Python

```python
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Money:
    cents: int = 100
    currency: int = 840

def demo():
    first, second, third = Money(), Money(), Money(currency=978)
    return int(first == second) * 10 + int(first == third)
```

An actual frozen dataclass and generated value equality are used; money.py is not imported.

[Standalone listing](examples/python/032_value_object.py)

## C#

```csharp
public sealed record Money(int Cents = 100, int Currency = 840);
public static class Example {
    public static int Demo() {
        Money first = new(), second = new(), third = new(Currency: 978);
        return (first == second ? 10 : 0) + (first == third ? 1 : 0);
    }
}
```

An actual record class is used; both fields and component-wise equality are retained.

[Standalone listing](examples/csharp/032_value_object.cs)

## LMX walkthrough

equals uses the single shared equality selection and an explicitly supplied MoneyFields projection. The projection selects only cents/currency, is evaluated once for each reached value, and returns integer fields. The shared equalFields is not applied to the entire Money structure in place of the domain relation. run returns 10 as before; copy/merge copy stored addresses; independent mutable fields must be created explicitly, while immutable values can be shared. The Money profile belongs to the client; the equality algorithm belongs to the core.

## Comparison

The original finite contract from 22-Nov and the short LMX client have been restored. The reference languages retain their natural standard facilities from 23-Nov. The narrow LMX implementation is shown separately; the more general algorithm from 23-Nov has a separate contract. The LMX implementation is shared and generic; the reference client retains the stated application profile. This does not assert equal full coverage of the standard libraries.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 569 | 27 |
| Python | 213 | 8 |
| C# | 203 | 7 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Equality follows component values rather than object identity.

**Separate implementation comparison:** [096. Money value equality — implementation](096_money_value_equality_implementation_comparision.en.md)

**Scenario.** Compare distinct Money(100,840) values, then compare with Money(100,978). Currency is an integer code.

**Expected observation.** The first pair is equal and the third value differs. demo encodes the two checks as 10; equality does not require object identity.

**LMX.** equals reuses the common equality dispatch with an explicit MoneyFields projection, evaluated once per reached value. The projection selects only cents and currency; equality over every physical Money field is not substituted for this domain relation. run still yields 10. copy/merge construct new values without changing the originals; Money is the client profile and the equality algorithm belongs to the core.

**Comparison.** The finite 22-Nov contract and short LMX client are restored. Controls retain the natural standard facilities from 23-Nov. The narrow LMX implementation is shown separately; the wider 23-Nov algorithm has its own contract. The LMX implementation is shared and generic; the foreign client retains its stated application profile. The source comparison does not equate the complete general-purpose library coverage.

**Scope and limitations.** Only cents and currency of already admissible Money values are compared. Components are read-only; low-level graph-fragment replacement is not part of the component API. Currency arithmetic, hashing, and rounding are excluded. Client and full implementation are counted separately; language type and storage guarantees are not equated.

### Dependencies and execution boundaries

- **LMX:** equals reuses the common equality dispatch with an explicit MoneyFields projection, evaluated once per reached value. The projection selects only cents and currency; equality over every physical Money field is not substituted for this domain relation. run still yields 10. copy/merge construct new values without changing the originals; Money is the client profile and the equality algorithm belongs to the core.
- **Python:** Real frozen dataclass and generated value equality; no money.py import.
- **C#:** Real record class; both fields and component equality are preserved.

## Sources

- [Python dataclasses](https://docs.python.org/3/library/dataclasses.html) — Official contract; independent implementations were written for the stated comparison boundary.
- [C# records](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records) — Official contract; independent implementations were written for the stated comparison boundary.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
