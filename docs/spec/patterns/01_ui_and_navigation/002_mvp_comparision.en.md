# 002. MVP (Model-View-Presenter)

A passive view receives a prepared value from the presenter.

## Shared scenario

Add 2 to the model's 5; the presenter explicitly updates the passive screen.

**Expected observation:** Model 7, screen 7, and demo returns 77.

**Comparison scope:** The scenario's core. The Passive View variant is selected. A supervising controller with the view's own binding is a different MVP variant.

## LMX

```lmx
Model:
    int: count 5

Screen:
    int: shown 0
    int: value
    show:
        node\shown := value

Presenter:
    @: model @Model
    @: view @Screen
    int: delta
    click:
        model\count += delta
        view\show(value := model\count)

Demo:
    return: int
    run:
        Model\count := 5
        Presenter\click(delta := 2)
        return: Model\count * 10 + Screen\shown
```

Call Demo\run(). Screen does not know Model; Presenter coordinates all transitions.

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

External call demo(); DOM and an HTTP server are outside the core.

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

External call Example.Demo(); a graphical toolkit and web host are outside the core.

[Separate listing](examples/csharp/002_mvp.cs)

## LMX walkthrough

Call Demo\run(). Screen does not know Model; Presenter coordinates all transitions.

## Comparison

The key difference from the MVC example is that the screen does not read the model. IView/the structural contract can be replaced with a recording test view.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 254 | 20 |
| TypeScript | 390 | 17 |
| C# | 478 | 21 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A passive view receives the final display value from its presenter.

**Scenario.** Add 2 to a model initially holding 5; the presenter explicitly updates a passive screen.

**Expected observation.** Model 7, screen 7; demo returns 77.

**LMX.** Call Demo\run(). Screen has no reference to Model; Presenter coordinates the changes.

**Comparison.** Unlike the MVC example, the screen never reads the model. Its view contract can be replaced with a recording test view.

**Scope and limitations.** This is the Passive View variant. A supervising controller with view-owned bindings is a different MVP variant.

### Dependencies and execution boundaries

- **LMX:** Call Demo\run(). Screen has no reference to Model; Presenter coordinates the changes.
- **TypeScript:** Call demo(); the DOM and HTTP server are outside the core.
- **C#:** Call Example.Demo(); a GUI toolkit and web host are outside the core.

## Sources

- [Martin Fowler — Passive View](https://martinfowler.com/eaaDev/PassiveScreen.html) — The presenter fully controls the passive view.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
