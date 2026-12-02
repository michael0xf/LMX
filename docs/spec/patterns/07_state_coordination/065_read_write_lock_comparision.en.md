# 065. Read-Write Lock

Reading a consistent snapshot while preventing overlap with modification.

## Common scenario

The initial value is 10. Read, write 20, then read again; next consider reads that arrive simultaneously.

**Expected observation:** The sequential scenario yields 10,20. Java/Rust allow parallel readers; the LMX owner serves them sequentially.

**Comparison boundary:** Protocol and ports. Identical throughput or a guarantee of parallel readers cannot be claimed. Fairness, starvation, and poisoning policies differ; Rust unwrap is chosen only for the failure-free scenario.

## LMX

```lmx
ValueMessage:
    int: newValue
    int: value 10
    return: int
    read:
        return: node\value
    write:
        node\value := newValue
        return: read()
```

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. All operations are performed on a single owner. In LMX, read/write access value atomically with respect to other turns; a scalar copy is returned, not a mutable reference into another arena. In the reference variants, methods may be called from different threads. After writing, write returns the result of the read method already shown; both calls remain within a single owner turn.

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

Java 21 excerpt; the launching harness is not included. All operations are performed on a single owner. In LMX, read/write access value atomically with respect to other turns; a scalar copy is returned, not a mutable reference into another arena. In the reference variants, methods may be called from different threads.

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

The Rust excerpt uses std; the launching harness is not included. All operations are performed on a single owner. In LMX, read/write access value atomically with respect to other turns; a scalar copy is returned, not a mutable reference into another arena. In the reference variants, methods may be called from different threads.

[Standalone listing](examples/rust/065_read_write_lock.rs)

## LMX analysis

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. All operations are performed on a single owner. In LMX, read/write access value atomically with respect to other turns; a scalar copy is returned, not a mutable reference into another arena. In the reference variants, methods may be called from different threads. After writing, write returns the result of the read method already shown; both calls remain within a single owner turn.

## Comparison

This is a functional alternative for consistent scalar reads, not an implementation of the RW-lock itself at L3. Parallel access to a large immutable snapshot can be factored into a separate protocol.

### Minor notation variants

Positional arguments can be written as named arguments, and a Boolean return can be expressed using if/return. Such local changes to notation and calls to leaf methods already shown are not repeated as complete listings.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 107 | 9 |
| Java | 348 | 14 |
| Rust | 239 | 10 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Reading a consistent snapshot without overlapping a mutation.

**Scenario.** Start at 10. Read, write 20, read again; then consider concurrent read requests.

**Expected observation.** The sequential trace returns 10,20. Java/Rust permit concurrent readers; the LMX owner serves them serially.

**LMX.** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. All operations address one owner. LMX read/write are atomic relative to other turns; results are scalar copies, not mutable references into a foreign arena. Control methods may be invoked from different threads. write returns the included read result after the write; both calls remain in the same owner turn.

**Comparison.** This is a functional alternative for consistent scalar reads, not an implementation of an L3 RW-lock. Parallel access to a large immutable snapshot requires a separate protocol.

**Scope and limitations.** Equal throughput or parallel-reader guarantees cannot be claimed. Fairness, starvation and poisoning policies differ; Rust unwrap is selected only for the failure-free fixture.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. All operations address one owner. LMX read/write are atomic relative to other turns; results are scalar copies, not mutable references into a foreign arena. Control methods may be invoked from different threads. write returns the included read result after the write; both calls remain in the same owner turn.
- **Java:** Java 21 fragment; the launching harness is not included. All operations address one owner. LMX read/write are atomic relative to other turns; results are scalar copies, not mutable references into a foreign arena. Control methods may be invoked from different threads.
- **Rust:** Rust fragment using std; the launching harness is not included. All operations address one owner. LMX read/write are atomic relative to other turns; results are scalar copies, not mutable references into a foreign arena. Control methods may be invoked from different threads.

## Sources

- [Java — ReentrantReadWriteLock](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/locks/ReentrantReadWriteLock.html) — Reading a consistent snapshot while preventing overlap with modification.
- [Rust — RwLock](https://doc.rust-lang.org/std/sync/struct.RwLock.html) — Reading a consistent snapshot while preventing overlap with modification.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
