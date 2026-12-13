# 003. MVVM (Model-View-ViewModel)

ViewModel exposes view state and notifies the binding of changes.

## Example

Enter the value 6; the displayed derived value is twice the input and updates through a subscription.

**Result** — 12; the update reaches the screen through the registered connection.

One subscriber and one derived property, without XAML/DOM, subscription cleanup, or two-way synchronization.

## LMX

```lmx
Screen:
    int:
        shown := 0
        value
    show:
        node\int\shown := value

ViewModel:
    int:
        count := 0
        value
    @: changed := @Screen\show
    set:
        node\int\count := value
        changed(value := node\int\count * 2)

Demo:
    return: int
    run:
        ViewModel\set(value := 6)
        return: Screen\int\shown
```

Call `Demo\run()`. changed is an explicitly passed connection, rather than built-in automatic observation of an arbitrary graph.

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

Call `demo()`; DOM and an HTTP server are outside the core.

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

Call `Example.Demo()`.

[Separate listing](examples/csharp/003_mvvm.cs)

## Comparison

LMX and TypeScript show one notification connection; C# uses the standard INotifyPropertyChanged. No language is credited with a full binding engine at no cost.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 222 | 19 |
| TypeScript | 268 | 16 |
| C# | 463 | 20 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft — Model-View-ViewModel](https://learn.microsoft.com/en-us/dotnet/architecture/maui/mvvm) — View/ViewModel separation and binding mechanisms.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
