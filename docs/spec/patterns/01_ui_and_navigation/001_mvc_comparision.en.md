# 001. MVC (Model-View-Controller)

The model holds state; the controller processes an action; the view reads the model.

## Shared scenario

Increment the counter from 5 to 6 and obtain its value through a separate view.

**Expected observation:** 6; the controller does not write the display field.

**Comparison scope:** The scenario's core. It demonstrates separation of roles and reading on demand. Observer subscriptions, DOM, rendering, and multi-user isolation are not implemented.

## LMX

```lmx
Model:
    int: count 5
    increment:
        node\count += 1

View:
    @: model @Model
    return: int
    render:
        return: model\count

Controller:
    @: model @Model
    click:
        model\increment()

Demo:
    return: int
    run:
        Model\count := 5
        Controller\click()
        return: View\render()
```

Call Demo\run(). The model state changes through explicit node\count. Model, View, and Controller belong to one sequential Message.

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

External call demo(); DOM and an HTTP server are outside the core.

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

External call Example.Demo(); a graphical toolkit and web host are outside the core.

[Separate listing](examples/csharp/001_mvc.cs)

## LMX walkthrough

Call Demo\run(). The model state changes through explicit node\count. Model, View, and Controller belong to one sequential Message.

## Comparison

All three versions retain the three roles. LMX holds model references in DATA; the comparison languages hold them in instance fields.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 210 | 19 |
| TypeScript | 302 | 14 |
| C# | 422 | 21 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

The model owns state, the controller handles input, and the view reads the model.

**Scenario.** Increment a counter from 5 to 6 and read it through a separate view.

**Expected observation.** 6; the controller never writes a displayed-value field.

**LMX.** Call Demo\run(). Explicit node\count changes model state. Model, View, and Controller belong to one serial Message.

**Comparison.** All variants preserve the three roles. LMX stores model references in DATA; the controls use instance fields.

**Scope and limitations.** This shows role separation and pull rendering. Observer subscription, DOM rendering, and multi-user isolation are outside the example.

### Dependencies and execution boundaries

- **LMX:** Call Demo\run(). Explicit node\count changes model state. Model, View, and Controller belong to one serial Message.
- **TypeScript:** Call demo(); the DOM and HTTP server are outside the core.
- **C#:** Call Example.Demo(); a GUI toolkit and web host are outside the core.

## Sources

- [Martin Fowler — GUI Architectures](https://martinfowler.com/eaaDev/uiArchs.html) — The MVC section and view separation.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
