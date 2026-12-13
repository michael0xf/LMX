# 097. Retry Library — Implementation

Операция `retry` повторяет вызов после тех отказов, которые допускают повтор. Правила повтора и задержки передаются отдельно.

**Примеры использования:** [039. Retry](039_retry_comparision.md), [045. Ambassador](045_ambassador_comparision.md)

## Пример

Первый клиент задаёт 3 попытки и записывающий delay: request возвращает 503,503,200. Второй клиент задаёт 2 попытки без delay: request возвращает 503,200. Также проверить немедленное завершение при 400 и отсутствие повторов при лимите 1.

**Результат** — первый клиент получает 200 после 3 вызовов и задержек [1,2]. Второй получает 200 после 2 вызовов без задержек. 400 возвращается после первого вызова; при лимите 1 ответ 503 возвращается без delay. Недопустимое число попыток отвергается до request.

LMX показывает общий алгоритм с фактическими типами и исходным контекстом. Контрольные реализации сохраняют явно указанный прикладной профиль. Сравнение одного профиля не означает одинакового охвата библиотек или скорости; для полной стоимости прибавляются общие зависимости и runtime каждого языка.

Это полная общая реализация для связанных клиентов всех трёх языков; её стоимость считается один раз отдельно и в суммарной цене компонента.

## LMX

```lmx
FxRetryValue:
    @: operation
    @: retryOn
    int: limit
    @: delay := 0
    @: arguments := ()
    return: @
    retry:
        throws: copy(@FxThrows\call) FxArity FxPredicate FxRecordArity ReceiverIndex
        int: heldLimit := limit
        if: heldLimit < 1
            throw: FxArity()
        @: heldOperation := operation
        @: heldArguments := arguments
        @: heldRetryOn := 0
        @: heldDelay := 0
        if: heldLimit > 1
            heldRetryOn := retryOn
            heldDelay := delay
        int: attempt := 1
        while: 1
            @: result := FxApply\apply(heldOperation heldArguments)
            if: attempt = heldLimit
                return: result
            @: retryArgs := FxTwo\make(result, (attempt FxRecordOperands\record))
            if: FxSeqPredicate\truth(FxApply\apply(heldRetryOn retryArgs)) = 0
                return: result
            if: heldDelay != 0
                FxApply\apply(heldDelay, FxOne\make((attempt FxRecordOperands\record)))
            attempt += 1

Http503:
    int: status
    int: attempt
    return: int
    retryOn:
        return: status = 503
```

Точное текущее определение FxRetryValue извлечено из общего ядра. Клиенты используют его каноническое имя и явные доменные аргументы; второго алгоритма в локальном модуле нет. Общие зависимости перечислены и считаются один раз в [реестре](../COMMON_OPERATION_DEPENDENCIES.md). Http503 — только профиль retryOn(status attempt), а не второй цикл повторения.

[Отдельный листинг](examples/lmx/097_retry_library_implementation.lm3)

## Go

```go
package retryhelper
func Run(request func() int, attempts int, delay func(int)) int {
    if attempts < 1 || attempts > 31 { panic("attempts") }
    pause := 1
    for attempt := 0; attempt < attempts; attempt++ {
        status := request()
        if status != 503 { return status }
        if attempt + 1 < attempts && delay != nil {
            delay(pause)
            pause *= 2
        }
    }
    return 503
}
```

Полностью реализована собственная библиотечная политика: допускается 1..31 попытка; повторяется только статус 503; остальные статусы возвращаются сразу; delay необязателен и вызывается только между повторяемыми попытками с интервалами 1,2,4. Ограничение 31 сохраняет промежуточный pause в int32. request():int и delay(int):void — поставленные синхронные callbacks; сеть и таймер библиотека не реализует. Ни один callback не должен ждать ответа, для обработки которого нужен следующий turn занятого Message. Все attempt/pause/status являются локалами вызова, не общим mutable состоянием библиотеки.

[Отдельный листинг](examples/go/097_retry_library_implementation.go)

## C#

```csharp
#nullable enable
namespace PatternHelpers {
    public static class RetryLibrary {
        public static int Run(System.Func<int> request, int attempts,
                              System.Action<int>? delay = null) {
            if (attempts < 1 || attempts > 31)
                throw new System.ArgumentOutOfRangeException(nameof(attempts));
            int pause = 1;
            for (int attempt = 0; attempt < attempts; attempt++) {
                int status = request();
                if (status != 503) return status;
                if (attempt + 1 < attempts && delay != null) {
                    delay(pause);
                    pause *= 2;
                }
            }
            return 503;
        }
    }
}
```

[Отдельный листинг](examples/csharp/097_retry_library_implementation.cs)

## Сопоставление

Сравниваются полные собственные реализации одного API, а не импортированный retry с одной стороны и ручной цикл с другой. LMX использует обычный операнд, Go — экспортированную функцию пакета, C# — статический метод. Для двух клиентов библиотека поставляется один раз. Размер клиентов и размер реализации показываются отдельно; их сумма не объявляется меньше исходных автономных листингов. Обобщённая версия сохранена [отдельно](extended_comparisons/097_retry_library_implementation_generalized_comparision.md); она не подменяет эту узкую задачу.

## Более общий случай

[Расширенный пример](extended_comparisons/097_retry_library_implementation_generalized_comparision.md). Его размер посчитан отдельно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 715 | 36 |
| Go | 276 | 14 |
| C# | 420 | 20 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) — Ограниченный повтор временного отказа с задержкой между попытками.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
