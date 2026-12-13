# 095. Specification combinator — implementation

The shared allOf builds a callable of any compatible signature with short-circuit evaluation.

**Usage examples:** [031. Specification](031_specification_comparision.en.md)

## Example

Store two callable references and return a new int predicate. On each call, check the left side; call the right side only after true.

**Result** — nonnegative both below100 yields false,true,false for -1,50,100. When the left side is false, the right-call counter does not increase. A repeated call uses the stored references.

LMX shows a shared algorithm with actual types and the original context. The reference implementations retain the explicitly specified application profile. Comparing a single profile does not imply equal library coverage or speed; the full cost also includes the shared dependencies and runtime of each language.

## LMX

```lmx
FxAllOfTypeToken:
    integer:
        int: value

FxAllOfState:
    @: predicates := 0

FxAllOfEngine:
    @: state frame
    return: @
    run:
        throws: FxCallFailure FxKernelFailure FxPredicate FxRecordArity FxTypeToken ReceiverIndex
        @: activeState := state, activeFrame := frame
        int: i := 0
        while: i < length(activeState\@\predicates)
            @:
                predicate := \activeState\@\predicates[i]
                flag := FxApplyPlaces\apply(predicate activeFrame)
            if: FxSeqPredicate\truth(flag) = 0
                return: (0 FxRecordOperands\record)
            i += 1
        return: (1 FxRecordOperands\record)

FxAllOf:
    @:
        predicates
        contract := 0
    return: @
    allOf:
        throws: copy(@FxThrows\adapter)
        @:
            values := FxSeqRecords\make(source := predicates)
            selected := contract
            integerType := FxKernel\normalizeType(FxAllOfTypeToken\integer[0])
            policy := 0
        if: selected = 0
            if: length(values) = 0
                throw: FxArity()
            @: first := \values[0], info := FxKernel\signature(first)
            selected := FxSignatures\make(info\inputTypes integerType)
            policy := FxFullPolicy\make(first)
        else:
            policy := FxOwnPolicy\make(selected)
        @: shape := FxKernel\signature(selected)
        if: shape\hasResult = 0
            throw: FxTypeToken()
        if: \shape\resultType != \integerType
            throw: FxTypeToken()
        @: failures := (copy(()))
        int: i := 0
        while: i < length(values)
            @: operation := \values[i], info := FxKernel\signature(operation)
            if: info\hasResult = 0 || length(info\inputTypes) != length(shape\inputTypes)
                throw: FxTypeToken()
            if: \info\resultType != \integerType
                throw: FxTypeToken()
            int: position := 0
            while: position < length(shape\inputTypes)
                if: \info\inputTypes[position] != \shape\inputTypes[position]
                    throw: FxTypeToken()
                position += 1
            failures := FxFailures\union(failures info\throws)
            i += 1
        @: state := (merge(@FxAllOfState, ()))
        state\@\predicates := values
        return: FxWrap\make(selected, @FxAllOfEngine\run, state, failures, policy)
```

The exact current definition of FxAllOfTypeToken, FxAllOfState, FxAllOfEngine, FxAllOf is extracted from the shared core. Clients use its canonical name and explicit domain arguments; there is no second algorithm in a local module. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md).

[Standalone listing](examples/lmx/095_specification_combinator_implementation.lm3)

## Python

```python
def both(left, right):
    def accepts(value):
        return left(value) and right(value)
    return accepts
```

Complete specification.py; an ordinary closure retains two references, and and implements short-circuit evaluation.

[Standalone listing](examples/python/095_specification_combinator_implementation.py)

## C#

```csharp
using System;
namespace ExampleLib {
    public static class Specification {
        public static Func<int,bool> Both(Func<int,bool> left, Func<int,bool> right) {
            return value => left(value) && right(value);
        }
    }
}
```

The complete ExampleLib.Specification component; Func is only the callable type, while Both is implemented here.

[Standalone listing](examples/csharp/095_specification_combinator_implementation.cs)

## Comparison

LMX explicitly constructs a retained graph and selects its owner; Python closures and C# lambdas retain references using language facilities. All three bodies show their own AND through &&/and and do not call a ready-made both. Neither an SQL-expression builder nor a hidden AST evaluator is used. The generalized version is retained [separately](extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md); it does not replace this narrow task.

## Separate extended contract

[Generalized or asynchronous counterpart](extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md). It is retained separately and is not included in the size of this primary row.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 1599 | 63 |
| Python | 83 | 4 |
| C# | 176 | 8 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Eric Evans and Martin Fowler — Specifications](https://martinfowler.com/apsupp/spec.pdf) — Pattern definition and boundaries.
- [Python — Boolean operations](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not) — The right operand of and is evaluated as needed.
- [Microsoft — conditional logical operators](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/boolean-logical-operators) — Short-circuit evaluation of built-in &&.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
