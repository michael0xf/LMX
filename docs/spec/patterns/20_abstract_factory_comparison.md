# 20. Abstract Factory: LMX и семь других языков

Абстрактная фабрика создаёт семейство объектов, рассчитанных на совместную работу.

## Как получается результат

Для одной темы нужны кнопка и рамка. Фабрика `Light` даёт им значения 1 и 10, а `Dark` — 2 и 20. Метод `render` передаёт кнопку рамке той же темы. Получаем 11 и 22.

Вызов `Client\demo()` возвращает **33**.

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

`derive` создаёт объект по образцу и заменяет указанные поля. Эту же операцию можно записать как `(merge(base overlay))`. Скобки собирают полученные поля в один объект.

### Как устроен `derive`

Ниже приведён фрагмент [библиотеки](LMX_Fn_Receivers/src/structures.lmx). В таблице учитывается только вызов из основного примера.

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

Вызов `demo()`.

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

Вызов `Example.demo()`.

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

Вызов `demo()`.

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

Вызов `Example.Demo()`.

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

Вызов `demo()`.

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

Вызов `demo()`.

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

Вызов `demo()`.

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

## Что показывает пример

Один выбор фабрики определил сразу оба элемента. Так клиент сохраняет согласованность темы при смене оформления.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 433 | 631 | 32 | 1.00× |
| Python | 468 | 652 | 35 | 1.08× |
| Java | 591 | 859 | 34 | 1.36× |
| C++ | 470 | 624 | 34 | 1.09× |
| C# | 572 | 834 | 34 | 1.32× |
| TypeScript | 636 | 818 | 36 | 1.47× |
| Go | 582 | 728 | 36 | 1.34× |
| Rust | 598 | 793 | 40 | 1.38× |

Общая таблица этой пятёрки доступна в [Excel](LMX_Comparison_19-23.xlsx) и [PDF](LMX_Comparison_19-23.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

[Как собрать поля в один объект](../LMX_semantics.ru.md#merge-two-forms)

- [Refactoring.Guru — Abstract Factory](https://refactoring.guru/design-patterns/abstract-factory)
- [Refactoring.Guru — Abstract Factory in Python](https://refactoring.guru/design-patterns/abstract-factory/python/example)
