# 05. Observer: LMX and seven other languages

An observer receives an event and decides what to remember about it.

## How the example works

`notify` passes 3 and then 8 to two handlers. `remember` replaces the last value and `accumulate` adds to the running total. After the second event, `last` is 8 and `total` is 11.

The call `observer\demo()` returns **11**.

## 1. LMX

```lmx
observer:
    int: value
    int: last := 0
    int: total := 0
    @: first := @remember
    @: second := @accumulate
    return: int
    remember:
        node\int\last := value
    accumulate:
        node\int\total += value
    notify:
        first(value)
        second(value)
    demo:
        node\int\last := 0
        node\int\total := 0
        notify(3)
        notify(8)
        return: node\int\total
```

## 2. Python

Call `demo()`.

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

## 3. Java

Call `Example.demo()`.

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

## 4. C++

Call `demo()`.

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

## 5. C#

Call `Example.Demo()`.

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

## 6. TypeScript

Call `demo()`.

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

## 7. Go

Call `demo()`.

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

## 8. Rust

Call `demo()`.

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

## What the example shows

The method returns the total. Both observers saw the same events, yet each kept the information it needed.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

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

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Observer in Python, original conceptual example](https://refactoring.guru/design-patterns/observer/python/example)
