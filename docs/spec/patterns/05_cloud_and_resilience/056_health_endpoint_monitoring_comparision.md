# 056. Health Endpoint Monitoring

Отдельный запрос о состоянии службы позволяет понять, готова ли она обслуживать клиентов.

## Пример

Процесс отвечает, но обязательная БД недоступна. Затем БД восстанавливается.

**Результат** — liveness=200 всегда при достижении handler; readiness меняется с 503 на 200.

Если owner заблокирован и handler недостижим, liveness не возвращает 200: внешний deadline обнаружит отказ. Необязательные зависимости не следует включать в readiness без причины.

## LMX

```lmx
HealthMessage:
    @: database
    return: int
    live:
        return: 200
    ready:
        if: database\probe() = 1
            return: 200
        return: 503
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

database.probe():int возвращает 1/0 и имеет ограниченный deadline у провайдера. HTTP route Table связывает /live и /ready с этими методами, а scalar result отображает в HTTP status. Проверяющий монитор — внешний потребитель.

[Отдельный листинг](examples/lmx/056_health_endpoint_monitoring.lm3)

## Go

```go
func Live() int { return 200 }
func Ready(probe func() bool) int {
    if probe() { return 200 }
    return 503
}
```

[Отдельный листинг](examples/go/056_health_endpoint_monitoring.go)

## C#

```csharp
static int Live() => 200;
static int Ready(System.Func<bool> probe) => probe() ? 200 : 503;
```

[Отдельный листинг](examples/csharp/056_health_endpoint_monitoring.cs)

## Сопоставление

LMX HTTP-профиль уже отделяет admission и семантический ответ, поэтому readiness берётся из результата handler. Один факт принятия письма не делает сервис готовым.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 96 | 9 |
| Go | 84 | 5 |
| C# | 77 | 2 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Health Endpoint Monitoring](https://learn.microsoft.com/en-us/azure/architecture/patterns/health-endpoint-monitoring) — Раздельные проверки показывают живость процесса и готовность обслуживать запросы.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
