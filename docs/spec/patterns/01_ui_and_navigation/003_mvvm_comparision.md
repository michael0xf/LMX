# 003. MVVM (Model-View-ViewModel)

Модель представления хранит данные в удобном для экрана виде. Когда значение меняется, привязка данных сообщает об этом представлению.

## Пример

Ввести значение 6; отображаемое производное значение равно удвоенному вводу и обновляется через подписку.

**Результат** — 12; обновление доходит до экрана через зарегистрированную связь.

Один подписчик, одна производная характеристика, без XAML/DOM, очистки подписок и двухсторонней синхронизации.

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

Вызов `Demo\run()`. changed — явно передаваемая связь, а не встроенное автоматическое наблюдение произвольного графа.

[Отдельный листинг](examples/lmx/003_mvvm.lm3)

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

Вызов `demo()`.

[Отдельный листинг](examples/typescript/003_mvvm.ts)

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

Вызов `Example.Demo()`.

[Отдельный листинг](examples/csharp/003_mvvm.cs)

## Сопоставление

LMX и TypeScript показывают одну связь уведомления; C# использует стандартный INotifyPropertyChanged. Полный binding engine ни одному языку не приписывается бесплатно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 222 | 19 |
| TypeScript | 268 | 16 |
| C# | 463 | 20 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft — Model-View-ViewModel](https://learn.microsoft.com/en-us/dotnet/architecture/maui/mvvm) — Разделение View/ViewModel и механизмы binding.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
