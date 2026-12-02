# 040. Bulkhead

Separate the limits on concurrently running work for independent destinations.

## Shared scenario

Destinations A and B each have one permit. A is occupied; a second request to A is rejected, while the first request to B is accepted.

**Expected observation:** acquire results for A are 1,0; for B, 1. Releasing A permits work again.

**Comparison boundary:** Protocol and ports. Admission isolation is shown, not process or memory isolation. Crash recovery requires leases or reconciliation; repeated release is prohibited by the example's contract.

## LMX

```lmx
BulkheadMessage:
    int: used 0
    return: int
    acquire:
        if: node\used = 1
            return: 0
        node\used := 1
        return: 1
    release:
        node\used := 0
        return: 1
```

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. The host creates two distinct BulkheadMessages, one per destination. acquire/release are addressed to their mailboxes. Long-running work takes place in separate worker Messages; only the recipient of a permit releases it, exactly once.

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

## LMX walkthrough

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. The host creates two distinct BulkheadMessages, one per destination. acquire/release are addressed to their mailboxes. Long-running work takes place in separate worker Messages; only the recipient of a permit releases it, exactly once.

## Comparison

LMX places permit ownership with two owners; Go and C# use two independent semaphores. A single shared Message executing both long-running operations would not provide latency isolation.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 113 | 11 |
| Go | 238 | 7 |
| C# | 196 | 6 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Partitioning concurrent work limits between independent destinations.

**Scenario.** Destinations A and B each have one permit. A is occupied; a second A request is rejected, while the first B request is admitted.

**Expected observation.** A acquire results: 1,0; B result: 1. Releasing A admits subsequent work.

**LMX.** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. The host creates two distinct BulkheadMessages, one per destination. acquire/release are addressed mail calls. Long work runs in separate worker Messages; only a successful acquirer releases exactly once.

**Comparison.** LMX assigns permits to two owners; Go and C# use independent semaphores. A single Message executing both long operations would not isolate their delays.

**Scope and limitations.** This isolates admission, not processes or memory. Crash recovery needs leases or reconciliation; duplicate release is excluded by the example contract.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. The host creates two distinct BulkheadMessages, one per destination. acquire/release are addressed mail calls. Long work runs in separate worker Messages; only a successful acquirer releases exactly once.
- **Go:** The host creates two distinct BulkheadMessages, one per destination. acquire/release are addressed mail calls. Long work runs in separate worker Messages; only a successful acquirer releases exactly once. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness.
- **C#:** The host creates two distinct BulkheadMessages, one per destination. acquire/release are addressed mail calls. Long work runs in separate worker Messages; only a successful acquirer releases exactly once. This C# fragment uses supplied delegates; namespace and test entry are shared harness.

## Sources

- [Microsoft Azure — Bulkhead](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) — Separate the limits on concurrently running work for independent destinations.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
