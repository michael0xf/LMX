# 034. Pessimistic Offline Lock

Reserve a record for a business session without holding an SQL transaction open.

## Shared scenario

Session A obtains lease token 41 for id=7. B is rejected. After A finishes, a new session obtains token 42; a delayed save with 41 is rejected.

**Expected observation:** At any given time, only the current owner can save the record. An old token does not become valid again after its lease expires.

**Comparison boundary:** Protocol and ports. acquire/save/release are shown; the session manager performs renewal under the same contract. TTL, network failure, fencing, and token authorization are mandatory for the adapter.

## LMX

```lmx
Edit:
    @: locks
    @: db
    int: id
    int: session
    int: token
    int: cents
    return: int
    acquire:
        return: locks\reserve(id; session)
    save:
        return: db\writeWithLease(id; session; token; cents)
    release:
        return: locks\release(id; session; token)
```

locks.reserve/renew/release and db.writeWithLease are explicit infrastructure ports. writeWithLease atomically validates the active lease and fencing token when writing; a single Message serial lane is no substitute.

[Standalone listing](examples/lmx/034_pessimistic_offline_lock.lm3)

## Python

```python
class Edit:
    def __init__(self, locks, db): self.locks, self.db = locks, db
    def acquire(self, id, session):
        return self.locks.reserve(id, session)
    def save(self, id, session, token, cents):
        return self.db.write_with_lease(id, session, token, cents)
    def release(self, id, session, token):
        return self.locks.release(id, session, token)
```

acquire/save/release are shown; the session manager performs renewal under the same contract. TTL, network failure, fencing, and token authorization are mandatory for the adapter.

[Standalone listing](examples/python/034_pessimistic_offline_lock.py)

## C#

```csharp
public interface ILocks {
    int Reserve(int id,int session);
    int Release(int id,int session,int token);
}
public interface IDb { int WriteWithLease(int id,int session,int token,int cents); }
public sealed class Edit(ILocks locks,IDb db) {
    public int Acquire(int id,int session) => locks.Reserve(id,session);
    public int Save(int id,int session,int token,int cents) => db.WriteWithLease(id,session,token,cents);
    public int Release(int id,int session,int token) => locks.Release(id,session,token);
}
```

acquire/save/release are shown; the session manager performs renewal under the same contract. TTL, network failure, fencing, and token authorization are mandatory for the adapter.

[Standalone listing](examples/csharp/034_pessimistic_offline_lock.cs)

## LMX walkthrough

locks.reserve/renew/release and db.writeWithLease are explicit infrastructure ports. writeWithLease atomically validates the active lease and fencing token when writing; a single Message serial lane is no substitute.

## Comparison

Every variant passes the token through to the write location. A guard object or process mutex without server-side validation does not protect editing between HTTP requests.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 200 | 14 |
| Python | 295 | 8 |
| C# | 438 | 10 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Reserve a row for a business session without holding one SQL transaction open.

**Scenario.** A acquires token 41 for row 7; B is refused. After A ends, a new session gets 42; a delayed write with 41 is rejected.

**Expected observation.** Only the current owner can save. Expired tokens never regain authority.

**LMX.** locks.reserve/renew/release and db.writeWithLease are explicit infrastructure ports. writeWithLease atomically validates the live lease and fencing token; one serial Message does not replace that contract.

**Comparison.** All variants carry the token to the protected write. A process-local guard does not protect editing across HTTP requests.

**Scope and limitations.** Acquire/save/release are shown; the session manager renews via the same contract. TTL, network failure, fencing and token authorization belong to the adapter.

### Dependencies and execution boundaries

- **LMX:** locks.reserve/renew/release and db.writeWithLease are explicit infrastructure ports. writeWithLease atomically validates the live lease and fencing token; one serial Message does not replace that contract.
- **Python:** Acquire/save/release are shown; the session manager renews via the same contract. TTL, network failure, fencing and token authorization belong to the adapter.
- **C#:** Acquire/save/release are shown; the session manager renews via the same contract. TTL, network failure, fencing and token authorization belong to the adapter.

## Sources

- [Martin Fowler — Pessimistic Offline Lock](https://martinfowler.com/eaaCatalog/pessimisticOfflineLock.html) — Pattern definition and boundaries.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
