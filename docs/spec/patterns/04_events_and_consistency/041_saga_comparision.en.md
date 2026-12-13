# 041. Saga

Coordinate local actions and explicit compensation on failure.

## Example

An order sends Reserve, receives Reserved(true), sends Charge, receives Charged(false), sends Release, and receives Released(true). Repeat every reply.

**Result** — States progress 0→1→2→3→4; the actions reserve,charge,release,failed each run once. Duplicates of already processed phases produce no actions. A successful Charge transitions to 5 and yields done.

A deterministic protocol core without process failures is shown. In production, state and the outgoing action are persisted atomically and participants are idempotent; timeouts, retries, and compensation failure require a policy. The HTTP profile carries the same Messages.

## LMX

```lmx
SagaMessage:
    int:
        phase := 0
        kind
        ok
    @: transport
    handle:
        int: action := 0
        if: kind = 0 && node\int\phase = 0
            action := 1
        if: kind = 1 && node\int\phase = 1
            if: ok
                action := 2
            else:
                action := 4
        ---
        if: kind = 2 && node\int\phase = 2
            if: ok
                action := 5
            else:
                action := 3
        ---
        if: kind = 3 && node\int\phase = 3 && ok
            action := 4
        if: action != 0
            node\int\phase := action
            node\@\transport\publish(action)
```

SagaMessage is a separate owner. kind=0 start,1 reserved,2 charged,3 released; ok=0/1. transport.publish(action) sends an ordinary Message with a saga-id and a command to the participant. Action numbers are described in the shared fixture: 1 reserve,2 charge,3 release,4 failed,5 done.

[Standalone listing](examples/lmx/041_saga.lm3)

## Java

```java
import java.util.function.IntConsumer;
final class Saga {
    private int phase;
    private final IntConsumer publish;
    Saga(IntConsumer publish) { this.publish=publish; }
    void handle(int kind,boolean ok) {
        int action=0;
        if (kind==0 && phase==0) { phase=1; action=1; }
        if (kind==1 && phase==1) {
            if (ok) { phase=2; action=2; } else { phase=4; action=4; }
        }
        if (kind==2 && phase==2) {
            if (ok) { phase=5; action=5; } else { phase=3; action=3; }
        }
        if (kind==3 && phase==3 && ok) { phase=4; action=4; }
        if (action!=0) publish.accept(action);
    }
}
```

[Standalone listing](examples/java/041_saga.java)

## Go

```go
package patterns
type Saga struct { Phase int; Publish func(int) }
func (s *Saga) Handle(kind int,ok bool) {
    action:=0
    if kind==0 && s.Phase==0 { s.Phase=1; action=1 }
    if kind==1 && s.Phase==1 {
        if ok { s.Phase=2; action=2 } else { s.Phase=4; action=4 }
    }
    if kind==2 && s.Phase==2 {
        if ok { s.Phase=5; action=5 } else { s.Phase=3; action=3 }
    }
    if kind==3 && s.Phase==3 && ok { s.Phase=4; action=4 }
    if action!=0 { s.Publish(action) }
}
```

[Standalone listing](examples/go/041_saga.go)

## Comparison

All three listings have the same state machine operating in the owner's sequential lane. Compensation is a separate business action, not automatic graph rollback or a distributed transaction.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 319 | 27 |
| Java | 452 | 18 |
| Go | 359 | 14 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Chris Richardson — Saga](https://microservices.io/patterns/data/saga.html) — Definition, mechanism, and boundaries of guarantees.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
