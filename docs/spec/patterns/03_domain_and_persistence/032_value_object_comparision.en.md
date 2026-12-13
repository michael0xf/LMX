# 032. Value Object

Equality is determined by value, not by the instance's address.

**Separate implementation comparison:** [096. Money value equality — implementation](096_money_value_equality_implementation_comparision.en.md)

## Example

Compare separately created Money(100,840) and Money(100,840), then Money(100,978). Currency is a numeric currency code.

**Result** — The first two values are equal; the third differs. demo encodes these two checks as 10; object identity is not required for equality.

Only cents and currency of two already valid Money values are compared. The components are immutable; low-level replacement of graph fragments is not part of the component's API. Currency arithmetic, hashing, and rounding are excluded. The client and the complete implementation are counted separately; the languages' types and storage rules are not equated.

LMX uses existing core facilities or an explicitly named compact group defined in the linked implementation comparison. Clients in other languages use actual language facilities or an installed library.

## LMX

```lmx
MoneyLibrary:
    immutable: Money:
        int: cents := 100
        int: currency := 840
    Equality:
        copy: FxPreparedOperands
        return: int
        equals:
            throws: OperandArity
            @: a := \left
            @: b := \right
            return: a\int\cents = b\int\cents && a\int\currency = b\int\currency

MoneyFields:
    @: value
    return: @
    select:
        return: (value\int\cents; value\int\currency)

Demo:
    return: int
    run:
        throws: copy(@FxThrows\predicate) FxRecordArity
        @: money := MoneyLibrary\immutable\Money
        @: first := (copy(money))
        @: second := (copy(money))
        @: third := (merge(money; immutable: (int: currency := 978)))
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

## Comparison

The amount is the same in both pairs. Changing the currency changes the second answer. Both fields are essential for equality of monetary values.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 569 | 27 |
| Python | 213 | 8 |
| C# | 203 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Python dataclasses](https://docs.python.org/3/library/dataclasses.html) — Official contract; independent implementations were written for the stated comparison boundary.
- [C# records](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/types/records) — Official contract; independent implementations were written for the stated comparison boundary.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
