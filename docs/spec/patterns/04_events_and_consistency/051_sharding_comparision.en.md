# 051. Sharding

Route keys to selected horizontal storage partitions.

## Example

Three shards. For nonnegative customerId values 7,8,9, compute shard=customerId%3 and forward get to the corresponding endpoint.

**Result** — Keys go to shards 1,2,0. A repeated key always selects the same shard while the set remains unchanged.

The shard count is fixed and greater than zero; id>=0. Changing N moves keys, so migration, metadata epochs, and distributed queries are not covered. This is a routing core, not a ready-made rebalancing system.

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
        int: index := id % length(targets)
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

[Standalone listing](examples/go/051_sharding.go)

## Comparison

Each language computes the same routing function and calls a port. In LMX, shards are separate Messages/services with independent state.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 171 | 11 |
| Java | 291 | 9 |
| Go | 240 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure Architecture Center — Sharding](https://learn.microsoft.com/en-us/azure/architecture/patterns/sharding) — Definition, mechanism, and boundaries of guarantees.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
