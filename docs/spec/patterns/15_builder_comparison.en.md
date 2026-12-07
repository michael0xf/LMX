# 15. Builder: LMX and seven other languages

November 20, 2026. Updated November 21, 2026. Series continuation: patterns 10–18.

## Task

Two steps set width and height; finish produces an independent rectangle. The first 3×4 product is retained while the same builder constructs the second 5×2 product. Their areas sum to 22.

**External LMX invocation:** `Rectangle\demo()`. **Expected result: 22.**

One product kind, two steps, builder reuse, and independent results. A separate Director and a family of different representations are outside the example. Dimensions are ordinary ints; no language adds geometric constraint validation.

## LMX architecture

Python separates Rectangle from Builder, which stores a workpiece and returns a copy. In LMX, Rectangle is the workpiece, and the builder operations are nested beside area and demo. builder has its own DATA for value and the Rectangle result; node\width and node\height select the workpiece's lexical fields. finish obtains the copied field stream of the already written graph through `merge(@Rectangle, ())` and returns one Structure, explicitly grouped as `(merge(@Rectangle, ()))`. [Field streams and grouping][S]

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 355 | 569 | 24 | 1.00× |
| Python | 499 | 680 | 32 | 1.41× |
| Java | 574 | 922 | 39 | 1.62× |
| C++ | 436 | 617 | 34 | 1.23× |
| C# | 581 | 925 | 40 | 1.64× |
| TypeScript | 514 | 704 | 35 | 1.45× |
| Go | 543 | 685 | 36 | 1.53× |
| Rust | 565 | 767 | 41 | 1.59× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## 1. LMX

```lmx
Rectangle:
    int: width 0
    int: height 0
    return: int
    area:
        return: width * height
    builder:
        int: value
        return: Rectangle
        set_width:
            node\width := value
        set_height:
            node\height := value
        finish:
            return: (merge(@Rectangle, ()))
    ---
    demo:
        builder\set_width(3)
        builder\set_height(4)
        @: first builder\finish()
        builder\set_width(5)
        builder\set_height(2)
        @: second builder\finish()
        return: first\area() + second\area()
```
External invocation: `Rectangle\demo()`. It is excluded from the measurement.

After the first two steps, first has dimensions 3 and 4. Changing the workpiece to 5 and 2 does not change first: finish creates a separate graph. second has an area of 10 and first an area of 12. Every demo sets both dimensions before the first finish, so a repeated run also returns 22.

## 2. Python

```python
from copy import copy

class Rectangle:
    def __init__(self):
        self.width = 0
        self.height = 0

    def area(self):
        return self.width * self.height

class Builder:
    def __init__(self):
        self.product = Rectangle()

    def set_width(self, value):
        self.product.width = value

    def set_height(self, value):
        self.product.height = value

    def finish(self):
        return copy(self.product)

def demo():
    builder = Builder()
    builder.set_width(3)
    builder.set_height(4)
    first = builder.finish()
    builder.set_width(5)
    builder.set_height(2)
    second = builder.finish()
    return first.area() + second.area()
```
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

```java
class Example {
    static class Rectangle {
        int width, height;

        int area() {
            return width * height;
        }
    }

    static class Builder {
        Rectangle product = new Rectangle();

        void setWidth(int value) {
            product.width = value;
        }

        void setHeight(int value) {
            product.height = value;
        }

        Rectangle finish() {
            Rectangle result = new Rectangle();
            result.width = product.width;
            result.height = product.height;
            return result;
        }
    }

    public static int demo() {
        Builder builder = new Builder();
        builder.setWidth(3);
        builder.setHeight(4);
        Rectangle first = builder.finish();
        builder.setWidth(5);
        builder.setHeight(2);
        Rectangle second = builder.finish();
        return first.area() + second.area();
    }
}
```
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

```cpp
struct Rectangle {
    int width = 0, height = 0;

    int area() const {
        return width * height;
    }
};

struct Builder {
    Rectangle product;

    void set_width(int value) {
        product.width = value;
    }

    void set_height(int value) {
        product.height = value;
    }

    Rectangle finish() const {
        return product;
    }
};

int demo() {
    Builder builder;
    builder.set_width(3);
    builder.set_height(4);
    auto first = builder.finish();
    builder.set_width(5);
    builder.set_height(2);
    auto second = builder.finish();
    return first.area() + second.area();
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

```csharp
static class Example {
    sealed class Rectangle {
        public int Width, Height;

        public int Area() {
            return Width * Height;
        }

        public Rectangle Copy() {
            return (Rectangle)MemberwiseClone();
        }
    }

    sealed class Builder {
        readonly Rectangle product = new Rectangle();

        public void SetWidth(int value) {
            product.Width = value;
        }

        public void SetHeight(int value) {
            product.Height = value;
        }

        public Rectangle Finish() {
            return product.Copy();
        }
    }

    public static int Demo() {
        var builder = new Builder();
        builder.SetWidth(3);
        builder.SetHeight(4);
        var first = builder.Finish();
        builder.SetWidth(5);
        builder.SetHeight(2);
        var second = builder.Finish();
        return first.Area() + second.Area();
    }
}
```
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

```typescript
class Rectangle {
    width = 0;
    height = 0;

    area(): number {
        return this.width * this.height;
    }
}

class Builder {
    product = new Rectangle();

    setWidth(value: number): void {
        this.product.width = value;
    }

    setHeight(value: number): void {
        this.product.height = value;
    }

    finish(): Rectangle {
        return Object.assign(new Rectangle(), this.product);
    }
}

function demo(): number {
    const builder = new Builder();
    builder.setWidth(3);
    builder.setHeight(4);
    const first = builder.finish();
    builder.setWidth(5);
    builder.setHeight(2);
    const second = builder.finish();
    return first.area() + second.area();
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

```go
package main

type Rectangle struct {
    width, height int
}

func (rectangle Rectangle) area() int {
    return rectangle.width * rectangle.height
}

type Builder struct {
    product Rectangle
}

func (builder *Builder) setWidth(value int) {
    builder.product.width = value
}

func (builder *Builder) setHeight(value int) {
    builder.product.height = value
}

func (builder Builder) finish() Rectangle {
    return builder.product
}

func demo() int {
    builder := Builder{}
    builder.setWidth(3)
    builder.setHeight(4)
    first := builder.finish()
    builder.setWidth(5)
    builder.setHeight(2)
    second := builder.finish()
    return first.area() + second.area()
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

```rust
#[derive(Clone, Default)]
struct Rectangle {
    width: i32,
    height: i32,
}

impl Rectangle {
    fn area(&self) -> i32 {
        self.width * self.height
    }
}

#[derive(Default)]
struct Builder {
    product: Rectangle,
}

impl Builder {
    fn set_width(&mut self, value: i32) {
        self.product.width = value;
    }

    fn set_height(&mut self, value: i32) {
        self.product.height = value;
    }

    fn finish(&self) -> Rectangle {
        self.product.clone()
    }
}

pub fn demo() -> i32 {
    let mut builder = Builder::default();
    builder.set_width(3);
    builder.set_height(4);
    let first = builder.finish();
    builder.set_width(5);
    builder.set_height(2);
    let second = builder.finish();
    first.area() + second.area()
}
```
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Builder](https://refactoring.guru/design-patterns/builder)
- [Refactoring.Guru — Builder in Python](https://refactoring.guru/design-patterns/builder/python/example)


[S]: ../LMX_semantics.en.md#merge-two-forms
