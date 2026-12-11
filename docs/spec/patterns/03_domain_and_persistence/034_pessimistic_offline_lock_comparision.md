# 034. Pessimistic Offline Lock

Перед редактированием участник закрепляет запись за собой до конца работы. Остальные участники должны дождаться освобождения записи.

## Пример

Сессия A получает для id=7 lease-токен 41. B получает отказ. После окончания A новая сессия получает токен 42; запоздалый save с 41 отвергается.

**Результат** — В каждый момент только действующий владелец может сохранить запись. Старый токен не оживает после истечения lease.

Показаны acquire/save/release; renewal выполняет менеджер сессии по тому же контракту. TTL, отказ сети, fencing и авторизация токена обязательны для адаптера.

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

locks.reserve/renew/release и db.writeWithLease — явные инфраструктурные порты. writeWithLease атомарно проверяет действующий lease и fencing token при записи; one Message serial lane этого не заменяет.

[Отдельный листинг](examples/lmx/034_pessimistic_offline_lock.lm3)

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

[Отдельный листинг](examples/python/034_pessimistic_offline_lock.py)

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

[Отдельный листинг](examples/csharp/034_pessimistic_offline_lock.cs)

## Сопоставление

Все варианты передают токен до места записи. Объект guard или процессный mutex без серверной проверки не защищает редактирование между HTTP-запросами.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 194 | 14 |
| Python | 295 | 8 |
| C# | 438 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Pessimistic Offline Lock](https://martinfowler.com/eaaCatalog/pessimisticOfflineLock.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
