# 040. Bulkhead

Separate the limits on concurrently running work for independent destinations.

## Example

Destinations A and B each have one permit. A is occupied; a second request to A is rejected, while the first request to B is accepted.

**Result** — acquire results for A are 1,0; for B, 1. Releasing A permits work again.

Admission isolation is shown, not process or memory isolation. Crash recovery requires leases or reconciliation; repeated release is prohibited by the example's contract.

## LMX

```lmx
BulkheadMessage:
    int: used := 0
    return: int
    acquire:
        if: node\int\used = 1
            return: 0
        node\int\used := 1
        return: 1
    release:
        node\int\used := 0
        return: 1
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

The host creates two distinct BulkheadMessages, one per destination. acquire/release are addressed to their mailboxes. Long-running work takes place in separate worker Messages; only the recipient of a permit releases it, exactly once.

[Standalone listing](examples/lmx/040_bulkhead.lm3)

## Go

```go
type Bulkhead chan struct{}
func NewBulkhead() Bulkhead { return make(chan struct{}, 1) }
func (b Bulkhead) Acquire() bool {
    select { case b <- struct{}{}: return true; default: return false }
}
func (b Bulkhead) Release() int { <-b; return 1 }
// a := NewBulkhead(); b := NewBulkhead()
```

The host creates two distinct BulkheadMessages, one per destination. acquire/release are addressed to their mailboxes. Long-running work takes place in separate worker Messages; only the recipient of a permit releases it, exactly once. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/040_bulkhead.go)

## C#

```csharp
sealed class Bulkhead {
    readonly System.Threading.SemaphoreSlim permit = new(1, 1);
    public bool Acquire() => permit.Wait(0);
    public int Release() { permit.Release(); return 1; }
}
// var a = new Bulkhead(); var b = new Bulkhead();
```

The host creates two distinct BulkheadMessages, one per destination. acquire/release are addressed to their mailboxes. Long-running work takes place in separate worker Messages; only the recipient of a permit releases it, exactly once. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/040_bulkhead.cs)

## Comparison

LMX places permit ownership with two owners; Go and C# use two independent semaphores. A single shared Message executing both long-running operations would not provide latency isolation.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 127 | 11 |
| Go | 238 | 7 |
| C# | 196 | 6 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Bulkhead](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) — Separate the limits on concurrently running work for independent destinations.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
