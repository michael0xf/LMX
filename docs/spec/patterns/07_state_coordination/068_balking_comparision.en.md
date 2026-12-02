# 068. Balking

If an action has already started, a repeated request immediately declines to execute it.

## Common scenario

Start saving, repeat start before finish, finish, then call start again.

**Expected observation:** start results are 1,0,1. The second request creates no additional work.

**Comparison boundary:** Protocol and ports. The flag is not a durable lock and does not publish arbitrary memory between Message instances. A lost finish after a crash requires recovery; duplicate finish calls are forbidden by the contract.

## LMX

```lmx
SaveMessage:
    int: busy 0
    return: int
    start:
        if: node\busy = 1
            return: 0
        node\busy := 1
        return: 1
    finish:
        node\busy := 0
        return: 1
```

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. The listing implements an admission gate; the caller starts the actual save only after start=1 and calls finish exactly once after completion. In LMX, the lengthy work runs in a separate Message, while SaveMessage remains available for repeated requests.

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

Java 21 excerpt; the launching harness is not included. The listing implements an admission gate; the caller starts the actual save only after start=1 and calls finish exactly once after completion. In LMX, the lengthy work runs in a separate Message, while SaveMessage remains available for repeated requests.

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

The Rust excerpt uses std; the launching harness is not included. The listing implements an admission gate; the caller starts the actual save only after start=1 and calls finish exactly once after completion. In LMX, the lengthy work runs in a separate Message, while SaveMessage remains available for repeated requests.

[Standalone listing](examples/rust/068_balking.rs)

## LMX analysis

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. The listing implements an admission gate; the caller starts the actual save only after start=1 and calls finish exactly once after completion. In LMX, the lengthy work runs in a separate Message, while SaveMessage remains available for repeated requests.

## Comparison

Balking returns a refusal, whereas Guarded Suspension retains the wait. LMX checks and modifies the flag in a single turn; Java/Rust use atomic compare-and-set.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 106 | 11 |
| Java | 211 | 6 |
| Rust | 296 | 9 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

If an action is already underway, another request immediately declines to execute it.

**Scenario.** Start a save, repeat start before finish, finish it, then start again.

**Expected observation.** start results: 1,0,1. The second request creates no extra work.

**LMX.** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. The listing implements an admission gate; the caller launches actual saving only after start succeeds and invokes finish exactly once on completion. LMX long work runs in another Message, leaving SaveMessage available for later requests.

**Comparison.** Balking refuses rather than retaining a waiter as Guarded Suspension does. LMX checks and changes its flag in one turn; Java/Rust use atomic compare-and-set.

**Scope and limitations.** The flag is not a durable lock and does not publish arbitrary memory across Messages. A lost finish after a crash requires recovery; duplicate finishes are excluded by the contract.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. The listing implements an admission gate; the caller launches actual saving only after start succeeds and invokes finish exactly once on completion. LMX long work runs in another Message, leaving SaveMessage available for later requests.
- **Java:** Java 21 fragment; the launching harness is not included. The listing implements an admission gate; the caller launches actual saving only after start succeeds and invokes finish exactly once on completion. LMX long work runs in another Message, leaving SaveMessage available for later requests.
- **Rust:** Rust fragment using std; the launching harness is not included. The listing implements an admission gate; the caller launches actual saving only after start succeeds and invokes finish exactly once on completion. LMX long work runs in another Message, leaving SaveMessage available for later requests.

## Sources

- [Java Language Specification — synchronization and memory model](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — If an action has already started, a repeated request immediately declines to execute it.
- [Rust — synchronization primitives](https://doc.rust-lang.org/std/sync/) — If an action has already started, a repeated request immediately declines to execute it.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
