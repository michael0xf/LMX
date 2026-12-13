# 20. Abstract Factory: LMX and seven other languages

Abstract Factory creates a family of objects designed to work together.

## How the example works

Each theme needs a button and a frame. `Light` gives them values 1 and 10, while `Dark` gives them 2 and 20. `render` passes the button to the frame from the same theme. The results are 11 and 22.

The call `Client\demo()` returns **33**.

## 1. LMX

<!-- counted-lmx: primary -->
```lmx
Button:
    int: value
    return: int
    render:
        return: value

Frame:
    int: value
    @: button
    return: int
    render:
        return: value + button\render()

Light:
    int: theme := 1
    return: @
    button:
        return: derive(@Button, (int: value := theme))
    frame:
        return: derive(@Frame, (int: value := theme * 10))

Dark: merge(@Light, (int: theme := 2))

Client:
    @: factory
    return: int
    render:
        @: button := factory\button()
        @: frame := factory\frame()
        return: frame\render(button := button)
    demo:
        return: render(factory := @Light) + render(factory := @Dark)
```

`derive` creates an object from a model and replaces the specified fields. You can also write this operation as `(merge(base overlay))`. The parentheses collect the resulting fields into one object.

### How `derive` works

This excerpt comes from the [library](LMX_Fn_Receivers/src/structures.lmx). The table counts only the call in the main example.

<!-- uncounted-lmx: core-implementation -->
```lmx
RxDerive:
    @: base
    @: extension
    return: @
    derive:
        return: (merge(base extension))
```

## 2. Python

Call `demo()`.

```python
class Button:
    def __init__(self, value):
        self.value = value

    def render(self):
        return self.value

class Frame:
    def __init__(self, value):
        self.value = value

    def render(self, button):
        return self.value + button.render()

class Light:
    def button(self):
        return Button(1)

    def frame(self):
        return Frame(10)

class Dark:
    def button(self):
        return Button(2)

    def frame(self):
        return Frame(20)

def render(factory):
    button = factory.button()
    frame = factory.frame()
    return frame.render(button)

def demo():
    return render(Light()) + render(Dark())
```

## 3. Java

Call `Example.demo()`.

```java
class Example {
    record Button(int value) {
        int render() { return value; }
    }

    record Frame(int value) {
        int render(Button button) { return value + button.render(); }
    }

    interface Factory {
        Button button();
        Frame frame();
    }

    static class Light implements Factory {
        public Button button() { return new Button(1); }
        public Frame frame() { return new Frame(10); }
    }

    static class Dark implements Factory {
        public Button button() { return new Button(2); }
        public Frame frame() { return new Frame(20); }
    }

    static int render(Factory factory) {
        Button button = factory.button();
        Frame frame = factory.frame();
        return frame.render(button);
    }

    static int demo() {
        return render(new Light()) + render(new Dark());
    }
}
```

## 4. C++

Call `demo()`.

```cpp
struct Button {
    int value;
    int render() const { return value; }
};

struct Frame {
    int value;
    int render(const Button& button) const { return value + button.render(); }
};

struct Factory {
    Button (*button)();
    Frame (*frame)();
};

const Factory light {
    [] { return Button{1}; },
    [] { return Frame{10}; }
};

const Factory dark {
    [] { return Button{2}; },
    [] { return Frame{20}; }
};

int render(const Factory& factory) {
    auto button = factory.button();
    auto frame = factory.frame();
    return frame.render(button);
}

int demo() {
    return render(light) + render(dark);
}
```

## 5. C#

Call `Example.Demo()`.

