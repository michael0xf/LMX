# 036. Page Controller

У каждой страницы есть свой контроллер. Он собирает данные, необходимые для ответа именно этой страницы.

## Пример

Обработчик страницы заказа принимает quantity=3 и строит значение subtotal=30.

**Результат** — 30; другая страница не участвует в вычислении.

Показана логика страницы после декодирования запроса. Пример не реализует template engine, сессии или полноценную HTTP-библиотеку.

## LMX

```lmx
OrderPage:
    int: quantity
    return: int
    handle:
        if: quantity < 1
            return: 0
        return: quantity * 10
    demo:
        return: handle(3)
```

Вызов `OrderPage\demo()`. В HTTP-профиле явная маршрутная Table связывает /orders/show с этим принимающим методом; host и HTML-представление не включены.

[Отдельный листинг](examples/lmx/036_page_controller.lm3)

## TypeScript

```typescript
class OrderPage {
    handle(quantity: number) {
        if (quantity < 1) return 0;
        return quantity * 10;
    }
}
function demo() { return new OrderPage().handle(3); }
```

Вызов `demo()`.

[Отдельный листинг](examples/typescript/036_page_controller.ts)

## C#

```csharp
static class Example {
    sealed class OrderPage {
        public int Handle(int quantity) {
            if (quantity < 1) return 0;
            return quantity * 10;
        }
    }
    public static int Demo() => new OrderPage().Handle(3);
}
```

Вызов `Example.Demo()`.

[Отдельный листинг](examples/csharp/036_page_controller.cs)

## Сопоставление

Page Controller отличается от Front Controller принадлежностью одному экрану/действию. Общий web-router может существовать перед ним; эти паттерны совместимы.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 99 | 9 |
| TypeScript | 128 | 7 |
| C# | 160 | 9 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Page Controller](https://martinfowler.com/eaaCatalog/pageController.html) — Обработчик одной страницы или действия.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
