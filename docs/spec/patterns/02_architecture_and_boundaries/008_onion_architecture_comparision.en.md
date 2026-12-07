# 008. Onion Architecture

The domain entity is at the center; the application operation uses an external persistence port.

## Shared scenario

Save Order(quantity=3, price=10) through the supplied repository and obtain the domain total.

**Expected observation:** 30; the exact supplied order object is saved.

**Comparison scope:** The scenario's core. In-memory storage does not provide durability. In the fixture, quantity is positive and price is nonnegative; SQL mapping and a transaction are outside the example.

## LMX

```lmx
Order:
    int: quantity 3
    int: price 10
    return: int
    total:
        return: quantity * price

Repository:
    @: last 0
    @: order
    save:
        node\last := order

Application:
    @: order
    @: save
    return: int
    submit:
        save(order := order)
        return: order\total()
    demo:
        return: submit(@Order, @Repository\save)
```

Call Application\demo(). Order does not depend on Repository; save(order:@) retains the reference in the test adapter. November 23 simplification: The retained save callback receives the caller order by its declared same-name input.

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

Core listing; external call Example.demo(), if defined. External ports are described in the scenario's scope.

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

Package listing; external call demo(), if defined. main and the transport host are excluded from the measurement.

[Separate listing](examples/go/008_onion_architecture.go)

## LMX walkthrough

Call Application\demo(). Order does not depend on Repository; save(order:@) retains the reference in the test adapter. November 23 simplification: The retained save callback receives the caller order by its declared same-name input.

## Comparison

The scenario emphasizes Onion's entity-centric organization. It is closely related to Hexagonal/Clean, but the separate original entry is retained.

### Small notation variants

Positional arguments can be written as named arguments, and a Boolean return can use if/return. Such local changes to notation and calls to already displayed leaf methods are not repeated as full listings.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 236 | 20 |
| Java | 363 | 13 |
| Go | 308 | 8 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A domain entity is central; application behavior uses an outer persistence port.

**Scenario.** Save Order(quantity=3, price=10) through an injected repository and obtain its domain total.

**Expected observation.** 30; the repository retains the supplied order object.

**LMX.** Call Application\demo(). Order has no repository dependency; the test adapter save(order:@) retains a reference.

**Comparison.** This highlights Onion’s entity-centered arrangement. It overlaps with Hexagonal/Clean but remains a separate original entry.

**Scope and limitations.** In-memory persistence is not durable. The fixture has positive quantity and nonnegative price; SQL mapping and transactions are outside scope.

### Dependencies and execution boundaries

- **LMX:** Call Application\demo(). Order has no repository dependency; the test adapter save(order:@) retains a reference.
- **Java:** Core listing; call Example.demo() when supplied. External ports are described in the scenario boundary.
- **Go:** Package listing; call demo() when supplied. main and the transport host are excluded.

## Sources

- [Jeffrey Palermo — The Onion Architecture, part 1](https://jeffreypalermo.com/2008/07/the-onion-architecture-part-1/) — The author's description of separating infrastructure from the domain.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
