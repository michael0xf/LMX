# 029. Lazy Load

Значение загружается при первом обращении. После успешного чтения его можно использовать повторно.

## Пример

Дважды прочитать holder.get; loader возвращает 0. В отдельном сценарии первая загрузка бросает исключение, вторая возвращает 0.

**Результат** — В первом сценарии loader вызван один раз. Во втором ошибка не устанавливает loaded, поэтому второе обращение повторяет загрузку.

Сериализованный доступ; потокобезопасность не выводится из двух проверок флага. В LMX общий holder размещается у владельца Message.

## LMX

```lmx
Holder:
    int: loaded := 0
    int: value := 0
    @: load
    return: int
    get:
        if: !node\int\loaded
            int: result := node\load()
            node\int\value := result
            node\int\loaded := 1
        return: node\int\value
```

loaded отделён от value: ноль является корректным значением, а не отсутствием. Изменения хранимого holder проходят через node.

[Отдельный листинг](examples/lmx/029_lazy_load.lm3)

## Python

```python
class Holder:
    def __init__(self, load):
        self.load, self.loaded, self.value = load, False, 0
    def get(self):
        if not self.loaded:
            value = self.load()
            self.value, self.loaded = value, True
        return self.value
```

[Отдельный листинг](examples/python/029_lazy_load.py)

## C#

```csharp
using System;
public sealed class Holder(Func<int> load) {
    bool loaded;
    int value;
    public int Get() {
        if (!loaded) {
            int result=load();
            value=result;
            loaded=true;
        }
        return value;
    }
}
```

[Отдельный листинг](examples/csharp/029_lazy_load.cs)

## Сопоставление

Во всех версиях одинаковый marker и одинаковый порядок: вычислить, сохранить, затем отметить loaded.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 133 | 11 |
| Python | 176 | 8 |
| C# | 155 | 13 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Lazy Load](https://martinfowler.com/eaaCatalog/lazyLoad.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
