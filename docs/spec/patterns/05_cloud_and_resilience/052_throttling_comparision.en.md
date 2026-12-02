# 052. Throttling

Admission limits the number of requests within a fixed time window.

## Shared scenario

The limit is two requests per window of length 10. Requests arrive at times 0,1,2,10.

**Expected observation:** allow results: 1,1,0,1.

**Comparison boundary:** Protocol and ports. A fixed window permits a burst at the boundary between adjacent windows. This is not a token bucket, a sliding window, or a distributed quota.

## LMX

```lmx
ThrottleMessage:
    int: now
    int: window -1
    int: count 0
    return: int
    allow:
        int: current now / 10
        if: current != node\window
            node\window := current
            node\count := 0
        if: node\count >= 2
            return: 0
        node\count += 1
        return: 1
```

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. now:int is nondecreasing integer time; division is integer division. Calls run sequentially within one owner. The HTTP profile maps allow=0 to the chosen admission rejection, such as 429, and does not execute the business operation.

[Standalone listing](examples/lmx/052_throttling.lm3)

## Go

```go
type Throttle struct { window, count int }
func (t *Throttle) Allow(now int) bool {
    current := now / 10
    if current != t.window { t.window = current; t.count = 0 }
    if t.count >= 2 { return false }
    t.count++; return true
}
```

now:int is nondecreasing integer time; division is integer division. Calls run sequentially within one owner. The HTTP profile maps allow=0 to the chosen admission rejection, such as 429, and does not execute the business operation. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/052_throttling.go)

## C#

```csharp
sealed class Throttle {
    int window = -1, count;
    public bool Allow(int now) {
        int current = now / 10;
        if (current != window) { window = current; count = 0; }
        if (count >= 2) return false;
        count++; return true;
    }
}
```

now:int is nondecreasing integer time; division is integer division. Calls run sequentially within one owner. The HTTP profile maps allow=0 to the chosen admission rejection, such as 429, and does not execute the business operation. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/052_throttling.cs)

## LMX walkthrough

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. now:int is nondecreasing integer time; division is integer division. Calls run sequentially within one owner. The HTTP profile maps allow=0 to the chosen admission rejection, such as 429, and does not execute the business operation.

## Comparison

The algorithm and state are identical; Message prevents concurrent modification of the counter within this owner. Different owners do not automatically share a single global limit.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 179 | 14 |
| Go | 177 | 7 |
| C# | 170 | 9 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Admission limits requests within a fixed time window.

**Scenario.** Limit two requests per window of length 10. Requests arrive at times 0,1,2,10.

**Expected observation.** allow results: 1,1,0,1.

**LMX.** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. now:int is nondecreasing integer time; division is integer division. Calls are serial in one owner. The HTTP profile maps allow=0 to an admission refusal such as 429 and does not execute the business operation.

**Comparison.** Algorithm and state are the same; a Message removes concurrent mutation within that owner. Different owners do not automatically share a global quota.

**Scope and limitations.** A fixed window permits a burst across adjacent window boundaries. This is not a token bucket, sliding window or distributed quota.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. now:int is nondecreasing integer time; division is integer division. Calls are serial in one owner. The HTTP profile maps allow=0 to an admission refusal such as 429 and does not execute the business operation.
- **Go:** now:int is nondecreasing integer time; division is integer division. Calls are serial in one owner. The HTTP profile maps allow=0 to an admission refusal such as 429 and does not execute the business operation. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness.
- **C#:** now:int is nondecreasing integer time; division is integer division. Calls are serial in one owner. The HTTP profile maps allow=0 to an admission refusal such as 429 and does not execute the business operation. This C# fragment uses supplied delegates; namespace and test entry are shared harness.

## Sources

- [Microsoft Azure — Throttling](https://learn.microsoft.com/en-us/azure/architecture/patterns/throttling) — Admission limits the number of requests within a fixed time window.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
