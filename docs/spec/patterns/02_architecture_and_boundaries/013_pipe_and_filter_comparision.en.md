# 013. Pipe and Filter

Independent transformations connect into an ordered data flow.

**Separate implementation comparison:** [093. Pipe — implementation](093_pipe_implementation_comparision.en.md)

## Example

For one item, -3, normalize its sign, double it, and add an offset of +1.

**Result** — 7; intermediate values are 3 and 6.

Library use. One int stream in one sequential context; the selected input does not overflow. Stages have one int input, an int result, and declare no recoverable failures. Queues, backpressure, and a scheduler are excluded. The Pipe body is excluded from the client size, but is shown in full and measured separately for all three languages.

LMX uses existing core facilities or an explicitly named compact group defined in the linked implementation comparison. Clients in the other languages use actual language facilities or an installed library.

## LMX

```lmx
Filters:
    value :int
    return: int
    normalize:
        if: value < 0
            return: -value
        return: value
    double:
        return: value * 2
    offset:
        return: value + 1
    pipeline:
        throws: copy(@(FxThrows\call)) FxArity FxRecordArity ReceiverIndex
        return: value pipe (@normalize @double @offset)
    demo:
        throws: copy(@(FxThrows\call)) FxArity FxRecordArity ReceiverIndex
        return: pipeline(-3)
```

pipe applies stages to the actual value and preserves the final stage's exact result; its operand and ordinary forms use one core algorithm. The normalize/double/offset stages in this domain example accept int, but the general traversal is not restricted to that type. Each stage is called once in order; unknown free names retain ordinary lexical binding; a caller's name is found only through `context`. compose separately constructs a function. The prepared input and full error contract are reflected in throws.

[Separate listing](examples/lmx/013_pipe_and_filter.lm3)

## Java

```java
import java.util.function.IntUnaryOperator;
class Example {
    static int normalize(int value) { return Math.abs(value); }
    static int twice(int value) { return value * 2; }
    static int offset(int value) { return value + 1; }
    static int pipeline(int value) {
        IntUnaryOperator first = Example::normalize;
        return first.andThen(Example::twice).andThen(Example::offset).applyAsInt(value);
    }
    static int demo() { return pipeline(-3); }
}
```

The actual java.util.function.IntUnaryOperator.andThen is used. The implementation from 093 is not included here.

[Separate listing](examples/java/013_pipe_and_filter.java)

## Go

```go
package main
func normalize(value int) int { if value < 0 { return -value }; return value }
func twice(value int) int { return value * 2 }
func offset(value int) int { return value + 1 }
func pipeline(value int) int { return offset(twice(normalize(value))) }
func demo() int { return pipeline(-3) }
```

Ordinary nested calls suffice for a fixed pipeline; a custom pipe package is not included.

[Separate listing](examples/go/013_pipe_and_filter.go)

## Comparison

The sequence is −3, 3, 6 and finally 7. Each step knows only its input and output. The order of the steps can change independently of their implementations.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 313 | 17 |
| Java | 374 | 11 |
| Go | 246 | 6 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Java IntUnaryOperator](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/IntUnaryOperator.html) — Official contract; independent implementations were written for the stated comparison scope.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
