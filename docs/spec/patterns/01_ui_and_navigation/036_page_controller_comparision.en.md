# 036. Page Controller

A separate handler belongs to a specific page or action.

## Shared scenario

The order-page handler receives quantity=3 and produces subtotal=30.

**Expected observation:** 30; no other page participates in the calculation.

**Comparison scope:** Protocol and ports. Page logic after request decoding is shown. The example does not implement a template engine, sessions, or a complete HTTP library.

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

Call OrderPage\demo(). In the HTTP profile, an explicit routing Table maps /orders/show to this receiving method; the host and HTML view are excluded.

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

External call demo(); DOM and an HTTP server are outside the core.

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

External call Example.Demo(); a graphical toolkit and web host are outside the core.

[Separate listing](examples/csharp/036_page_controller.cs)

## LMX walkthrough

Call OrderPage\demo(). In the HTTP profile, an explicit routing Table maps /orders/show to this receiving method; the host and HTML view are excluded.

## Comparison

A Page Controller differs from a Front Controller by belonging to one screen/action. A shared web router can precede it; these patterns are compatible.

### Small notation variants

Positional arguments can be written as named arguments, and a Boolean return can use if/return. Such local changes to notation and calls to already displayed leaf methods are not repeated as full listings.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 99 | 9 |
| TypeScript | 128 | 7 |
| C# | 160 | 9 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A dedicated handler belongs to a specific page or action.

**Scenario.** An order-page handler receives quantity=3 and produces subtotal=30.

**Expected observation.** 30; no other page participates.

**LMX.** Call OrderPage\demo(). An explicit HTTP route Table maps /orders/show to this receiver; the host and HTML rendering are excluded.

**Comparison.** A page controller belongs to one page/action. A shared web router may precede it; it can coexist with a front controller.

**Scope and limitations.** The code shows page logic after request decoding. It does not implement a template engine, sessions, or an HTTP library.

### Dependencies and execution boundaries

- **LMX:** Call OrderPage\demo(). An explicit HTTP route Table maps /orders/show to this receiver; the host and HTML rendering are excluded.
- **TypeScript:** Call demo(); the DOM and HTTP server are outside the core.
- **C#:** Call Example.Demo(); a GUI toolkit and web host are outside the core.

## Sources

- [Martin Fowler — Page Controller](https://martinfowler.com/eaaCatalog/pageController.html) — A handler for one page or action.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
