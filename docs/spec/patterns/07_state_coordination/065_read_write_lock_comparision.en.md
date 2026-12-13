# 065. Read-Write Lock

Reading a consistent snapshot while preventing overlap with modification.

## Example

The initial value is 10. Read, write 20, then read again; next consider reads that arrive simultaneously.

**Result** — The sequential scenario yields 10,20. Java/Rust allow parallel readers; the LMX owner serves them sequentially.

Identical throughput or a guarantee of parallel readers cannot be claimed. Fairness, starvation, and poisoning policies differ; Rust unwrap is chosen only for the failure-free scenario.

## LMX

```lmx
ValueMessage:
    int: newValue
    int: value := 10
    return: int
    read:
        return: node\int\value
    write:
        node\int\value := newValue
        return: read()
```

In LMX a single owner receives [messages](../MESSAGE_HTTP_PROFILE.md) and processes them one at a time. Only that owner can change the data.

All operations are performed on a single owner. In LMX, read/write access value atomically with respect to other turns; a scalar copy is returned, not a mutable reference into another arena. In the reference variants, methods may be called from different threads. After writing, write returns the result of the read method already shown; both calls remain within a single owner turn.

[Standalone listing](examples/lmx/065_read_write_lock.lm3)

## Java

```java
final class Value {
    private final java.util.concurrent.locks.ReentrantReadWriteLock lock =
        new java.util.concurrent.locks.ReentrantReadWriteLock();
    private int value = 10;
    int read() {
        lock.readLock().lock();
        try { return value; } finally { lock.readLock().unlock(); }
    }
    int write(int next) {
        lock.writeLock().lock();
        try { value = next; return value; }
        finally { lock.writeLock().unlock(); }
    }
}
```

[Standalone listing](examples/java/065_read_write_lock.java)

## Rust

```rust
use std::sync::RwLock;
struct Value { value: RwLock<i32> }
impl Value {
    fn new() -> Self { Self { value: RwLock::new(10) } }
    fn read(&self) -> i32 { *self.value.read().unwrap() }
    fn write(&self, next: i32) -> i32 {
        let mut value = self.value.write().unwrap();
        *value = next; *value
    }
}
```

[Standalone listing](examples/rust/065_read_write_lock.rs)

## Comparison

This is a functional alternative for consistent scalar reads, not an implementation of the RW-lock itself at L3. Parallel access to a large immutable snapshot can be factored into a separate protocol.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 107 | 9 |
| Java | 348 | 14 |
| Rust | 239 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Java — ReentrantReadWriteLock](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/locks/ReentrantReadWriteLock.html) — Reading a consistent snapshot while preventing overlap with modification.
- [Rust — RwLock](https://doc.rust-lang.org/std/sync/struct.RwLock.html) — Reading a consistent snapshot while preventing overlap with modification.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
