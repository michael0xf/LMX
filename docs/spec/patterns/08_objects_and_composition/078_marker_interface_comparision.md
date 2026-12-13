# 078. Marker Interface

Иногда достаточно отметить, что объект принадлежит к определённой группе. Для этого служит интерфейс без дополнительных методов.

## Пример

Проверить помеченный и непомеченный объект; результат кодируется как accepted*10 + rejected.

**Результат** — 10.

Метаданные не являются авторизацией. Структурную метку нельзя считать неподлежающей подделке capability или буквальным эквивалентом Java nominal marker.

## LMX

```lmx
Marker:
    auditable:

Marked:
    auditable:

Unmarked:
    int: value := 7

Check:
    @: item
    return: int
    accepts:
        return: satisfies(item, @Marker) != 0
    demo:
        return: accepts(item := @Marked) * 10 + accepts(item := @Unmarked)
```

Вызов `Check\demo()`. Используется непустой структурный шаблон с именованной ветвью auditable. Совершенно пустая Structure не различала бы наличие метки.

[Отдельный листинг](examples/lmx/078_marker_interface.lm3)

## Java

```java
class Example {
    interface Auditable {}
    static class Marked implements Auditable {}
    static class Unmarked { int value = 7; }
    static int accepts(Object item) { return item instanceof Auditable ? 1 : 0; }
    static int demo() { return accepts(new Marked()) * 10 + accepts(new Unmarked()); }
}
```

Вызов `Example.demo()`.

[Отдельный листинг](examples/java/078_marker_interface.java)

## Python

```python
class Auditable:
    pass

class Marked(Auditable):
    pass

class Unmarked:
    value = 7

def accepts(item):
    return int(isinstance(item, Auditable))

def demo():
    return accepts(Marked()) * 10 + accepts(Unmarked())
```

Вызов `demo()`.

[Отдельный листинг](examples/python/078_marker_interface.py)

## Сопоставление

Java и Python проверяют номинальную принадлежность. LMX проверяет явно требуемую структуру; такую ветвь может построить другой автор. Положительный сценарий совпадает, сила номинальной гарантии различается.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 180 | 13 |
| Java | 238 | 7 |
| Python | 177 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Oracle — java.io.Serializable](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/io/Serializable.html) — Реальный Java marker без собственных методов и полей.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
