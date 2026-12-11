# 056. Health Endpoint Monitoring

Separate checks indicate process liveness and readiness to serve requests.

## Example

The process responds, but the required database is unavailable. The database then recovers.

**Result** — liveness=200 whenever the handler is reached; readiness changes from 503 to 200.

If the owner is blocked and the handler cannot be reached, liveness does not return 200: an external deadline detects the failure. Optional dependencies should not be included in readiness without a reason.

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

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

database.probe():int returns 1/0 and has a bounded deadline enforced by the provider. The HTTP route Table maps /live and /ready to these methods and maps the scalar result to an HTTP status. The probing monitor is an external consumer.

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

## Comparison

The LMX HTTP profile already separates admission from the semantic reply, so readiness is obtained from the handler result. Merely accepting a message does not make the service ready.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 96 | 9 |
| Go | 84 | 5 |
| C# | 77 | 2 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Health Endpoint Monitoring](https://learn.microsoft.com/en-us/azure/architecture/patterns/health-endpoint-monitoring) — Separate checks indicate process liveness and readiness to serve requests.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
