# 045. Ambassador

Локальный посредник берёт на себя обращения к удалённой службе. Для приложения они выглядят как работа с известным ему интерфейсом.

**Отдельное сравнение реализации:** [097. Retry Library — Implementation](097_retry_library_implementation_comparision.md)

## Пример

Клиент просит получить каталог. Ambassador обращается к заданному endpoint: первый результат 503, второй 200.

**Результат** — клиент получает 200; внешний провайдер вызван дважды, с одним и тем же endpoint/route.

Пример повторяет только безопасное чтение. TLS не реализуется вручную; auth, backoff и метрики — обязательства выбранного провайдера/политики.

## LMX

```lmx
AmbassadorMessage:
    @: http
    return: int
    read:
        return: node\http\post("https://catalog.example" "/catalog/read")
    catalog:
        throws: copy(@FxThrows\call) FxArity FxPredicate FxRecordArity ReceiverIndex
        return: retry(@read, @Http503\retryOn, 2)
```

retry использует общий алгоритм с Http503 как явной политикой и двумя попытками. Endpoint и route остаются в read; отсутствие delay передано обычным пропуском аргумента. read получает установленный provider через node\http, поэтому промежуточные вызовы не подменяют его. Результат сохраняет фактический int-профиль клиента. Асинхронный retryPost остаётся другой операцией с Message job и отдельным жизненным циклом.

[Отдельный листинг](examples/lmx/045_ambassador.lm3)

## Go

```go
import "example/retryhelper"
func Ambassador(post func(string, string) int) int {
    read := func() int { return post("https://catalog.example", "/catalog/read") }
    return retryhelper.Run(read, 2, nil)
}
```

http.post(endpoint,route): int — поставленный провайдер HTTPS с фиксированным идемпотентным read-телом application/lmx. Возврат — статус семантического ответа. Ambassador развёрнут отдельно от клиента на том же хосте; это указано в общем deployment profile.

[Отдельный листинг](examples/go/045_ambassador.go)

## C#

```csharp
using PatternHelpers;
static int Ambassador(System.Func<string,string,int> post) {
    int Read() => post("https://catalog.example", "/catalog/read");
    return RetryLibrary.Run(Read, 2);
}
```

[Отдельный листинг](examples/csharp/045_ambassador.cs)

## Сопоставление

При синхронном вызове конечные завершённые callbacks, retry только по статусу 503. Все три клиента используют полностью показанный helper 097. Его реализация считается один раз отдельно. Асинхронные retryPost/Polly/backoff примеры сохранены отдельно и не смешиваются с этим договором. [Асинхронная пара](extended_comparisons/045_ambassador_async_comparision.md). Реализация LMX общая и обобщённая; контрольный клиент сохраняет оговорённый прикладной профиль. Это не утверждение равного полного охвата стандартных библиотек.

## Более общий случай

[Расширенный пример](extended_comparisons/045_ambassador_async_comparision.md). Его размер посчитан отдельно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 219 | 8 |
| Go | 177 | 5 |
| C# | 167 | 5 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Ambassador](https://learn.microsoft.com/en-us/azure/architecture/patterns/ambassador) — Локальный сетевой посредник скрывает внешний endpoint и политику повторов от клиента.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
