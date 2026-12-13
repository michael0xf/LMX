# 067. Guarded Suspension

A request receives a result only after the readiness predicate is satisfied.

## Example

Two clients wait for a value; publish(7) makes it ready and completes both waits.

**Result** — There are no responses before publish; afterward, both clients receive 7. The LMX owner continues to serve publish while requests are waiting.

Cancellation of a wait, disappearance of a client, and repeated publish calls require a policy. Without one, the waiters list may grow; this does not automatically extend the lifetime of the original stack frame.

## LMX

```lmx
ReadyMessage:
    int: requestId
    int: next
    int: ready := 0
    int: value := 0
    @: waiters
    @: replies
    reply:
        replies\send(requestId node\int\value)
    awaitValue:
        if: node\int\ready = 1
            reply()
            return
        waiters\push(requestId)
    publish:
        node\int\value := next
        node\int\ready := 1
        while: waiters\size() > 0
            reply(waiters\pop())
```

In LMX a single owner receives [messages](../MESSAGE_HTTP_PROFILE.md) and processes them one at a time. Only that owner can change the data.

waiters.push(int)/pop():int/size():int is an owner-local FIFO of logical request IDs. replies.send(id:int,value:int):void provides supplied reliable delivery to a specific live waiting Message. The ID is an application identifier for this explicitly chosen deferred protocol, not a replacement for standard post correlation. The owner must not block on its own queue. The shared reply is shown and counted in full: a ready request passes requestId explicitly, while publish passes the next ID from the FIFO positionally. This adds no waiting and does not change the rule for repeated publication.

[Standalone listing](examples/lmx/067_guarded_suspension.lm3)

## Java

```java
final class Ready {
    private boolean ready;
    private int value;
    synchronized int awaitValue() throws InterruptedException {
        while (!ready) wait();
        return value;
    }
    synchronized void publish(int next) {
        value = next; ready = true; notifyAll();
    }
}
```

[Standalone listing](examples/java/067_guarded_suspension.java)

## Rust

```rust
use std::sync::{Condvar, Mutex};
struct Ready { value: Mutex<Option<i32>>, changed: Condvar }
impl Ready {
    fn new() -> Self { Self { value: Mutex::new(None), changed: Condvar::new() } }
    fn wait(&self) -> i32 {
        let guard = self.value.lock().unwrap();
        let guard = self.changed.wait_while(guard, |v| v.is_none()).unwrap();
        guard.unwrap()
    }
    fn publish(&self, next: i32) {
        *self.value.lock().unwrap() = Some(next);
        self.changed.notify_all();
    }
}
```

[Standalone listing](examples/rust/067_guarded_suspension.rs)

## Comparison

Java/Rust release the lock while waiting and check the predicate again. LMX retains the request and ends the turn, allowing publish to reach the owner; this is an event-driven form of guarded wait.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 252 | 19 |
| Java | 208 | 11 |
| Rust | 386 | 14 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Java Language Specification — Wait Sets and Notification](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — A request receives a result only after the readiness predicate is satisfied.
- [Rust — Condvar](https://doc.rust-lang.org/std/sync/struct.Condvar.html) — A request receives a result only after the readiness predicate is satisfied.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
