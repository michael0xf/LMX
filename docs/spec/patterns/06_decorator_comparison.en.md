# 06. Decorator: LMX and seven other languages

A decorator wraps an operation to add a step of its own.

## How the example works

`with_three(10)` passes 10 to `with_one`, which calls `base`. As the calls return, `base` doubles 10, `with_one` adds 1 to 20, and `with_three` multiplies 21 by 3.

The call `transform\demo()` returns **63**.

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

## 2. Python

Call `demo()`.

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

## 3. Java

Call `Example.demo()`.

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

## 4. C++

Call `demo()`.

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

## 5. C#

Call `Example.Demo()`.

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

## 6. TypeScript

Call `demo()`.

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

## 7. Go

Call `demo()`.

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

## 8. Rust

Call `demo()`.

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

## What the example shows

Each layer accepts one number and returns one number. A caller can use the original operation or stop at any layer.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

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

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Decorator in Python, original conceptual example](https://refactoring.guru/design-patterns/decorator/python/example)
