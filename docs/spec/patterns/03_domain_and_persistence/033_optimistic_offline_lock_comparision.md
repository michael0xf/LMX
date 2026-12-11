# 033. Optimistic Offline Lock

При чтении программа запоминает версию записи. Обновление разрешено только в том случае, если за это время никто другой не успел изменить запись.

## Пример

Две сессии прочитали id=7,version=4. Первая сохраняет 120, вторая пробует сохранить 150 со старой version=4.

**Результат** — первый UPDATE меняет одну строку и версию на 5. Второй меняет ноль строк и сообщает Conflict; 120 сохраняется.

Долгая пользовательская сессия не держит DB-lock. Повтор, merge конфликтов и атомарность нескольких агрегатов задаются отдельно.

## LMX

```lmx
Save:
    @: db
    int: id
    int: version
    int: cents
    execute:
        throws: Conflict
        if: db\compareAndSet(id version cents) != 1
            throw: Conflict()
```

db.compareAndSet(id,expected,cents) — один атомарный UPDATE с WHERE id/version и version=version+1; возвращает число строк. Не раздельные read/check/write.

[Отдельный листинг](examples/lmx/033_optimistic_offline_lock.lm3)

## Python

```python
def save(db, id, version, cents):
    if db.compare_and_set(id, version, cents) != 1:
        raise RuntimeError('conflict')
```

[Отдельный листинг](examples/python/033_optimistic_offline_lock.py)

## C#

```csharp
using System;
public interface IDb { int CompareAndSet(int id,int version,int cents); }
public static class Saves {
    public static void Save(IDb db,int id,int version,int cents) {
        if (db.CompareAndSet(id,version,cents)!=1) throw new InvalidOperationException("conflict");
    }
}
```

[Отдельный листинг](examples/csharp/033_optimistic_offline_lock.cs)

## Сопоставление

Во всех языках корректность обеспечивается одинаковой DB-операцией; локальная проверка версии перед обычным UPDATE была бы гонкой.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 112 | 9 |
| Python | 100 | 3 |
| C# | 242 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Optimistic Offline Lock](https://martinfowler.com/eaaCatalog/optimisticOfflineLock.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
