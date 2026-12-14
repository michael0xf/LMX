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
    @: request delay
    return: int
    Wait:
        delay :@
        attempt :int
        pause:
            delay(1 << (attempt - 1))
    ---
    run:
        throws: copy(@(FxThrows\call)) copy(@(partial\throws)) FxArity FxPredicate FxRecordArity ReceiverIndex
        return: retry(request, @(Http503\retryOn), 3, delay := partial(@(Wait\pause), (delay)))
```

`retry` вызывает переданный метод, проверяет результат и решает, нужна ли следующая попытка. Условие `Http503` разрешает повтор только после кода 503. `Wait` превращает номер завершённой попытки в задержки 1 и 2.

`request` выполняет одно синхронное чтение, а `delay` задаёт паузу. В LMX этот метод работает в отдельном Message. Пока он ожидает внешнее чтение, другой ход того же владельца не начинается. Для обмена с последующим ответным сообщением используется отдельный асинхронный пример.

[Отдельный листинг](examples/lmx/039_retry.lm3)

## Go

```go
import "example/retryhelper"
func Retry(request func() int, delay func(int)) int {
    return retryhelper.Run(request, 3, delay)
}
```

`request` передаётся как функция, возвращающая код ответа, а `delay` — как функция задержки. Пакет `example/retryhelper` содержит показанную рядом библиотеку повторов. Клиент задаёт три попытки; общая библиотека выбирает, когда повторять запрос.

[Отдельный листинг](examples/go/039_retry.go)

## C#

```csharp
using PatternHelpers;
static int Retry(System.Func<int> request, System.Action<int> delay) {
    return RetryLibrary.Run(request, 3, delay);
}
```

Делегат `request` возвращает код ответа, а `delay` задаёт задержку. `RetryLibrary` из `PatternHelpers` содержит ту же общую политику повторов. Клиент передаёт ей три попытки и нужные действия.

[Отдельный листинг](examples/csharp/039_retry.cs)

## Сопоставление

Все три клиента используют общий компонент [097](097_retry_library_implementation_comparision.md). Каждый вызов завершается синхронно; повтор разрешён только после кода 503. Реализация компонента показана и посчитана отдельно один раз.

Обмен с ответом в последующем сообщении разобран в [асинхронном примере](extended_comparisons/039_retry_async_comparision.md).

## Более общий случай

[Расширенный пример](extended_comparisons/039_retry_async_comparision.md). Его размер посчитан отдельно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 270 | 12 |
| Go | 112 | 4 |
| C# | 125 | 4 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) — Ограниченный повтор временного отказа с задержкой между попытками.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
