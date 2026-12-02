# 066. Double-Checked Locking

Safe, one-time lazy initialization under concurrent access.

## Common scenario

Two clients request a resource simultaneously; the factory builds the value 42 and counts its calls.

**Expected observation:** Both receive 42; the factory is called once. Java uses volatile+DCL, Rust uses OnceLock, and LMX uses a single owner.

**Comparison boundary:** Protocol and ports. Equal fast-path cost is not promised: an LMX client sends a request. A reentrant factory, failure/retry, and asynchronous initialization require an explicit initializing state and a separate policy.

## LMX

```lmx
LazyMessage:
    @: build
    int: ready 0
    int: value 0
    return: int
    get:
        if: node\ready = 0
            node\value := build()
            node\ready := 1
        return: node\value
```

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. build():int / IntSupplier / FnOnce is a supplied synchronous factory that successfully returns 42. Initialization finishes within a single owner turn; the factory does not wait for a message to the same busy owner.

[Standalone listing](examples/lmx/066_double_checked_locking.lm3)

## Java

```java
final class Lazy {
    private volatile Integer value;
    private final java.util.function.IntSupplier build;
    Lazy(java.util.function.IntSupplier build) { this.build = build; }
    int get() {
        Integer result = value;
        if (result == null) {
            synchronized (this) {
                result = value;
                if (result == null) value = result = build.getAsInt();
            }
        }
        return result;
    }
}
```

Java 21 excerpt; the launching harness is not included. build():int / IntSupplier / FnOnce is a supplied synchronous factory that successfully returns 42. Initialization finishes within a single owner turn; the factory does not wait for a message to the same busy owner.

[Standalone listing](examples/java/066_double_checked_locking.java)

## Rust

```rust
use std::sync::OnceLock;
struct Lazy { value: OnceLock<i32> }
impl Lazy {
    fn new() -> Self { Self { value: OnceLock::new() } }
    fn get(&self, build: impl FnOnce() -> i32) -> i32 {
        *self.value.get_or_init(build)
    }
}
```

The Rust excerpt uses std; the launching harness is not included. build():int / IntSupplier / FnOnce is a supplied synchronous factory that successfully returns 42. Initialization finishes within a single owner turn; the factory does not wait for a message to the same busy owner.

[Standalone listing](examples/rust/066_double_checked_locking.rs)

## LMX analysis

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. build():int / IntSupplier / FnOnce is a supplied synchronous factory that successfully returns 42. Initialization finishes within a single owner turn; the factory does not wait for a message to the same busy owner.

## Comparison

LMX does not need a double check because concurrent clients are serialized at the owner. This changes the mechanism while preserving the once-only goal. In Java, volatile is required for the selected DCL; Rust uses a ready-made, correct primitive.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 117 | 10 |
| Java | 292 | 15 |
| Rust | 179 | 8 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Safe once-only lazy initialization under concurrent access.

**Scenario.** Two clients concurrently request a resource; the factory builds 42 and counts invocations.

**Expected observation.** Both receive 42; one factory invocation. Java uses volatile+DCL, Rust OnceLock, and LMX one owner.

**LMX.** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. build():int / IntSupplier / FnOnce is a supplied synchronous factory successfully returning 42. Initialization completes within one owner turn; the factory does not wait for mail to that busy owner.

**Comparison.** LMX needs no double check because concurrent clients serialize at the owner. The mechanism changes while retaining the once-only goal. Java requires volatile for this DCL; Rust uses an established primitive.

**Scope and limitations.** Fast-path costs differ: an LMX client sends a request. Reentrant factories, failure/retry and asynchronous initialization require an explicit initializing state and policy.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. build():int / IntSupplier / FnOnce is a supplied synchronous factory successfully returning 42. Initialization completes within one owner turn; the factory does not wait for mail to that busy owner.
- **Java:** Java 21 fragment; the launching harness is not included. build():int / IntSupplier / FnOnce is a supplied synchronous factory successfully returning 42. Initialization completes within one owner turn; the factory does not wait for mail to that busy owner.
- **Rust:** Rust fragment using std; the launching harness is not included. build():int / IntSupplier / FnOnce is a supplied synchronous factory successfully returning 42. Initialization completes within one owner turn; the factory does not wait for mail to that busy owner.

## Sources

- [Java Language Specification — threads and memory model](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — Safe, one-time lazy initialization under concurrent access.
- [Rust — OnceLock](https://doc.rust-lang.org/std/sync/struct.OnceLock.html) — Safe, one-time lazy initialization under concurrent access.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
