# 096. Money value equality — implementation

The shared equals compares values through an explicit projection and unified equality.

**Usage examples:** [032. Value Object](032_value_object_comparision.en.md)

## Example

Store read-only cents/currency and compare both components in the specified order. Defaults are 100/840; the alternative currency is 978.

**Result** — Two independently created Money(100,840) values yield true; Money(100,978) yields false. Direct writes to the components are not part of the permitted API.

LMX shows a shared algorithm with actual types and the original context. The reference implementations retain the explicitly specified application profile. Comparing a single profile does not imply equal library coverage or speed; the full cost also includes the shared dependencies and runtime of each language.

## LMX

```lmx
FxEquals:
    @:
        first
        second
        projection := 0
        same := 0
    return: int
    equals:
        throws: copy(@(FxThrows\predicate))
        @:
            heldFirst := first
            heldSecond := second
            heldProjection := projection
            heldSame := same
            a := FxProjectValue\get(heldFirst heldProjection)
            b := FxProjectValue\get(heldSecond heldProjection)
        return: FxValueSame\test(a b heldSame)
```

The exact current definition of FxEquals is extracted from the shared core. Clients use its canonical name and explicit domain arguments; there is no second algorithm in a local module. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md).

[Standalone listing](examples/lmx/096_money_value_equality_implementation.lm3)

## Python

```python
class Money(tuple):
    __slots__ = ()
    def __new__(cls, cents=100, currency=840):
        return tuple.__new__(cls, (cents, currency))
    @property
    def cents(self): return self[0]
    @property
    def currency(self): return self[1]

def same(left, right):
    return left.cents == right.cents and left.currency == right.currency
```

Complete money.py; only the basic tuple and a custom comparison of two fields are used.

[Standalone listing](examples/python/096_money_value_equality_implementation.py)

## C#

```csharp
namespace ExampleLib {
    public readonly struct Money {
        public int Cents { get; }
        public int Currency { get; }
        public Money(int cents, int currency) { Cents = cents; Currency = currency; }
        public static Money Create(int cents = 100, int currency = 840) => new Money(cents, currency);
        public static bool Same(Money left, Money right) =>
            left.Cents == right.Cents && left.Currency == right.Currency;
    }
}
```

Complete ExampleLib.Money; readonly components and a custom Same, without record-generated equality.

[Standalone listing](examples/csharp/096_money_value_equality_implementation.cs)

## Comparison

Python uses the basic immutable tuple, prohibits an instance dictionary through __slots__, and provides read-only properties; same is written manually. C# uses a readonly struct/get-only properties and a manually written Same. LMX uses ready-made immutable primitive records and a manually written operator. The custom implementation does not import an equality helper library; dataclass/record equality does not replace the displayed algorithm. The generalized version is retained [separately](extended_comparisons/096_money_value_equality_implementation_generalized_comparision.md); it does not replace this narrow task.

## Separate extended contract

[Generalized or asynchronous counterpart](extended_comparisons/096_money_value_equality_implementation_generalized_comparision.md). It is retained separately and is not included in the size of this primary row.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 297 | 17 |
| Python | 268 | 10 |
| C# | 335 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Value Object](https://martinfowler.com/eaaCatalog/valueObject.html) — Pattern definition and boundaries.
- [Python — immutable tuples](https://docs.python.org/3/library/stdtypes.html#tuples) — A basic immutable representation of two components.
- [Python — data model and slots](https://docs.python.org/3/reference/datamodel.html#slots) — Tuple subclass construction and the absence of an instance dictionary.
- [Microsoft — readonly struct](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/struct#readonly-struct) — Read-only structure fields and properties.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
