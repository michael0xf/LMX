# 076. Simple Factory

Фабрика выбирает, какой объект создать, по переданному признаку.

## Пример

Создать два продукта kind=0 и kind=1 со стоимостью 5 и 9.

**Результат** — сумма 14; каждый вызов создаёт отдельный продукт.

kind ограничен 0 и 1; иной kind в этом fixture использует второй вариант. Память/конструкторы отличаются, измеряется только показанная задача.

## LMX

```lmx
Small:
    int: cost := 5

Large:
    int: cost := 9

Factory:
    int: kind
    return: @
    create:
        if: kind = 0
            return: (merge(@Small, ()))
        return: (merge(@Large, ()))

Demo:
    return: int
    run:
        @: a := Factory\create(kind := 0)
        @: b := Factory\create(kind := 1)
        return: a\int\cost + b\int\cost
```

Вызов `Demo\run()`. Явная группа собирает поля copy в один новый продукт. У продукта нет метода, поэтому отдельные слоты группирующего контейнера не создают неоднозначности владельца состояния.

[Отдельный листинг](examples/lmx/076_simple_factory.lm3)

## Java

```java
class Example {
    record Product(int cost) {}
    static Product create(int kind) { return new Product(kind == 0 ? 5 : 9); }
    static int demo() { return create(0).cost() + create(1).cost(); }
}
```

Вызов `Example.demo()`.

[Отдельный листинг](examples/java/076_simple_factory.java)

## Python

```python
class Product:
    def __init__(self, cost):
        self.cost = cost

def create(kind):
    return Product(5 if kind == 0 else 9)

def demo():
    return create(0).cost + create(1).cost
```

Вызов `demo()`.

[Отдельный листинг](examples/python/076_simple_factory.py)

## Сопоставление

Выбор типа продукта инкапсулирован в функции. Это Simple Factory, без виртуального factory method и без семейства Abstract Factory.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 211 | 17 |
| Java | 155 | 5 |
| Python | 141 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Java Design Patterns — Factory programmatic example](https://java-design-patterns.com/patterns/factory/) — Исходный каталог со статической функцией выбора продукта; используется именно simple-factory форма примера.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
