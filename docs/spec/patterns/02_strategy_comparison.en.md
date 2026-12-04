# 02. Strategy: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task and scope

Python's twice/thrice/apply/demo are moved into one strategy group with shared DATA. The selected reference changes between two calls to apply; the prepared default operation=twice is preserved.

**Expected result: 25.**

Two algorithms, a shared consumer, a default, and reference reassignment are preserved. An additional named contract for the callable variable is outside the task. All calls follow ordinary argument admission for the selected method.

## LMX architecture

The Python functions twice, thrice, apply, and demo become methods of a single strategy group. Shared DATA declarations replace repeated parameters; selected remains a genuinely reassignable reference, and apply retains its operation default.

The structure provides the shared DATA of related methods. A method accesses the fields it needs; the remaining fields do not require a separate wrapper for demo. An ordinary reference `@: name method` retains method without calling it; `name(...)` calls the selected Structure. The program still uses the types of declared fields and the rules of specific calls. [Binding and references](../LMX_semantics.en.md#binding-places)

A blank line closes the root syntactic block. An internal `---` is retained where the enclosing structure must continue. `node\` selects a lexical relationship, rather than a traversal to parent. [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is the **number of non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. Whitespace is excluded only from the measurement; the source retains its required formatting. The total size and number of physical lines are also provided. Normalization: LF, no leading or trailing blank lines, and one LF after the final line.

The entire displayed listing is counted: declarations, imports, required language wrappers, methods, and the demonstration. The external invocation, main, printing, test harness, Markdown, and runtime/standard-library implementation are excluded. Names are not normalized. Python omits optional annotations; equivalent static guarantees are not claimed. The table measures these programs, rather than a theoretical minimum for each language.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 206 | 327 | 15 | 1.00× |
| Python | 204 | 272 | 17 | 0.99× |
| Java | 428 | 605 | 26 | 2.08× |
| C++ | 304 | 393 | 22 | 1.48× |
| C# | 360 | 540 | 26 | 1.75× |
| TypeScript | 345 | 439 | 20 | 1.67× |
| Go | 318 | 434 | 25 | 1.54× |
| Rust | 305 | 398 | 20 | 1.48× |

A ratio greater than 1 means a longer listing by non-whitespace character count.

## 1. LMX

```lmx
strategy:
    int: value
    @: operation @twice
    return: int
    twice:
        return: value * 2
    thrice:
        return: value * 3
    apply:
        return: operation(value)
    demo:
        @: selected @twice
        int: first apply(5; selected)
        selected := @thrice
        return: first + apply(5; selected)
```
External invocation: `strategy\demo()`. It is excluded from the measurement.

All methods use the value, operation, and return declarations in shared DATA. A method need not access every field. apply(5; selected) explicitly supplies value and operation. operation(value) calls the selected method and processes the explicit argument again in the same active DATA: value remains 5, operation retains the explicitly selected operation and is not used by the arithmetic body. demo is an ordinary method of the group. @: selected @twice creates a reference to the method without calling it; selected := @thrice reassigns it under the general rules. The program introduces no separate positional-signature description. On a new independent entry, apply(5) uses the default twice; within already active DATA, omitting operation preserves its current prepared value. A same-named CODE local does not displace it by itself.

The first apply(5; selected) uses twice and returns 10. After selected := @thrice, the second returns 15. A new independent apply(5) receives the original default twice; a call in the same active DATA would retain the last explicitly supplied operation.

## 2. Python

```python
def twice(value):
    return value * 2


def thrice(value):
    return value * 3


def apply(input, operation=twice):
    return operation(input)


def demo():
    selected = twice
    first = apply(5, selected)
    selected = thrice
    return first + apply(5, selected)
```
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

```java
import java.util.function.IntUnaryOperator;

class Example {
    static int twice(int value) {
        return value * 2;
    }

    static int thrice(int value) {
        return value * 3;
    }

    static int apply(int input, IntUnaryOperator operation) {
        return operation.applyAsInt(input);
    }

    static int apply(int input) {
        return apply(input, Example::twice);
    }

    public static int demo() {
        IntUnaryOperator selected = Example::twice;
        int first = apply(5, selected);
        selected = Example::thrice;
        return first + apply(5, selected);
    }
}
```
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

```cpp
#include <functional>

using Transform = std::function<int(int)>;

int twice(int value) {
    return value * 2;
}

int thrice(int value) {
    return value * 3;
}

int apply(int input, Transform operation = twice) {
    return operation(input);
}

int demo() {
    Transform selected = twice;
    int first = apply(5, selected);
    selected = thrice;
    return first + apply(5, selected);
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

```csharp
using System;

static class Example {
    static int Twice(int value) {
        return value * 2;
    }

    static int Thrice(int value) {
        return value * 3;
    }

    static int Apply(int input, Func<int, int> operation) {
        return operation(input);
    }

    static int Apply(int input) {
        return Apply(input, Twice);
    }

    public static int Demo() {
        Func<int, int> selected = Twice;
        int first = Apply(5, selected);
        selected = Thrice;
        return first + Apply(5, selected);
    }
}
```
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

```typescript
type Transform = (x: number) => number;

function twice(value: number): number {
    return value * 2;
}

function thrice(value: number): number {
    return value * 3;
}

function apply(input: number, operation: Transform = twice): number {
    return operation(input);
}

function demo(): number {
    let selected: Transform = twice;
    const first = apply(5, selected);
    selected = thrice;
    return first + apply(5, selected);
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

```go
package main

type Transform func(int) int

func twice(value int) int {
    return value * 2
}

func thrice(value int) int {
    return value * 3
}

func apply(input int, operation Transform) int {
    if operation == nil {
        operation = twice
    }
    return operation(input)
}

func demo() int {
    var selected Transform = twice
    first := apply(5, selected)
    selected = thrice
    return first + apply(5, selected)
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

```rust
type Transform = fn(i32) -> i32;

fn twice(value: i32) -> i32 {
    value * 2
}

fn thrice(value: i32) -> i32 {
    value * 3
}

fn apply(input: i32, operation: Option<Transform>) -> i32 {
    operation.unwrap_or(twice)(input)
}

pub fn demo() -> i32 {
    let mut selected: Transform = twice;
    let first = apply(5, Some(selected));
    selected = thrice;
    first + apply(5, Some(selected))
}
```
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

Shared DATA, ordinary references, and the operation default are preserved. Links to the rules have been moved to docs.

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

- [Refactoring.Guru — Strategy in Python: Conceptual Example](https://refactoring.guru/design-patterns/strategy/python/example)
