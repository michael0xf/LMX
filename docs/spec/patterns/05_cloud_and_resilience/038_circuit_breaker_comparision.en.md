# 038. Circuit Breaker

After two consecutive failures, the owner temporarily blocks new calls and then allows a probe.

## Example

Calls at times 0 and 1 fail; the call at 2 must be rejected; the probe at 6 succeeds.

**Result** — Results are 0, 0, −1, 1; the provider is called three times; the failure counter is zero after the probe.

This is a minimal breaker based on consecutive failures. Windowed statistics, concurrent in-flight requests, error classification, and the duration of an individual attempt require a separate profile.

## LMX

**Status:** OCC occurrence selection requires new P0 support; this LMX example has not yet been validated with the new syntax.

```lmx
# OCC occurrence selection requires new P0 support; not yet validated.
BreakerMessage:
    int: now
    @: request
    int:
        failures := 0
        until := 0
    return: int
    invoke:
        if: now < node\(1)int\until
            return: -1
        int: ok := request()
        if: ok = 1
            node\(1)int\failures := 0
            node\(1)int\until := 0
            return: 1
        node\(1)int\failures += 1
        if: node\(1)int\failures >= 2
            node\(1)int\until := now + 5
        return: 0
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

request(): int returns 1 only on semantic success and 0 on failure; now is monotonic time from the host. The provider completes one attempt before returning; the test supplies the sequence 0,0,1. All three implementations are called sequentially by one owner.

[Standalone listing](examples/lmx/038_circuit_breaker.lm3)

## Go

```go
type Breaker struct { failures, until int }
func (b *Breaker) Invoke(now int, request func() int) int {
    if now < b.until { return -1 }
    if request() == 1 { b.failures = 0; b.until = 0; return 1 }
    b.failures++
    if b.failures >= 2 { b.until = now + 5 }
    return 0
}
```

request(): int returns 1 only on semantic success and 0 on failure; now is monotonic time from the host. The provider completes one attempt before returning; the test supplies the sequence 0,0,1. All three implementations are called sequentially by one owner. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/038_circuit_breaker.go)

## C#

```csharp
sealed class Breaker {
    int failures, until;
    public int Invoke(int now, System.Func<int> request) {
        if (now < until) return -1;
        if (request() == 1) { failures = 0; until = 0; return 1; }
        failures++;
        if (failures >= 2) until = now + 5;
        return 0;
    }
}
```

request(): int returns 1 only on semantic success and 0 on failure; now is monotonic time from the host. The provider completes one attempt before returning; the test supplies the sequence 0,0,1. All three implementations are called sequentially by one owner. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/038_circuit_breaker.cs)

## Comparison

LMX expresses the state machine through Message state; Go and C# use instance state. The single probe is ensured by the chosen sequential contract, not by an atomic check of a shared flag.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 320 | 20 |
| Go | 205 | 8 |
| C# | 200 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) — After two consecutive failures, the owner temporarily blocks new calls and then allows a probe.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
