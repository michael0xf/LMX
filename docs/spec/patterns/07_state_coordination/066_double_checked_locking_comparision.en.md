# 066. Double-Checked Locking

Safe, one-time lazy initialization under concurrent access.

## Example

Two clients request a resource simultaneously; the factory builds the value 42 and counts its calls.

**Result** — Both receive 42; the factory is called once. Java uses volatile+DCL, Rust uses OnceLock, and LMX uses a single owner.

Equal fast-path cost is not promised: an LMX client sends a request. A reentrant factory, failure/retry, and asynchronous initialization require an explicit initializing state and a separate policy.

## LMX

```lmx
LazyMessage:
    @: build
    int:
        ready := 0
        value := 0
    return: int
    get:
        if: node\int\ready = 0
            node\int\value := build()
            node\int\ready := 1
        return: node\int\value
```

In LMX a single owner receives [messages](../MESSAGE_HTTP_PROFILE.md) and processes them one at a time. Only that owner can change the data.

build():int / IntSupplier / FnOnce is a supplied synchronous factory that successfully returns 42. Initialization finishes within a single owner turn; the factory does not wait for a message to the same busy owner.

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

[Standalone listing](examples/rust/066_double_checked_locking.rs)

## Comparison

LMX does not need a double check because concurrent clients are serialized at the owner. This changes the mechanism while preserving the once-only goal. In Java, volatile is required for the selected DCL; Rust uses a ready-made, correct primitive.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 133 | 11 |
| Java | 292 | 15 |
| Rust | 179 | 8 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Java Language Specification — threads and memory model](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — Safe, one-time lazy initialization under concurrent access.
- [Rust — OnceLock](https://doc.rust-lang.org/std/sync/struct.OnceLock.html) — Safe, one-time lazy initialization under concurrent access.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
