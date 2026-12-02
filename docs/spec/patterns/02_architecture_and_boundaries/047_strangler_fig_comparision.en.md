# 047. Strangler Fig

A router gradually transfers individual capabilities to a new implementation.

## Shared scenario

Route 1 is initially served by legacy, then by new; route 2 remains on legacy.

**Expected observation:** Responses 101, 201, 102; demo returns the sum 404.

**Comparison scope:** Protocol and ports. Real backend calls, data synchronization, and migration reversibility are excluded. The returned numbers are fixture payloads, rather than HTTP status codes.

## LMX

```lmx
Backends:
    int: route
    return: int
    legacy:
        return: 100 + route
    modern:
        return: 200 + route

Router:
    int: migrated 0
    int: route
    return: int
    handle:
        if: route = 1 && node\migrated != 0
            return: Backends\modern(route)
        return: Backends\legacy(route)
    demo:
        node\migrated := 0
        int: before handle(route := 1)
        node\migrated := 1
        return: before + handle(route := 1) + handle(route := 2)
```

Call Router\demo(). In the HTTP profile, Router owns an explicit routing Table and accepts changes in its Message turn. The listing shows the routing decision after decoder/admission.

[Separate listing](examples/lmx/047_strangler_fig.lm3)

## Java

```java
class Example {
    static class Router {
        boolean migrated;
        int legacy(int route) { return 100 + route; }
        int modern(int route) { return 200 + route; }
        int handle(int route) {
            return route == 1 && migrated ? modern(route) : legacy(route);
        }
    }
    static int demo() {
        Router r = new Router(); int before = r.handle(1);
        r.migrated = true;
        return before + r.handle(1) + r.handle(2);
    }
}
```

Core listing; external call Example.demo(), if defined. External ports are described in the scenario's scope.

[Separate listing](examples/java/047_strangler_fig.java)

## Go

```go
package main
type Router struct { Migrated bool }
func (r *Router) Handle(route int) int {
    if route == 1 && r.Migrated { return 200 + route }
    return 100 + route
}
func demo() int {
    r := &Router{}
    before := r.Handle(1)
    r.Migrated = true
    return before + r.Handle(1) + r.Handle(2)
}
```

Package listing; external call demo(), if defined. main and the transport host are excluded from the measurement.

[Separate listing](examples/go/047_strangler_fig.go)

## LMX walkthrough

Call Router\demo(). In the HTTP profile, Router owns an explicit routing Table and accepts changes in its Message turn. The listing shows the routing decision after decoder/admission.

## Comparison

Switching one capability is separated from updating the entire system. An enabled flag does not imply fallback after the new service has already performed side effects.

### Small notation variants

Positional arguments can be written as named arguments, and a Boolean return can use if/return. Such local changes to notation and calls to already displayed leaf methods are not repeated as full listings.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 316 | 20 |
| Java | 309 | 15 |
| Go | 227 | 12 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A router progressively moves selected capabilities to a new implementation.

**Scenario.** Route 1 initially uses legacy and then new; route 2 remains on legacy.

**Expected observation.** Responses 101, 201, 102; demo returns their sum, 404.

**LMX.** Call Router\demo(). In the HTTP profile Router owns an explicit route Table and changes it on its Message turn. The listing shows routing after decoding/admission.

**Comparison.** One capability switches independently of the rest. Enabling it does not imply fallback after the new service has already produced effects.

**Scope and limitations.** Real backend calls, data synchronization, and migration reversibility are excluded. Returned numbers are fixture payloads, not HTTP status codes.

### Dependencies and execution boundaries

- **LMX:** Call Router\demo(). In the HTTP profile Router owns an explicit route Table and changes it on its Message turn. The listing shows routing after decoding/admission.
- **Java:** Core listing; call Example.demo() when supplied. External ports are described in the scenario boundary.
- **Go:** Package listing; call demo() when supplied. main and the transport host are excluded.

## Sources

- [Martin Fowler — Strangler Fig](https://martinfowler.com/bliki/StranglerFigApplication.html) — Gradual replacement of parts of a running system.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
