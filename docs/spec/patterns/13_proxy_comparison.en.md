# 13. Proxy: LMX and seven other languages

November 20, 2026. Updated November 21, 2026. Series continuation: patterns 10–18.

## Task

The service doubles a number. The proxy permits only nonnegative values, returning 0 on rejection. One request variable first denotes the proxy, then the service itself: the caller keeps the same invocation form.

**External LMX invocation:** `requests\demo()`. **Expected result: 8.**

This is a minimal protection proxy with a fixed service and a numeric admission rule. Rejection and delegation are distinguished; full authorization, caching, and a generic proxy constructor are outside the scenario. The policy is defined by the example itself, rather than the language.

## LMX architecture

Python's real, proxy, and demo are collected in one requests group. Shared DATA contains value and the result type. proxy calls real() with value passed automatically. demo stores and changes an ordinary method reference. No separate wrapper object is needed because this proxy has no state.

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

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
        @: request @proxy
        int: denied request(-3)
        int: allowed request(7)
        request := @real
        return: denied + allowed + request(-3)
```
External invocation: `requests\demo()`. It is excluded from the measurement.

request(-3) through proxy returns 0 without calling real. request(7) delegates and produces 14. After request := @real, the same negative request returns −6. The demo total is 0 + 14 − 6 = 8.

## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Proxy in Python, conceptual example](https://refactoring.guru/design-patterns/proxy/python/example)
