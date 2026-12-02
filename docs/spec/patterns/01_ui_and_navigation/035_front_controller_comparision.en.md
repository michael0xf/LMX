# 035. Front Controller

One entry point applies a shared policy and routes the request to a handler.

## Shared scenario

Route 1 returns 200 only when admission=1; otherwise, 403. An unknown route returns 404.

**Expected observation:** demo = 200; additional checks: (0,1) → 403, (1,9) → 404.

**Comparison scope:** Protocol and ports. admitted is an already validated decision, rather than a trust flag from the client. The numbers 403/404/200 do not mean that the call itself sent an HTTP response.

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
        return: handle(1; 1)
```

Call Front\demo(). This is the receiving core of the HTTP profile: the provider decodes application/lmx into a Message, normalizes endpoint/route, and performs admission before calling handle. The numbers are results of the selected test response-mapping.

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

External call demo(); DOM and an HTTP server are outside the core.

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

External call Example.Demo(); a graphical toolkit and web host are outside the core.

[Separate listing](examples/csharp/035_front_controller.cs)

## LMX walkthrough

Call Front\demo(). This is the receiving core of the HTTP profile: the provider decodes application/lmx into a Message, normalizes endpoint/route, and performs admission before calling handle. The numbers are results of the selected test response-mapping.

## Comparison

The shared policy is applied before endpoint selection. All listings measure the same dispatch core, excluding the HTTP host, decoding, and real authentication.

### Small notation variants

Positional arguments can be written as named arguments, and a Boolean return can use if/return. Such local changes to notation and calls to already displayed leaf methods are not repeated as full listings.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 120 | 12 |
| TypeScript | 147 | 6 |
| C# | 153 | 8 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

One entry applies common policy and dispatches to a request handler.

**Scenario.** Route 1 returns 200 only when admission=1; otherwise 403. An unknown route returns 404.

**Expected observation.** demo = 200; extra checks: (0,1) → 403 and (1,9) → 404.

**LMX.** Call Front\demo(). This is the receiving core of the HTTP profile: its provider decodes application/lmx into a Message, normalizes endpoint/route, and performs admission before handle. Numbers are the test response mapping.

**Comparison.** Common policy precedes endpoint selection. All listings measure the same dispatch core, excluding the HTTP host, decoding, and real authentication.

**Scope and limitations.** admitted is a previously verified decision, not a trusted client flag. Returning 403/404/200 does not itself send an HTTP response.

### Dependencies and execution boundaries

- **LMX:** Call Front\demo(). This is the receiving core of the HTTP profile: its provider decodes application/lmx into a Message, normalizes endpoint/route, and performs admission before handle. Numbers are the test response mapping.
- **TypeScript:** Call demo(); the DOM and HTTP server are outside the core.
- **C#:** Call Example.Demo(); a GUI toolkit and web host are outside the core.

## Sources

- [Martin Fowler — Front Controller](https://martinfowler.com/eaaCatalog/frontController.html) — Shared processing of all incoming requests.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
