# 05. Observer: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task and scope

Two retained handlers receive events 3 and 8. The first stores the latest value, and the second accumulates the sum. After the demonstration, last = 8 and total = 11.

**Expected result: 11.**

Two synchronous callback slots and one state. A queue, a dynamic subscription list, unsubscription, and an error policy require additional logic. Python and the other versions may represent the state and publisher as separate objects; LMX combines them in one group for this scenario.

## LMX architecture

Python stores one state and two handler references. In LMX, the related data, handlers, notify, and demo are grouped in observer. The two callback slots are preserved; separate classes or namespace wrappers are unnecessary for this demonstration.

The structure provides the shared DATA of related methods. A method accesses the fields it needs; the remaining fields do not require a separate wrapper for demo. An ordinary reference `@: name method` retains method without calling it; `name(...)` calls the selected Structure. The program still uses the types of declared fields and the rules of specific calls. [Binding and references](../LMX_semantics.en.md#binding-places)

A blank line closes the root syntactic block. An internal `---` is retained where the enclosing structure must continue. `node\` selects a lexical relationship, rather than a traversal to parent. [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is the **number of non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. Whitespace is excluded only from the measurement; the source retains its required formatting. The total size and number of physical lines are also provided. Normalization: LF, no leading or trailing blank lines, and one LF after the final line.

The entire displayed listing is counted: declarations, imports, required language wrappers, methods, and the demonstration. The external invocation, main, printing, test harness, Markdown, and runtime/standard-library implementation are excluded. Names are not normalized. Python omits optional annotations; equivalent static guarantees are not claimed. The table measures these programs, rather than a theoretical minimum for each language.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 230 | 381 | 20 | 1.00× |
| Python | 425 | 588 | 28 | 1.85× |
| Java | 565 | 884 | 39 | 2.46× |
| C++ | 469 | 655 | 35 | 2.04× |
| C# | 552 | 924 | 47 | 2.40× |
| TypeScript | 543 | 752 | 37 | 2.36× |
| Go | 468 | 593 | 32 | 2.03× |
| Rust | 662 | 902 | 44 | 2.88× |

A ratio greater than 1 means a longer listing by non-whitespace character count.

## 1. LMX

```lmx
observer:
    int: value
    int: last 0
    int: total 0
    @: first @remember
    @: second @accumulate
    return: int
    remember:
        node\last := value
    accumulate:
        node\total += value
    notify:
        first(value)
        second(value)
    demo:
        node\last := 0
        node\total := 0
        notify(3)
        notify(8)
        return: node\total
```
External invocation: `observer\demo()`. It is excluded from the measurement.

As in the original Python, remember and accumulate operate on one state, and notify calls two retained references. In LMX, these methods naturally belong to one observer structure. first and second initially point to remember and accumulate through the ordinary @: name value form; no separate signature description is added. notify(3) and notify(8) explicitly supply value in the shared active DATA; first(value) and second(value) process that actual argument again in the same DATA places. node\last and node\total explicitly select observer's lexical state, which persists between notifications. demo resets this state before the sequence. Shared DATA may have fields that an individual method does not read. return:int describes demo's permitted numeric result; calls to notify and the handlers are used only for their effects, do not consume a result, and require no synthetic return.

Event 3 gives last = 3 and total = 3; event 8 gives last = 8 and total = 11. Two handlers per event mean four calls. A repeated demo starts a new sequence by explicitly resetting the state.

## 2. Python

```python
class ObserverState:
    def __init__(self):
        self.last = 0
        self.total = 0

    def remember(self, observed):
        self.last = observed

    def accumulate(self, amount):
        self.total += amount


class Publisher:
    def __init__(self, first, second):
        self.first = first
        self.second = second

    def notify(self, event):
        self.first(event)
        self.second(event)


def demo():
    state = ObserverState()
    publisher = Publisher(state.remember, state.accumulate)
    publisher.notify(3)
    publisher.notify(8)
    return state.total
```
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

```java
import java.util.function.IntConsumer;

class Example {
    static class ObserverState {
        int last;
        int total;

        void remember(int observed) {
            last = observed;
        }

        void accumulate(int amount) {
            total += amount;
        }
    }

    static class Publisher {
        IntConsumer first;
        IntConsumer second;

        Publisher(IntConsumer first, IntConsumer second) {
            this.first = first;
            this.second = second;
        }

        void notify(int event) {
            first.accept(event);
            second.accept(event);
        }
    }

    public static int demo() {
        ObserverState state = new ObserverState();
        Publisher publisher = new Publisher(state::remember, state::accumulate);
        publisher.notify(3);
        publisher.notify(8);
        return state.total;
    }
}
```
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

```cpp
#include <functional>

struct ObserverState {
    int last = 0;
    int total = 0;

    void remember(int observed) {
        last = observed;
    }

    void accumulate(int amount) {
        total += amount;
    }
};

struct Publisher {
    std::function<void(int)> first;
    std::function<void(int)> second;

    void notify(int event) {
        first(event);
        second(event);
    }
};

int demo() {
    ObserverState state;
    Publisher publisher{
        [&state](int value) { state.remember(value); },
        [&state](int value) { state.accumulate(value); }
    };
    publisher.notify(3);
    publisher.notify(8);
    return state.total;
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

```csharp
using System;

static class Example
{
    sealed class ObserverState
    {
        public int Last;
        public int Total;

        public void Remember(int observed)
        {
            Last = observed;
        }

        public void Accumulate(int amount)
        {
            Total += amount;
        }
    }

    sealed class Publisher
    {
        public Action<int> First;
        public Action<int> Second;

        public Publisher(Action<int> first, Action<int> second)
        {
            First = first;
            Second = second;
        }

        public void Notify(int value)
        {
            First(value);
            Second(value);
        }
    }

    public static int Demo()
    {
        var state = new ObserverState();
        var publisher = new Publisher(state.Remember, state.Accumulate);
        publisher.Notify(3);
        publisher.Notify(8);
        return state.Total;
    }
}
```
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

```typescript
type Listener = (value: number) => void;

class ObserverState {
    last = 0;
    total = 0;

    remember = (observed: number): void => {
        this.last = observed;
    };

    accumulate = (amount: number): void => {
        this.total += amount;
    };
}

class Publisher {
    first: Listener;
    second: Listener;

    constructor(first: Listener, second: Listener) {
        this.first = first;
        this.second = second;
    }

    notify(event: number): void {
        this.first(event);
        this.second(event);
    }
}

function demo(): number {
    const state = new ObserverState();
    const publisher = new Publisher(state.remember, state.accumulate);
    publisher.notify(3);
    publisher.notify(8);
    return state.total;
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

```go
package main

type ObserverState struct {
    last  int
    total int
}

func (state *ObserverState) remember(observed int) {
    state.last = observed
}

func (state *ObserverState) accumulate(amount int) {
    state.total += amount
}

type Publisher struct {
    first  func(int)
    second func(int)
}

func (publisher *Publisher) notify(event int) {
    publisher.first(event)
    publisher.second(event)
}

func demo() int {
    state := ObserverState{}
    publisher := Publisher{state.remember, state.accumulate}
    publisher.notify(3)
    publisher.notify(8)
    return state.total
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

```rust
use std::cell::Cell;

struct ObserverState {
    last: Cell<i32>,
    total: Cell<i32>,
}

impl ObserverState {
    fn remember(&self, observed: i32) {
        self.last.set(observed);
    }

    fn accumulate(&self, amount: i32) {
        self.total.set(self.total.get() + amount);
    }
}

struct Publisher<'a> {
    first: &'a dyn Fn(i32),
    second: &'a dyn Fn(i32),
}

impl<'a> Publisher<'a> {
    fn notify(&self, event: i32) {
        (self.first)(event);
        (self.second)(event);
    }
}

pub fn demo() -> i32 {
    let state = ObserverState {
        last: Cell::new(0),
        total: Cell::new(0),
    };
    let remember = |observed| state.remember(observed);
    let accumulate = |amount| state.accumulate(amount);
    let publisher = Publisher {
        first: &remember,
        second: &accumulate,
    };
    publisher.notify(3);
    publisher.notify(8);
    state.total.get()
}
```
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

The two handlers and explicit writes to observer's lexical state are preserved. Links to the rules have been moved to docs.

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

- [Refactoring.Guru — Observer in Python, original conceptual example](https://refactoring.guru/design-patterns/observer/python/example)
