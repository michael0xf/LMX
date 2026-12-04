# 20. Abstract Factory: LMX and seven other languages

November 20, 2026. Updated November 21, 2026. Series continuation: patterns 19–23.

## Task

Light creates a Button with value 1 and a Frame with value 10; Dark creates Button(2) and Frame(20). The consumer calls both factory methods and passes the button to the frame. Frame.render(button) adds its own value to button.render(). The two families produce 11 and 22; demo returns 33.

**External LMX invocation:** `Client\demo()`. **Expected result: 33.**

Two configuration families and two product kinds; family compatibility is ensured by the selected factory and the consumer's sequence of actions. Products share a format and differ in configuration: separate LightButton/DarkButton subclasses are unnecessary for this scenario. No language here prevents manually mixing products from the two families. This is not a comparison of GUI libraries or automatic proof of compatibility. C++ expresses the factory interface through two function pointers, preserving the same runtime family selection.

## LMX architecture

Light defines the factory methods once and stores theme=1. Dark copies the fields and methods through merge, changing only theme to 2. button()/frame() compute theme and theme*10; the copy retains the correct lexical owner. Both families, independent products, and explicit passing of button to Frame remain part of the contract.

Button and Frame have different roles and separate DATA. Light and Dark are ordinary structures with two factory methods; each method combines the model and configuration through `merge` and explicitly groups the stream into one returned product. The factory's current DATA is not among the `merge` sources. [Field streams and grouping][S] Client knows only button(), frame(), and render(): its algorithm contains no concrete family name. In frame\render(), the button field without an initializer obtains a reference from the caller's local context; the frame's prepared value is retained. demo passes the factory itself using an explicit `@Light` or `@Dark` pointer, preserving it as one argument. Python expresses the same roles through small classes without an unnecessary base-class hierarchy.

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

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
    int: theme 1
    return: @
    button:
        return: derive(@Button; (int: value theme))
    frame:
        return: derive(@Frame; (int: value theme * 10))

Dark: merge(@Light; (int: theme 2))

Client:
    @: factory
    return: int
    render:
        @: button factory\button()
        @: frame factory\frame()
        return: frame\render(button := button)
    demo:
        return: render(factory := @Light) + render(factory := @Dark)
```
External invocation: `Client\demo()`. It is excluded from the measurement.

Client\render(factory := @Light) obtains button 1 and frame 10, then Frame.render calls Button.render and returns 11. The same Client\render(factory := @Dark) obtains 2 and 20 and returns 22. The family is selected by one factory argument, and both products are created through it. Repeated factory-method calls create separate products.

### Direct receiver in the current core

`derive(base; overlay)` performs the same general composition as the previous grouped merge. All Button/Frame fields, both families, the retained button reference, and both render methods remain in the program. This is LMX's architectural expression of the operation; the receiver contains no additional application logic. Constructors and ordinary fields in the comparison languages perform comparable object creation/initialization. No core import is required.

[The full RxDerive definition](LMX_Fn_Receivers/src/structures.lmx) contains an ordinary merge and is shown here to make the boundary verifiable. Its text is excluded from the client size, as is the code of other languages' runtime/constructor mechanisms.

<!-- uncounted-lmx: core-implementation -->
```lmx
RxDerive:
    @: base
    @: extension
    return: @
    derive:
        return: (merge(base; extension))
```
### A small variation without repeating the listing

The two shared `derive(model; overlay)` calls can be written as `(merge(model; overlay))`. This is the same composition, so a full duplicate listing is omitted.


## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Abstract Factory](https://refactoring.guru/design-patterns/abstract-factory)
- [Refactoring.Guru — Abstract Factory in Python](https://refactoring.guru/design-patterns/abstract-factory/python/example)


[S]: ../LMX_semantics.en.md#merge-two-forms
