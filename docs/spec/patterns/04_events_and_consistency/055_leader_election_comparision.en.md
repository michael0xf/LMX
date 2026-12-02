# 055. Leader Election

Obtain confirmed leadership and protect the resource against an old owner.

## Shared scenario

A obtains lease/token=10, while B temporarily does not. After the lease is lost, B obtains 11. Delayed work from A with 10 attempts to write to the resource.

**Expected observation:** The current owner B can write with 11; the resource rejects A's write with 10. acquire returns 0 when leadership is absent, so work does not start.

**Comparison boundary:** Protocol and ports. The internal election/lease library is excluded from the code metric. acquire must return a monotonically increasing fencing token; release must release only its own lease. Exceptions from write do not remove the TTL/renewal requirements; the lease manager enforces them. The snippet handles one work attempt.

## LMX

```lmx
CandidateMessage:
    @: coordinator
    @: resource
    int: id
    return: int
    attempt:
        int: token coordinator\acquire(id)
        if: token = 0
            return: 0
        int: result resource\writeIfCurrent(token; id)
        coordinator\release(id; token)
        return: result
```

CandidateMessage is a participant. coordinator.acquire(id) and resource.writeIfCurrent(token,id) are explicit distributed-coordination ports. The service atomically verifies current ownership and fencing when writing; a single local Message or an HTTP timeout does not prove that the previous leader has stopped.

[Standalone listing](examples/lmx/055_leader_election.lm3)

## Java

```java
interface Coordinator {
    int acquire(int id);
    void release(int id,int token);
}
interface Resource { boolean writeIfCurrent(int token,int id); }
final class Candidate {
    static boolean attempt(Coordinator c,Resource r,int id) {
        int token=c.acquire(id);
        if (token==0) return false;
        boolean result=r.writeIfCurrent(token,id);
        c.release(id,token);
        return result;
    }
}
```

The internal election/lease library is excluded from the code metric. acquire must return a monotonically increasing fencing token; release must release only its own lease. Exceptions from write do not remove the TTL/renewal requirements; the lease manager enforces them. The snippet handles one work attempt.

[Standalone listing](examples/java/055_leader_election.java)

## Go

```go
package patterns
type Coordinator interface { Acquire(int) int; Release(int,int) }
type Resource interface { WriteIfCurrent(int,int) bool }
func Attempt(c Coordinator,r Resource,id int) bool {
    token:=c.Acquire(id)
    if token==0 { return false }
    result:=r.WriteIfCurrent(token,id)
    c.Release(id,token)
    return result
}
```

The internal election/lease library is excluded from the code metric. acquire must return a monotonically increasing fencing token; release must release only its own lease. Exceptions from write do not remove the TTL/renewal requirements; the lease manager enforces them. The snippet handles one work attempt.

[Standalone listing](examples/go/055_leader_election.go)

## LMX walkthrough

CandidateMessage is a participant. coordinator.acquire(id) and resource.writeIfCurrent(token,id) are explicit distributed-coordination ports. The service atomically verifies current ownership and fencing when writing; a single local Message or an HTTP timeout does not prove that the previous leader has stopped.

## Comparison

The listings compare the client protocol for using an elected leader, not Raft/Paxos implementations. Java and Go receive the same contracts. etcd Election/Lease is an example of possible infrastructure, not an implicit LMX dependency.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 199 | 12 |
| Java | 319 | 14 |
| Go | 278 | 10 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Acquire confirmed leadership and reject stale-owner resource writes.

**Scenario.** A holds token 10 while B is refused; after lease loss B obtains 11. A delayed write still carries 10.

**Expected observation.** B can write with 11; the resource rejects A with 10. acquire returns zero when no leadership was obtained and no work starts.

**LMX.** CandidateMessage is one participant. Coordinator and protected-resource operations are explicit distributed ports. The resource atomically validates current ownership and fencing; a local Message or HTTP timeout cannot establish that an old leader stopped.

**Comparison.** The listings compare a leader client protocol, not Raft/Paxos implementations. Java and Go use the same contracts. etcd Election/Lease is a possible adapter infrastructure, not an implicit LMX dependency.

**Scope and limitations.** Coordinator implementation is excluded from code counts. acquire returns a monotonic fencing token; release affects only that lease. The lease manager provides TTL/renewal even when work fails. The snippet shows one work attempt.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** CandidateMessage is one participant. Coordinator and protected-resource operations are explicit distributed ports. The resource atomically validates current ownership and fencing; a local Message or HTTP timeout cannot establish that an old leader stopped.
- **Java:** Coordinator implementation is excluded from code counts. acquire returns a monotonic fencing token; release affects only that lease. The lease manager provides TTL/renewal even when work fails. The snippet shows one work attempt.
- **Go:** Coordinator implementation is excluded from code counts. acquire returns a monotonic fencing token; release affects only that lease. The lease manager provides TTL/renewal even when work fails. The snippet shows one work attempt.

## Sources

- [Microsoft Azure Architecture Center — Leader Election](https://learn.microsoft.com/en-us/azure/architecture/patterns/leader-election) — Definition, mechanism, and boundaries of guarantees.
- [etcd Go concurrency package — Election and Session](https://pkg.go.dev/go.etcd.io/etcd/client/v3/concurrency) — An example of an actual coordination API; resource fencing remains an explicit requirement.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
