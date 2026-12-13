# 049. Cache-Aside

The application loads a missing value and explicitly invalidates the cache after writing to the store.

## Example

For a single fixed key, store contains 7. Perform get,get,put(9),get.

**Result** — Reads return 7,7,9; store.read is called twice. put first changes store, then clears ready.

TTL, external writers, a cache stampede across different owners, and a failure between writing and invalidation require an additional protocol.

## LMX

```lmx
CacheMessage:
    @: store
    int:
        value
        ready := 0
        cached := 0
    return: int
    get:
        if: node\int\ready = 0
            node\int\cached := store\read()
            node\int\ready := 1
        return: node\int\cached
    put:
        store\write(value)
        node\int\ready := 0
        return: value
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

store.read(): int / write(int): void is a supplied single-key store with completed operations. All get/put operations on this cache run sequentially; a separate ready distinguishes absence from numeric zero.

[Standalone listing](examples/lmx/049_cache_aside.lm3)

## Go

```go
type Store interface { Read() int; Write(int) }
type Cache struct { store Store; ready bool; value int }
func (c *Cache) Get() int {
    if !c.ready { c.value = c.store.Read(); c.ready = true }
    return c.value
}
func (c *Cache) Put(v int) int { c.store.Write(v); c.ready = false; return v }
```

store.read(): int / write(int): void is a supplied single-key store with completed operations. All get/put operations on this cache run sequentially; a separate ready distinguishes absence from numeric zero. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/049_cache_aside.go)

## C#

```csharp
interface IStore { int Read(); void Write(int value); }
sealed class Cache(IStore store) {
    bool ready; int value;
    public int Get() {
        if (!ready) { value = store.Read(); ready = true; }
        return value;
    }
    public int Put(int v) { store.Write(v); ready = false; return v; }
}
```

store.read(): int / write(int): void is a supplied single-key store with completed operations. All get/put operations on this cache run sequentially; a separate ready distinguishes absence from numeric zero. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/049_cache_aside.cs)

## Comparison

LMX keeps the cache with a Message owner that controls get and put. The reference versions have the same confinement; this is not a consistent distributed cache for multiple clients.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 198 | 16 |
| Go | 234 | 7 |
| C# | 222 | 9 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Cache-Aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) — The application loads a missing value and explicitly invalidates the cache after writing to the store.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
