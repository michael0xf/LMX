# 02. Strategy: LMX and seven other languages

Strategy lets the caller choose how a value will be computed.

## How the example works

`selected` holds a method reference. With `twice` it turns 5 into 10. Replacing the reference with `thrice` turns the same 5 into 15. The example adds both answers.

The call `strategy\demo()` returns **25**.

## 1. LMX

```lmx
strategy:
    int: value
    @: operation := @twice
    return: int
    twice:
        return: value * 2
    thrice:
        return: value * 3
    apply:
        return: operation(value)
    demo:
        @: selected := @twice
        int: first := apply(5 selected)
        selected := @thrice
        return: first + apply(5 selected)
```

## 2. Python

Call `demo()`.

```python
def twice(value):
    return value * 2


def thrice(value):
    return value * 3


def apply(input, operation=twice):
    return operation(input)


def demo():
    selected = twice
    first = apply(5, selected)
    selected = thrice
    return first + apply(5, selected)
```

## 3. Java

Call `Example.demo()`.

```java
import java.util.function.IntUnaryOperator;

class Example {
    static int twice(int value) {
        return value * 2;
    }

    static int thrice(int value) {
        return value * 3;
    }

    static int apply(int input, IntUnaryOperator operation) {
        return operation.applyAsInt(input);
    }

    static int apply(int input) {
        return apply(input, Example::twice);
    }

    public static int demo() {
        IntUnaryOperator selected = Example::twice;
        int first = apply(5, selected);
        selected = Example::thrice;
        return first + apply(5, selected);
    }
}
```

## 4. C++

Call `demo()`.

```cpp
#include <functional>

using Transform = std::function<int(int)>;

int twice(int value) {
    return value * 2;
}

int thrice(int value) {
    return value * 3;
}

int apply(int input, Transform operation = twice) {
    return operation(input);
}

int demo() {
    Transform selected = twice;
    int first = apply(5, selected);
    selected = thrice;
    return first + apply(5, selected);
}
```

## 5. C#

Call `Example.Demo()`.

```csharp
using System;

static class Example {
    static int Twice(int value) {
        return value * 2;
    }

    static int Thrice(int value) {
        return value * 3;
    }

    static int Apply(int input, Func<int, int> operation) {
        return operation(input);
    }

    static int Apply(int input) {
        return Apply(input, Twice);
    }

    public static int Demo() {
        Func<int, int> selected = Twice;
        int first = Apply(5, selected);
        selected = Thrice;
        return first + Apply(5, selected);
    }
}
```

## 6. TypeScript

Call `demo()`.

```typescript
type Transform = (x: number) => number;

function twice(value: number): number {
    return value * 2;
}

function thrice(value: number): number {
    return value * 3;
}

function apply(input: number, operation: Transform = twice): number {
    return operation(input);
}

function demo(): number {
    let selected: Transform = twice;
    const first = apply(5, selected);
    selected = thrice;
    return first + apply(5, selected);
}
```

## 7. Go

Call `demo()`.

```go
package main

type Transform func(int) int

func twice(value int) int {
    return value * 2
}

func thrice(value int) int {
    return value * 3
}

func apply(input int, operation Transform) int {
    if operation == nil {
        operation = twice
    }
    return operation(input)
}

func demo() int {
    var selected Transform = twice
    first := apply(5, selected)
    selected = thrice
    return first + apply(5, selected)
}
```

## 8. Rust

Call `demo()`.

```rust
type Transform = fn(i32) -> i32;

fn twice(value: i32) -> i32 {
    value * 2
}

fn thrice(value: i32) -> i32 {
    value * 3
}

fn apply(input: i32, operation: Option<Transform>) -> i32 {
    operation.unwrap_or(twice)(input)
}

pub fn demo() -> i32 {
    let mut selected: Transform = twice;
    let first = apply(5, Some(selected));
    selected = thrice;
    first + apply(5, Some(selected))
}
```

## What the example shows

`apply` calls both strategies in the same way. To add another calculation, supply another method with the same calling convention.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 206 | 327 | 15 | 1.00× |
| Python | 204 | 272 | 17 | 0.99× |
| Java | 428 | 605 | 26 | 2.08× |
| C++ | 304 | 393 | 22 | 1.48× |
| C# | 360 | 540 | 26 | 1.75× |
| TypeScript | 345 | 439 | 20 | 1.67× |
| Go | 318 | 434 | 25 | 1.54× |
| Rust | 305 | 398 | 20 | 1.48× |

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Strategy in Python: Conceptual Example](https://refactoring.guru/design-patterns/strategy/python/example)
