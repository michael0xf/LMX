# 002. MVP (Model-View-Presenter)

В MVP за обновление экрана отвечает презентер. Он читает данные модели и передаёт представлению готовое значение.

## Пример

К модели 5 прибавить 2; презентер явно обновляет пассивный экран.

**Результат** — модель 7, экран 7, demo возвращает 77.

Выбран вариант Passive View. Супервизирующий контроллер с самостоятельным binding представления — другая разновидность MVP.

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

Вызов `Demo\run()`. Screen не знает Model; все переходы координирует Presenter.

[Отдельный листинг](examples/lmx/002_mvp.lm3)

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

Вызов `demo()`.

[Отдельный листинг](examples/typescript/002_mvp.ts)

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

Вызов `Example.Demo()`.

[Отдельный листинг](examples/csharp/002_mvp.cs)

## Сопоставление

Ключевое отличие от MVC-примера — экран не читает модель. Интерфейс IView/структурный контракт можно подменить записывающим тестовым представлением.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 281 | 20 |
| TypeScript | 390 | 17 |
| C# | 478 | 21 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Passive View](https://martinfowler.com/eaaDev/PassiveScreen.html) — Презентер полностью управляет пассивным представлением.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
