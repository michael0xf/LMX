# 028. Identity Map

В течение сеанса за каждым ключом закреплён один объект. При повторном запросе приложение получает уже знакомую ему ссылку.

## Пример

Вызвать get(7) дважды, затем get(9); loader создаёт новый объект при каждом реальном чтении.

**Результат** — Loader вызывается дважды. Два результата для id=7 имеют одну идентичность; объект id=9 другой.

Один последовательный владелец; конкурентный miss требует координации. Инвалидация между транзакциями и составные ключи задаются приложением.

## LMX

```lmx
Session:
    @: cache
    @: load
    int: id
    return: @
    get:
        if: !cache\has(id)
            cache\set(id, load(id))
        return: cache\get(id)
```

cache — явная карта с has/get/set; load — переданный callable. Identity Map принадлежит одной сессии или одному Message, не скрытому глобальному registry.

[Отдельный листинг](examples/lmx/028_identity_map.lm3)

## Python

```python
class Session:
    def __init__(self, load): self.load, self.cache = load, {}
    def get(self, id):
        if id not in self.cache:
            self.cache[id] = self.load(id)
        return self.cache[id]
```

[Отдельный листинг](examples/python/028_identity_map.py)

## C#

```csharp
using System;
using System.Collections.Generic;
public sealed class Session(Func<int,object> load) {
    readonly Dictionary<int,object> cache = new();
    public object Get(int id) {
        if (!cache.TryGetValue(id,out var value)) {
            value=load(id);
            cache.Add(id,value);
        }
        return value;
    }
}
```

[Отдельный листинг](examples/csharp/028_identity_map.cs)

## Сопоставление

Словарь Python, Dictionary C# и карта LMX хранят именно ссылки. Копирование объекта при каждом get уничтожило бы смысл паттерна.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 98 | 9 |
| Python | 148 | 6 |
| C# | 245 | 12 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Identity Map](https://martinfowler.com/eaaCatalog/identityMap.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
