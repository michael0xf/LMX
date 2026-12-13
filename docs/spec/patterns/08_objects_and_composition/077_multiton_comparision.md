# 077. Multiton

Для каждого ключа предусмотрен один экземпляр. Повторные запросы с тем же ключом возвращают ту же ссылку.

## Пример

Закрытый набор ключей 0 и 1. Две выдачи ключа 0 разделяют запись value=7; ключ 1 сохраняет 0.

**Результат** — 70.

Закрытый двухключевой eager registry. Не реализованы ленивый открытый dictionary, eviction и процессная/кластерная уникальность.

## LMX

```lmx
First:
    int: value := 0

Second:
    int: value := 0

Registry:
    int: key
    return: @
    get:
        if: key = 0
            return: First
        return: Second

Demo:
    return: int
    run:
        First\int\value := 0
        Second\int\value := 0
        @:
            a := Registry\get(key := 0)
            b := Registry\get(key := 0)
            c := Registry\get(key := 1)
        a\int\value := 7
        return: b\int\value * 10 + c\int\value
```

Вызов `Demo\run()`. Область уникальности — конкретный Registry в одном Message; копия графа или другой Message может иметь свой набор.

[Отдельный листинг](examples/lmx/077_multiton.lm3)

## Java

```java
class Example {
    static class Settings { int value; }
    static class Registry {
        final Settings first = new Settings(), second = new Settings();
        Settings get(int key) { return key == 0 ? first : second; }
    }
    static int demo() {
        Registry r = new Registry();
        Settings a = r.get(0), b = r.get(0), c = r.get(1);
        a.value = 7;
        return b.value * 10 + c.value;
    }
}
```

Вызов `Example.demo()`.

[Отдельный листинг](examples/java/077_multiton.java)

## Python

```python
class Settings:
    def __init__(self):
        self.value = 0

class Registry:
    def __init__(self):
        self.first, self.second = Settings(), Settings()
    def get(self, key):
        return self.first if key == 0 else self.second

def demo():
    registry = Registry()
    a, b, c = registry.get(0), registry.get(0), registry.get(1)
    a.value = 7
    return b.value * 10 + c.value
```

Вызов `demo()`.

[Отдельный листинг](examples/python/077_multiton.py)

## Сопоставление

В отличие от Flyweight объекты здесь изменяемы и идентифицируются ключом, а не автоматически интернированным содержимым.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 272 | 22 |
| Java | 283 | 13 |
| Python | 291 | 13 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Java Design Patterns — Multiton](https://java-design-patterns.com/patterns/multiton/) — По одному экземпляру на ключ, включая eager конечный набор.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
