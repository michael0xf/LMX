# 050. Materialized View

Maintain a precomputed projection for inexpensive reads.

## Shared scenario

ProjectionMessage receives events (seq=1,delta=10),(2,5), duplicate (2,5), then an erroneous gap (4,9). Read total.

**Expected observation:** total=15,last=2. The duplicate is ignored. The sequence gap raises Gap before state changes.

**Comparison boundary:** Protocol and ports. This is an in-memory-only projection that can be rebuilt by replay. For persistence across crashes, total and checkpoint are written atomically; multiple streams need a checkpoint for each, not a shared last.

## LMX

```lmx
ProjectionMessage:
    int: total 0
    int: last 0
    int: seq
    int: delta
    return: int
    apply:
        throws: Gap
        if: seq <= node\last
            return: query()
        if: seq != node\last + 1
            throw: Gap()
        node\total += delta
        node\last := seq
        return: query()
    query:
        return: node\total
```

One Message owns total/last. The seq/delta parameters arrive through Message or HTTP intake; apply modifies only its own graph. Returning query does not scan the source log.

[Standalone listing](examples/lmx/050_materialized_view.lm3)

## Java

```java
final class Projection {
    private int total,last;
    int apply(int seq,int delta) {
        if (seq<=last) return total;
        if (seq!=last+1) throw new IllegalStateException("gap");
        total+=delta;
        last=seq;
        return total;
    }
    int query() { return total; }
}
```

This is an in-memory-only projection that can be rebuilt by replay. For persistence across crashes, total and checkpoint are written atomically; multiple streams need a checkpoint for each, not a shared last.

[Standalone listing](examples/java/050_materialized_view.java)

## Go

```go
package patterns
import "fmt"
type Projection struct { Total,Last int }
func (p *Projection) Apply(seq,delta int) (int,error) {
    if seq<=p.Last { return p.Total,nil }
    if seq!=p.Last+1 { return 0,fmt.Errorf("gap") }
    p.Total+=delta
    p.Last=seq
    return p.Total,nil
}
func (p *Projection) Query() int { return p.Total }
```

This is an in-memory-only projection that can be rebuilt by replay. For persistence across crashes, total and checkpoint are written atomically; multiple streams need a checkpoint for each, not a shared last.

[Standalone listing](examples/go/050_materialized_view.go)

## LMX walkthrough

One Message owns total/last. The seq/delta parameters arrive through Message or HTTP intake; apply modifies only its own graph. Returning query does not scan the source log.

## Comparison

All three variants store the sum and checkpoint separately from the event source. Deduplication here is correct for a single ordered contiguous stream.

### Minor notation variants

Positional arguments can be written as named arguments, and a boolean return can be expressed through if/return. Such local changes to the notation and calls of leaf methods already shown are not repeated as complete listings.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 208 | 17 |
| Java | 205 | 11 |
| Go | 269 | 11 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Maintain a precomputed projection for cheap reads.

**Scenario.** Apply (1,10),(2,5), duplicate (2,5), then a gap (4,9); query total.

**Expected observation.** Total is 15 and last is 2. The duplicate is ignored; the gap fails before changing state.

**LMX.** One Message owns total/last. Events arrive through Message or HTTP intake. apply changes its own graph; query does not rescan the event log.

**Comparison.** Each version stores a sum and checkpoint separately from the source stream. Deduplication assumes one contiguous ordered stream.

**Scope and limitations.** This memory-only view can be rebuilt. Durable total/checkpoint must be committed atomically; multiple streams need separate checkpoints.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** One Message owns total/last. Events arrive through Message or HTTP intake. apply changes its own graph; query does not rescan the event log.
- **Java:** This memory-only view can be rebuilt. Durable total/checkpoint must be committed atomically; multiple streams need separate checkpoints.
- **Go:** This memory-only view can be rebuilt. Durable total/checkpoint must be committed atomically; multiple streams need separate checkpoints.

## Sources

- [Microsoft Azure Architecture Center — Materialized View](https://learn.microsoft.com/en-us/azure/architecture/patterns/materialized-view) — Definition, mechanism, and boundaries of guarantees.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
