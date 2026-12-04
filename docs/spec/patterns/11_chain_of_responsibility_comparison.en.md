# 11. Chain of Responsibility: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task

negative handles a negative number and returns 1; even handles an even number and returns 2. Zero means that the handler declines. dispatch uses negative and even by default, but allows both other references to be passed explicitly or their order to be reversed.

**External LMX invocation:** `chain\demo()`. **Expected result: 5.**

A minimal chain of exactly two configurable handlers. The first handler that accepts the request ends processing; if both decline, the result is 0. Arbitrary chain length, an empty chain, and asynchronous handlers are outside this scenario.

## LMX architecture

Like a Python function with two default parameters, LMX DATA defines first = negative and second = even. dispatch calls first and, if the result is zero, calls second. value is passed to the handlers as an explicit argument. Prepared defaults are not replaced by same-named locals: the order is explicitly reversed through dispatch(-2; @even; @negative). Java and C# provide an ordinary overload for the defaults; Go and Rust use a short wrapper function.

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 305 | 527 | 24 | 1.00× |
| Python | 297 | 401 | 18 | 0.97× |
| Java | 549 | 773 | 29 | 1.80× |
| C++ | 361 | 484 | 23 | 1.18× |
| C# | 461 | 688 | 29 | 1.51× |
| TypeScript | 437 | 566 | 23 | 1.43× |
| Go | 441 | 628 | 37 | 1.45× |
| Rust | 434 | 597 | 29 | 1.42× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## 1. LMX

```lmx
chain:
    int: value
    @: first @negative
    @: second @even
    return: int
    negative:
        if: value < 0
            return: 1
        return: 0
    even:
        if: value % 2 = 0
            return: 2
        return: 0
    dispatch:
        int: result first(value)
        if: result
            return: result
        return: second(value)
    demo:
        int: result dispatch(-2)
        result += dispatch(4)
        result += dispatch(3)
        result += dispatch(-2; @even; @negative)
        return: result
```
External invocation: `chain\demo()`. It is excluded from the measurement.

With the default order, requests −2, 4, and 3 produce 1, 2, and 0. Then an explicit call with the order even, negative produces 2 for the same −2. The total is 5. If the first handler accepts a request, the second is not called.

## 2. Python

```python
def negative(value):
    return 1 if value < 0 else 0

def even(value):
    return 2 if value % 2 == 0 else 0

def dispatch(value, first=negative, second=even):
    result = first(value)
    if result:
        return result
    return second(value)

def demo():
    result = dispatch(-2)
    result += dispatch(4)
    result += dispatch(3)
    result += dispatch(-2, even, negative)
    return result
```
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

```java
import java.util.function.IntUnaryOperator;

class Example {
    static int negative(int value) {
        return value < 0 ? 1 : 0;
    }

    static int even(int value) {
        return value % 2 == 0 ? 2 : 0;
    }

    static int dispatch(int value, IntUnaryOperator first, IntUnaryOperator second) {
        int result = first.applyAsInt(value);
        if (result != 0) return result;
        return second.applyAsInt(value);
    }

    static int dispatch(int value) {
        return dispatch(value, Example::negative, Example::even);
    }

    public static int demo() {
        int result = dispatch(-2);
        result += dispatch(4);
        result += dispatch(3);
        result += dispatch(-2, Example::even, Example::negative);
        return result;
    }
}
```
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

```cpp
using Handler = int (*)(int);

int negative(int value) {
    return value < 0 ? 1 : 0;
}

int even(int value) {
    return value % 2 == 0 ? 2 : 0;
}

int dispatch(int value, Handler first = negative, Handler second = even) {
    int result = first(value);
    if (result != 0) return result;
    return second(value);
}

int demo() {
    int result = dispatch(-2);
    result += dispatch(4);
    result += dispatch(3);
    result += dispatch(-2, even, negative);
    return result;
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

```csharp
using System;

static class Example {
    static int Negative(int value) {
        return value < 0 ? 1 : 0;
    }

    static int Even(int value) {
        return value % 2 == 0 ? 2 : 0;
    }

    static int Dispatch(int value, Func<int, int> first, Func<int, int> second) {
        int result = first(value);
        if (result != 0) return result;
        return second(value);
    }

    static int Dispatch(int value) {
        return Dispatch(value, Negative, Even);
    }

    public static int Demo() {
        int result = Dispatch(-2);
        result += Dispatch(4);
        result += Dispatch(3);
        result += Dispatch(-2, Even, Negative);
        return result;
    }
}
```
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

```typescript
type Handler = (value: number) => number;

function negative(value: number): number {
    return value < 0 ? 1 : 0;
}

function even(value: number): number {
    return value % 2 === 0 ? 2 : 0;
}

function dispatch(value: number, first: Handler = negative, second: Handler = even): number {
    const result = first(value);
    if (result !== 0) return result;
    return second(value);
}

function demo(): number {
    let result = dispatch(-2);
    result += dispatch(4);
    result += dispatch(3);
    result += dispatch(-2, even, negative);
    return result;
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

```go
package main

type Handler func(int) int

func negative(value int) int {
    if value < 0 {
        return 1
    }
    return 0
}

func even(value int) int {
    if value % 2 == 0 {
        return 2
    }
    return 0
}

func dispatchWith(value int, first, second Handler) int {
    result := first(value)
    if result != 0 {
        return result
    }
    return second(value)
}

func dispatch(value int) int {
    return dispatchWith(value, negative, even)
}

func demo() int {
    result := dispatch(-2)
    result += dispatch(4)
    result += dispatch(3)
    result += dispatchWith(-2, even, negative)
    return result
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

```rust
type Handler = fn(i32) -> i32;

fn negative(value: i32) -> i32 {
    if value < 0 { 1 } else { 0 }
}

fn even(value: i32) -> i32 {
    if value % 2 == 0 { 2 } else { 0 }
}

fn dispatch_with(value: i32, first: Handler, second: Handler) -> i32 {
    let result = first(value);
    if result != 0 {
        return result;
    }
    second(value)
}

fn dispatch(value: i32) -> i32 {
    dispatch_with(value, negative, even)
}

pub fn demo() -> i32 {
    let mut result = dispatch(-2);
    result += dispatch(4);
    result += dispatch(3);
    result += dispatch_with(-2, even, negative);
    result
}
```
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

The LMX comparison uses the current operand =. Handler order, defaults, and expected results are preserved.

The other seven listings are unchanged from the uploaded archive.

## Verification

LMX was checked against the rules in docs: DATA/CODE roles, arguments, binding, lexical node, and syntactic boundaries. For copy/merge, the result stream and explicit grouping are taken into account. The expected results refer to this model.

The original revision reported execution of Python, Java, C++, and TypeScript and static inspection of C#, Go, and Rust. Their listings are unchanged; this revision claims no new runs. The LMX core was not run here.

The metrics are recalculated directly from the eight main source blocks. The external invocation and test harness are excluded.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Chain of Responsibility in Python, conceptual example](https://refactoring.guru/design-patterns/chain-of-responsibility/python/example)
