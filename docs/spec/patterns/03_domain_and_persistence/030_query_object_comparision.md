# 030. Query Object

Условия поиска можно передавать как данные. Отдельный объект собирает из них запрос, в котором значения отделены от текста команды.

## Пример

Объект диапазона min=100,max=200 выбирает строки с cents внутри включительных границ.

**Результат** — драйвер получает SQL с двумя placeholders и параметры (100,200); данные 99,100,200,201 дают две подходящие строки.

Задана только грамматика диапазона одной колонки; это не универсальный SQL AST. Проверка min<=max выполняется во всех трёх вариантах.

## LMX

```lmx
RangeQuery:
    int: minimum
    int: maximum
    @: db
    return: @
    execute:
        throws: Range
        if: minimum > maximum
            throw: Range()
        return: db\query("SELECT id,cents FROM account WHERE cents BETWEEN ? AND ?" minimum maximum)
```

Поля query обычные данные; execute выполняет их интерпретацию. db.query(sql,min,max) — явный адаптер, результат — массив строк.

[Отдельный листинг](examples/lmx/030_query_object.lm3)

## Python

```python
from dataclasses import dataclass
@dataclass(frozen=True)
class RangeQuery:
    minimum: int
    maximum: int
    def execute(self, db):
        if self.minimum > self.maximum: raise ValueError('range')
        return db.query('SELECT id,cents FROM account WHERE cents BETWEEN ? AND ?', self.minimum, self.maximum)
```

[Отдельный листинг](examples/python/030_query_object.py)

## C#

```csharp
using System;
public interface IDb { object Query(string sql,int minimum,int maximum); }
public sealed record RangeQuery(int Minimum,int Maximum) {
    public object Execute(IDb db) {
        if (Minimum>Maximum) throw new ArgumentException("range");
        return db.Query("SELECT id,cents FROM account WHERE cents BETWEEN ? AND ?",Minimum,Maximum);
    }
}
```

[Отдельный листинг](examples/csharp/030_query_object.cs)

## Сопоставление

Объект запроса не обязан строить строку конкатенацией. Все реализации сохраняют значения отдельно от SQL.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 176 | 10 |
| Python | 254 | 8 |
| C# | 294 | 8 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Query Object](https://martinfowler.com/eaaCatalog/queryObject.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
