# 095. Specification combinator — implementation

The shared allOf builds a callable of any compatible signature with short-circuit evaluation.

**Usage examples:** [031. Specification](031_specification_comparision.en.md)

## Shared scenario

Store two callable references and return a new int predicate. On each call, check the left side; call the right side only after true.

**Expected observation:** nonnegative both below100 yields false,true,false for -1,50,100. When the left side is false, the right-call counter does not increase. A repeated call uses the stored references.

**Comparison boundary:** Library implementation. LMX shows a shared algorithm with actual types and the original context. The reference implementations retain the explicitly specified application profile. Comparing a single profile does not imply equal library coverage or speed; the full cost also includes the shared dependencies and runtime of each language.

This is a standalone implementation comparison. All displayed code is counted here; the linked clients in other languages use actual library facilities. Shared runtime primitives and their boundaries are listed separately.

## LMX

```lmx
FxAllOfTypeToken:
    integer:
        int: value

FxAllOfState:
    @: predicates 0

FxAllOfEngine:
    @: state
    @: frame
    return: @
    run:
        throws: FxCallFailure FxKernelFailure FxPredicate FxRecordArity FxTypeToken ReceiverIndex
        @: activeState state
        @: activeFrame frame
        int: i 0
        while: i < length(activeState\predicates)
            @: predicate \activeState\predicates[i]
            @: flag FxApplyPlaces\apply(predicate; activeFrame)
            if: FxSeqPredicate\truth(flag) = 0
                return: (0 FxRecordOperands\record)
            i += 1
        return: (1 FxRecordOperands\record)

FxAllOf:
    @: predicates
    @: contract 0
    required: predicates
    return: @
    allOf:
        throws: copy(@FxThrows\adapter)
        @: values FxSeqRecords\make(source := predicates)
        @: selected contract
        @: integerType FxKernel\normalizeType(FxAllOfTypeToken\integer[0])
        @: policy 0
        if: selected = 0
            if: length(values) = 0
                throw: FxArity()
            @: first \values[0]
            @: info FxKernel\signature(first)
            selected := FxSignatures\make(info\inputTypes; integerType)
            policy := FxFullPolicy\make(first)
        else:
            policy := FxOwnPolicy\make(selected)
        @: shape FxKernel\signature(selected)
        if: shape\hasResult = 0
            throw: FxTypeToken()
        if: \shape\resultType != \integerType
            throw: FxTypeToken()
        @: failures (copy(()))
        int: i 0
        while: i < length(values)
            @: operation \values[i]
            @: info FxKernel\signature(operation)
            if: info\hasResult = 0 || length(info\inputTypes) != length(shape\inputTypes)
                throw: FxTypeToken()
            if: \info\resultType != \integerType
                throw: FxTypeToken()
            int: position 0
            while: position < length(shape\inputTypes)
                if: \info\inputTypes[position] != \shape\inputTypes[position]
                    throw: FxTypeToken()
                position += 1
            failures := FxFailures\union(failures; info\throws)
            i += 1
        @: state (@: predicates 0)
        state\predicates := values
        return: FxWrap\make(selected; @FxAllOfEngine\run; state; failures; policy)
```

The exact current definition of FxAllOfTypeToken, FxAllOfState, FxAllOfEngine, FxAllOf is extracted from the shared core. Clients use its canonical name and explicit domain arguments; there is no second algorithm in a local module. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md). The modified LMX source has not been executed.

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

## LMX walkthrough

The exact current definition of FxAllOfTypeToken, FxAllOfState, FxAllOfEngine, FxAllOf is extracted from the shared core. Clients use its canonical name and explicit domain arguments; there is no second algorithm in a local module. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md). The modified LMX source has not been executed.

## Comparison

LMX explicitly constructs a retained graph and selects its owner; Python closures and C# lambdas retain references using language facilities. All three bodies show their own AND through &&/and and do not call a ready-made both. Neither an SQL-expression builder nor a hidden AST evaluator is used. The generalized 23-Nov version is retained [separately](extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md); it does not replace this narrow task.

## Separate extended contract

[Generalized or asynchronous 23-Nov counterpart](extended_comparisons/095_specification_combinator_implementation_generalized_comparision.md). It is retained separately and is not included in the size of this primary row.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 1580 | 65 |
| Python | 83 | 4 |
| C# | 176 | 8 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Generic allOf builds a short-circuit callable with the actual compatible signature.

**Usage examples:** [031. Specification](031_specification_comparision.en.md)

**Scenario.** Retain two callable references and return a new int predicate. At each invocation evaluate the left side, then the right side only after true.

**Expected observation.** nonnegative both below100 yields false,true,false for -1,50,100. A false left result does not increment a right-call counter. Repeated calls reuse the retained references.

**LMX.** The exact current FxAllOfTypeToken, FxAllOfState, FxAllOfEngine, FxAllOf definitions are extracted from the common core. Clients use canonical names and explicit domain arguments. The dependency ledger accounts for shared definitions once; no local duplicate algorithm is introduced. The revised LMX source has not been executed.

**Comparison.** LMX explicitly constructs the retained graph and selects its owner; Python closures and C# lambdas retain references through language facilities. All three implement their own AND using &&/and, without calling a ready both. No SQL expression builder or hidden AST evaluator is used. The wider 23-Nov contract remains in a separate comparison and does not replace this finite task.

**Scope and limitations.** LMX shows the common algorithm with actual types and original context. Foreign implementations retain the stated application profile. A comparison for one profile does not establish equal library coverage or speed; complete cost includes shared dependencies and each runtime.

### Dependencies and execution boundaries

- **LMX:** The exact current FxAllOfTypeToken, FxAllOfState, FxAllOfEngine, FxAllOf definitions are extracted from the common core. Clients use canonical names and explicit domain arguments. The dependency ledger accounts for shared definitions once; no local duplicate algorithm is introduced. The revised LMX source has not been executed.
- **Python:** Complete specification.py; an ordinary closure retains two references, and implements short-circuiting.
- **C#:** Complete ExampleLib.Specification; Func is only the callable type, and Both is implemented here.

## Sources

- [Eric Evans and Martin Fowler — Specifications](https://martinfowler.com/apsupp/spec.pdf) — Pattern definition and boundaries.
- [Python — Boolean operations](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not) — The right operand of and is evaluated as needed.
- [Microsoft — conditional logical operators](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/boolean-logical-operators) — Short-circuit evaluation of built-in &&.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
