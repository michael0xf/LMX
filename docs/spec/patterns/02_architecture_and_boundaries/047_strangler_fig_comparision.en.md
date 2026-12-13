# 047. Strangler Fig

A router gradually transfers individual capabilities to a new implementation.

## Example

Route 1 is initially served by legacy, then by new; route 2 remains on legacy.

**Result** — Responses 101, 201, 102; demo returns the sum 404.

Real backend calls, data synchronization, and migration reversibility are excluded. The returned numbers are fixture payloads, rather than HTTP status codes.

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
    int:
        migrated := 0
        route
    return: int
    handle:
        if: route = 1 && node\int\migrated != 0
            return: Backends\modern(route)
        return: Backends\legacy(route)
    demo:
        node\int\migrated := 0
        int: before := handle(route := 1)
        node\int\migrated := 1
        return: before + handle(route := 1) + handle(route := 2)
```

Call `Router\demo()`. In the HTTP profile, Router owns an explicit routing Table and accepts changes in its Message turn. The listing shows the routing decision after decoder/admission.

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

[Separate listing](examples/go/047_strangler_fig.go)

## Comparison

Switching one capability is separated from updating the entire system. An enabled flag does not imply fallback after the new service has already performed side effects.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 328 | 21 |
| Java | 309 | 15 |
| Go | 227 | 12 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Strangler Fig](https://martinfowler.com/bliki/StranglerFigApplication.html) — Gradual replacement of parts of a running system.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
