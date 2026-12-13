# 055. Leader Election

Obtain confirmed leadership and protect the resource against an old owner.

## Example

A obtains lease/token=10, while B temporarily does not. After the lease is lost, B obtains 11. Delayed work from A with 10 attempts to write to the resource.

**Result** — The current owner B can write with 11; the resource rejects A's write with 10. acquire returns 0 when leadership is absent, so work does not start.

The internal election/lease library is excluded from the code metric. acquire must return a monotonically increasing fencing token; release must release only its own lease. Exceptions from write do not remove the TTL/renewal requirements; the lease manager enforces them. The snippet handles one work attempt.

## LMX

```lmx
CandidateMessage:
    @: coordinator
    @: resource
    int: id
    return: int
    attempt:
        int: token := coordinator\acquire(id)
        if: token = 0
            return: 0
        int: result := resource\writeIfCurrent(token id)
        coordinator\release(id token)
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

[Standalone listing](examples/go/055_leader_election.go)

## Comparison

The listings compare the client protocol for using an elected leader, not Raft/Paxos implementations. Java and Go receive the same contracts. etcd Election/Lease is an example of possible infrastructure, not an implicit LMX dependency.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 197 | 12 |
| Java | 319 | 14 |
| Go | 278 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure Architecture Center — Leader Election](https://learn.microsoft.com/en-us/azure/architecture/patterns/leader-election) — Definition, mechanism, and boundaries of guarantees.
- [etcd Go concurrency package — Election and Session](https://pkg.go.dev/go.etcd.io/etcd/client/v3/concurrency) — An example of an actual coordination API; resource fencing remains an explicit requirement.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
