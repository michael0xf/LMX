# 017. Unit of Work

Одна деловая операция может изменить сразу несколько объектов. Единица работы собирает изменения и записывает их вместе в одной транзакции.

## Пример

Пометить id=7 значениями 120, затем 130, и id=9 значением 200; выполнить flush. Повторная пометка одного id заменяет предыдущее изменение.

**Результат** — до flush записей в БД нет. Успешный flush записывает (7,130),(9,200) в одной транзакции и очищает dirty. При исключении dirty сохраняется, БД откатывается.

Карта сохраняет порядок первой вставки. Порт atomic гарантирует commit при нормальном возврате и rollback при исключении; nested transactions и обнаружение изменений по перехвату setters не показаны.

## LMX

```lmx
Work:
    @: dirty
    @: db
    int: id
    int: cents
    mark:
        node\@\dirty\set(id cents)
    writeAll:
        @: rows := node\@\dirty\entries()
        int: i := 0
        while: i < length(rows)
            @: row := rows[i]
            node\@\db\upsert(row\int\id row\int\cents)
            i += 1
    ---
    flush:
        node\@\db\atomic(body := writeAll)
        node\@\dirty\clear()
```

dirty — явно переданная обычная карта с set/entries/clear, db — порт с upsert/atomic. atomic вызывает callback один раз в транзакции; commit/rollback реализует адаптер. node выбирает состояние этого Unit of Work. Имена формалов этих портов закреплены в примере: atomic(body: @), save(account: @), publish(event: @) или publish(ticket: @), consume(payload: @) по соответствующему листингу. Явное `@Struct` сохраняет структуру или метод целиком; именованный actual выбирает уже определённое место DATA и не меняет правило раскрытия `lmx`.

[Отдельный листинг](examples/lmx/017_unit_of_work.lm3)

## Python

```python
class UnitOfWork:
    def __init__(self, db):
        self.db, self.dirty = db, {}
    def mark(self, id, cents):
        self.dirty[id] = cents
    def flush(self):
        def write_all():
            for id, cents in self.dirty.items():
                self.db.upsert(id, cents)
        self.db.atomic(write_all)
        self.dirty.clear()
```

[Отдельный листинг](examples/python/017_unit_of_work.py)

## C#

```csharp
using System;
using System.Collections.Generic;
public interface IDb {
    void Upsert(int id, int cents);
    void Atomic(Action body);
}
public sealed class UnitOfWork(IDb db) {
    readonly Dictionary<int,int> dirty = new();
    public void Mark(int id, int cents) => dirty[id] = cents;
    public void Flush() {
        db.Atomic(() => { foreach (var row in dirty) db.Upsert(row.Key,row.Value); });
        dirty.Clear();
    }
}
```

[Отдельный листинг](examples/csharp/017_unit_of_work.cs)

## Сопоставление

Python использует dict, C# Dictionary, LMX — переданную карту. Атомарность во всех трёх версиях принадлежит одному и тому же db.atomic контракту.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 224 | 18 |
| Python | 233 | 11 |
| C# | 339 | 14 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Unit of Work](https://martinfowler.com/eaaCatalog/unitOfWork.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
