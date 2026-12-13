# 080. Type Object

Свойства вида объектов хранятся в отдельном описании. Несколько экземпляров могут ссылаться на один и тот же вид.

## Пример

Два объекта ссылаются на один TypeData с damage=2. Изменить damage на 3; второй объект увидит новое значение.

**Результат** — 23: первое чтение 2, второе 3.

Изменение общего TypeData влияет на все ссылки и требует одного владельца Message либо явного протокола обновления. Иерархия наследования типов и редактор данных не реализованы.

## LMX

```lmx
TypeData:
    int: damage := 2

First:
    @: kind := @TypeData
Second:
    @: kind := @TypeData
Operations:
    @: item
    return: int
    damage:
        return: item\@\kind\int\damage
    demo:
        TypeData\int\damage := 2
        int: before := damage(item := @First)
        TypeData\int\damage := 3
        return: before * 10 + damage(item := @Second)
```

Вызов `Operations\demo()`. TypeData — пользовательский доменный объект, не физический type code записи и не замена type.

[Отдельный листинг](examples/lmx/080_type_object.lm3)

## Java

```java
class Example {
    static class TypeData { int damage = 2; }
    record Item(TypeData kind) {}
    static int damage(Item item) { return item.kind().damage; }
    static int demo() {
        TypeData kind = new TypeData();
        Item first = new Item(kind), second = new Item(kind);
        int before = damage(first); kind.damage = 3;
        return before * 10 + damage(second);
    }
}
```

Вызов `Example.demo()`.

[Отдельный листинг](examples/java/080_type_object.java)

## Python

```python
class TypeData:
    def __init__(self, damage):
        self.damage = damage

class Item:
    def __init__(self, kind):
        self.kind = kind

def damage(item):
    return item.kind.damage

def demo():
    kind = TypeData(2)
    first, second = Item(kind), Item(kind)
    before = damage(first)
    kind.damage = 3
    return before * 10 + damage(second)
```

Вызов `demo()`.

[Отдельный листинг](examples/python/080_type_object.py)

## Сопоставление

Общие свойства становятся данными во всех трёх языках. Возможность LMX читать/компоновать граф удобна для загрузки таких описаний, но в этом примере loader не требуется.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 251 | 16 |
| Java | 283 | 11 |
| Python | 265 | 14 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Java Design Patterns — Type Object implementation](https://java-design-patterns.com/patterns/type-object/) — Исходная демонстрация вида как объекта данных и ссылок на него.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
