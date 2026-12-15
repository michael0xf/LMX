# 006. Hexagonal Architecture (Ports and Adapters)

The application core receives external dependencies through ports.

## Example

One core calculates the cost of two units using price adapters of 10 and 12.

**Result** — 20 + 24 = 44; the core remains unchanged when the adapter is replaced.

The adapters are in-memory. A real SQL/HTTP adapter must implement the same port with explicitly selected errors and lifetime.

## LMX

```lmx
Adapters:
    return: int
    memory:
        return: 10
    alternate:
        return: 12

Core:
    quantity :int
    price :@
    return: int
    quote:
        return: quantity * price()
    demo:
        return: quote(2, @(Adapters\memory)) + quote(2, @(Adapters\alternate))
```

Call `Core\demo()`. price is an explicitly supplied callable; there is neither a global service locator nor lookup of an implementation by name.

[Separate listing](examples/lmx/006_hexagonal_architecture.lm3)

## Java

```java
import java.util.function.IntSupplier;
class Example {
    static int quote(int quantity, IntSupplier price) {
        return quantity * price.getAsInt();
    }
    static int memory() { return 10; }
    static int alternate() { return 12; }
    static int demo() { return quote(2, Example::memory) + quote(2, Example::alternate); }
}
```

[Separate listing](examples/java/006_hexagonal_architecture.java)

## Go

```go
package main
func quote(quantity int, price func() int) int { return quantity * price() }
func memory() int { return 10 }
func alternate() int { return 12 }
func demo() int { return quote(2, memory) + quote(2, alternate) }
```

[Separate listing](examples/go/006_hexagonal_architecture.go)

## Comparison

In every language, the port has a ()→int contract and is called once. A functional port suffices; a separate adapter class is optional here.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 187 | 14 |
| Java | 264 | 9 |
| Go | 183 | 5 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Alistair Cockburn — Hexagonal architecture](https://alistair.cockburn.us/hexagonal-architecture) — The author's original article on ports and adapters.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
