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
        return: node\@\http\post("https://catalog.example" "/catalog/read")
    catalog:
        throws: copy(@FxThrows\call) FxArity FxPredicate FxRecordArity ReceiverIndex
        return: retry(@read, @Http503\retryOn, 2)
```

`read` хранит адрес службы и путь запроса. Он обращается к установленному HTTP-провайдеру через `node\http`, поэтому промежуточные вызовы используют ту же зависимость.

`catalog` задаёт политику: максимум две попытки, повтор только после 503. Задержка между попытками не задана. Так клиент выбирает службу и политику, а общий `retry` выполняет цикл.

[Отдельный листинг](examples/lmx/045_ambassador.lm3)

## Go

```go
import "example/retryhelper"
func Ambassador(post func(string, string) int) int {
    read := func() int { return post("https://catalog.example", "/catalog/read") }
    return retryhelper.Run(read, 2, nil)
}
```

Замыкание `read` сохраняет адрес службы и путь запроса. Пакет `example/retryhelper` получает это действие, предел в две попытки и `nil` вместо задержки. Переданная функция `post` выполняет безопасное синхронное чтение по HTTPS и возвращает код ответа.

[Отдельный листинг](examples/go/045_ambassador.go)

## C#

```csharp
using PatternHelpers;
static int Ambassador(System.Func<string,string,int> post) {
    int Read() => post("https://catalog.example", "/catalog/read");
    return RetryLibrary.Run(Read, 2);
}
```

Локальный метод `Read` сохраняет адрес службы и путь запроса. `RetryLibrary` из `PatternHelpers` вызывает его не более двух раз. Делегат `post` выполняет безопасное синхронное чтение по HTTPS и возвращает код ответа.

[Отдельный листинг](examples/csharp/045_ambassador.cs)

## Сопоставление

Все три клиента используют общий компонент [097](097_retry_library_implementation_comparision.md). Каждый вызов завершается синхронно; повтор разрешён только после кода 503. Реализация компонента показана и посчитана отдельно один раз.

Обмен с ответом в последующем сообщении разобран в [асинхронном примере](extended_comparisons/045_ambassador_async_comparision.md).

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
