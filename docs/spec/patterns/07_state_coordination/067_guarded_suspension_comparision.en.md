# 067. Guarded Suspension

A request receives a result only after the readiness predicate is satisfied.

## Common scenario

Two clients wait for a value; publish(7) makes it ready and completes both waits.

**Expected observation:** There are no responses before publish; afterward, both clients receive 7. The LMX owner continues to serve publish while requests are waiting.

**Comparison boundary:** Protocol and ports. Cancellation of a wait, disappearance of a client, and repeated publish calls require a policy. Without one, the waiters list may grow; this does not automatically extend the lifetime of the original stack frame.

## LMX

```lmx
ReadyMessage:
    int: requestId
    int: next
    int: ready 0
    int: value 0
    @: waiters
    @: replies
    reply:
        replies\send(requestId; node\value)
    awaitValue:
        if: node\ready = 1
            reply(requestId := requestId)
            return
        waiters\push(requestId)
    publish:
        node\value := next
        node\ready := 1
        while: waiters\size() > 0
            reply(waiters\pop())
```

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. waiters.push(int)/pop():int/size():int is an owner-local FIFO of logical request IDs. replies.send(id:int,value:int):void provides supplied reliable delivery to a specific live waiting Message. The ID is an application identifier for this explicitly chosen deferred protocol, not a replacement for standard post correlation. The owner must not block on its own queue. The shared reply is shown and counted in full: a ready request passes requestId explicitly, while publish passes the next ID from the FIFO positionally. This adds no waiting and does not change the rule for repeated publication.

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

Java 21 excerpt; the launching harness is not included. waiters.push(int)/pop():int/size():int is an owner-local FIFO of logical request IDs. replies.send(id:int,value:int):void provides supplied reliable delivery to a specific live waiting Message. The ID is an application identifier for this explicitly chosen deferred protocol, not a replacement for standard post correlation. The owner must not block on its own queue.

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

The Rust excerpt uses std; the launching harness is not included. waiters.push(int)/pop():int/size():int is an owner-local FIFO of logical request IDs. replies.send(id:int,value:int):void provides supplied reliable delivery to a specific live waiting Message. The ID is an application identifier for this explicitly chosen deferred protocol, not a replacement for standard post correlation. The owner must not block on its own queue.

[Standalone listing](examples/rust/067_guarded_suspension.rs)

## LMX analysis

LMX implements coordination through a separate owner Message; methods are invoked by addressed messages, and mutable state changes only on its execution lane. The host explicitly creates the template as an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and the common post/HTTP path; the listings are protocol cores, not complete servers. waiters.push(int)/pop():int/size():int is an owner-local FIFO of logical request IDs. replies.send(id:int,value:int):void provides supplied reliable delivery to a specific live waiting Message. The ID is an application identifier for this explicitly chosen deferred protocol, not a replacement for standard post correlation. The owner must not block on its own queue. The shared reply is shown and counted in full: a ready request passes requestId explicitly, while publish passes the next ID from the FIFO positionally. This adds no waiting and does not change the rule for repeated publication.

## Comparison

Java/Rust release the lock while waiting and check the predicate again. LMX retains the request and ends the turn, allowing publish to reach the owner; this is an event-driven form of guarded wait.

### Minor notation variants

Positional arguments can be written as named arguments, and a Boolean return can be expressed using if/return. Such local changes to notation and calls to leaf methods already shown are not repeated as complete listings.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 273 | 19 |
| Java | 208 | 11 |
| Rust | 386 | 14 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A request receives its result only after a readiness predicate becomes true.

**Scenario.** Two clients wait for a value; publish(7) makes it ready and completes both waits.

**Expected observation.** No replies before publish; afterwards both clients receive 7. The LMX owner remains able to process publish while requests wait.

**LMX.** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. waiters.push(int)/pop():int/size():int is an owner-local FIFO of logical request IDs. replies.send(id:int,value:int):void is supplied reliable delivery to a specific live waiting Message. IDs belong to this explicitly selected deferred protocol, not a replacement for built-in post correlation. The owner must not block on its own queue. The complete counted reply body is shared: an already-ready request explicitly supplies requestId, while publish supplies each FIFO ID positionally. This adds no wait and does not change republishing policy.

**Comparison.** Java/Rust release the lock while waiting and recheck the predicate. LMX stores the request and ends its turn so publish can reach the owner: an event-driven guarded wait.

**Scope and limitations.** Cancellation, client death and repeated publish need policy. Without it waiters can accumulate; retaining a request does not automatically extend a source stack frame lifetime.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX coordinates through a separate owner Message; methods are invoked by addressed mail and mutate state only on its lane. The host explicitly creates an executable Thread with its own arena. MESSAGE_HTTP_PROFILE.md describes launch and shared post/HTTP integration; listings are protocol cores, not complete servers. waiters.push(int)/pop():int/size():int is an owner-local FIFO of logical request IDs. replies.send(id:int,value:int):void is supplied reliable delivery to a specific live waiting Message. IDs belong to this explicitly selected deferred protocol, not a replacement for built-in post correlation. The owner must not block on its own queue. The complete counted reply body is shared: an already-ready request explicitly supplies requestId, while publish supplies each FIFO ID positionally. This adds no wait and does not change republishing policy.
- **Java:** Java 21 fragment; the launching harness is not included. waiters.push(int)/pop():int/size():int is an owner-local FIFO of logical request IDs. replies.send(id:int,value:int):void is supplied reliable delivery to a specific live waiting Message. IDs belong to this explicitly selected deferred protocol, not a replacement for built-in post correlation. The owner must not block on its own queue.
- **Rust:** Rust fragment using std; the launching harness is not included. waiters.push(int)/pop():int/size():int is an owner-local FIFO of logical request IDs. replies.send(id:int,value:int):void is supplied reliable delivery to a specific live waiting Message. IDs belong to this explicitly selected deferred protocol, not a replacement for built-in post correlation. The owner must not block on its own queue.

## Sources

- [Java Language Specification — Wait Sets and Notification](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — A request receives a result only after the readiness predicate is satisfied.
- [Rust — Condvar](https://doc.rust-lang.org/std/sync/struct.Condvar.html) — A request receives a result only after the readiness predicate is satisfied.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
