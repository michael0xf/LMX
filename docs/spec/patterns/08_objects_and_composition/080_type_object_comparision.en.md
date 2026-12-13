# 080. Type Object

An object kind is described by ordinary data shared by its instances.

## Example

Two objects reference one TypeData with damage=2. Change damage to 3; the second object sees the new value.

**Result** — 23: the first read is 2 and the second is 3.

Changing the shared TypeData affects all references and requires a single Message owner or an explicit update protocol. A type-inheritance hierarchy and data editor are not implemented.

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

Call `Operations\demo()`. TypeData is a user-defined domain object, not the physical type code of a record or a replacement for type.

[Standalone listing](examples/lmx/080_type_object.lm3)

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

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/080_type_object.java)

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

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/080_type_object.py)

## Comparison

Shared properties become data in all three languages. LMX's ability to read and compose the graph is useful for loading such descriptions, but this example does not require a loader.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 251 | 16 |
| Java | 283 | 11 |
| Python | 265 | 14 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Java Design Patterns — Type Object implementation](https://java-design-patterns.com/patterns/type-object/) — The original demonstration of a kind as a data object and references to it.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
