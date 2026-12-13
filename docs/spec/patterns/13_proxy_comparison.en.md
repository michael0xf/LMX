# 13. Proxy: LMX and seven other languages

A proxy accepts the same requests as the underlying operation and decides which to forward.

## How the example works

`proxy` rejects −3 and returns 0. It forwards 7 to `real`, which doubles it to 14. Now `request` points directly to `real`, so a second call with −3 gives −6.

The call `requests\demo()` returns **8**.

## 1. LMX

```lmx
requests:
    int: value
    return: int
    real:
        return: value * 2
    proxy:
        if: value < 0
            return: 0
        return: real(value)
    demo:
        @: request := @proxy
        int: denied := request(-3)
        int: allowed := request(7)
        request := @real
        return: denied + allowed + request(-3)
```

## 2. Python

Call `demo()`.

```python
def real(value):
    return value * 2

def proxy(value):
    if value < 0:
        return 0
    return real(value)

def demo():
    request = proxy
    denied = request(-3)
    allowed = request(7)
    request = real
    return denied + allowed + request(-3)
```

## 3. Java

Call `Example.demo()`.

```java
import java.util.function.IntUnaryOperator;

class Example {
    static int real(int value) {
        return value * 2;
    }

    static int proxy(int value) {
        if (value < 0) return 0;
        return real(value);
    }

    static int demo() {
        IntUnaryOperator request = Example::proxy;
        int denied = request.applyAsInt(-3);
        int allowed = request.applyAsInt(7);
        request = Example::real;
        return denied + allowed + request.applyAsInt(-3);
    }
}
```

## 4. C++

Call `demo()`.

```cpp
int real(int value) {
    return value * 2;
}

int proxy(int value) {
    if (value < 0) return 0;
    return real(value);
}

int demo() {
    auto request = proxy;
    int denied = request(-3);
    int allowed = request(7);
    request = real;
    return denied + allowed + request(-3);
}
```

## 5. C#

Call `Example.Demo()`.

```csharp
using System;

static class Example {
    static int Real(int value) {
        return value * 2;
    }

    static int Proxy(int value) {
        if (value < 0) return 0;
        return Real(value);
    }

    public static int Demo() {
        Func<int, int> request = Proxy;
        int denied = request(-3);
        int allowed = request(7);
        request = Real;
        return denied + allowed + request(-3);
    }
}
```

## 6. TypeScript

Call `demo()`.

```typescript
function real(value: number): number {
    return value * 2;
}

function proxy(value: number): number {
    if (value < 0) return 0;
    return real(value);
}

function demo(): number {
    let request = proxy;
    const denied = request(-3);
    const allowed = request(7);
    request = real;
    return denied + allowed + request(-3);
}
```

## 7. Go

Call `demo()`.

```go
package main

func real(value int) int {
    return value * 2
}

func proxy(value int) int {
    if value < 0 {
        return 0
    }
    return real(value)
}

func demo() int {
    request := proxy
    denied := request(-3)
    allowed := request(7)
    request = real
    return denied + allowed + request(-3)
}
```

## 8. Rust

Call `demo()`.

```rust
fn real(value: i32) -> i32 {
    value * 2
}

fn proxy(value: i32) -> i32 {
    if value < 0 {
        return 0;
    }
    real(value)
}

pub fn demo() -> i32 {
    let mut request: fn(i32) -> i32 = proxy;
    let denied = request(-3);
    let allowed = request(7);
    request = real;
    denied + allowed + request(-3)
}
```

## What the example shows

The sum 0 + 14 − 6 reveals where the restriction applies. Only the proxy performs the check, so a direct call bypasses it.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 196 | 330 | 15 | 1.00× |
| Python | 181 | 259 | 14 | 0.92× |
| Java | 346 | 493 | 20 | 1.77× |
| C++ | 209 | 290 | 16 | 1.07× |
| C# | 274 | 424 | 20 | 1.40× |
| TypeScript | 256 | 340 | 16 | 1.31× |
| Go | 217 | 315 | 20 | 1.11× |
| Rust | 220 | 323 | 18 | 1.12× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Proxy in Python, conceptual example](https://refactoring.guru/design-patterns/proxy/python/example)
