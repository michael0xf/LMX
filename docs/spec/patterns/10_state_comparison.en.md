# 10. State: LMX and seven other languages

In State, the current state determines the next action of an object.

## How the example works

The `state` field of `machine` initially points to `closed`. Each `demo` creates its own machine `m`. The `closed` method selects `opened` and returns 0. The `opened` method selects `closed` and returns 1. Three calls produce 0, 1 and 0.

The call `machine\demo()` returns **1**.

## 1. LMX

```lmx
machine:
    return: int
    closed:
        node\lmx\state := @opened
        return: 0
    opened:
        node\lmx\state := @closed
        return: 1
    lmx: state := @closed
    demo:
        @: m := (merge(@machine, ()))
        int: result := m\lmx\state()
        result += m\lmx\state()
        result += m\lmx\state()
        return: result
```

## 2. Python

Call `demo()`.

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

## 3. Java

Call `Example.demo()`.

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

## 4. C++

Call `demo()`.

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

## 5. C#

Call `Example.Demo()`.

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

## 6. TypeScript

Call `demo()`.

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

## 7. Go

Call `demo()`.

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

## 8. Rust

Call `demo()`.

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

## What the example shows

`merge` copies the machine graph and remaps its `parent` links. A write to `node\lmx\state` therefore changes the field that the next `m\lmx\state()` reads. Empty parentheses call the selected method without arguments. After the third call `m` points to `opened` and the `machine` prototype still points to `closed`.

`import` uses the source declarations and `copy` transfers the addresses held in source slots. Both retain the original parent of the method. This example requires an independent instance for each run.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 222 | 351 | 15 | 1.00× |
| Python | 250 | 362 | 18 | 1.13× |
| Java | 326 | 481 | 23 | 1.47× |
| C++ | 307 | 435 | 22 | 1.38× |
| C# | 267 | 443 | 27 | 1.20× |
| TypeScript | 283 | 414 | 21 | 1.27× |
| Go | 325 | 429 | 24 | 1.46× |
| Rust | 340 | 481 | 23 | 1.53× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — State in Python, conceptual example](https://refactoring.guru/design-patterns/state/python/example)
