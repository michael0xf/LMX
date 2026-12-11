# 022. DAO — Data Access Object

Объект доступа к данным, или DAO, скрывает детали хранилища за методами чтения и записи.

## Пример

Один сервис читает баланс id=7 через DAO. Подставить адаптер БД с результатом 100, затем тестовый DAO с результатом 25.

**Результат** — сервис возвращает 100 и 25 без изменения своей реализации.

Проверка интерфейса не гарантирует корректность SQL или транзакций. Структуры адаптеров создаются и снабжаются зависимостями явно.

## LMX

```lmx
DbDao:
    @: db
    int: id
    return: int
    readBalance:
        return: db\scalar("SELECT cents FROM account WHERE id = ?" id)

FixedDao:
    int: id
    return: int
    readBalance:
        return: 25

Service:
    @: dao
    int: id
    return: int
    read:
        return: dao\readBalance(id)
```

Балансовый DAO — обычная переданная структура с методом readBalance. Реализация DbDao хранит явно заданный db; FixedDao предназначен для теста.

[Отдельный листинг](examples/lmx/022_dao.lm3)

## Python

```python
class DbDao:
    def __init__(self, db): self.db = db
    def read_balance(self, id):
        return self.db.scalar('SELECT cents FROM account WHERE id = ?', id)
class FixedDao:
    def read_balance(self, id): return 25
def read(dao, id):
    return dao.read_balance(id)
```

[Отдельный листинг](examples/python/022_dao.py)

## C#

```csharp
public interface IDao { int ReadBalance(int id); }
public interface IDb { int Scalar(string sql,int id); }
public sealed class DbDao(IDb db) : IDao {
    public int ReadBalance(int id) => db.Scalar("SELECT cents FROM account WHERE id = ?",id);
}
public sealed class FixedDao : IDao {
    public int ReadBalance(int id) => 25;
}
public static class Service {
    public static int Read(IDao dao,int id) => dao.ReadBalance(id);
}
```

[Отдельный листинг](examples/csharp/022_dao.cs)

## Сопоставление

Структурная совместимость LMX, duck typing Python и интерфейс C# выражают одинаковую границу. DAO здесь возвращает scalar, а Repository обычно предоставляет доменную коллекцию.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 197 | 17 |
| Python | 214 | 8 |
| C# | 349 | 11 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Oracle — Core J2EE Patterns: Data Access Object](https://www.oracle.com/java/technologies/dataaccessobject.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
