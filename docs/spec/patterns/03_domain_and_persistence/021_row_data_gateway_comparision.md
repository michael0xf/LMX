# 021. Row Data Gateway

Шлюз строки хранит ключ и поля одной записи. Приложение решает, что изменить, а шлюз записывает изменения.

## Пример

Шлюз строки id=7 получает новое значение cents=150 и вызывает update.

**Результат** — UPDATE получает параметры (150,7). В шлюзе нет правила доступного баланса или списания.

Отдельный finder и получение результата SQL не показаны. Конкурентное обновление без версии может перезаписать чужое изменение.

## LMX

```lmx
Row:
    @: db
    int:
        id := 7
        cents := 150
    return: int
    update:
        return: node\@\db\execute("UPDATE account SET cents = ? WHERE id = ?" node\int\cents node\int\id)
```

node выбирает хранимые id/cents шлюза. Внешний код может явным присваиванием изменить поле перед update.

[Отдельный листинг](examples/lmx/021_row_data_gateway.lm3)

## Python

```python
class RowGateway:
    def __init__(self, db, id, cents):
        self.db, self.id, self.cents = db, id, cents
    def update(self):
        return self.db.execute('UPDATE account SET cents = ? WHERE id = ?', self.cents, self.id)
```

[Отдельный листинг](examples/python/021_row_data_gateway.py)

## C#

```csharp
public interface IDb { int Execute(string sql,int cents,int id); }
public sealed class RowGateway(IDb db,int id,int cents) {
    public int Cents { get; set; } = cents;
    public int Update() => db.Execute("UPDATE account SET cents = ? WHERE id = ?",Cents,id);
}
```

[Отдельный листинг](examples/csharp/021_row_data_gateway.cs)

## Сопоставление

Один экземпляр на строку отличает этот вариант от Table Data Gateway; отсутствие доменного debit отличает его от Active Record.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 129 | 8 |
| Python | 176 | 5 |
| C# | 214 | 5 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Row Data Gateway](https://martinfowler.com/eaaCatalog/rowDataGateway.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