```csharp
static class Example {
    sealed record Button(int Value) {
        public int Render() => Value;
    }

    sealed record Frame(int Value) {
        public int Render(Button button) => Value + button.Render();
    }

    interface IFactory {
        Button Button();
        Frame Frame();
    }

    sealed class Light : IFactory {
        public Button Button() => new Button(1);
        public Frame Frame() => new Frame(10);
    }

    sealed class Dark : IFactory {
        public Button Button() => new Button(2);
        public Frame Frame() => new Frame(20);
    }

    static int Render(IFactory factory) {
        var button = factory.Button();
        var frame = factory.Frame();
        return frame.Render(button);
    }

    public static int Demo() {
        return Render(new Light()) + Render(new Dark());
    }
}
```

## 6. TypeScript

Call `demo()`.

```typescript
class Button {
    value: number;
    constructor(value: number) { this.value = value; }
    render(): number { return this.value; }
}

class Frame {
    value: number;
    constructor(value: number) { this.value = value; }
    render(button: Button): number { return this.value + button.render(); }
}

interface Factory {
    button(): Button;
    frame(): Frame;
}

class Light {
    button(): Button { return new Button(1); }
    frame(): Frame { return new Frame(10); }
}

class Dark {
    button(): Button { return new Button(2); }
    frame(): Frame { return new Frame(20); }
}

function render(factory: Factory): number {
    const button = factory.button();
    const frame = factory.frame();
    return frame.render(button);
}

function demo(): number {
    return render(new Light()) + render(new Dark());
}
```

## 7. Go

Call `demo()`.

```go
package main

type Button struct { value int }

func (button Button) render() int { return button.value }

type Frame struct { value int }

func (frame Frame) render(button Button) int {
    return frame.value + button.render()
}

type Factory interface {
    button() Button
    frame() Frame
}

type Light struct{}

func (Light) button() Button { return Button{1} }
func (Light) frame() Frame { return Frame{10} }

type Dark struct{}

func (Dark) button() Button { return Button{2} }
func (Dark) frame() Frame { return Frame{20} }

func render(factory Factory) int {
    button := factory.button()
    frame := factory.frame()
    return frame.render(button)
}

func demo() int {
    return render(Light{}) + render(Dark{})
}
```

## 8. Rust

Call `demo()`.

```rust
struct Button { value: i32 }

impl Button {
    fn render(&self) -> i32 { self.value }
}

struct Frame { value: i32 }

impl Frame {
    fn render(&self, button: &Button) -> i32 { self.value + button.render() }
}

trait Factory {
    fn button(&self) -> Button;
    fn frame(&self) -> Frame;
}

struct Light;

impl Factory for Light {
    fn button(&self) -> Button { Button { value: 1 } }
    fn frame(&self) -> Frame { Frame { value: 10 } }
}

struct Dark;

impl Factory for Dark {
    fn button(&self) -> Button { Button { value: 2 } }
    fn frame(&self) -> Frame { Frame { value: 20 } }
}

fn render(factory: &dyn Factory) -> i32 {
    let button = factory.button();
    let frame = factory.frame();
    frame.render(&button)
}

pub fn demo() -> i32 {
    render(&Light) + render(&Dark)
}
```

## What the example shows

One choice of factory determines both elements. That keeps the theme consistent when the client switches the appearance.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 428 | 626 | 32 | 1.00× |
| Python | 468 | 652 | 35 | 1.09× |
| Java | 591 | 859 | 34 | 1.38× |
| C++ | 470 | 624 | 34 | 1.10× |
| C# | 572 | 834 | 34 | 1.34× |
| TypeScript | 636 | 818 | 36 | 1.49× |
| Go | 582 | 728 | 36 | 1.36× |
| Rust | 598 | 793 | 40 | 1.40× |

The combined table for these five patterns is available in [Excel](LMX_Comparison_19-23.xlsx) and [PDF](LMX_Comparison_19-23.pdf).

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

[Collecting fields into a single object](../LMX_semantics.en.md#merge-two-forms)

- [Refactoring.Guru — Abstract Factory](https://refactoring.guru/design-patterns/abstract-factory)
- [Refactoring.Guru — Abstract Factory in Python](https://refactoring.guru/design-patterns/abstract-factory/python/example)
