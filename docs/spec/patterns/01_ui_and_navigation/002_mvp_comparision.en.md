# 002. MVP (Model-View-Presenter)

A passive view receives a prepared value from the presenter.

## Example

Add 2 to the model's 5; the presenter explicitly updates the passive screen.

**Result** — Model 7, screen 7, and demo returns 77.

The Passive View variant is selected. A supervising controller with the view's own binding is a different MVP variant.

## LMX

```lmx
Model:
    int: count := 5

Screen:
    int:
        shown := 0
        value
    show:
        node\int\shown := value

Presenter:
    @: model := @Model, view := @Screen
    int: delta
    click:
        model\int\count += delta
        view\show(value := model\int\count)

Demo:
    return: int
    run:
        Model\int\count := 5
        Presenter\click(delta := 2)
        return: Model\int\count * 10 + Screen\int\shown
```

Call `Demo\run()`. Screen does not know Model; Presenter coordinates all transitions.

[Separate listing](examples/lmx/002_mvp.lm3)

## TypeScript

```typescript
interface View { show(value: number): void; }
class Screen implements View {
    shown = 0;
    show(value: number) { this.shown = value; }
}
class Presenter {
    constructor(private model: {count: number}, private view: View) {}
    click(delta: number) {
        this.model.count += delta;
        this.view.show(this.model.count);
    }
}
function demo() {
    const model = {count: 5}, screen = new Screen();
    new Presenter(model, screen).click(2);
    return model.count * 10 + screen.shown;
}
```

Call `demo()`; DOM and an HTTP server are outside the core.

[Separate listing](examples/typescript/002_mvp.ts)

## C#

```csharp
static class Example {
    interface IView { void Show(int value); }
    sealed class Model { public int Count = 5; }
    sealed class Screen : IView {
        public int Shown;
        public void Show(int value) { Shown = value; }
    }
    sealed class Presenter {
        readonly Model model; readonly IView view;
        public Presenter(Model m, IView v) { model = m; view = v; }
        public void Click(int delta) {
            model.Count += delta;
            view.Show(model.Count);
        }
    }
    public static int Demo() {
        var model = new Model(); var screen = new Screen();
        new Presenter(model, screen).Click(2);
        return model.Count * 10 + screen.Shown;
    }
}
```

Call `Example.Demo()`.

[Separate listing](examples/csharp/002_mvp.cs)

## Comparison

The key difference from the MVC example is that the screen does not read the model. IView/the structural contract can be replaced with a recording test view.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 281 | 20 |
| TypeScript | 390 | 17 |
| C# | 478 | 21 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Passive View](https://martinfowler.com/eaaDev/PassiveScreen.html) — The presenter fully controls the passive view.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
