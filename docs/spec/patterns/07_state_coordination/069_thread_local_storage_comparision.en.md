# 069. Thread-Local Storage

Isolating a counter within a particular worker.

## Example

Participant A calls next twice, and participant B calls it once.

**Result** — A receives 1,2; B receives 1. In LMX, a participant is a Message; in Java/Rust, it is an OS/Java thread.

An OS-thread affinity promise cannot be transferred to Message. In Java, the value belongs to the thread, not automatically to an HTTP request; in Rust, a LocalKey reference must not escape its lifetime contract.

## LMX

```lmx
CounterMessage:
    int: count := 0
    return: int
    next:
        node\int\count += 1
        return: node\int\count
```

In LMX a single owner receives [messages](../MESSAGE_HTTP_PROFILE.md) and processes them one at a time. Only that owner can change the data.

The host creates two independent CounterMessage instances. It does not use an ancestor node as global storage. The reference harness runs A and B on different threads; in Java, clear is called at the end of the bounded request scope if the thread is reused.

[Standalone listing](examples/lmx/069_thread_local_storage.lm3)

## Java

```java
final class LocalCounter {
    private static final ThreadLocal<Integer> count = ThreadLocal.withInitial(() -> 0);
    static int next() {
        int value = count.get() + 1; count.set(value); return value;
    }
    static void clear() { count.remove(); }
}
```

[Standalone listing](examples/java/069_thread_local_storage.java)

## Rust

```rust
use std::cell::Cell;
thread_local! { static COUNT: Cell<i32> = const { Cell::new(0) }; }
fn next() -> i32 {
    COUNT.with(|count| { let value = count.get() + 1; count.set(value); value })
}
```

[Standalone listing](examples/rust/069_thread_local_storage.rs)

## Comparison

Message-local state is retained when a turn migrates to a different OS worker. This is a useful alternative based on task/actor-local state, but it is not identical to TLS: a thread-affine native resource specifically requires an OS-thread affinity policy.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 80 | 6 |
| Java | 202 | 7 |
| Rust | 157 | 5 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Rust — LocalKey](https://doc.rust-lang.org/std/thread/struct.LocalKey.html) — Isolating a counter within a particular worker.
- [Java — ThreadLocal](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/ThreadLocal.html) — Isolating a counter within a particular worker.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
