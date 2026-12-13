# 079. Fluent Interface

Чтобы связать несколько действий в цепочку, каждый метод возвращает объект, у которого можно вызвать следующий метод.

## Пример

Одним выражением настроить count=3 и price=7 через операнды, возвращающие тот же контекст, затем получить произведение.

**Результат** — 21; оба setter возвращают исходный объект.

Сравниваются ровно два бинарных setter и один последовательный владелец. Это разделяемая изменяемая конфигурация; persistent builder и произвольное число правых аргументов не обещаются. Пример становится выразительнее, даже если заголовок увеличивает число символов.

## LMX

```lmx
Options:
    copy: sys\OPERANDS_TEMPLATE
    int: count := 0
    int: price := 0
    return: @
    withCount:
        @: target := \left
        target\int\count := \right
        return: target
    withPrice:
        @: target := \left
        target\int\price := \right
        return: target

Demo:
    return: int
    run:
        import: Options
        @: options := (@Options withCount 3) withPrice 7
        return: options\int\count * options\int\price
```

Вызов `Demo\run()`. sys\OPERANDS_TEMPLATE — предоставленный DATA-фрагмент из примера Interpreter; строка copy учитывается. Режим 0 передаёт подготовленные target и число. Каждый setter использует ровно один правый аргумент и возвращает ту же ссылку; скобки явно задают левую группировку.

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

withCount и withPrice — обычные методы с общим DATA-заголовком, полученным через copy: sys\OPERANDS_TEMPLATE. \left получает ссылку на Options, \right[0] — значение настройки. Возврат target связывает два реальных применения операндов в цепочку; это не специальный синтаксис setter и не скрытая библиотека настроек.

## Сопоставление

LMX теперь показывает саму fluent-цепочку в expression; Java и Python используют цепочку методов. Все три изменяют и возвращают тот же объект, а не создают независимые варианты конфигурации. Общий заголовок операндов учтён строкой copy.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 280 | 19 |
| Java | 251 | 9 |
| Python | 220 | 11 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Fluent Interface](https://martinfowler.com/bliki/FluentInterface.html) — Читаемый DSL-подобный API и возвращаемый контекст.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
