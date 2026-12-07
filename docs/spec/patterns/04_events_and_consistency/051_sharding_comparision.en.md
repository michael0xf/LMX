# 051. Sharding

Route keys to selected horizontal storage partitions.

## Shared scenario

Three shards. For nonnegative customerId values 7,8,9, compute shard=customerId%3 and forward get to the corresponding endpoint.

**Expected observation:** Keys go to shards 1,2,0. A repeated key always selects the same shard while the set remains unchanged.

**Comparison boundary:** Protocol and ports. The shard count is fixed and greater than zero; id>=0. Changing N moves keys, so migration, metadata epochs, and distributed queries are not covered. This is a routing core, not a ready-made rebalancing system.

## LMX

```lmx
RouterMessage:
    []@: targets
    @: transport
    int: id
    return: @
    get:
        throws: Shard
        if: id < 0 || length(targets) = 0
            throw: Shard()
        int: index id % length(targets)
        return: transport\get(targets[index], id)
```

RouterMessage owns the targets table and receives requests. transport.get(target,id) is a synchronous profile of the documented HTTP transport: target contains endpoint+route, and the result is obtained after Message intake/execution on the shard. This is a separate explicitly supplied adapter, not a built-in HTTP singleton.

[Standalone listing](examples/lmx/051_sharding.lm3)

## Java

```java
import java.util.List;
interface Transport { Object get(String target,int id); }
final class Router {
    static Object get(List<String> targets,Transport transport,int id) {
        if (id<0 || targets.isEmpty()) throw new IllegalArgumentException("shard");
        int index=id%targets.size();
        return transport.get(targets.get(index),id);
    }
}
```

The shard count is fixed and greater than zero; id>=0. Changing N moves keys, so migration, metadata epochs, and distributed queries are not covered. This is a routing core, not a ready-made rebalancing system.

[Standalone listing](examples/java/051_sharding.java)

## Go

```go
package patterns
import "fmt"
type Transport interface { Get(string,int) (any,error) }
func Get(targets []string,transport Transport,id int) (any,error) {
    if id<0 || len(targets)==0 { return nil,fmt.Errorf("shard") }
    return transport.Get(targets[id%len(targets)],id)
}
```

The shard count is fixed and greater than zero; id>=0. Changing N moves keys, so migration, metadata epochs, and distributed queries are not covered. This is a routing core, not a ready-made rebalancing system.

[Standalone listing](examples/go/051_sharding.go)

## LMX walkthrough

RouterMessage owns the targets table and receives requests. transport.get(target,id) is a synchronous profile of the documented HTTP transport: target contains endpoint+route, and the result is obtained after Message intake/execution on the shard. This is a separate explicitly supplied adapter, not a built-in HTTP singleton.

## Comparison

Each language computes the same routing function and calls a port. In LMX, shards are separate Messages/services with independent state.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 171 | 11 |
| Java | 291 | 9 |
| Go | 240 | 7 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Route keys to horizontal storage partitions.

**Scenario.** For three shards, route nonnegative customer IDs 7,8,9 using id modulo 3.

**Expected observation.** The selected shards are 1,2,0; repeated keys retain placement while the shard set is unchanged.

**LMX.** RouterMessage owns targets. transport.get(target,id) is an explicitly supplied synchronous adapter to the documented HTTP profile; target contains endpoint and route, and the result follows remote Message execution.

**Comparison.** Every language implements the same routing function and port call. LMX shards are separate Messages/services with isolated state.

**Scope and limitations.** The shard count is fixed and positive and IDs are nonnegative. Changing the count relocates keys; migration, epochs and cross-shard queries are outside this routing core.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** RouterMessage owns targets. transport.get(target,id) is an explicitly supplied synchronous adapter to the documented HTTP profile; target contains endpoint and route, and the result follows remote Message execution.
- **Java:** The shard count is fixed and positive and IDs are nonnegative. Changing the count relocates keys; migration, epochs and cross-shard queries are outside this routing core.
- **Go:** The shard count is fixed and positive and IDs are nonnegative. Changing the count relocates keys; migration, epochs and cross-shard queries are outside this routing core.

## Sources

- [Microsoft Azure Architecture Center — Sharding](https://learn.microsoft.com/en-us/azure/architecture/patterns/sharding) — Definition, mechanism, and boundaries of guarantees.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
