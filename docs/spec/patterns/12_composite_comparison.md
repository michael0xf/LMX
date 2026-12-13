# 12. Composite: LMX и семь других языков

Компоновщик позволяет одинаково обращаться с отдельным элементом и с группой элементов.

## Как получается результат

Лист `Leaf` возвращает своё число. Узел `Pair` вызывает `total` у обеих частей и складывает ответы. Внутренняя пара даёт 3 + 5, внешняя добавляет к этой сумме 2.

Вызов `Pair\demo()` возвращает **10**.

## 1. LMX

```lmx
Leaf:
    int: value
    return: int
    total:
        return: value

Pair:
    @:
        left
        right
    return: int
    total:
        return: left\total() + right\total()
    demo:
        @:
            a := derive(@Leaf, (int: value := 2))
            b := derive(@Leaf, (int: value := 3))
            c := derive(@Leaf, (int: value := 5))
            inner := derive(@Pair, (@: left := b, right := c))
            tree := derive(@Pair, (@: left := a, right := inner))
        return: tree\total()
```

`derive` создаёт объект по образцу и заменяет указанные поля. Эту же операцию можно записать как `(merge(base overlay))`. Скобки собирают полученные поля в один объект.

## 2. Python

Вызов `demo()`.

```python
class Leaf:
    def __init__(self, value):
        self.value = value

    def total(self):
        return self.value

class Pair:
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def total(self):
        return self.left.total() + self.right.total()

def demo():
    a = Leaf(2)
    b = Leaf(3)
    c = Leaf(5)
    inner = Pair(b, c)
    tree = Pair(a, inner)
    return tree.total()
```

## 3. Java

Вызов `Example.demo()`.

```java
class Example {
    interface Component {
        int total();
    }

    static class Leaf implements Component {
        final int value;

        Leaf(int value) { this.value = value; }

        public int total() { return value; }
    }

    static class Pair implements Component {
        final Component left, right;

        Pair(Component left, Component right) {
            this.left = left;
            this.right = right;
        }

        public int total() { return left.total() + right.total(); }
    }

    public static int demo() {
        Leaf a = new Leaf(2);
        Leaf b = new Leaf(3);
        Leaf c = new Leaf(5);
        Pair inner = new Pair(b, c);
        Pair tree = new Pair(a, inner);
        return tree.total();
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
struct Component {
    virtual int total() const = 0;
    virtual ~Component() = default;
};

struct Leaf : Component {
    int value;
    explicit Leaf(int value) : value(value) {}
    int total() const override { return value; }
};

struct Pair : Component {
    const Component& left;
    const Component& right;
    Pair(const Component& left, const Component& right) : left(left), right(right) {}
    int total() const override { return left.total() + right.total(); }
};

int demo() {
    Leaf a(2), b(3), c(5);
    Pair inner(b, c);
    Pair tree(a, inner);
    return tree.total();
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
static class Example {
    interface Component {
        int Total();
    }

    class Leaf : Component {
        readonly int value;

        public Leaf(int value) { this.value = value; }

        public int Total() { return value; }
    }

    class Pair : Component {
        readonly Component left, right;

        public Pair(Component left, Component right) {
            this.left = left;
            this.right = right;
        }

        public int Total() { return left.Total() + right.Total(); }
    }

    public static int Demo() {
        var a = new Leaf(2);
        var b = new Leaf(3);
        var c = new Leaf(5);
        var inner = new Pair(b, c);
        var tree = new Pair(a, inner);
        return tree.Total();
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
interface Component {
    total(): number;
}

class Leaf implements Component {
    value: number;

    constructor(value: number) { this.value = value; }

    total(): number { return this.value; }
}

class Pair implements Component {
    left: Component;
    right: Component;

    constructor(left: Component, right: Component) {
        this.left = left;
        this.right = right;
    }

    total(): number { return this.left.total() + this.right.total(); }
}

function demo(): number {
    const a = new Leaf(2);
    const b = new Leaf(3);
    const c = new Leaf(5);
    const inner = new Pair(b, c);
    const tree = new Pair(a, inner);
    return tree.total();
}
```

## 7. Go

Вызов `demo()`.

```go
package main

type Component interface {
    total() int
}

type Leaf struct {
    value int
}

func (leaf Leaf) total() int { return leaf.value }

type Pair struct {
    left, right Component
}

func (pair Pair) total() int {
    return pair.left.total() + pair.right.total()
}

func demo() int {
    a := Leaf{2}
    b := Leaf{3}
    c := Leaf{5}
    inner := Pair{b, c}
    tree := Pair{a, inner}
    return tree.total()
}
```

## 8. Rust

Вызов `demo()`.

```rust
trait Component {
    fn total(&self) -> i32;
}

struct Leaf(i32);

impl Component for Leaf {
    fn total(&self) -> i32 { self.0 }
}

struct Pair<'a> {
    left: &'a dyn Component,
    right: &'a dyn Component,
}

impl Component for Pair<'_> {
    fn total(&self) -> i32 {
        self.left.total() + self.right.total()
    }
}

pub fn demo() -> i32 {
    let a = Leaf(2);
    let b = Leaf(3);
    let c = Leaf(5);
    let inner = Pair { left: &b, right: &c };
    let tree = Pair { left: &a, right: &inner };
    tree.total()
}
```

## Что показывает пример

Один вызов `total` у корня охватывает всё дерево. Каждый узел знает только о своих непосредственных частях.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 311 | 512 | 21 | 1.00× |
| Python | 295 | 430 | 22 | 0.95× |
| Java | 480 | 756 | 33 | 1.54× |
| C++ | 453 | 592 | 24 | 1.46× |
| C# | 469 | 746 | 33 | 1.51× |
| TypeScript | 499 | 673 | 32 | 1.60× |
| Go | 312 | 426 | 28 | 1.00× |
| Rust | 379 | 530 | 29 | 1.22× |

Общая таблица серии доступна в [Excel](LMX_Comparison_10-18.xlsx) и [PDF](LMX_Comparison_10-18.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

[Как собрать поля в один объект](../LMX_semantics.ru.md#merge-two-forms)

- [Refactoring.Guru — Composite in Python, conceptual example](https://refactoring.guru/design-patterns/composite/python/example)
