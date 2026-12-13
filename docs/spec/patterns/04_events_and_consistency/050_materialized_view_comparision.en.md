# 050. Materialized View

Maintain a precomputed projection for inexpensive reads.

## Example

ProjectionMessage receives events (seq=1,delta=10),(2,5), duplicate (2,5), then an erroneous gap (4,9). Read total.

**Result** — total=15,last=2. The duplicate is ignored. The sequence gap raises Gap before state changes.

This is an in-memory-only projection that can be rebuilt by replay. For persistence across crashes, total and checkpoint are written atomically; multiple streams need a checkpoint for each, not a shared last.

## LMX

```lmx
ProjectionMessage:
    int:
        total := 0
        last := 0
        seq
        delta
    return: int
    apply:
        throws: Gap
        if: seq <= node\int\last
            return: query()
        if: seq != node\int\last + 1
            throw: Gap()
        node\int\total += delta
        node\int\last := seq
        return: query()
    query:
        return: node\int\total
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

[Standalone listing](examples/go/050_materialized_view.go)

## Comparison

All three variants store the sum and checkpoint separately from the event source. Deduplication here is correct for a single ordered contiguous stream.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 220 | 18 |
| Java | 205 | 11 |
| Go | 269 | 11 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure Architecture Center — Materialized View](https://learn.microsoft.com/en-us/azure/architecture/patterns/materialized-view) — Definition, mechanism, and boundaries of guarantees.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
