# 070. Monitor Object

An object protects the invariant of an entire operation on its state.

## Example

The balance is 10. Two clients request withdraw(7); the check and debit must be a single operation.

**Result** — Exactly one request succeeds; the final balance is 3. Separate read+write operations do not have this property.

Integer overflow, durability, and transfers involving multiple accounts are outside the scenario. An error after modifying the graph does not imply automatic rollback.

## LMX

```lmx
AccountMessage:
    int: amount
    int: balance := 10
    return: int
    withdraw:
        if: amount < 0 || read() < amount
            return: 0
        node\int\balance -= amount
        return: 1
    read:
        return: node\int\balance
```

In LMX a single owner receives [messages](../MESSAGE_HTTP_PROFILE.md) and processes them one at a time. Only that owner can change the data.

One AccountMessage receives both withdraw calls through ordinary mail. The invariant is entirely inside the handler, with no wait for an external response between the check and the write. The reference versions protect the entire method with one monitor/Mutex. The check uses the read() method already shown as a local call: there is no post or wait between the check and the debit. For a negative amount, short-circuiting still skips reading the balance.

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

[Standalone listing](examples/rust/070_monitor_object.rs)

## Comparison

A sequential turn makes it possible to express an owner invariant without a user lock at L3. This is not a distributed transaction: another owner is not automatically included in the same atomic operation.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 143 | 11 |
| Java | 184 | 8 |
| Rust | 299 | 11 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Java Language Specification — monitors](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — An object protects the invariant of an entire operation on its state.
- [Rust — synchronization primitives](https://doc.rust-lang.org/std/sync/) — An object protects the invariant of an entire operation on its state.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
