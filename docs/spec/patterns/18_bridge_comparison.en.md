# 18. Bridge: LMX and seven other languages

November 20, 2026. Updated November 21, 2026. Series continuation: patterns 10–18.

## Task

A numeric model of device control. basic passes level unchanged; boost increments it by 1. The radio implementation returns 2 × level, and speaker returns 3 × level. The control and output references are selected independently; demo executes all four combinations.

**External LMX invocation:** `bridge\demo()`. **Expected result: 45.**

This is a functional expression of Bridge: independent families of abstractions and implementations are expressed as functions, without mandatory class hierarchies. Both axes appear in demo; the example is not reduced to a single function with one replaceable strategy. Returned numbers model a device action; no actual drivers are involved.

## LMX architecture

Python passes output explicitly to basic and boost. In LMX, both methods receive it through the declared uninitialized @: output field of shared DATA. When output() calls the implementation, level is passed automatically. boost changes only its own level; demo's original value is unchanged. The two variables in demo independently select the high-level mode and low-level implementation.

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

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
        @: control @basic
        @: output @radio
        int: total control(4; output)
        output := @speaker
        total += control(4; output)
        control := @boost
        total += control(4; output)
        output := @radio
        return: total + control(4; output)
```
External invocation: `bridge\demo()`. It is excluded from the measurement.

For level = 4, basic/radio produces 8, basic/speaker 12, boost/speaker 15, and boost/radio 10. The sum is 45. Switching output does not require changing control; switching control does not require changing output.

## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Bridge in Python, conceptual example](https://refactoring.guru/design-patterns/bridge/python/example)
