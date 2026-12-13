# 12. Composite: LMX and seven other languages

Composite lets a caller treat an individual item and a group of items alike.

## How the example works

A `Leaf` returns its number. A `Pair` calls `total` on both children and adds their answers. The inner pair contributes 3 + 5 and the outer pair adds 2.

The call `Pair\demo()` returns **10**.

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

`derive` creates an object from a model and replaces the specified fields. You can also write this operation as `(merge(base overlay))`. The parentheses collect the resulting fields into one object.

## 2. Python

Call `demo()`.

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

Call `Example.demo()`.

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

Call `demo()`.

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

Call `Example.Demo()`.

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

Call `demo()`.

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

Call `demo()`.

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

Call `demo()`.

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

## What the example shows

One call to `total` at the root covers the entire tree. Each node only needs to know its immediate children.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 311 | 512 | 21 | 1.00× |
| Python | 295 | 430 | 22 | 0.95× |
| Java | 480 | 756 | 33 | 1.54× |
| C++ | 453 | 592 | 24 | 1.46× |
| C# | 469 | 746 | 33 | 1.51× |
| TypeScript | 499 | 673 | 32 | 1.60× |
| Go | 312 | 426 | 28 | 1.00× |
| Rust | 379 | 530 | 29 | 1.22× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

[Collecting fields into a single object](../LMX_semantics.en.md#merge-two-forms)

- [Refactoring.Guru — Composite in Python, conceptual example](https://refactoring.guru/design-patterns/composite/python/example)
