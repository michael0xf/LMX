# 12. Composite: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task

A leaf returns its own value; Pair adds the totals of its left and right children. Each child can be another Pair, so tree depth is not hardcoded into the algorithm. demo builds the tree 2 + (3 + 5), producing 10.

**External LMX invocation:** `Pair\demo()`. **Expected result: 10.**

A finite acyclic binary tree: each internal node has exactly two children, and depth is arbitrary. LMX merge copies the graph in use and redirects references; these are not shared mutable a/b/c. Other versions use references or borrows. The comparison covers construction and reading without later changes to the leaves; copying costs and tree-editing semantics are not equated.

## LMX architecture

The Leaf and Pair structures reproduce the two roles of the Python prototype. Pair does not identify the specific child kind: it calls the same total method. `merge` combines the model with an explicitly supplied value structure and produces a field stream. The core operation `derive(base; extension)` performs the same `(merge(base; extension))` and returns the assembled instance. It requires no import; the core source is shown separately in [structures.lmx](LMX_Fn_Receivers/src/structures.lmx). The left/right fields are populated under the ordinary rules of one merge; the receiving variable does not participate in the merge. Both sources are processed as standard CODE arguments. [Field streams and grouping](../LMX_semantics.en.md#stream-or-group) A binary tree needs neither a variable-length container nor length.

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 296 | 452 | 19 | 1.00× |
| Python | 295 | 430 | 22 | 1.00× |
| Java | 480 | 756 | 33 | 1.62× |
| C++ | 453 | 592 | 24 | 1.53× |
| C# | 469 | 746 | 33 | 1.58× |
| TypeScript | 499 | 673 | 32 | 1.69× |
| Go | 312 | 426 | 28 | 1.05× |
| Rust | 379 | 530 | 29 | 1.28× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## 1. LMX

```lmx
Leaf:
    int: value
    return: int
    total:
        return: value

Pair:
    @: left
    @: right
    return: int
    total:
        return: left\total() + right\total()
    demo:
        @: a derive(@Leaf; (int: value 2))
        @: b derive(@Leaf; (int: value 3))
        @: c derive(@Leaf; (int: value 5))
        @: inner derive(@Pair; (@: left b; @: right c))
        @: tree derive(@Pair; (@: left a; @: right inner))
        return: tree\total()
```
External invocation: `Pair\demo()`. It is excluded from the measurement.

Leaves a=2, b=3, and c=5 are created; inner combines b and c, while tree combines a and inner. inner\total() returns 8, then tree\total() returns 10. Exactly the same operation applies to further nesting of Pair.

## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

The five merge results are explicitly grouped when populating reference variables. Each merge still combines exactly its two sources; the receiving variable does not become a source or model.

The other seven listings are unchanged from the uploaded archive.

## Verification

LMX was checked against the rules in docs: DATA/CODE roles, arguments, binding, lexical node, and syntactic boundaries. For copy/merge, the result stream and explicit grouping are taken into account. The expected results refer to this model.

The original revision reported execution of Python, Java, C++, and TypeScript and static inspection of C#, Go, and Rust. Their listings are unchanged; this revision claims no new runs. The LMX core was not run here.

The metrics are recalculated directly from the eight main source blocks. The external invocation and test harness are excluded.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Composite in Python, conceptual example](https://refactoring.guru/design-patterns/composite/python/example)



### A small variation without repeating the listing

`derive(base; overlay)` can be replaced with `(merge(base; overlay))` on the five node-creation lines. The remaining lines and the algorithm are identical, so a second full listing is omitted.
