# 079. Fluent Interface

Чтобы связать несколько действий в цепочку, каждый метод возвращает объект, у которого можно вызвать следующий метод.

## Пример

Одной цепочкой вызовов задать количество 3 и цену 7, затем получить произведение.

**Результат** — 21; оба setter возвращают исходный объект.

Настройки меняет один последовательный владелец. Оба метода возвращают адрес того же объекта.

## LMX

```lmx
Options:
    int: value count price
    return: @
    withCount:
        node\int\count := value
        return: @node
    withPrice:
        node\int\price := value
        return: @node

Demo:
    return: int
    run:
        @: options := Options\withCount(3)\withPrice(7)
        return: options\int\count * options\int\price
```

Параметр `value` стоит первым. Оба метода меняют поля через `node` и возвращают адрес `Options`.

[Отдельный листинг](examples/lmx/079_fluent_interface.lm3)

## Java

```java
class Example {
    static class Options {
        int count, price;
        Options withCount(int value) { count = value; return this; }
        Options withPrice(int value) { price = value; return this; }
        int total() { return count * price; }
    }
    static int demo() { return new Options().withCount(3).withPrice(7).total(); }
}
```

Вызов `Example.demo()`.

[Отдельный листинг](examples/java/079_fluent_interface.java)

## Python

```python
class Options:
    def with_count(self, value):
        self.count = value
        return self
    def with_price(self, value):
        self.price = value
        return self
    def total(self):
        return self.count * self.price

def demo():
    return Options().with_count(3).with_price(7).total()
```

Вызов `demo()`.

[Отдельный листинг](examples/python/079_fluent_interface.py)

## Разбор LMX

Параметр `value` стоит первым. Оба метода меняют поля через `node` и возвращают адрес `Options`.

## Сопоставление

Во всех трёх версиях второй метод получает объект, который вернул первый. Чтение полей завершает цепочку в LMX.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 226 | 14 |
| Java | 251 | 9 |
| Python | 220 | 11 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Fluent Interface](https://martinfowler.com/bliki/FluentInterface.html) — Читаемый DSL-подобный API и возвращаемый контекст.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
