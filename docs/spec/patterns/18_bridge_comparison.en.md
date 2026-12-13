# 18. Bridge: LMX and seven other languages

Bridge lets a caller choose a control and a device independently.

## How the example works

`basic` passes level 4 unchanged and `boost` raises it to 5. The radio doubles the level and the speaker triples it. The four combinations produce 8, 12, 15 and 10.

The call `bridge\demo()` returns **45**.

## 1. LMX

```lmx
bridge:
    int: level
    @: output
    return: int
    radio:
        return: level * 2
    speaker:
        return: level * 3
    basic:
        return: output(level)
    boost:
        level += 1
        return: output(level)
    demo:
        @: control := @basic
        @: output := @radio
        int: total := control(4 output)
        output := @speaker
        total += control(4 output)
        control := @boost
        total += control(4 output)
        output := @radio
        return: total + control(4 output)
```

## 2. Python

Call `demo()`.

```python
def radio(level):
    return level * 2

def speaker(level):
    return level * 3

def basic(level, output):
    return output(level)

def boost(level, output):
    return output(level + 1)

def demo():
    control = basic
    output = radio
    total = control(4, output)
    output = speaker
    total += control(4, output)
    control = boost
    total += control(4, output)
    output = radio
    return total + control(4, output)
```

## 3. Java

Call `Example.demo()`.

```java
import java.util.function.IntUnaryOperator;

class Example {
    interface Control {
        int apply(int level, IntUnaryOperator output);
    }

    static int radio(int level) {
        return level * 2;
    }

    static int speaker(int level) {
        return level * 3;
    }

    static int basic(int level, IntUnaryOperator output) {
        return output.applyAsInt(level);
    }

    static int boost(int level, IntUnaryOperator output) {
        return output.applyAsInt(level + 1);
    }

    static int demo() {
        Control control = Example::basic;
        IntUnaryOperator output = Example::radio;
        int total = control.apply(4, output);
        output = Example::speaker;
        total += control.apply(4, output);
        control = Example::boost;
        total += control.apply(4, output);
        output = Example::radio;
        return total + control.apply(4, output);
    }
}
```

## 4. C++

Call `demo()`.

```cpp
using Output = int (*)(int);

int radio(int level) {
    return level * 2;
}

int speaker(int level) {
    return level * 3;
}

int basic(int level, Output output) {
    return output(level);
}

int boost(int level, Output output) {
    return output(level + 1);
}

int demo() {
    auto control = basic;
    Output output = radio;
    int total = control(4, output);
    output = speaker;
    total += control(4, output);
    control = boost;
    total += control(4, output);
    output = radio;
    return total + control(4, output);
}
```

## 5. C#

Call `Example.Demo()`.

```csharp
using System;

static class Example {
    static int Radio(int level) {
        return level * 2;
    }

    static int Speaker(int level) {
        return level * 3;
    }

    static int Basic(int level, Func<int, int> output) {
        return output(level);
    }

    static int Boost(int level, Func<int, int> output) {
        return output(level + 1);
    }

    public static int Demo() {
        Func<int, Func<int, int>, int> control = Basic;
        Func<int, int> output = Radio;
        int total = control(4, output);
        output = Speaker;
        total += control(4, output);
        control = Boost;
        total += control(4, output);
        output = Radio;
        return total + control(4, output);
    }
}
```

## 6. TypeScript

Call `demo()`.

```typescript
type Output = (level: number) => number;

function radio(level: number): number {
    return level * 2;
}

function speaker(level: number): number {
    return level * 3;
}

function basic(level: number, output: Output): number {
    return output(level);
}

function boost(level: number, output: Output): number {
    return output(level + 1);
}

function demo(): number {
    let control = basic;
    let output: Output = radio;
    let total = control(4, output);
    output = speaker;
    total += control(4, output);
    control = boost;
    total += control(4, output);
    output = radio;
    return total + control(4, output);
}
```

## 7. Go

Call `demo()`.

```go
package main

type Output func(int) int

func radio(level int) int {
    return level * 2
}

func speaker(level int) int {
    return level * 3
}

func basic(level int, output Output) int {
    return output(level)
}

func boost(level int, output Output) int {
    return output(level + 1)
}

func demo() int {
    control := basic
    output := Output(radio)
    total := control(4, output)
    output = speaker
    total += control(4, output)
    control = boost
    total += control(4, output)
    output = radio
    return total + control(4, output)
}
```

## 8. Rust

Call `demo()`.

```rust
type Output = fn(i32) -> i32;

fn radio(level: i32) -> i32 {
    level * 2
}

fn speaker(level: i32) -> i32 {
    level * 3
}

fn basic(level: i32, output: Output) -> i32 {
    output(level)
}

fn boost(level: i32, output: Output) -> i32 {
    output(level + 1)
}

pub fn demo() -> i32 {
    let mut control: fn(i32, Output) -> i32 = basic;
    let mut output: Output = radio;
    let mut total = control(4, output);
    output = speaker;
    total += control(4, output);
    control = boost;
    total += control(4, output);
    output = radio;
    total + control(4, output)
}
```

## What the example shows

The four results come from two controls and two devices. Either side can be extended independently.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 314 | 517 | 23 | 1.00× |
| Python | 320 | 434 | 22 | 1.02× |
| Java | 645 | 908 | 35 | 2.05× |
| C++ | 399 | 538 | 29 | 1.27× |
| C# | 487 | 732 | 31 | 1.55× |
| TypeScript | 490 | 637 | 29 | 1.56× |
| Go | 413 | 556 | 31 | 1.32× |
| Rust | 425 | 579 | 29 | 1.35× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Bridge in Python, conceptual example](https://refactoring.guru/design-patterns/bridge/python/example)
