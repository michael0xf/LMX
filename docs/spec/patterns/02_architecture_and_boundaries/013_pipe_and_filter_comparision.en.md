# 013. Pipe and Filter

Independent transformations connect into an ordered data flow.

**Separate implementation comparison:** [093. Pipe — implementation](093_pipe_implementation_comparision.en.md)

## Shared scenario

For one item, -3, normalize its sign, double it, and add an offset of +1.

**Expected observation:** 7; intermediate values are 3 and 6.

**Comparison scope:** Library use. One int stream in one sequential context; the selected input does not overflow. Stages have one int input, an int result, and declare no recoverable failures. Queues, backpressure, and a scheduler are excluded. The Pipe body is excluded from the client size, but is shown in full and measured separately for all three languages.

LMX uses existing core facilities or an explicitly named compact group defined in the linked implementation comparison. Clients in the other languages use actual language facilities or an installed library.

## LMX

```lmx
Filters:
    int: value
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
        throws: copy(@FxThrows\call) FxArity FxRecordArity ReceiverIndex
        return: value pipe (@normalize @double @offset)
    demo:
        throws: copy(@FxThrows\call) FxArity FxRecordArity ReceiverIndex
        return: pipeline(-3)
```

pipe applies stages to the actual value and preserves the final stage's exact result; its operand and ordinary forms use one core algorithm. The normalize/double/offset stages in this domain example accept int, but the general traversal is not restricted to that type. Each stage is called once in order; unknown free names retain ordinary dynamic binding. compose separately constructs a function. The prepared input and full error contract are reflected in throws.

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

## LMX walkthrough

pipe applies stages to the actual value and preserves the final stage's exact result; its operand and ordinary forms use one core algorithm. The normalize/double/offset stages in this domain example accept int, but the general traversal is not restricted to that type. Each stage is called once in order; unknown free names retain ordinary dynamic binding. compose separately constructs a function. The prepared input and full error contract are reflected in throws.

## Comparison

The original finite contract from November 22 and the short LMX client are restored. The comparison languages retain their natural standard facilities from November 23. The narrow LMX implementation is shown separately; the more general November 23 algorithm has its own contract. The LMX implementation is shared and generic; the comparison client retains the agreed application profile. This does not claim equal full coverage of the standard libraries.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 309 | 17 |
| Java | 374 | 11 |
| Go | 246 | 6 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Independent transformations are connected in an ordered data flow.

**Separate implementation comparison:** [093. Pipe — implementation](093_pipe_implementation_comparision.en.md)

**Scenario.** For one item -3, normalize its sign, double it, then add 1.

**Expected observation.** 7; intermediate values are 3 and 6.

**LMX.** pipe applies stages to the actual typed value and preserves the final stage's result requirement. Its receiver and operand forms share the core algorithm. These three application stages use int, while the common traversal is generic. Each stage is reached once in order and dynamic binding is preserved. compose separately constructs a callable; the complete reached failures are declared.

**Comparison.** The finite 22-Nov contract and short LMX client are restored. Controls retain the natural standard facilities from 23-Nov. The narrow LMX implementation is shown separately; the wider 23-Nov algorithm has its own contract. The LMX implementation is shared and generic; the foreign client retains its stated application profile. The source comparison does not equate the complete general-purpose library coverage.

**Scope and limitations.** One int flow in one sequential context; the fixture does not overflow. Stages have one int input and result and declare no recoverable failures. Queues, backpressure, and scheduling are excluded. Pipe implementation is excluded from client size but shown and measured separately for every language.

### Dependencies and execution boundaries

- **LMX:** pipe applies stages to the actual typed value and preserves the final stage's result requirement. Its receiver and operand forms share the core algorithm. These three application stages use int, while the common traversal is generic. Each stage is reached once in order and dynamic binding is preserved. compose separately constructs a callable; the complete reached failures are declared.
- **Java:** Uses the real java.util.function.IntUnaryOperator.andThen. The implementation in093 is not imported here.
- **Go:** Ordinary nested calls express this fixed pipeline; no custom pipe package is imported.

## Sources

- [Java IntUnaryOperator](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/IntUnaryOperator.html) — Official contract; independent implementations were written for the stated comparison scope.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
