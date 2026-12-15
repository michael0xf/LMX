# 04. Adapter: LMX and seven other languages

An adapter fits an existing operation to the interface expected by its caller. Here it changes the order of two arguments.

## How the example works

The example already contains `legacy\subtract`. Its arguments are `right` followed by `left`, while its result is `left - right`. The name `legacy` identifies that existing implementation; no external library is involved.

The caller expects `subtract(left right)`. The adapter therefore receives `8` and `3`, reverses their order, and calls `legacy\subtract(3 8)`. The function evaluates `8 - 3` and returns `5`.

The call `adapter\demo()` returns **5**.

## 1. LMX

```lmx
legacy:
    int:
        right
        left
    return: int
    subtract:
        return: left - right

adapter:
    int:
        left
        right
    return: int
    subtract:
        return: legacy\subtract(right left)
    demo:
        return: subtract(8 3)
```

## 2. Python

Call `demo()`.

```python
def legacy_subtract(right, left):
    return left - right


def subtract(minuend, subtrahend):
    return legacy_subtract(right=subtrahend, left=minuend)


def demo():
    return subtract(8, 3)
```

## 3. Java

Call `Example.demo()`.

```java
class Example {
    static int legacySubtract(int right, int left) {
        return left - right;
    }

    static int subtract(int minuend, int subtrahend) {
        return legacySubtract(subtrahend, minuend);
    }

    public static int demo() {
        return subtract(8, 3);
    }
}
```

## 4. C++

Call `demo()`.

```cpp
int legacySubtract(int right, int left) {
    return left - right;
}

int subtract(int minuend, int subtrahend) {
    return legacySubtract(subtrahend, minuend);
}

int demo() {
    return subtract(8, 3);
}
```

## 5. C#

Call `Example.Demo()`.

```csharp
static class Example
{
    static int LegacySubtract(int right, int left)
    {
        return left - right;
    }

    static int Subtract(int minuend, int subtrahend)
    {
        return LegacySubtract(subtrahend, minuend);
    }

    public static int Demo()
    {
        return Subtract(8, 3);
    }
}
```

## 6. TypeScript

Call `demo()`.

```typescript
function legacySubtract(right: number, left: number): number {
    return left - right;
}

function subtract(minuend: number, subtrahend: number): number {
    return legacySubtract(subtrahend, minuend);
}

function demo(): number {
    return subtract(8, 3);
}
```

## 7. Go

Call `demo()`.

```go
package main

func legacySubtract(right, left int) int {
    return left - right
}

func subtract(minuend, subtrahend int) int {
    return legacySubtract(subtrahend, minuend)
}

func demo() int {
    return subtract(8, 3)
}
```

## 8. Rust

Call `demo()`.

```rust
fn legacy_subtract(right: i32, left: i32) -> i32 {
    left - right
}

fn subtract(minuend: i32, subtrahend: i32) -> i32 {
    legacy_subtract(subtrahend, minuend)
}

pub fn demo() -> i32 {
    subtract(8, 3)
}
```

## What the example shows

The library computes 8 − 3. One place handles the change in argument order, so every caller can use the familiar order.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 153 | 263 | 17 | 1.00× |
| Python | 160 | 194 | 10 | 1.05× |
| Java | 203 | 289 | 13 | 1.33× |
| C++ | 165 | 207 | 11 | 1.08× |
| C# | 209 | 308 | 17 | 1.37× |
| TypeScript | 217 | 262 | 11 | 1.42× |
| Go | 179 | 225 | 13 | 1.17× |
| Rust | 165 | 211 | 11 | 1.08× |

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Adapter in Python, original conceptual examples](https://refactoring.guru/design-patterns/adapter/python/example)
