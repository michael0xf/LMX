# 056. Health Endpoint Monitoring

Separate checks indicate process liveness and readiness to serve requests.

## Shared scenario

The process responds, but the required database is unavailable. The database then recovers.

**Expected observation:** liveness=200 whenever the handler is reached; readiness changes from 503 to 200.

**Comparison boundary:** Protocol and ports. If the owner is blocked and the handler cannot be reached, liveness does not return 200: an external deadline detects the failure. Optional dependencies should not be included in readiness without a reason.

## LMX

```lmx
HealthMessage:
    @: database
    return: int
    live:
        return: 200
    ready:
        if: database\probe() = 1
            return: 200
        return: 503
```

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. database.probe():int returns 1/0 and has a bounded deadline enforced by the provider. The HTTP route Table maps /live and /ready to these methods and maps the scalar result to an HTTP status. The probing monitor is an external consumer.

[Standalone listing](examples/lmx/056_health_endpoint_monitoring.lm3)

## Go

```go
func Live() int { return 200 }
func Ready(probe func() bool) int {
    if probe() { return 200 }
    return 503
}
```

database.probe():int returns 1/0 and has a bounded deadline enforced by the provider. The HTTP route Table maps /live and /ready to these methods and maps the scalar result to an HTTP status. The probing monitor is an external consumer. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/056_health_endpoint_monitoring.go)

## C#

```csharp
static int Live() => 200;
static int Ready(System.Func<bool> probe) => probe() ? 200 : 503;
```

database.probe():int returns 1/0 and has a bounded deadline enforced by the provider. The HTTP route Table maps /live and /ready to these methods and maps the scalar result to an HTTP status. The probing monitor is an external consumer. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/056_health_endpoint_monitoring.cs)

## LMX walkthrough

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. database.probe():int returns 1/0 and has a bounded deadline enforced by the provider. The HTTP route Table maps /live and /ready to these methods and maps the scalar result to an HTTP status. The probing monitor is an external consumer.

## Comparison

The LMX HTTP profile already separates admission from the semantic reply, so readiness is obtained from the handler result. Merely accepting a message does not make the service ready.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 96 | 9 |
| Go | 84 | 5 |
| C# | 77 | 2 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Separate checks report process liveness and readiness to serve requests.

**Scenario.** The process responds but its required database is unavailable; the database then recovers.

**Expected observation.** Liveness is 200 when the handler is reached; readiness changes from 503 to 200.

**LMX.** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. database.probe():int returns 1/0 under a provider deadline. The HTTP route Table binds /live and /ready to these methods and maps the scalar result to HTTP status. The monitor is an external consumer.

**Comparison.** The existing LMX HTTP profile separates admission from semantic response, so readiness comes from the handler result. Mail acceptance alone does not make the service ready.

**Scope and limitations.** If the owner is blocked and the handler cannot run, liveness does not return 200: the external deadline detects failure. Optional dependencies should not automatically determine readiness.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. database.probe():int returns 1/0 under a provider deadline. The HTTP route Table binds /live and /ready to these methods and maps the scalar result to HTTP status. The monitor is an external consumer.
- **Go:** database.probe():int returns 1/0 under a provider deadline. The HTTP route Table binds /live and /ready to these methods and maps the scalar result to HTTP status. The monitor is an external consumer. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness.
- **C#:** database.probe():int returns 1/0 under a provider deadline. The HTTP route Table binds /live and /ready to these methods and maps the scalar result to HTTP status. The monitor is an external consumer. This C# fragment uses supplied delegates; namespace and test entry are shared harness.

## Sources

- [Microsoft Azure — Health Endpoint Monitoring](https://learn.microsoft.com/en-us/azure/architecture/patterns/health-endpoint-monitoring) — Separate checks indicate process liveness and readiness to serve requests.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
