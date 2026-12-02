# 069. Thread-Local Storage

Isolating a counter within a particular worker.

## Common scenario

Participant A calls next twice, and participant B calls it once.

**Expected observation:** A receives 1,2; B receives 1. In LMX, a participant is a Message; in Java/Rust, it is an OS/Java thread.

**Comparison boundary:** Protocol and ports. An OS-thread affinity promise cannot be transferred to Message. In Java, the value belongs to the thread, not automatically to an HTTP request; in Rust, a LocalKey reference must not escape its lifetime contract.

## LMX

```lmx
CounterMessage:
    int: count 0
    return: int
    next:
        node\count += 1
        return: node\count
```

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. The host creates two independent CounterMessage instances. It does not use an ancestor node as global storage. The reference harness runs A and B on different threads; in Java, clear is called at the end of the bounded request scope if the thread is reused.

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

Java 21 excerpt; the launching harness is not included. The host creates two independent CounterMessage instances. It does not use an ancestor node as global storage. The reference harness runs A and B on different threads; in Java, clear is called at the end of the bounded request scope if the thread is reused.

[Standalone listing](examples/java/069_thread_local_storage.java)

## Rust

```rust
use std::cell::Cell;
thread_local! { static COUNT: Cell<i32> = const { Cell::new(0) }; }
fn next() -> i32 {
    COUNT.with(|count| { let value = count.get() + 1; count.set(value); value })
}
```

The Rust excerpt uses std; the launching harness is not included. The host creates two independent CounterMessage instances. It does not use an ancestor node as global storage. The reference harness runs A and B on different threads; in Java, clear is called at the end of the bounded request scope if the thread is reused.

[Standalone listing](examples/rust/069_thread_local_storage.rs)

## LMX analysis

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. The host creates two independent CounterMessage instances. It does not use an ancestor node as global storage. The reference harness runs A and B on different threads; in Java, clear is called at the end of the bounded request scope if the thread is reused.

## Comparison

Message-local state is retained when a turn migrates to a different OS worker. This is a useful alternative based on task/actor-local state, but it is not identical to TLS: a thread-affine native resource specifically requires an OS-thread affinity policy.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 70 | 6 |
| Java | 202 | 7 |
| Rust | 157 | 5 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Isolating a counter within one execution participant.

**Scenario.** Participant A calls next twice; participant B calls it once.

**Expected observation.** A receives 1,2; B receives 1. In LMX the participant is a Message; in Java/Rust it is a thread.

**LMX.** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. The host creates two independent CounterMessages; it does not use a lexical ancestor as global storage. The control harness runs A and B on separate threads; Java clear is used at request-scope completion when a worker thread is reused.

**Comparison.** Message-local state survives migration to another OS worker between turns. It is a useful task/actor-local alternative, not literal TLS: thread-affine native resources need an OS-thread-affinity policy.

**Scope and limitations.** OS-thread affinity cannot be inferred for Message. Java values belong to a thread, not automatically an HTTP request; Rust LocalKey references must obey their lifetime contract.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. The host creates two independent CounterMessages; it does not use a lexical ancestor as global storage. The control harness runs A and B on separate threads; Java clear is used at request-scope completion when a worker thread is reused.
- **Java:** Java 21 fragment; the launching harness is not included. The host creates two independent CounterMessages; it does not use a lexical ancestor as global storage. The control harness runs A and B on separate threads; Java clear is used at request-scope completion when a worker thread is reused.
- **Rust:** Rust fragment using std; the launching harness is not included. The host creates two independent CounterMessages; it does not use a lexical ancestor as global storage. The control harness runs A and B on separate threads; Java clear is used at request-scope completion when a worker thread is reused.

## Sources

- [Rust — LocalKey](https://doc.rust-lang.org/std/thread/struct.LocalKey.html) — Isolating a counter within a particular worker.
- [Java — ThreadLocal](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/ThreadLocal.html) — Isolating a counter within a particular worker.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
