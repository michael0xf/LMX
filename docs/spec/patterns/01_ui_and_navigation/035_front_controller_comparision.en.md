# 035. Front Controller

One entry point applies a shared policy and routes the request to a handler.

## Example

Route 1 returns 200 only when admission=1; otherwise, 403. An unknown route returns 404.

**Result** — demo = 200; additional checks: (0,1) → 403, (1,9) → 404.

admitted is an already validated decision, rather than a trust flag from the client. The numbers 403/404/200 do not mean that the call itself sent an HTTP response.

## LMX

```lmx
Front:
    int: admitted
    int: route
    return: int
    handle:
        if: admitted = 0
            return: 403
        if: route = 1
            return: 200
        return: 404
    demo:
        return: handle(1 1)
```

Call `Front\demo()`. This is the receiving core of the HTTP profile: the provider decodes application/lmx into a Message, normalizes endpoint/route, and performs admission before calling handle. The numbers are results of the selected test response-mapping.

[Separate listing](examples/lmx/035_front_controller.lm3)

## TypeScript

```typescript
function handle(admitted: boolean, route: number): number {
    if (!admitted) return 403;
    if (route === 1) return 200;
    return 404;
}
function demo() { return handle(true, 1); }
```

Call `demo()`; DOM and an HTTP server are outside the core.

[Separate listing](examples/typescript/035_front_controller.ts)

## C#

```csharp
static class Example {
    static int Handle(bool admitted, int route) {
        if (!admitted) return 403;
        if (route == 1) return 200;
        return 404;
    }
    public static int Demo() => Handle(true, 1);
}
```

Call `Example.Demo()`.

[Separate listing](examples/csharp/035_front_controller.cs)

## Comparison

The shared policy is applied before endpoint selection. All listings measure the same dispatch core, excluding the HTTP host, decoding, and real authentication.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 119 | 12 |
| TypeScript | 147 | 6 |
| C# | 153 | 8 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Front Controller](https://martinfowler.com/eaaCatalog/frontController.html) — Shared processing of all incoming requests.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
