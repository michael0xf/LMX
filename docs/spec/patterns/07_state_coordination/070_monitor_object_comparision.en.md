# 070. Monitor Object

An object protects the invariant of an entire operation on its state.

## Common scenario

The balance is 10. Two clients request withdraw(7); the check and debit must be a single operation.

**Expected observation:** Exactly one request succeeds; the final balance is 3. Separate read+write operations do not have this property.

**Comparison boundary:** Protocol and ports. Integer overflow, durability, and transfers involving multiple accounts are outside the scenario. An error after modifying the graph does not imply automatic rollback.

## LMX

```lmx
AccountMessage:
    int: amount
    int: balance 10
    return: int
    withdraw:
        if: amount < 0 || read() < amount
            return: 0
        node\balance -= amount
        return: 1
    read:
        return: node\balance
```

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. One AccountMessage receives both withdraw calls through ordinary mail. The invariant is entirely inside the handler, with no wait for an external response between the check and the write. The reference versions protect the entire method with one monitor/Mutex. The check uses the read() method already shown as a local call: there is no post or wait between the check and the debit. For a negative amount, short-circuiting still skips reading the balance.

[Standalone listing](examples/lmx/070_monitor_object.lm3)

## Java

```java
final class Account {
    private int balance = 10;
    synchronized boolean withdraw(int amount) {
        if (amount < 0 || balance < amount) return false;
        balance -= amount; return true;
    }
    synchronized int read() { return balance; }
}
```

Java 21 excerpt; the launching harness is not included. One AccountMessage receives both withdraw calls through ordinary mail. The invariant is entirely inside the handler, with no wait for an external response between the check and the write. The reference versions protect the entire method with one monitor/Mutex.

[Standalone listing](examples/java/070_monitor_object.java)

## Rust

```rust
use std::sync::Mutex;
struct Account { balance: Mutex<i32> }
impl Account {
    fn new() -> Self { Self { balance: Mutex::new(10) } }
    fn withdraw(&self, amount: i32) -> bool {
        let mut balance = self.balance.lock().unwrap();
        if amount < 0 || *balance < amount { return false; }
        *balance -= amount; true
    }
    fn read(&self) -> i32 { *self.balance.lock().unwrap() }
}
```

The Rust excerpt uses std; the launching harness is not included. One AccountMessage receives both withdraw calls through ordinary mail. The invariant is entirely inside the handler, with no wait for an external response between the check and the write. The reference versions protect the entire method with one monitor/Mutex.

[Standalone listing](examples/rust/070_monitor_object.rs)

## LMX analysis

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. One AccountMessage receives both withdraw calls through ordinary mail. The invariant is entirely inside the handler, with no wait for an external response between the check and the write. The reference versions protect the entire method with one monitor/Mutex. The check uses the read() method already shown as a local call: there is no post or wait between the check and the debit. For a negative amount, short-circuiting still skips reading the balance.

## Comparison

A sequential turn makes it possible to express an owner invariant without a user lock at L3. This is not a distributed transaction: another owner is not automatically included in the same atomic operation.

### Minor notation variants

Positional arguments can be written as named arguments, and a Boolean return can be expressed using if/return. Such local changes to notation and calls to leaf methods already shown are not repeated as complete listings.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 143 | 11 |
| Java | 184 | 8 |
| Rust | 299 | 11 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

An object protects an invariant across a complete operation on its state.

**Scenario.** Balance is 10. Two clients request withdraw(7); checking and decrementing must be one operation.

**Expected observation.** Exactly one request succeeds; final balance is 3. Separate read+write requests do not have this property.

**LMX.** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. One AccountMessage receives both withdraw requests through ordinary mail. The entire invariant lives inside one handler with no external wait between check and write. Controls protect the whole method using a monitor/Mutex. The predicate uses the included read() as a local call: there is no post or wait between check and debit. Short-circuiting still skips the balance read for a negative amount.

**Comparison.** A serial turn expresses an invariant-owning object without an application L3 lock. It is not a distributed transaction: another owner does not automatically join the atomic operation.

**Scope and limitations.** Integer overflow, durability and multi-account transfer are outside this scenario. Failure after graph mutation does not imply automatic rollback.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. One AccountMessage receives both withdraw requests through ordinary mail. The entire invariant lives inside one handler with no external wait between check and write. Controls protect the whole method using a monitor/Mutex. The predicate uses the included read() as a local call: there is no post or wait between check and debit. Short-circuiting still skips the balance read for a negative amount.
- **Java:** Java 21 fragment; the launching harness is not included. One AccountMessage receives both withdraw requests through ordinary mail. The entire invariant lives inside one handler with no external wait between check and write. Controls protect the whole method using a monitor/Mutex.
- **Rust:** Rust fragment using std; the launching harness is not included. One AccountMessage receives both withdraw requests through ordinary mail. The entire invariant lives inside one handler with no external wait between check and write. Controls protect the whole method using a monitor/Mutex.

## Sources

- [Java Language Specification — monitors](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — An object protects the invariant of an entire operation on its state.
- [Rust — synchronization primitives](https://doc.rust-lang.org/std/sync/) — An object protects the invariant of an entire operation on its state.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
