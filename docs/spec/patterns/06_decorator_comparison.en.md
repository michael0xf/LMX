# 06. Decorator: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task and scope

The three functions and demo from Python are collected in one transform group. The value input and int result are declared once. Each wrapper calls the preceding link and extends its result.

**Expected result: 63.**

A fixed chain of wrappers. No listing implements arbitrary assembly or reordering of the chain at runtime. The direct external call is used consistently across all languages.

## LMX architecture

The author's translation of Python's base / with_one / with_three / demo uses a single transform group. value and return are declared once, and nested calls pass value explicitly. In all eight versions, demo calls the outer wrapper directly.

The structure provides the shared DATA of related methods. A method accesses the fields it needs; the remaining fields do not require a separate wrapper for demo. An ordinary reference `@: name method` retains method without calling it; `name(...)` calls the selected Structure. The program still uses the types of declared fields and the rules of specific calls. [Binding and references](../LMX_semantics.en.md#binding-places)

A blank line closes the root syntactic block. An internal `---` is retained where the enclosing structure must continue. `node\` selects a lexical relationship, rather than a traversal to parent. [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is the **number of non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. Whitespace is excluded only from the measurement; the source retains its required formatting. The total size and number of physical lines are also provided. Normalization: LF, no leading or trailing blank lines, and one LF after the final line.

The entire displayed listing is counted: declarations, imports, required language wrappers, methods, and the demonstration. The external invocation, main, printing, test harness, Markdown, and runtime/standard-library implementation are excluded. Names are not normalized. Python omits optional annotations; equivalent static guarantees are not claimed. The table measures these programs, rather than a theoretical minimum for each language.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 138 | 217 | 11 | 1.00× |
| Python | 140 | 184 | 14 | 1.01× |
| Java | 197 | 306 | 17 | 1.43× |
| C++ | 153 | 205 | 15 | 1.11× |
| C# | 203 | 329 | 22 | 1.47× |
| TypeScript | 213 | 269 | 15 | 1.54× |
| Go | 176 | 235 | 17 | 1.28× |
| Rust | 151 | 208 | 15 | 1.09× |

A ratio greater than 1 means a longer listing by non-whitespace character count.

## 1. LMX

```lmx
transform:
    int: value
    return: int
    base:
        return: value * 2
    with_one:
        return: base(value) + 1
    with_three:
        return: with_one(value) * 3
    demo:
        return: with_three(10)
```
External invocation: `transform\demo()`. It is excluded from the measurement.

demo calls with_three(10). Then with_one(value) and base(value) explicitly pass value into the group's shared active DATA. base returns 20, with_one returns 21, and with_three returns 63. The value DATA place is reused; each CODE has separate local places, and no graph writes are needed. demo is an ordinary method of the same group; it need not use every field of the group's DATA.

with_three(10) calls with_one(value), which calls base(value). Each receives value = 10; the results return as 20 → 21 → 63. Selecting base(10) or with_one(10) would produce 20 or 21.

## 2. Python

```python
def base(value):
    return value * 2


def with_one(value):
    return base(value) + 1


def with_three(value):
    return with_one(value) * 3


def demo():
    return with_three(10)
```
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

```java
class Example {
    static int base(int value) {
        return value * 2;
    }

    static int withOne(int value) {
        return base(value) + 1;
    }

    static int withThree(int value) {
        return withOne(value) * 3;
    }

    public static int demo() {
        return withThree(10);
    }
}
```
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

```cpp
int base(int value) {
    return value * 2;
}

int withOne(int value) {
    return base(value) + 1;
}

int withThree(int value) {
    return withOne(value) * 3;
}

int demo() {
    return withThree(10);
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

```csharp
static class Example
{
    static int Base(int value)
    {
        return value * 2;
    }

    static int WithOne(int value)
    {
        return Base(value) + 1;
    }

    static int WithThree(int value)
    {
        return WithOne(value) * 3;
    }

    public static int Demo()
    {
        return WithThree(10);
    }
}
```
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

```typescript
function base(value: number): number {
    return value * 2;
}

function withOne(value: number): number {
    return base(value) + 1;
}

function withThree(value: number): number {
    return withOne(value) * 3;
}

function demo(): number {
    return withThree(10);
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

```go
package main

func base(value int) int {
    return value * 2
}

func withOne(value int) int {
    return base(value) + 1
}

func withThree(value int) int {
    return withOne(value) * 3
}

func demo() int {
    return withThree(10)
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

```rust
fn base(value: i32) -> i32 {
    value * 2
}

fn with_one(value: i32) -> i32 {
    base(value) + 1
}

fn with_three(value: i32) -> i32 {
    with_one(value) * 3
}

pub fn demo() -> i32 {
    with_three(10)
}
```
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

The author's concise Decorator is preserved, with explicit value passing between methods. Links to the rules have been moved to docs.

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

- [Refactoring.Guru — Decorator in Python, original conceptual example](https://refactoring.guru/design-patterns/decorator/python/example)
