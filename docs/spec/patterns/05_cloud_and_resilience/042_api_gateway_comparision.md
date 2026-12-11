# 042. API Gateway

Общий шлюз принимает запрос клиента и выбирает службы, которые смогут на него ответить.

## Пример

Декодер входа преобразует /orders в route=1, /stock в route=2. Неизвестный путь получает 404.

**Результат** — маршруты 1 и 2 вызывают соответственно /orders/get и /stock/get; неизвестный маршрут не вызывает провайдера.

Не показаны TLS, авторизация, копирование тела и потоковая передача. Они остаются обязательствами HTTP-провайдера и admission во всех трёх реализациях.

## LMX

```lmx
GatewayMessage:
    int: route
    @: http
    return: int
    dispatch:
        if: route = 1
            return: http\post("https://orders.example" "/orders/get")
        if: route = 2
            return: http\post("https://stock.example" "/stock/get")
        return: 404
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

http.post(endpoint: string, route: string): int — поставленный HTTP-провайдер: кодирует фиксированное тело LMX как application/lmx и возвращает статус синхронного семантического ответа. Декодирование URI и explicit route Table находятся в общем профиле, а не в магическом поиске методов.

[Отдельный листинг](examples/lmx/042_api_gateway.lm3)

## Go

```go
func Route(id int, post func(string, string) int) int {
    routes := map[int][2]string{
        1: {"https://orders.example", "/orders/get"},
        2: {"https://stock.example", "/stock/get"},
    }
    target, ok := routes[id]
    if !ok { return 404 }
    return post(target[0], target[1])
}
```

[Отдельный листинг](examples/go/042_api_gateway.go)

## C#

```csharp
static int Route(int id, System.Func<string,string,int> post) {
    return id switch {
        1 => post("https://orders.example", "/orders/get"),
        2 => post("https://stock.example", "/stock/get"),
        _ => 404
    };
}
```

[Отдельный листинг](examples/csharp/042_api_gateway.cs)

## Сопоставление

У LMX уже есть HTTP-профиль и admission; прикладная таблица маршрутов всё равно нужна. Контрольные листинги используют тот же контракт транспорта.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 187 | 10 |
| Go | 227 | 9 |
| C# | 175 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Gateway Routing](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-routing) — Один HTTP endpoint выбирает явный маршрут к одному из внутренних сервисов.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
