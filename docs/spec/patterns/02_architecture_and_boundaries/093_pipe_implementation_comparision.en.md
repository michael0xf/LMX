# 093. Pipe — implementation

The shared pipe applies stages to a value; its actual type can change between stages.

**Usage examples:** [013. Pipe and Filter](013_pipe_and_filter_comparision.en.md)

## Example

Receive an initial int and an ordered list of int→int callables. Apply each once; return the original value for an empty list.

**Result** — For -3 and stages normalize,double,offset, the results are 3,6,7; an empty list preserves -3.

LMX shows the general algorithm with actual types and the original context. The comparison implementations retain the explicitly stated application profile. Comparing one profile does not imply equal library coverage or speed; full cost includes each language's shared dependencies and runtime.

## LMX

```lmx
FxPipe:
    @: value
    @: stages
    return: @
    pipe:
        throws: copy(@FxThrows\call) FxArity ReceiverIndex
        @: heldStages := stages
        FxSeqInfo\get(heldStages)
        @: current := value
        int: i := 0
        while: i < length(heldStages)
            @: stage := \FxSeqRead\read(heldStages i)
            @: shape := FxKernel\signature(stage)
            if: length(shape\inputTypes) != 1 || shape\hasResult = 0
                throw: FxArity()
            current := FxApply\apply(stage, FxOne\make(current))
            i += 1
        return: current
```

The exact current FxPipe definition is extracted from the shared core. Clients use its canonical name and explicit domain arguments; the local module contains no second algorithm. Shared dependencies are listed and counted once in the [registry](../COMMON_OPERATION_DEPENDENCIES.md).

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

## Comparison

In LMX, the shared executor constructs right, and the library explicitly performs traversal. Java uses an int-specialized functional interface, while Go uses ordinary functions and a variadic slice. No version imports a ready-made Pipe or a ready-made pipeline/fold to implement Pipe itself. The generalized November 23 version is retained [separately](extended_comparisons/093_pipe_implementation_generalized_comparision.md); it does not replace this narrow task.

## Separate extended contract

[The generalized or asynchronous November 23 pair](extended_comparisons/093_pipe_implementation_generalized_comparision.md). It is retained separately and excluded from the size of this main row.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 369 | 18 |
| Java | 215 | 8 |
| Go | 111 | 5 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Gregor Hohpe and Bobby Woolf — Pipes and Filters](https://www.enterpriseintegrationpatterns.com/patterns/messaging/PipesAndFilters.html) — Independent stages and connecting channels.
- [Oracle — IntUnaryOperator](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/function/IntUnaryOperator.html) — The int→int contract and direct applyAsInt.
- [Go specification — variadic parameters](https://go.dev/ref/spec#Passing_arguments_to_..._parameters) — Passing a variadic list as a slice and preserving its order.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
