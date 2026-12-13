# 008. Onion Architecture

The domain entity is at the center; the application operation uses an external persistence port.

## Example

Save Order(quantity=3, price=10) through the supplied repository and obtain the domain total.

**Result** — 30; the exact supplied order object is saved.

In-memory storage does not provide durability. In the fixture, quantity is positive and price is nonnegative; SQL mapping and a transaction are outside the example.

## LMX

```lmx
Order:
    int:
        quantity := 3
        price := 10
    return: int
    total:
        return: quantity * price

Repository:
    @:
        last := 0
        order
    save:
        node\@\last := order

Application:
    @: order save
    return: int
    submit:
        save(order := order)
        return: order\total()
    demo:
        return: submit(@Order, @Repository\save)
```

Call `Application\demo()`. Order does not depend on Repository; save(order:@) retains the reference in the test adapter. November 23 simplification: The retained save callback receives the caller order by its declared same-name input.

[Separate listing](examples/lmx/008_onion_architecture.lm3)

## Java

```java
class Example {
    record Order(int quantity, int price) { int total() { return quantity * price; } }
    interface Repository { void save(Order order); }
    static class Memory implements Repository {
        Order last;
        public void save(Order order) { last = order; }
    }
    static int submit(Order order, Repository repository) {
        repository.save(order);
        return order.total();
    }
    static int demo() { return submit(new Order(3, 10), new Memory()); }
}
```

[Separate listing](examples/java/008_onion_architecture.java)

## Go

```go
package main
type Order struct { Quantity, Price int }
func (o *Order) Total() int { return o.Quantity * o.Price }
type Repository interface { Save(*Order) }
type Memory struct { Last *Order }
func (m *Memory) Save(o *Order) { m.Last = o }
func submit(o *Order, r Repository) int { r.Save(o); return o.Total() }
func demo() int { return submit(&Order{3, 10}, &Memory{}) }
```

[Separate listing](examples/go/008_onion_architecture.go)

## Comparison

The scenario emphasizes Onion's entity-centric organization. It is closely related to Hexagonal/Clean, but the separate original entry is retained.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 236 | 21 |
| Java | 363 | 13 |
| Go | 308 | 8 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Jeffrey Palermo — The Onion Architecture, part 1](https://jeffreypalermo.com/2008/07/the-onion-architecture-part-1/) — The author's description of separating infrastructure from the domain.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
