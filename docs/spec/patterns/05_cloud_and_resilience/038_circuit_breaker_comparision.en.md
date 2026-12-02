# 038. Circuit Breaker

After two consecutive failures, the owner temporarily blocks new calls and then allows a probe.

## Shared scenario

Calls at times 0 and 1 fail; the call at 2 must be rejected; the probe at 6 succeeds.

**Expected observation:** Results are 0, 0, −1, 1; the provider is called three times; the failure counter is zero after the probe.

**Comparison boundary:** Protocol and ports. This is a minimal breaker based on consecutive failures. Windowed statistics, concurrent in-flight requests, error classification, and the duration of an individual attempt require a separate profile.

## LMX

```lmx
BreakerMessage:
    int: now
    @: request
    int: failures 0
    int: until 0
    return: int
    invoke:
        if: now < node\until
            return: -1
        int: ok request()
        if: ok = 1
            node\failures := 0
            node\until := 0
            return: 1
        node\failures += 1
        if: node\failures >= 2
            node\until := now + 5
        return: 0
```

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. request(): int returns 1 only on semantic success and 0 on failure; now is monotonic time from the host. The provider completes one attempt before returning; the test supplies the sequence 0,0,1. All three implementations are called sequentially by one owner.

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

## LMX walkthrough

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. request(): int returns 1 only on semantic success and 0 on failure; now is monotonic time from the host. The provider completes one attempt before returning; the test supplies the sequence 0,0,1. All three implementations are called sequentially by one owner.

## Comparison

LMX expresses the state machine through Message state; Go and C# use instance state. The single probe is ensured by the chosen sequential contract, not by an atomic check of a shared flag.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 216 | 18 |
| Go | 205 | 8 |
| C# | 200 | 10 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

After two consecutive failures the owner temporarily rejects calls, then admits a recovery probe.

**Scenario.** Calls at times 0 and 1 fail; the call at 2 must be rejected; the probe at 6 succeeds.

**Expected observation.** Results are 0, 0, -1, 1; three provider calls; the successful probe resets the failure count.

**LMX.** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. request(): int returns 1 only for semantic success and 0 for failure; now is host monotonic time. One attempt completes before return; the fixture supplies 0,0,1. All three implementations are called serially by one owner.

**Comparison.** LMX stores the machine in a Message; Go and C# use an instance. The serial contract, rather than a shared atomic flag, permits only one recovery probe at a time.

**Scope and limitations.** This is a consecutive-failure breaker. Windowed statistics, concurrent in-flight calls, error classification and per-attempt deadlines require an extended profile.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. request(): int returns 1 only for semantic success and 0 for failure; now is host monotonic time. One attempt completes before return; the fixture supplies 0,0,1. All three implementations are called serially by one owner.
- **Go:** request(): int returns 1 only for semantic success and 0 for failure; now is host monotonic time. One attempt completes before return; the fixture supplies 0,0,1. All three implementations are called serially by one owner. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness.
- **C#:** request(): int returns 1 only for semantic success and 0 for failure; now is host monotonic time. One attempt completes before return; the fixture supplies 0,0,1. All three implementations are called serially by one owner. This C# fragment uses supplied delegates; namespace and test entry are shared harness.

## Sources

- [Microsoft Azure — Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) — After two consecutive failures, the owner temporarily blocks new calls and then allows a probe.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
