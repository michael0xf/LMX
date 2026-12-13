# 037. Application Controller

Контроллер приложения определяет, какой экран или действие следует за предыдущим шагом пользователя.

## Пример

На экране 1 успешная проверка переводит на экран 2; отказ оставляет экран 1.

**Результат** — 2 после успешного перехода; (screen=1, valid=0) возвращает 1.

Два экрана и одно событие. История, восстановление сессии, back navigation и маршрутизация транспортных запросов добавляются отдельно.

## LMX

```lmx
Navigation:
    int:
        screen := 1
        valid
    return: int
    submit:
        if: node\int\screen = 1 && valid != 0
            node\int\screen := 2
        return: node\int\screen
    demo:
        node\int\screen := 1
        return: submit(valid := 1)
```

Вызов `Navigation\demo()`. node\screen хранит состояние конкретного владельца навигации; в многопользовательском сервисе это отдельный session Message, не глобальная переменная.

[Отдельный листинг](examples/lmx/037_application_controller.lm3)

## TypeScript

```typescript
class Navigation {
    private screen = 1;
    submit(valid: boolean) {
        if (this.screen === 1 && valid) this.screen = 2;
        return this.screen;
    }
}
function demo() { return new Navigation().submit(true); }
```

Вызов `demo()`.

[Отдельный листинг](examples/typescript/037_application_controller.ts)

## C#

```csharp
static class Example {
    sealed class Navigation {
        int screen = 1;
        public int Submit(bool valid) {
            if (screen == 1 && valid) screen = 2;
            return screen;
        }
    }
    public static int Demo() => new Navigation().Submit(true);
}
```

Вызов `Example.Demo()`.

[Отдельный листинг](examples/csharp/037_application_controller.cs)

## Сопоставление

Смысл паттерна — концентрация правил перехода. Автоматический переход от изменения любого поля модели во всех трёх вариантах отсутствует.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 162 | 12 |
| TypeScript | 165 | 8 |
| C# | 177 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Application Controller](https://martinfowler.com/eaaCatalog/applicationController.html) — Централизация навигации и потока приложения.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
