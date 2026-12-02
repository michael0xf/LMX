# 049. Cache-Aside

The application loads a missing value and explicitly invalidates the cache after writing to the store.

## Shared scenario

For a single fixed key, store contains 7. Perform get,get,put(9),get.

**Expected observation:** Reads return 7,7,9; store.read is called twice. put first changes store, then clears ready.

**Comparison boundary:** Protocol and ports. TTL, external writers, a cache stampede across different owners, and a failure between writing and invalidation require an additional protocol.

## LMX

```lmx
CacheMessage:
    @: store
    int: value
    int: ready 0
    int: cached 0
    return: int
    get:
        if: node\ready = 0
            node\cached := store\read()
            node\ready := 1
        return: node\cached
    put:
        store\write(value)
        node\ready := 0
        return: value
```

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. store.read(): int / write(int): void is a supplied single-key store with completed operations. All get/put operations on this cache run sequentially; a separate ready distinguishes absence from numeric zero.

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

## LMX walkthrough

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. store.read(): int / write(int): void is a supplied single-key store with completed operations. All get/put operations on this cache run sequentially; a separate ready distinguishes absence from numeric zero.

## Comparison

LMX keeps the cache with a Message owner that controls get and put. The reference versions have the same confinement; this is not a consistent distributed cache for multiple clients.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 182 | 15 |
| Go | 234 | 7 |
| C# | 222 | 9 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

The application loads a missing value and explicitly invalidates the cache after a store update.

**Scenario.** For one fixed key the store contains 7. Execute get,get,put(9),get.

**Expected observation.** Reads return 7,7,9; store.read is called twice. put updates the store before clearing ready.

**LMX.** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. store.read(): int / write(int): void is a supplied single-key store with completed operations. All cache get/put calls are serial; ready distinguishes absence from zero.

**Comparison.** LMX places the cache in its owner Message, controlling get and put. Control versions have the same confinement; this is not a globally coherent distributed cache.

**Scope and limitations.** TTL, external writers, cross-owner cache stampedes and failure between write and invalidation require additional protocol.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. store.read(): int / write(int): void is a supplied single-key store with completed operations. All cache get/put calls are serial; ready distinguishes absence from zero.
- **Go:** store.read(): int / write(int): void is a supplied single-key store with completed operations. All cache get/put calls are serial; ready distinguishes absence from zero. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness.
- **C#:** store.read(): int / write(int): void is a supplied single-key store with completed operations. All cache get/put calls are serial; ready distinguishes absence from zero. This C# fragment uses supplied delegates; namespace and test entry are shared harness.

## Sources

- [Microsoft Azure — Cache-Aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) — The application loads a missing value and explicitly invalidates the cache after writing to the store.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
