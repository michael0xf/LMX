# 001. MVC (Model-View-Controller)

Пользователь нажимает кнопку. Контроллер передаёт действие модели, которая хранит данные, а представление запрашивает у неё новое значение.

## Пример

Увеличить счётчик с 5 до 6 и получить значение через отдельное представление.

**Результат** — на экране 6. Контроллер не записывает значение в поле отображения.

Показано разделение ролей и чтение по запросу. Подписка наблюдателей, DOM, отрисовка и многопользовательская изоляция не реализованы.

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

Вызов `Demo\run()`. Контроллер просит модель увеличить поле `node\count`. После этого представление читает обновлённое значение. Действия выполняются по очереди.

[Отдельный листинг](examples/lmx/001_mvc.lm3)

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

Вызов `demo()`.

[Отдельный листинг](examples/typescript/001_mvc.ts)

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

Вызов `Example.Demo()`.

[Отдельный листинг](examples/csharp/001_mvc.cs)

## Сопоставление

Заметьте, кто обновляет экран. Контроллеру достаточно изменить модель, а представление само запросит новое значение. В LMX ссылка на модель хранится в данных метода (`DATA`), в TypeScript и C# — в поле объекта.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 228 | 19 |
| TypeScript | 302 | 14 |
| C# | 422 | 21 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — GUI Architectures](https://martinfowler.com/eaaDev/uiArchs.html) — Раздел MVC и отделение представления.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
