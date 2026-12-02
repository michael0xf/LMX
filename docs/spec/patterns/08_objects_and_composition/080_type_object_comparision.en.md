# 080. Type Object

An object kind is described by ordinary data shared by its instances.

## Common scenario

Two objects reference one TypeData with damage=2. Change damage to 3; the second object sees the new value.

**Expected observation:** 23: the first read is 2 and the second is 3.

**Comparison boundary:** Scenario core. Changing the shared TypeData affects all references and requires a single Message owner or an explicit update protocol. A type-inheritance hierarchy and data editor are not implemented.

## LMX

```lmx
TypeData:
    int: damage 2

First:
    @: kind @TypeData
Second:
    @: kind @TypeData
Operations:
    @: item
    return: int
    damage:
        return: item\kind\damage
    demo:
        TypeData\damage := 2
        int: before damage(item := @First)
        TypeData\damage := 3
        return: before * 10 + damage(item := @Second)
```

Call Operations\demo(). TypeData is a user-defined domain object, not the physical type code of a record or a replacement for typeof.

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

## LMX analysis

Call Operations\demo(). TypeData is a user-defined domain object, not the physical type code of a record or a replacement for typeof.

## Comparison

Shared properties become data in all three languages. LMX's ability to read and compose the graph is useful for loading such descriptions, but this example does not require a loader.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 229 | 16 |
| Java | 283 | 11 |
| Python | 265 | 14 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

An object’s kind is described by ordinary data shared by instances.

**Scenario.** Two objects reference one TypeData with damage=2. Change damage to 3; the second object sees the new value.

**Expected observation.** 23: the first read is 2 and the second is 3.

**LMX.** Call Operations\demo(). TypeData is a domain object, not a physical record type code or replacement for typeof.

**Comparison.** Shared properties become data in all three languages. LMX graph inspection/composition can help load such descriptions, but this example needs no loader.

**Scope and limitations.** Changing shared TypeData affects all references and needs one owning Message or an explicit update protocol. Type inheritance and data editors are not implemented.

### Dependencies and execution boundaries

- **LMX:** Call Operations\demo(). TypeData is a domain object, not a physical record type code or replacement for typeof.
- **Java:** Call Example.demo(); main and printing are excluded.
- **Python:** Call demo(); all shown classes and functions are counted.

## Sources

- [Java Design Patterns — Type Object implementation](https://java-design-patterns.com/patterns/type-object/) — The original demonstration of a kind as a data object and references to it.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
