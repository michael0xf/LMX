# 068. Balking

If an action has already started, a repeated request immediately declines to execute it.

## Example

Start saving, repeat start before finish, finish, then call start again.

**Result** — start results are 1,0,1. The second request creates no additional work.

The flag is not a durable lock and does not publish arbitrary memory between Message instances. A lost finish after a crash requires recovery; duplicate finish calls are forbidden by the contract.

## LMX

```lmx
SaveMessage:
    int: busy := 0
    return: int
    start:
        if: node\int\busy = 1
            return: 0
        node\int\busy := 1
        return: 1
    finish:
        node\int\busy := 0
        return: 1
```

In LMX a single owner receives [messages](../MESSAGE_HTTP_PROFILE.md) and processes them one at a time. Only that owner can change the data.

The listing implements an admission gate; the caller starts the actual save only after start=1 and calls finish exactly once after completion. In LMX, the lengthy work runs in a separate Message, while SaveMessage remains available for repeated requests.

[Standalone listing](examples/lmx/068_balking.lm3)

## Java

```java
final class Save {
    private final java.util.concurrent.atomic.AtomicBoolean busy =
        new java.util.concurrent.atomic.AtomicBoolean();
    boolean start() { return busy.compareAndSet(false, true); }
    int finish() { busy.set(false); return 1; }
}
```

[Standalone listing](examples/java/068_balking.java)

## Rust

```rust
use std::sync::atomic::{AtomicBool, Ordering};
struct Save { busy: AtomicBool }
impl Save {
    fn new() -> Self { Self { busy: AtomicBool::new(false) } }
    fn start(&self) -> bool {
        self.busy.compare_exchange(false, true, Ordering::AcqRel, Ordering::Acquire).is_ok()
    }
    fn finish(&self) -> i32 { self.busy.store(false, Ordering::Release); 1 }
}
```

[Standalone listing](examples/rust/068_balking.rs)

## Comparison

Balking returns a refusal, whereas Guarded Suspension retains the wait. LMX checks and modifies the flag in a single turn; Java/Rust use atomic compare-and-set.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 120 | 11 |
| Java | 211 | 6 |
| Rust | 296 | 9 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Java Language Specification — synchronization and memory model](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — If an action has already started, a repeated request immediately declines to execute it.
- [Rust — synchronization primitives](https://doc.rust-lang.org/std/sync/) — If an action has already started, a repeated request immediately declines to execute it.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
