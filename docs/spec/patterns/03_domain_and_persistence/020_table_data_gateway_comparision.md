# 020. Table Data Gateway

Шлюз таблицы собирает в одном месте операции чтения и записи для всех её строк.

## Пример

Прочитать balance строки 7, затем обновить balance строки 9 на 200. SQL и параметры сосредоточены в шлюзе.

**Результат** — вызваны SELECT с id=7 и UPDATE с cents=200,id=9; данные не вставлены в текст SQL.

Синтаксис ? в учебном драйвере — позиционный placeholder; адаптер переводит его в синтаксис конкретной БД. Транзакция определяется вызывающим.

## LMX

```lmx
Accounts:
    @: db
    int: id
    int: cents
    return: int
    balance:
        return: db\scalar("SELECT cents FROM account WHERE id = ?" id)
    update:
        return: db\execute("UPDATE account SET cents = ? WHERE id = ?" cents id)
```

db.scalar(sql,id) и db.execute(sql,cents,id) — явно переданный драйвер параметризованных запросов. Текст SQL одинаков для всех трёх вариантов.

[Отдельный листинг](examples/lmx/020_table_data_gateway.lm3)

## Python

```python
class Accounts:
    def __init__(self, db): self.db = db
    def balance(self, id):
        return self.db.scalar('SELECT cents FROM account WHERE id = ?', id)
    def update(self, id, cents):
        return self.db.execute('UPDATE account SET cents = ? WHERE id = ?', cents, id)
```

[Отдельный листинг](examples/python/020_table_data_gateway.py)

## C#

```csharp
public interface IDb {
    int Scalar(string sql,int id);
    int Execute(string sql,int cents,int id);
}
public sealed class Accounts(IDb db) {
    public int Balance(int id) => db.Scalar("SELECT cents FROM account WHERE id = ?",id);
    public int Update(int id,int cents) => db.Execute("UPDATE account SET cents = ? WHERE id = ?",cents,id);
}
```

[Отдельный листинг](examples/csharp/020_table_data_gateway.cs)

## Сопоставление

LMX объединяет операции структурой, Python и C# классом. Это шлюз таблицы, а не объект одной строки.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 166 | 9 |
| Python | 214 | 6 |
| C# | 280 | 8 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Table Data Gateway](https://martinfowler.com/eaaCatalog/tableDataGateway.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
