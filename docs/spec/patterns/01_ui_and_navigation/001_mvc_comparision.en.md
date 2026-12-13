# 001. MVC (Model-View-Controller)

The model holds state; the controller processes an action; the view reads the model.

## Example

Increment the counter from 5 to 6 and obtain its value through a separate view.

**Result** — 6; the controller does not write the display field.

It demonstrates separation of roles and reading on demand. Observer subscriptions, DOM, rendering, and multi-user isolation are not implemented.

## LMX

```lmx
Model:
    int: count := 5
    increment:
        node\int\count += 1

View:
    @: model := @Model
    return: int
    render:
        return: model\int\count

Controller:
    @: model := @Model
    click:
        model\increment()

Demo:
    return: int
    run:
        Model\int\count := 5
        Controller\click()
        return: View\render()
```

Call `Demo\run()`. The model state changes through explicit node\count. Model, View, and Controller belong to one sequential Message.

[Separate listing](examples/lmx/001_mvc.lm3)

## TypeScript

```typescript
class Model { count = 5; increment() { this.count++; } }
class View {
    constructor(private model: Model) {}
    render() { return this.model.count; }
}
class Controller {
    constructor(private model: Model) {}
    click() { this.model.increment(); }
}
function demo() {
    const model = new Model();
    new Controller(model).click();
    return new View(model).render();
}
```

Call `demo()`; DOM and an HTTP server are outside the core.

[Separate listing](examples/typescript/001_mvc.ts)

## C#

```csharp
static class Example {
    sealed class Model {
        public int Count = 5;
        public void Increment() { Count++; }
    }
    sealed class View {
        readonly Model model;
        public View(Model model) { this.model = model; }
        public int Render() => model.Count;
    }
    sealed class Controller {
        readonly Model model;
        public Controller(Model model) { this.model = model; }
        public void Click() { model.Increment(); }
    }
    public static int Demo() {
        var model = new Model();
        new Controller(model).Click();
        return new View(model).Render();
    }
}
```

Call `Example.Demo()`.

[Separate listing](examples/csharp/001_mvc.cs)

## Comparison

All three versions retain the three roles. LMX holds model references in DATA; the comparison languages hold them in instance fields.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 228 | 19 |
| TypeScript | 302 | 14 |
| C# | 422 | 21 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — GUI Architectures](https://martinfowler.com/eaaDev/uiArchs.html) — The MVC section and view separation.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
