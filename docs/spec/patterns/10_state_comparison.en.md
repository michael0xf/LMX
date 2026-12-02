# 10. State: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task

The two states closed and opened return 0 and 1 and transition the machine to each other. Three successive calls must produce 0, 1, 0. The client calls the current reference instead of checking a numeric state code.

**External LMX invocation:** `machine\demo()`. **Expected result: 1.**

These are behavioral states represented as callables, without a mandatory State class hierarchy. The demonstration creates a separate MachineState and explicitly passes it to each state. The method replaces state\current, so the next call selects new behavior. A new demo creates a new context.

## LMX architecture

In Python, Machine holds the current reference, which denotes a bound method. LMX holds current in a separate MachineState; demo explicitly passes state to the selected closed or opened method. Each method changes state\current, and the next call selects new behavior from the same structure.

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 264 | 397 | 18 | 1.00× |
| Python | 250 | 362 | 18 | 0.95× |
| Java | 326 | 481 | 23 | 1.23× |
| C++ | 307 | 435 | 22 | 1.16× |
| C# | 267 | 443 | 27 | 1.01× |
| TypeScript | 283 | 414 | 21 | 1.07× |
| Go | 325 | 429 | 24 | 1.23× |
| Rust | 340 | 481 | 23 | 1.29× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## 1. LMX

```lmx
MachineState:
    @: current @machine\closed

machine:
    @: state
    return: int
    closed:
        state\current := @opened
        return: 0
    opened:
        state\current := @closed
        return: 1
    demo:
        @: state (@: current @machine\closed)
        int: result state\current(state)
        result += state\current(state)
        result += state\current(state)
        return: result
```
External invocation: `machine\demo()`. It is excluded from the measurement.

demo creates a MachineState with current = closed. The first call returns 0 and selects opened; the second returns 1 and selects closed; the third returns 0. The calls are split into three statements, so the order of effects does not depend on precedence within a single arithmetic expression. The sum is 1.

## 2. Python

```python
class Machine:
    def __init__(self):
        self.state = self.closed

    def closed(self):
        self.state = self.opened
        return 0

    def opened(self):
        self.state = self.closed
        return 1

def demo():
    machine = Machine()
    result = machine.state()
    result += machine.state()
    result += machine.state()
    return result
```
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

```java
import java.util.function.IntSupplier;

class Example {
    IntSupplier state = this::closed;

    int closed() {
        state = this::opened;
        return 0;
    }

    int opened() {
        state = this::closed;
        return 1;
    }

    public static int demo() {
        Example machine = new Example();
        int result = machine.state.getAsInt();
        result += machine.state.getAsInt();
        result += machine.state.getAsInt();
        return result;
    }
}
```
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

```cpp
struct Machine {
    using State = int (Machine::*)();
    State state = &Machine::closed;

    int closed() {
        state = &Machine::opened;
        return 0;
    }

    int opened() {
        state = &Machine::closed;
        return 1;
    }
};

int demo() {
    Machine machine;
    int result = (machine.*machine.state)();
    result += (machine.*machine.state)();
    result += (machine.*machine.state)();
    return result;
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

```csharp
using System;

class Example {
    Func<int> state;

    Example() {
        state = Closed;
    }

    int Closed() {
        state = Opened;
        return 0;
    }

    int Opened() {
        state = Closed;
        return 1;
    }

    public static int Demo() {
        var machine = new Example();
        int result = machine.state();
        result += machine.state();
        result += machine.state();
        return result;
    }
}
```
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

```typescript
class Machine {
    closed = (): number => {
        this.state = this.opened;
        return 0;
    };

    opened = (): number => {
        this.state = this.closed;
        return 1;
    };

    state: () => number = this.closed;
}

function demo(): number {
    const machine = new Machine();
    let result = machine.state();
    result += machine.state();
    result += machine.state();
    return result;
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

```go
package main

type Machine struct {
    state func() int
}

func (machine *Machine) closed() int {
    machine.state = machine.opened
    return 0
}

func (machine *Machine) opened() int {
    machine.state = machine.closed
    return 1
}

func demo() int {
    machine := &Machine{}
    machine.state = machine.closed
    result := machine.state()
    result += machine.state()
    result += machine.state()
    return result
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

```rust
struct Machine {
    state: fn(&mut Machine) -> i32,
}

impl Machine {
    fn closed(&mut self) -> i32 {
        self.state = Self::opened;
        0
    }

    fn opened(&mut self) -> i32 {
        self.state = Self::closed;
        1
    }
}

pub fn demo() -> i32 {
    let mut machine = Machine { state: Machine::closed };
    let mut result = (machine.state)(&mut machine);
    result += (machine.state)(&mut machine);
    result += (machine.state)(&mut machine);
    result
}
```
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

The three successive calls and mutable state reference in demo's local context are preserved. Links to the rules have been moved to docs.

The other seven listings are unchanged from the uploaded archive.

## Verification

LMX was checked against the rules in docs: DATA/CODE roles, arguments, binding, lexical node, and syntactic boundaries. For copy/merge, the result stream and explicit grouping are taken into account. The expected results refer to this model.

The original revision reported execution of Python, Java, C++, and TypeScript and static inspection of C#, Go, and Rust. Their listings are unchanged; this revision claims no new runs. The LMX core was not run here.

The metrics are recalculated directly from the eight main source blocks. The external invocation and test harness are excluded.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — State in Python, conceptual example](https://refactoring.guru/design-patterns/state/python/example)
