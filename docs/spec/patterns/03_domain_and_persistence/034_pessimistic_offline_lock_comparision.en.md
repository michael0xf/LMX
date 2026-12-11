# 034. Pessimistic Offline Lock

Reserve a record for a business session without holding an SQL transaction open.

## Example

Session A obtains lease token 41 for id=7. B is rejected. After A finishes, a new session obtains token 42; a delayed save with 41 is rejected.

**Result** — At any given time, only the current owner can save the record. An old token does not become valid again after its lease expires.

acquire/save/release are shown; the session manager performs renewal under the same contract. TTL, network failure, fencing, and token authorization are mandatory for the adapter.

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
        return: locks\reserve(id session)
    save:
        return: db\writeWithLease(id session token cents)
    release:
        return: locks\release(id session token)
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

[Standalone listing](examples/csharp/034_pessimistic_offline_lock.cs)

## Comparison

Every variant passes the token through to the write location. A guard object or process mutex without server-side validation does not protect editing between HTTP requests.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 194 | 14 |
| Python | 295 | 8 |
| C# | 438 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Pessimistic Offline Lock](https://martinfowler.com/eaaCatalog/pessimisticOfflineLock.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
