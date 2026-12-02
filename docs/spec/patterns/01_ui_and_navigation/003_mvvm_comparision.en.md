# 003. MVVM (Model-View-ViewModel)

ViewModel exposes view state and notifies the binding of changes.

## Shared scenario

Enter the value 6; the displayed derived value is twice the input and updates through a subscription.

**Expected observation:** 12; the update reaches the screen through the registered connection.

**Comparison scope:** The scenario's core. One subscriber and one derived property, without XAML/DOM, subscription cleanup, or two-way synchronization.

## LMX

```lmx
Screen:
    int: shown 0
    int: value
    show:
        node\shown := value

ViewModel:
    int: count 0
    int: value
    @: changed @Screen\show
    set:
        node\count := value
        changed(value := node\count * 2)

Demo:
    return: int
    run:
        ViewModel\set(value := 6)
        return: Screen\shown
```

Call Demo\run(). changed is an explicitly passed connection, rather than built-in automatic observation of an arbitrary graph.

[Separate listing](examples/lmx/003_mvvm.lm3)

## TypeScript

```typescript
class ViewModel {
    private count = 0;
    changed: (value: number) => void = () => {};
    get doubled() { return this.count * 2; }
    set(value: number) {
        this.count = value;
        this.changed(this.doubled);
    }
}
function demo() {
    const vm = new ViewModel();
    let shown = 0;
    vm.changed = value => { shown = value; };
    vm.set(6);
    return shown;
}
```

External call demo(); DOM and an HTTP server are outside the core.

[Separate listing](examples/typescript/003_mvvm.ts)

## C#

```csharp
using System.ComponentModel;
static class Example {
    sealed class ViewModel : INotifyPropertyChanged {
        int count;
        public event PropertyChangedEventHandler? PropertyChanged;
        public int Doubled => count * 2;
        public void Set(int value) {
            count = value;
            PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(nameof(Doubled)));
        }
    }
    public static int Demo() {
        var vm = new ViewModel(); int shown = 0;
        vm.PropertyChanged += (_, e) => {
            if (e.PropertyName == nameof(ViewModel.Doubled)) shown = vm.Doubled;
        };
        vm.Set(6);
        return shown;
    }
}
```

External call Example.Demo(); a graphical toolkit and web host are outside the core.

[Separate listing](examples/csharp/003_mvvm.cs)

## LMX walkthrough

Call Demo\run(). changed is an explicitly passed connection, rather than built-in automatic observation of an arbitrary graph.

## Comparison

LMX and TypeScript show one notification connection; C# uses the standard INotifyPropertyChanged. No language is credited with a full binding engine at no cost.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 208 | 17 |
| TypeScript | 268 | 16 |
| C# | 463 | 20 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A view model exposes presentation state and notifies a binding when it changes.

**Scenario.** Set the input to 6; a subscription updates the displayed derived value to twice the input.

**Expected observation.** 12; the registered binding propagates the update to the screen.

**LMX.** Call Demo\run(). changed is an explicit binding, not automatic observation of arbitrary graph mutations.

**Comparison.** LMX and TypeScript show one explicit notification binding; C# uses INotifyPropertyChanged. No language is credited with an unimplemented binding engine.

**Scope and limitations.** One subscriber and one derived property; XAML/DOM, subscription cleanup, and two-way synchronization are excluded.

### Dependencies and execution boundaries

- **LMX:** Call Demo\run(). changed is an explicit binding, not automatic observation of arbitrary graph mutations.
- **TypeScript:** Call demo(); the DOM and HTTP server are outside the core.
- **C#:** Call Example.Demo(); a GUI toolkit and web host are outside the core.

## Sources

- [Microsoft — Model-View-ViewModel](https://learn.microsoft.com/en-us/dotnet/architecture/maui/mvvm) — View/ViewModel separation and binding mechanisms.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
