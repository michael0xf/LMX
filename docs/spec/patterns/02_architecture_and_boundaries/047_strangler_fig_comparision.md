# 047. Strangler Fig

При постепенной замене приложения часть запросов направляют новой реализации. Остальные пока обслуживает прежняя.

## Пример

Маршрут 1 сначала обслуживает legacy, затем new; маршрут 2 остаётся на legacy.

**Результат** — ответы 101, 201, 102; demo возвращает сумму 404.

Реальные backend-вызовы, синхронизация данных и обратимость миграции не включены. Возвращаемые числа — fixture payload, а не HTTP status codes.

## LMX

```lmx
Backends:
    int: route
    return: int
    legacy:
        return: 100 + route
    modern:
        return: 200 + route

Router:
    int:
        migrated := 0
        route
    return: int
    handle:
        if: route = 1 && node\int\migrated != 0
            return: Backends\modern(route)
        return: Backends\legacy(route)
    demo:
        node\int\migrated := 0
        int: before := handle(route := 1)
        node\int\migrated := 1
        return: before + handle(route := 1) + handle(route := 2)
```

Вызов `Router\demo()`. В HTTP-профиле Router — владелец явной маршрутной Table; изменения принимает своим Message turn. Листинг показывает решение о маршруте после decoder/admission.

[Отдельный листинг](examples/lmx/047_strangler_fig.lm3)

## Java

```java
class Example {
    static class Router {
        boolean migrated;
        int legacy(int route) { return 100 + route; }
        int modern(int route) { return 200 + route; }
        int handle(int route) {
            return route == 1 && migrated ? modern(route) : legacy(route);
        }
    }
    static int demo() {
        Router r = new Router(); int before = r.handle(1);
        r.migrated = true;
        return before + r.handle(1) + r.handle(2);
    }
}
```

[Отдельный листинг](examples/java/047_strangler_fig.java)

## Go

```go
package main
type Router struct { Migrated bool }
func (r *Router) Handle(route int) int {
    if route == 1 && r.Migrated { return 200 + route }
    return 100 + route
}
func demo() int {
    r := &Router{}
    before := r.Handle(1)
    r.Migrated = true
    return before + r.Handle(1) + r.Handle(2)
}
```

[Отдельный листинг](examples/go/047_strangler_fig.go)

## Сопоставление

Переключение одной capability отделено от обновления всей системы. Включённый флаг не означает fallback после уже выполненных побочных эффектов нового сервиса.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 328 | 21 |
| Java | 309 | 15 |
| Go | 227 | 12 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Strangler Fig](https://martinfowler.com/bliki/StranglerFigApplication.html) — Постепенная замена частей работающей системы.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
