# 01. Iterator: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task and scope

The iterator stores its position in numbers; the custom cycles\iterate executes the supplied declaration form and body. demo is a method of numbers, the natural group for this demonstration.

**Expected result: 12.**

The example contains a concrete sequence of three values and a custom loop. Stop ends the sequence; the handler covers the entire iteration, so Stop from the body also ends the loop. No generic container API is assumed.

## LMX architecture

In Python, Numbers stores the position, iterate accepts a step and a handler, and demo accumulates total. LMX preserves these roles: numbers contains next and demo, while cycles contains the custom iterate. The supplied declaration form binds the current item to the body.

The structure provides the shared DATA of related methods. A method accesses the fields it needs; the remaining fields do not require a separate wrapper for demo. An ordinary reference `@: name method` retains method without calling it; `name(...)` calls the selected Structure. The program still uses the types of declared fields and the rules of specific calls. [Binding and references](../LMX_semantics.en.md#binding-places)

A blank line closes the root syntactic block. An internal `---` is retained where the enclosing structure must continue. `node\` selects a lexical relationship, rather than a traversal to parent. [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is the **number of non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. Whitespace is excluded only from the measurement; the source retains its required formatting. The total size and number of physical lines are also provided. Normalization: LF, no leading or trailing blank lines, and one LF after the final line.

The entire displayed listing is counted: declarations, imports, required language wrappers, methods, and the demonstration. The external invocation, main, printing, test harness, Markdown, and runtime/standard-library implementation are excluded. Names are not normalized. Python omits optional annotations; equivalent static guarantees are not claimed. The table measures these programs, rather than a theoretical minimum for each language.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 287 | 561 | 28 | 1.00× |
| Python | 363 | 579 | 33 | 1.26× |
| Java | 524 | 858 | 36 | 1.83× |
| C++ | 375 | 595 | 34 | 1.31× |
| C# | 389 | 731 | 36 | 1.36× |
| TypeScript | 413 | 687 | 35 | 1.44× |
| Go | 391 | 592 | 33 | 1.36× |
| Rust | 424 | 665 | 33 | 1.48× |

A ratio greater than 1 means a longer listing by non-whitespace character count.

## 1. LMX

```lmx
cycles:
    @: iteration
    @: body
    iterate:
        while: 1
            iteration()
            catch:
                Stop:
                    break
            ---
            body()

numbers:
    int: position 0
    return: int
    next:
        throws: Stop
        if: node\position >= 3
            throw: Stop()
        node\position += 1
        return: node\position
    demo:
        node\position := 0
        int: total 0
        cycles\iterate: int: item numbers\next()
            item *= 2
            total += item
        return: total
```
External invocation: `numbers\demo()`. It is excluded from the measurement.

node\position addresses the lexically stored field of numbers. demo resets it, creates a local total, and then directly calls the qualified head cycles\iterate:. The form int: item numbers\next() and the shared body context are preserved verbatim; total changes in demo's local place. For the three values 1, 2, 3, the body accumulates 2, 4, 6; the next Stop ends the loop.

The successive values 1, 2, 3 are doubled to 2, 4, 6; total becomes 12. The next call to next produces Stop. The position is reset at the start of demo, and total is created anew as a local variable.

## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

The concise iterator and iterate are preserved: the supplied declaration remains an executable form, and the body uses the same item place. Links to the rules have been moved to docs.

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

- [Refactoring.Guru — Iterator in Python: Conceptual Example](https://refactoring.guru/design-patterns/iterator/python/example)
