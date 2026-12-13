# 15. Builder: LMX and seven other languages

Builder lets a caller specify the properties of an object in stages.

## How the example works

Set the width to 3 and height to 4. `finish` produces a rectangle of area 12. Use the same builder to create a second rectangle with sides 5 and 2. Its area is 10.

The call `Rectangle\demo()` returns **22**.

## 1. LMX

```lmx
Rectangle:
    int:
        width := 0
        height := 0
    return: int
    area:
        return: width * height
    builder:
        int: value
        return: Rectangle
        set_width:
            Rectangle\int\width := value
        set_height:
            Rectangle\int\height := value
        finish:
            return: (merge(@Rectangle, ()))
    ---
    demo:
        builder\set_width(3)
        builder\set_height(4)
        @: first := builder\finish()
        builder\set_width(5)
        builder\set_height(2)
        @: second := builder\finish()
        return: first\area() + second\area()
```

## 2. Python

Call `demo()`.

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

## 3. Java

Call `Example.demo()`.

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

## 4. C++

Call `demo()`.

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

## 5. C#

Call `Example.Demo()`.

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

## 6. TypeScript

Call `demo()`.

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

## 7. Go

Call `demo()`.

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

## 8. Rust

Call `demo()`.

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

## What the example shows

The combined area is still 22. Each call to `finish` creates an independent result, so reconfiguring the builder leaves the earlier rectangle intact.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 382 | 612 | 25 | 1.00× |
| Python | 499 | 680 | 32 | 1.31× |
| Java | 574 | 922 | 39 | 1.50× |
| C++ | 436 | 617 | 34 | 1.14× |
| C# | 581 | 925 | 40 | 1.52× |
| TypeScript | 514 | 704 | 35 | 1.35× |
| Go | 543 | 685 | 36 | 1.42× |
| Rust | 565 | 767 | 41 | 1.48× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

[Collecting fields into a single object](../LMX_semantics.en.md#merge-two-forms)

- [Refactoring.Guru — Builder](https://refactoring.guru/design-patterns/builder)
- [Refactoring.Guru — Builder in Python](https://refactoring.guru/design-patterns/builder/python/example)
