# 07. Command: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task and scope

demo creates a separate CommandState with value = 0. invoke(state) first executes add_two by default, then invoke(state; @twice) selects the second command. Both commands change state\value; the result is 4.

**Expected result: 4.**

Synchronous execution of two commands while the local context is available. A queue, undo, and serialization are outside this example. An ordinary method reference does not by itself extend a local variable's lifetime.

## LMX architecture

The Python demo contains a local counter, two commands, and invoke. In LMX, the related methods reside in commands, while the mutable value remains local to demo. invoke obtains this place before calling the selected command.

The structure provides the shared DATA of related methods. A method accesses the fields it needs; the remaining fields do not require a separate wrapper for demo. An ordinary reference `@: name method` retains method without calling it; `name(...)` calls the selected Structure. The program still uses the types of declared fields and the rules of specific calls. [Binding and references](../LMX_semantics.en.md#binding-places)

A blank line closes the root syntactic block. An internal `---` is retained where the enclosing structure must continue. `node\` selects a lexical relationship, rather than a traversal to parent. [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is the **number of non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. Whitespace is excluded only from the measurement; the source retains its required formatting. The total size and number of physical lines are also provided. Normalization: LF, no leading or trailing blank lines, and one LF after the final line.

The entire displayed listing is counted: declarations, imports, required language wrappers, methods, and the demonstration. The external invocation, main, printing, test harness, Markdown, and runtime/standard-library implementation are excluded. Names are not normalized. Python omits optional annotations; equivalent static guarantees are not claimed. The table measures these programs, rather than a theoretical minimum for each language.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 210 | 330 | 18 | 1.00× |
| Python | 185 | 283 | 17 | 0.88× |
| Java | 317 | 543 | 28 | 1.51× |
| C++ | 252 | 371 | 18 | 1.20× |
| C# | 250 | 437 | 20 | 1.19× |
| TypeScript | 210 | 318 | 15 | 1.00× |
| Go | 214 | 353 | 20 | 1.02× |
| Rust | 281 | 361 | 13 | 1.34× |

A ratio greater than 1 means a longer listing by non-whitespace character count.

## 1. LMX

```lmx
CommandState:
    int: value 0

commands:
    @: state
    @: command @add_two
    return: int
    add_two:
        state\value += 2
    twice:
        state\value *= 2
    invoke:
        command(state)
    demo:
        @: state (int: value 0)
        invoke(state)
        invoke(state; @twice)
        return: state\value
```
External invocation: `commands\demo()`. It is excluded from the measurement.

The commands structure groups related methods. The declaration @: command @add_two defines an ordinary reference with a default value. demo creates a separate CommandState, and invoke(state; command) passes the same reference to the selected command. add_two and twice change state\value: 0 → 2 → 4. A new demo creates a new state. Simple state passing is expressed through arguments; there are no intermediate dynamic variables here. The shared return:int describes demo's numeric result; action results are not consumed.

At the start of demo, a CommandState with value = 0 is created. invoke(state) uses add_two and changes state\value to 2. invoke(state; @twice) explicitly selects the second command and changes the same field to 4. A repeated demo creates a new state.

## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

The commands operating on the caller's value place are preserved. required in invoke reaches that place before the command is called; no separate graph state object is added.

The other seven listings are unchanged from the uploaded archive.

## Verification

LMX was checked against the rules in docs: DATA/CODE roles, arguments, binding, lexical node, and syntactic boundaries. For copy/merge, the result stream and explicit grouping are taken into account. The expected results refer to this model.

The original revision reported execution of Python, Java, C++, and TypeScript and static inspection of C#, Go, and Rust. Their listings are unchanged; this revision claims no new runs. The LMX core was not run here.

The metrics are recalculated directly from the eight main source blocks. The external invocation and test harness are excluded.

## Sources for rules and examples

- [Binding](../LMX_semantics.en.md#binding-places), [structural calls](../LMX_semantics.en.md#structural-call), and the optional standalone [`Name :: DATA` contract](../LMX_semantics.en.md#fn-signature).
- [Supplied declarations](../LMX_semantics.en.md#declaration-arguments) and [importing root const declarations](../LMX_semantics.en.md#import-receiver).
- [A blank line closes a root block](../LMX_grammar.en.md#levels).

Previously used online examples of the pattern's roles are retained as sources. The programs shown are adaptations of a shared scenario, rather than verbatim copies or measurements of those pages' length.

- [Refactoring.Guru — Command](https://refactoring.guru/design-patterns/command)
- [Refactoring.Guru — Command in Python, conceptual example](https://refactoring.guru/design-patterns/command/python/example)
