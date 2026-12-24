# 01. Iterator: LMX and seven other languages

Iterator returns one item at a time and remembers where to resume.

## How the example works

`numbers\next` advances `position` and returns 1, 2 and 3. The loop in `cycles\iterate` passes each number to a body that doubles it and adds it to the running total. That gives 2 + 4 + 6.

The call `numbers\demo()` returns **12**.

## 1. LMX

```lmx
cycles:
    @: iteration body
    iterate:
        while: 1
            iteration()
            catch:
                Stop:
                    break
            ---
            body()

numbers:
    position :int 0
    return: int
    next:
        throws: Stop
        if: \position >= 3
            throw: Stop()
        \position += 1
        return: \position
    demo:
        \position := 0
        total :int 0
        cycles\iterate: item :int numbers\next()
            item *= 2
            total += item
        return: total
```

`\position` names the field retained between calls to `next`. Before starting the loop, `demo` resets the position. The `Stop` handler also ends the loop if the body signals `Stop`.

To sum 1 + 2 + 3 without doubling, replace the two statements with `[total := total + item]`. The square brackets pass one structure in the `body` position. Without them the ordinary method `cycles\iterate` would look for an input named `total`. Parentheses leave that meaning unchanged. The kernel control receiver `each` interprets the clean graph itself and runs `total := total + item` as its loop body.

## 2. Python

Call `demo()`.

```python
class Numbers:
    def __init__(self):
        self.position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= 3:
            raise StopIteration
        self.position += 1
        return self.position


def iterate(iteration, body):
    while True:
        try:
            body(next(iteration))
        except StopIteration:
            return


def demo():
    numbers = Numbers()
    total = 0

    def body(item):
        nonlocal total
        item *= 2
        total += item

    iterate(numbers, body)
    return total
```

## 3. Java

Call `Example.demo()`.

```java
import java.util.NoSuchElementException;
import java.util.function.IntConsumer;
import java.util.function.IntSupplier;

class Example {
    static class Numbers {
        int position;

        int next() {
            if (position >= 3) {
                throw new NoSuchElementException();
            }
            return ++position;
        }
    }

    static void iterate(IntSupplier iteration, IntConsumer body) {
        while (true) {
            try {
                body.accept(iteration.getAsInt());
            } catch (NoSuchElementException stop) {
                return;
            }
        }
    }

    public static int demo() {
        Numbers numbers = new Numbers();
        int[] total = {0};
        iterate(numbers::next, item -> {
            item *= 2;
            total[0] += item;
        });
        return total[0];
    }
}
```

## 4. C++

Call `demo()`.

```cpp
#include <functional>

struct Stop {};

struct Numbers {
    int position = 0;

    int next() {
        if (position >= 3) {
            throw Stop{};
        }
        return ++position;
    }
};

void iterate(std::function<int()> iteration, std::function<void(int)> body) {
    while (true) {
        try {
            body(iteration());
        } catch (const Stop&) {
            return;
        }
    }
}

int demo() {
    Numbers numbers;
    int total = 0;
    iterate([&] { return numbers.next(); }, [&](int item) {
        item *= 2;
        total += item;
    });
    return total;
}
```

## 5. C#

Call `Example.Demo()`.

```csharp
using System;

static class Example {
    sealed class Stop : Exception {}

    sealed class Numbers {
        int position;

        public int Next() {
            if (position >= 3) {
                throw new Stop();
            }
            return ++position;
        }
    }

    static void Iterate(Func<int> iteration, Action<int> body) {
        while (true) {
            try {
                body(iteration());
            } catch (Stop) {
                return;
            }
        }
    }

    public static int Demo() {
        var numbers = new Numbers();
        int total = 0;
        Iterate(numbers.Next, item => {
            item *= 2;
            total += item;
        });
        return total;
    }
}
```

## 6. TypeScript

Call `demo()`.

```typescript
class Stop extends Error {}

class Numbers {
    position = 0;

    next(): number {
        if (this.position >= 3) {
            throw new Stop();
        }
        return ++this.position;
    }
}

function iterate(iteration: () => number, body: (item: number) => void): void {
    while (true) {
        try {
            body(iteration());
        } catch (error) {
            if (error instanceof Stop) {
                return;
            }
            throw error;
        }
    }
}

function demo(): number {
    const numbers = new Numbers();
    let total = 0;
    iterate(() => numbers.next(), item => {
        item *= 2;
        total += item;
    });
    return total;
}
```

## 7. Go

Call `demo()`.

```go
package main

type Numbers struct {
    position int
}

func (numbers *Numbers) next() (int, bool) {
    if numbers.position >= 3 {
        return 0, false
    }
    numbers.position++
    return numbers.position, true
}

func iterate(iteration func() (int, bool), body func(int) bool) {
    for {
        item, ok := iteration()
        if !ok || !body(item) {
            return
        }
    }
}

func demo() int {
    numbers := Numbers{}
    total := 0
    iterate(numbers.next, func(item int) bool {
        item *= 2
        total += item
        return true
    })
    return total
}
```

## 8. Rust

Call `demo()`.

```rust
struct Numbers {
    position: i32,
}

impl Numbers {
    fn next(&mut self) -> Option<i32> {
        if self.position >= 3 {
            return None;
        }
        self.position += 1;
        Some(self.position)
    }
}

fn iterate(mut iteration: impl FnMut() -> Option<i32>,
           mut body: impl FnMut(i32) -> Option<()>) {
    while let Some(item) = iteration() {
        if body(item).is_none() {
            return;
        }
    }
}

pub fn demo() -> i32 {
    let mut numbers = Numbers { position: 0 };
    let mut total = 0;
    iterate(|| numbers.next(), |mut item| {
        item *= 2;
        total += item;
        Some(())
    });
    total
}
```

## What the example shows

The next call to `next` signals the end with `Stop`. The source determines how many items there are, leaving the loop body to process a single item.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 269 | 538 | 27 | 1.00× |
| Python | 363 | 579 | 33 | 1.35× |
| Java | 524 | 858 | 36 | 1.95× |
| C++ | 375 | 595 | 34 | 1.39× |
| C# | 389 | 731 | 36 | 1.45× |
| TypeScript | 413 | 687 | 35 | 1.54× |
| Go | 391 | 592 | 33 | 1.45× |
| Rust | 424 | 665 | 33 | 1.58× |

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Iterator in Python: Conceptual Example](https://refactoring.guru/design-patterns/iterator/python/example)
