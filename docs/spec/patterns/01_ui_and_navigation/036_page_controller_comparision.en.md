# 036. Page Controller

A separate handler belongs to a specific page or action.

## Example

The order-page handler receives quantity=3 and produces subtotal=30.

**Result** — 30; no other page participates in the calculation.

Page logic after request decoding is shown. The example does not implement a template engine, sessions, or a complete HTTP library.

## LMX

```lmx
OrderPage:
    int: quantity
    return: int
    handle:
        if: quantity < 1
            return: 0
        return: quantity * 10
    demo:
        return: handle(3)
```

Call `OrderPage\demo()`. In the HTTP profile, an explicit routing Table maps /orders/show to this receiving method; the host and HTML view are excluded.

[Separate listing](examples/lmx/036_page_controller.lm3)

## TypeScript

```typescript
class OrderPage {
    handle(quantity: number) {
        if (quantity < 1) return 0;
        return quantity * 10;
    }
}
function demo() { return new OrderPage().handle(3); }
```

Call `demo()`; DOM and an HTTP server are outside the core.

[Separate listing](examples/typescript/036_page_controller.ts)

## C#

```csharp
static class Example {
    sealed class OrderPage {
        public int Handle(int quantity) {
            if (quantity < 1) return 0;
            return quantity * 10;
        }
    }
    public static int Demo() => new OrderPage().Handle(3);
}
```

Call `Example.Demo()`.

[Separate listing](examples/csharp/036_page_controller.cs)

## Comparison

A Page Controller differs from a Front Controller by belonging to one screen/action. A shared web router can precede it; these patterns are compatible.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 99 | 9 |
| TypeScript | 128 | 7 |
| C# | 160 | 9 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Page Controller](https://martinfowler.com/eaaCatalog/pageController.html) — A handler for one page or action.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
