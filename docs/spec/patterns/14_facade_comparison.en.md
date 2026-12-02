# 14. Facade: LMX and seven other languages

November 20, 2026. Updated November 21, 2026. Series continuation: patterns 10–18.

## Task

The subtotal operation computes quantity × price; fee computes weight × 2 + zone × 5. The quote facade calls both and returns the total cost. All numbers are integers in arbitrary units.

**External LMX invocation:** `checkout\demo()`. **Expected result: 39.**

The facade coordinates two independently callable operations for calculating goods and delivery costs. They need no separate namespaces or classes to remain separate operations: as in Python, they are collected in one group. Payment, inventory transactions, and rounding rules are outside the task.

## LMX architecture

Like functions in one Python module, subtotal, fee, quote, and demo reside in a shared checkout group. DATA declares quantity, price, weight, zone, and return once; each method uses only the fields it needs. quote calls subtotal() and fee() with values passed automatically. These two operations can also be called separately: checkout\subtotal(3; 10) and checkout\fee(weight := 2; zone := 1). Named arguments to fee select the required fields of the shared DATA, rather than its first two positions.

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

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
        return: subtotal(quantity; price) + fee(weight := weight; zone := zone)
    demo:
        return: quote(3; 10; 2; 1)
```
External invocation: `checkout\demo()`. It is excluded from the measurement.

quote(3; 10; 2; 1) obtains subtotal = 30 and fee = 9, then returns 39. The additional scenario quote(1; 8; 3; 2) returns 24.

## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Facade in Python, conceptual example](https://refactoring.guru/design-patterns/facade/python/example)
