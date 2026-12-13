# 018. Data Mapper

Строка таблицы и объект программы могут быть устроены по-разному. Отдельный преобразователь переводит данные из одной формы в другую.

## Пример

В БД строка [7,1250]; доменный объект имеет именованные поля id и cents. Загрузить его, затем сохранить cents=1300.

**Результат** — после load: id=7,cents=1250. После save в rowStore записана строка [7,1300]. Доменный объект не содержит ссылку на БД.

Пример одной таблицы и двух целых колонок. Nullability, миграции схемы, отношения и SQL-драйвер требуют отдельного адаптера.

## LMX

```lmx
independent: AccountData:
    int: id := 0
    int: cents := 0

Mapper:
    @: rowStore
    int: id
    @: account
    return: @
    load:
        @: row := rowStore\read(id)
        @: result := (int: id := 0; int: cents := 0)
        result\int\id := row[0]
        result\int\cents := row[1]
        return: result
    save:
        rowStore\write(account\int\id account\int\cents)
        return: account
```

rowStore.read(id) возвращает массив из двух int; write(id,cents) сохраняет такую строку. AccountData — independent-шаблон готовых примитивных полей. load копирует его и явно записывает id/cents в слоты результата; доменный объект не содержит rowStore.

[Отдельный листинг](examples/lmx/018_data_mapper.lm3)

## Python

```python
from dataclasses import dataclass
@dataclass
class Account:
    id: int
    cents: int
class Mapper:
    def __init__(self, rows): self.rows = rows
    def load(self, id):
        row = self.rows.read(id)
        return Account(row[0], row[1])
    def save(self, account):
        self.rows.write(account.id, account.cents)
        return account
```

[Отдельный листинг](examples/python/018_data_mapper.py)

## C#

```csharp
public sealed record Account(int Id, int Cents);
public interface IRows {
    int[] Read(int id);
    void Write(int id, int cents);
}
public sealed class Mapper(IRows rows) {
    public Account Load(int id) {
        int[] row = rows.Read(id);
        return new Account(row[0],row[1]);
    }
    public Account Save(Account value) {
        rows.Write(value.Id,value.Cents);
        return value;
    }
}
```

[Отдельный листинг](examples/csharp/018_data_mapper.cs)

## Сопоставление

Маппинг находится в отдельном компоненте во всех языках. Создание record/dataclass в контролях соответствует созданию обычной Structure LMX.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 244 | 17 |
| Python | 260 | 13 |
| C# | 302 | 15 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Data Mapper](https://martinfowler.com/eaaCatalog/dataMapper.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
