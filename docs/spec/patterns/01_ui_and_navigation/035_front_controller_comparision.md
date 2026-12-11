# 035. Front Controller

Единый контроллер получает все входящие запросы и направляет каждый подходящему обработчику.

## Пример

Маршрут 1 возвращает 200 только при admission=1; иначе 403. Неизвестный маршрут даёт 404.

**Результат** — demo = 200; дополнительные проверки: (0,1) → 403, (1,9) → 404.

admitted — уже проверенное решение, а не клиентский флаг доверия. Цифры 403/404/200 не означают, что вызов сам отправил HTTP-ответ.

## LMX

```lmx
Front:
    int: admitted
    int: route
    return: int
    handle:
        if: admitted = 0
            return: 403
        if: route = 1
            return: 200
        return: 404
    demo:
        return: handle(1 1)
```

Вызов `Front\demo()`. Это принимающее ядро HTTP-профиля: провайдер декодирует application/lmx в Message, нормализует endpoint/route и выполняет admission до вызова handle. Числа — результаты выбранного тестового response-mapping.

[Отдельный листинг](examples/lmx/035_front_controller.lm3)

## TypeScript

```typescript
function handle(admitted: boolean, route: number): number {
    if (!admitted) return 403;
    if (route === 1) return 200;
    return 404;
}
function demo() { return handle(true, 1); }
```

Вызов `demo()`.

[Отдельный листинг](examples/typescript/035_front_controller.ts)

## C#

```csharp
static class Example {
    static int Handle(bool admitted, int route) {
        if (!admitted) return 403;
        if (route == 1) return 200;
        return 404;
    }
    public static int Demo() => Handle(true, 1);
}
```

Вызов `Example.Demo()`.

[Отдельный листинг](examples/csharp/035_front_controller.cs)

## Сопоставление

Общая политика применяется до выбора endpoint. Все листинги измеряют одинаковый dispatch-core, исключая HTTP host, декодирование и реальную аутентификацию.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 119 | 12 |
| TypeScript | 147 | 6 |
| C# | 153 | 8 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Front Controller](https://martinfowler.com/eaaCatalog/frontController.html) — Общая обработка всех входящих запросов.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
