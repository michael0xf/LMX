# 039. Retry

После временного сбоя запрос можно повторить. Для этого нужно определить, какие ошибки допускают повтор и когда пора остановиться.

**Отдельное сравнение реализации:** [097. Retry Library — Implementation](097_retry_library_implementation_comparision.md)

## Пример

Первый запрос на чтение получает код 503. Это означает, что служба временно недоступна. Разрешено ещё две попытки, с задержками в одну и две единицы времени. Повторное чтение не меняет данные.

**Результат** — после двух ответов 503 приходит код успеха 200. Всего три обращения и две задержки. Ошибка запроса 400 прекратила бы повторы сразу.

Дедлайн, jitter, Retry-After и защита неидемпотентных операций не реализованы. Повтор после timeout может дублировать уже выполненный эффект.

## LMX

```lmx
RetryMessage:
    @: request
    @: delay
    return: int
    Wait:
        @: delay
        int: attempt
        pause:
            delay(1 << (attempt - 1))
    ---
    run:
        throws: copy(@FxThrows\call) copy(@partial\throws) FxArity FxPredicate FxRecordArity ReceiverIndex
        return: retry(request, @Http503\retryOn, 3, delay := partial(@Wait\pause, (delay)))
```

Методу `retry` передают операцию, условие повтора, предел числа попыток и при необходимости задержку. Http503 задаёт только доменное условие status = 503; Wait переводит номер завершённой попытки в прежние интервалы 1, 2. Проход, сохранение фактического результата и остановка находятся в ядре. request/read/delay не выполняются при передаче ссылок. Синхронный provider вызывается в отдельном Message и не ждёт собственного mailbox. Это тот же профиль идемпотентного HTTP-чтения, не новая гарантия таймера или scheduler.

[Отдельный листинг](examples/lmx/039_retry.lm3)

## Go

```go
import "example/retryhelper"
func Retry(request func() int, delay func(int)) int {
    return retryhelper.Run(request, 3, delay)
}
```

request(): int — одна завершённая синхронная HTTP попытка идемпотентного чтения, возвращающая статус; delay(int): void — хостовый таймер. В тесте delay записывает интервалы. В LMX работа выполняется отдельным Message, ожидание не запускает параллельный turn того же владельца.

[Отдельный листинг](examples/go/039_retry.go)

## C#

```csharp
using PatternHelpers;
static int Retry(System.Func<int> request, System.Action<int> delay) {
    return RetryLibrary.Run(request, 3, delay);
}
```

[Отдельный листинг](examples/csharp/039_retry.cs)

## Сопоставление

При синхронном вызове конечные завершённые callbacks, retry только по статусу 503. Все три клиента используют полностью показанный helper 097. Его реализация считается один раз отдельно. Асинхронные retryPost/Polly/backoff примеры сохранены отдельно и не смешиваются с этим договором. [Асинхронная пара](extended_comparisons/039_retry_async_comparision.md). Реализация LMX общая и обобщённая; контрольный клиент сохраняет оговорённый прикладной профиль. Это не утверждение равного полного охвата стандартных библиотек.

## Более общий случай

[Расширенный пример](extended_comparisons/039_retry_async_comparision.md). Его размер посчитан отдельно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 264 | 13 |
| Go | 112 | 4 |
| C# | 125 | 4 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) — Ограниченный повтор временного отказа с задержкой между попытками.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
