# 026. Table Module

Вместо отдельной операции над каждой строкой модуль принимает таблицу и применяет общее правило ко всему набору данных.

## Пример

Таблица содержит строки quantity=2,price=10 и quantity=3,price=7. Модуль вычисляет сумму заказа.

**Результат** — итог 41; строки остаются неизменными.

Налог, округление и переполнение исключены согласованным диапазоном целых входов. SQL и DataTable не обязательны для демонстрации Table Module.

## LMX

```lmx
OrderTable:
    []@: rows
    return: int
    total:
        int: result := 0
        int: i := 0
        while: i < length(rows)
            @: row := rows[i]
            result += row\quantity * row\price
            i += 1
        return: result
```

rows — массив структур quantity/price. Один метод обслуживает весь набор, не создавая доменный объект на каждую строку.

[Отдельный листинг](examples/lmx/026_table_module.lm3)

## Python

```python
class OrderTable:
    def __init__(self, rows): self.rows = rows
    def total(self):
        result = 0
        for row in self.rows:
            result += row['quantity'] * row['price']
        return result
```

[Отдельный листинг](examples/python/026_table_module.py)

## C#

```csharp
using System.Collections.Generic;
public sealed record Row(int Quantity,int Price);
public sealed class OrderTable(IReadOnlyList<Row> rows) {
    public int Total() {
        int result=0;
        foreach (var row in rows) result += row.Quantity*row.Price;
        return result;
    }
}
```

[Отдельный листинг](examples/csharp/026_table_module.cs)

## Сопоставление

LMX и Python обходят строки, C# использует цикл с тем же умножением и сложением. Здесь важна единица организации логики, а не тип коллекции.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 131 | 11 |
| Python | 142 | 7 |
| C# | 224 | 9 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Table Module](https://martinfowler.com/eaaCatalog/tableModule.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
