# 14. Facade: LMX and seven other languages

A facade brings several operations together behind a single call.

## How the example works

`quote` calculates the cost of an order. Three items at 10 cost 30. Shipping depends on weight and zone and costs 2 × 2 + 1 × 5 = 9. The named arguments `weight` and `zone` pass these inputs to `fee`.

The call `checkout\demo()` returns **39**.

## 1. LMX

```lmx
checkout:
    int: quantity
    int: price
    int: weight
    int: zone
    return: int
    subtotal:
        return: quantity * price
    fee:
        return: weight * 2 + zone * 5
    quote:
        return: subtotal(quantity price) + fee(weight := weight, zone := zone)
    demo:
        return: quote(3 10 2 1)
```

## 2. Python

Call `demo()`.

```python
def subtotal(quantity, price):
    return quantity * price

def fee(weight, zone):
    return weight * 2 + zone * 5

def quote(quantity, price, weight, zone):
    return subtotal(quantity, price) + fee(weight, zone)

def demo():
    return quote(3, 10, 2, 1)
```

## 3. Java

Call `Example.demo()`.

```java
class Example {
    static int subtotal(int quantity, int price) {
        return quantity * price;
    }

    static int fee(int weight, int zone) {
        return weight * 2 + zone * 5;
    }

    static int quote(int quantity, int price, int weight, int zone) {
        return subtotal(quantity, price) + fee(weight, zone);
    }

    static int demo() {
        return quote(3, 10, 2, 1);
    }
}
```

## 4. C++

Call `demo()`.

```cpp
int subtotal(int quantity, int price) {
    return quantity * price;
}

int fee(int weight, int zone) {
    return weight * 2 + zone * 5;
}

int quote(int quantity, int price, int weight, int zone) {
    return subtotal(quantity, price) + fee(weight, zone);
}

int demo() {
    return quote(3, 10, 2, 1);
}
```

## 5. C#

Call `Example.Demo()`.

```csharp
static class Example {
    static int Subtotal(int quantity, int price) {
        return quantity * price;
    }

    static int Fee(int weight, int zone) {
        return weight * 2 + zone * 5;
    }

    static int Quote(int quantity, int price, int weight, int zone) {
        return Subtotal(quantity, price) + Fee(weight, zone);
    }

    public static int Demo() {
        return Quote(3, 10, 2, 1);
    }
}
```

## 6. TypeScript

Call `demo()`.

```typescript
function subtotal(quantity: number, price: number): number {
    return quantity * price;
}

function fee(weight: number, zone: number): number {
    return weight * 2 + zone * 5;
}

function quote(quantity: number, price: number, weight: number, zone: number): number {
    return subtotal(quantity, price) + fee(weight, zone);
}

function demo(): number {
    return quote(3, 10, 2, 1);
}
```

## 7. Go

Call `demo()`.

```go
package main

func subtotal(quantity, price int) int {
    return quantity * price
}

func fee(weight, zone int) int {
    return weight * 2 + zone * 5
}

func quote(quantity, price, weight, zone int) int {
    return subtotal(quantity, price) + fee(weight, zone)
}

func demo() int {
    return quote(3, 10, 2, 1)
}
```

## 8. Rust

Call `demo()`.

```rust
fn subtotal(quantity: i32, price: i32) -> i32 {
    quantity * price
}

fn fee(weight: i32, zone: i32) -> i32 {
    weight * 2 + zone * 5
}

fn quote(quantity: i32, price: i32, weight: i32, zone: i32) -> i32 {
    subtotal(quantity, price) + fee(weight, zone)
}

pub fn demo() -> i32 {
    quote(3, 10, 2, 1)
}
```

## What the example shows

The customer wants the total. A caller that needs only one part of the calculation can still use `subtotal` or `fee` separately.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 209 | 319 | 14 | 1.00× |
| Python | 204 | 259 | 11 | 0.98× |
| Java | 274 | 401 | 17 | 1.31× |
| C++ | 236 | 307 | 15 | 1.13× |
| C# | 286 | 415 | 17 | 1.37× |
| TypeScript | 316 | 391 | 15 | 1.51× |
| Go | 244 | 317 | 17 | 1.17× |
| Rust | 235 | 311 | 15 | 1.12× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Facade in Python, conceptual example](https://refactoring.guru/design-patterns/facade/python/example)
