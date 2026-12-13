# 07. Command: LMX and seven other languages

Command gives an action a value that can be stored and passed to an invoker.

## How the example works

Each call of `demo` starts with `value = 0`. The first `actions\invoke()` runs the default command and adds 2. The second call passes `@actions\twice` and doubles the same value. The two commands share the variable in the active `demo` frame, just like `nonlocal value` in Python.

The call `commands\demo()` returns **4**.

## 1. LMX

```lmx
commands:
    int: value := 0
    return: int
    actions:
        lmx: command := @add_two
        add_two:
            value += 2
        twice:
            value *= 2
        invoke:
            command()
    demo:
        actions\invoke()
        actions\invoke(@actions\twice)
        return: value
```

## 2. Python

Call `demo()`.

```python
def demo():
    value = 0

    def add_two_command():
        nonlocal value
        value += 2

    def double_command():
        nonlocal value
        value *= 2

    def invoke(command=add_two_command):
        command()

    invoke()
    invoke(double_command)
    return value
```

## 3. Java

Call `Example.demo()`.

```java
class Example {
    static class Counter {
        int value = 0;

        void addTwoCommand() {
            value += 2;
        }

        void doubleCommand() {
            value *= 2;
        }

        void invoke(Runnable command) {
            command.run();
        }

        void invoke() {
            invoke(this::addTwoCommand);
        }
    }

    public static int demo() {
        Counter counter = new Counter();
        counter.invoke();
        counter.invoke(counter::doubleCommand);
        return counter.value;
    }
}
```

## 4. C++

Call `demo()`.

```cpp
#include <functional>

int demo() {
    int value = 0;
    auto addTwoCommand = [&value] {
        value += 2;
    };
    auto doubleCommand = [&value] {
        value *= 2;
    };
    auto invoke = [&](std::function<void()> command = {}) {
        if (command) command();
        else addTwoCommand();
    };
    invoke();
    invoke(doubleCommand);
    return value;
}
```

## 5. C#

Call `Example.Demo()`.

```csharp
using System;

static class Example {
    public static int Demo() {
        int value = 0;
        void AddTwoCommand() {
            value += 2;
        }
        void DoubleCommand() {
            value *= 2;
        }
        void Invoke(Action command = null) {
            if (command == null) command = AddTwoCommand;
            command();
        }
        Invoke();
        Invoke(DoubleCommand);
        return value;
    }
}
```

## 6. TypeScript

Call `demo()`.

```typescript
function demo(): number {
    let value = 0;
    const addTwoCommand = () => {
        value += 2;
    };
    const doubleCommand = () => {
        value *= 2;
    };
    function invoke(command: () => void = addTwoCommand): void {
        command();
    }
    invoke();
    invoke(doubleCommand);
    return value;
}
```

## 7. Go

Call `demo()`.

```go
package main

func demo() int {
    value := 0
    addTwoCommand := func() {
        value += 2
    }
    doubleCommand := func() {
        value *= 2
    }
    invoke := func(command func()) {
        if command == nil {
            command = addTwoCommand
        }
        command()
    }
    invoke(nil)
    invoke(doubleCommand)
    return value
}
```

## 8. Rust

Call `demo()`.

```rust
use std::cell::Cell;

pub fn demo() -> i32 {
    let value = Cell::new(0);
    let add_two_command = || value.set(value.get() + 2);
    let double_command = || value.set(value.get() * 2);
    let invoke = |command: Option<&dyn Fn()>| {
        command.unwrap_or(&add_two_command)();
    };
    invoke(None);
    invoke(Some(&double_command));
    value.get()
}
```

## What the example shows

Both commands update the same field. The invoker determines when to act, and the selected command determines how the number changes.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 169 | 304 | 15 | 1.00× |
| Python | 185 | 283 | 17 | 1.09× |
| Java | 317 | 543 | 28 | 1.88× |
| C++ | 252 | 371 | 18 | 1.49× |
| C# | 250 | 437 | 20 | 1.48× |
| TypeScript | 210 | 318 | 15 | 1.24× |
| Go | 214 | 353 | 20 | 1.27× |
| Rust | 281 | 361 | 13 | 1.66× |

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Command](https://refactoring.guru/design-patterns/command)
- [Refactoring.Guru — Command in Python, conceptual example](https://refactoring.guru/design-patterns/command/python/example)
