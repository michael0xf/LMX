# 08. Template Method: LMX and seven other languages

Template Method fixes the order of the steps while allowing the actions at those steps to vary.

## How the example works

`execute` passes the result of `prepare` to `finish`. In both calls `increment` turns 4 into 5. The first call doubles that value with `twice` and the second squares it with `square`. We add 10 and 25.

The call `pipeline\demo()` returns **35**.

## 1. LMX

```lmx
pipeline:
    int: value
    @: prepare
    @: finish
    return: int
    increment:
        return: value + 1
    twice:
        return: value * 2
    square:
        return: value * value
    execute:
        value := prepare(value)
        return: finish(value)
    demo:
        int: first := execute(4, @increment, @twice)
        return: first + execute(4, @increment, @square)
```

## 2. Python

Call `demo()`.

```python
def increment(value):
    return value + 1

def twice(value):
    return value * 2

def square(value):
    return value * value

def pipeline(input, prepare, finish):
    intermediate = prepare(input)
    return finish(intermediate)

def demo():
    prepare = increment
    finish = twice
    first = pipeline(4, prepare, finish)
    finish = square
    return first + pipeline(4, prepare, finish)
```

## 3. Java

Call `Example.demo()`.

```java
import java.util.function.IntUnaryOperator;

class Example {
    static int increment(int value) {
        return value + 1;
    }

    static int twice(int value) {
        return value * 2;
    }

    static int square(int value) {
        return value * value;
    }

    static int pipeline(int input, IntUnaryOperator prepare,
                        IntUnaryOperator finish) {
        int intermediate = prepare.applyAsInt(input);
        return finish.applyAsInt(intermediate);
    }

    public static int demo() {
        IntUnaryOperator prepare = Example::increment;
        IntUnaryOperator finish = Example::twice;
        int first = pipeline(4, prepare, finish);
        finish = Example::square;
        return first + pipeline(4, prepare, finish);
    }
}
```

## 4. C++

Call `demo()`.

```cpp
int increment(int value) {
    return value + 1;
}

int twice(int value) {
    return value * 2;
}

int square(int value) {
    return value * value;
}

using Step = int (*)(int);

int pipeline(int input, Step prepare, Step finish) {
    int intermediate = prepare(input);
    return finish(intermediate);
}

int demo() {
    Step prepare = increment;
    Step finish = twice;
    int first = pipeline(4, prepare, finish);
    finish = square;
    return first + pipeline(4, prepare, finish);
}
```

## 5. C#

Call `Example.Demo()`.

```csharp
using System;

static class Example {
    static int Increment(int value) {
        return value + 1;
    }

    static int Twice(int value) {
        return value * 2;
    }

    static int Square(int value) {
        return value * value;
    }

    static int Pipeline(int input, Func<int, int> prepare,
                        Func<int, int> finish) {
        int intermediate = prepare(input);
        return finish(intermediate);
    }

    public static int Demo() {
        Func<int, int> prepare = Increment;
        Func<int, int> finish = Twice;
        int first = Pipeline(4, prepare, finish);
        finish = Square;
        return first + Pipeline(4, prepare, finish);
    }
}
```

## 6. TypeScript

Call `demo()`.

```typescript
function increment(value: number): number {
    return value + 1;
}

function twice(value: number): number {
    return value * 2;
}

function square(value: number): number {
    return value * value;
}

type Step = (value: number) => number;

function pipeline(input: number, prepare: Step, finish: Step): number {
    const intermediate = prepare(input);
    return finish(intermediate);
}

function demo(): number {
    const prepare: Step = increment;
    let finish: Step = twice;
    const first = pipeline(4, prepare, finish);
    finish = square;
    return first + pipeline(4, prepare, finish);
}
```

## 7. Go

Call `demo()`.

```go
package main

func increment(value int) int {
    return value + 1
}

func twice(value int) int {
    return value * 2
}

func square(value int) int {
    return value * value
}

type Step func(int) int

func pipeline(input int, prepare Step, finish Step) int {
    intermediate := prepare(input)
    return finish(intermediate)
}

func demo() int {
    prepare := Step(increment)
    finish := Step(twice)
    first := pipeline(4, prepare, finish)
    finish = square
    return first + pipeline(4, prepare, finish)
}
```

## 8. Rust

Call `demo()`.

```rust
fn increment(value: i32) -> i32 {
    value + 1
}

fn twice(value: i32) -> i32 {
    value * 2
}

fn square(value: i32) -> i32 {
    value * value
}

type Step = fn(i32) -> i32;

fn pipeline(input: i32, prepare: Step, finish: Step) -> i32 {
    let intermediate = prepare(input);
    finish(intermediate)
}

pub fn demo() -> i32 {
    let prepare: Step = increment;
    let mut finish: Step = twice;
    let first = pipeline(4, prepare, finish);
    finish = square;
    first + pipeline(4, prepare, finish)
}
```

## What the example shows

Changing the final step produces a new calculation while preserving the common sequence of preparation and completion.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 243 | 377 | 17 | 1.00× |
| Python | 305 | 398 | 19 | 1.26× |
| Java | 543 | 773 | 29 | 2.23× |
| C++ | 376 | 495 | 26 | 1.55× |
| C# | 458 | 693 | 29 | 1.88× |
| TypeScript | 478 | 606 | 26 | 1.97× |
| Go | 397 | 519 | 28 | 1.63× |
| Rust | 381 | 510 | 26 | 1.57× |

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Template Method](https://refactoring.guru/design-patterns/template-method)
- [Refactoring.Guru — Template Method in Rust, conceptual example](https://refactoring.guru/design-patterns/template-method/rust/example)
