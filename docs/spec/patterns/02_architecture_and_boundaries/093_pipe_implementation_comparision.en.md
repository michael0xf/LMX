# 093. Pipe — implementation

The shared pipe applies stages to a value; its actual type can change between stages.

**Usage examples:** [013. Pipe and Filter](013_pipe_and_filter_comparision.en.md)

## Shared scenario

Receive an initial int and an ordered list of int→int callables. Apply each once; return the original value for an empty list.

**Expected observation:** For -3 and stages normalize,double,offset, the results are 3,6,7; an empty list preserves -3.

**Comparison scope:** Library implementation. LMX shows the general algorithm with actual types and the original context. The comparison implementations retain the explicitly stated application profile. Comparing one profile does not imply equal library coverage or speed; full cost includes each language's shared dependencies and runtime.

This is a standalone implementation comparison. All displayed code is counted here; the linked clients in other languages use actual library facilities. Shared runtime primitives and their boundaries are listed separately.

## LMX

```lmx
FxPipe:
    @: value
    @: stages
    required: value stages
    return: @
    pipe:
        throws: copy(@FxThrows\call) FxArity ReceiverIndex
        @: heldStages stages
        FxSeqInfo\get(heldStages)
        @: current value
        int: i 0
        while: i < length(heldStages)
            @: stage \FxSeqRead\read(heldStages; i)
            @: shape FxKernel\signature(stage)
            if: length(shape\inputTypes) != 1 || shape\hasResult = 0
                throw: FxArity()
            current := FxApply\apply(stage; FxOne\make(current))
            i += 1
        return: current
```

The exact current FxPipe definition is extracted from the shared core. Clients use its canonical name and explicit domain arguments; the local module contains no second algorithm. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md). The modified LMX source has not been executed.

[Separate listing](examples/lmx/093_pipe_implementation.lm3)

## Java

```java
package examplelib;
import java.util.function.IntUnaryOperator;
public final class Pipe {
    public static int apply(int value, IntUnaryOperator... stages) {
        for (IntUnaryOperator stage : stages) value = stage.applyAsInt(value);
        return value;
    }
}
```

The complete examplelib/Pipe.java. IntUnaryOperator defines only the call contract; traversal is implemented here.

[Separate listing](examples/java/093_pipe_implementation.java)

## Go

```go
package pipe
func Apply(value int, stages ...func(int) int) int {
    for _, stage := range stages { value = stage(value) }
    return value
}
```

The complete pipe/pipe.go in the example module; Apply does not use a ready-made pipeline function.

[Separate listing](examples/go/093_pipe_implementation.go)

## LMX walkthrough

The exact current FxPipe definition is extracted from the shared core. Clients use its canonical name and explicit domain arguments; the local module contains no second algorithm. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md). The modified LMX source has not been executed.

## Comparison

In LMX, the shared executor constructs right, and the library explicitly performs traversal. Java uses an int-specialized functional interface, while Go uses ordinary functions and a variadic slice. No version imports a ready-made Pipe or a ready-made pipeline/fold to implement Pipe itself. The generalized November 23 version is retained [separately](extended_comparisons/093_pipe_implementation_generalized_comparision.md); it does not replace this narrow task.

## Separate extended contract

[The generalized or asynchronous November 23 pair](extended_comparisons/093_pipe_implementation_generalized_comparision.md). It is retained separately and excluded from the size of this main row.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 390 | 19 |
| Java | 215 | 8 |
| Go | 111 | 5 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Generic pipe applies stages to a value whose actual type may change between stages.

**Usage examples:** [013. Pipe and Filter](013_pipe_and_filter_comparision.en.md)

**Scenario.** Receive an int and an ordered list of int→int callables. Apply each once; return the input for an empty list.

**Expected observation.** For -3 with normalize,double,offset the intermediate values are 3,6,7; an empty list preserves -3.

**LMX.** The exact current FxPipe definitions are extracted from the common core. Clients use canonical names and explicit domain arguments. The dependency ledger accounts for shared definitions once; no local duplicate algorithm is introduced. The revised LMX source has not been executed.

**Comparison.** The expression executor forms LMX right; the library explicitly iterates it. Java uses an int-specialized functional interface, Go ordinary functions and a variadic slice. None imports the ready Pipe or a ready pipeline/fold to implement Pipe. The wider 23-Nov contract remains in a separate comparison and does not replace this finite task.

**Scope and limitations.** LMX shows the common algorithm with actual types and original context. Foreign implementations retain the stated application profile. A comparison for one profile does not establish equal library coverage or speed; complete cost includes shared dependencies and each runtime.

### Dependencies and execution boundaries

- **LMX:** The exact current FxPipe definitions are extracted from the common core. Clients use canonical names and explicit domain arguments. The dependency ledger accounts for shared definitions once; no local duplicate algorithm is introduced. The revised LMX source has not been executed.
- **Java:** Complete examplelib/Pipe.java. IntUnaryOperator supplies the call contract only; iteration is implemented here.
- **Go:** Complete pipe/pipe.go in module example; Apply uses no ready pipeline function.

## Sources

- [Gregor Hohpe and Bobby Woolf — Pipes and Filters](https://www.enterpriseintegrationpatterns.com/patterns/messaging/PipesAndFilters.html) — Independent stages and connecting channels.
- [Oracle — IntUnaryOperator](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/function/IntUnaryOperator.html) — The int→int contract and direct applyAsInt.
- [Go specification — variadic parameters](https://go.dev/ref/spec#Passing_arguments_to_..._parameters) — Passing a variadic list as a slice and preserving its order.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
