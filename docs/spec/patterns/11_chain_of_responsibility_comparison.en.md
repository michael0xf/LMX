# 11. Chain of Responsibility: LMX and seven other languages

Chain of Responsibility passes a request along a sequence of handlers until one accepts it.

## How the example works

`negative` returns 1 for a negative number and `even` returns 2 for an even one. Zero passes the request on. The inputs −2, 4 and 3 yield 1, 2 and 0. With `even` first, −2 yields 2.

The call `chain\demo()` returns **5**.

## 1. LMX

```lmx
chain:
    int: value
    @: first := @negative
    @: second := @even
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
        int: result := first(value)
        if: result
            return: result
        return: second(value)
    demo:
        int: result := dispatch(-2)
        result += dispatch(4)
        result += dispatch(3)
        result += dispatch(-2, @even, @negative)
        return: result
```

## 2. Python

Call `demo()`.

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

## 3. Java

Call `Example.demo()`.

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

## 4. C++

Call `demo()`.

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

## 5. C#

Call `Example.Demo()`.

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

## 6. TypeScript

Call `demo()`.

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

## 7. Go

Call `demo()`.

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

## 8. Rust

Call `demo()`.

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

## What the example shows

The answers sum to 5. Both handlers can accept −2, so their order determines the answer.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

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

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Chain of Responsibility in Python, conceptual example](https://refactoring.guru/design-patterns/chain-of-responsibility/python/example)
