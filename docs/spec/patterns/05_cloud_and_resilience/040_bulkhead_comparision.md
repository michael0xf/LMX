# 040. Bulkhead

Группам запросов выделяют отдельные доли ресурсов. Если одна группа исчерпает свой запас, остальные смогут продолжить работу.

## Пример

У направлений A и B по одному разрешению. A занято; второй запрос A отвергается, первый B принимается.

**Результат** — для A результаты acquire: 1,0; для B: 1. Освобождение A снова разрешает работу.

Показана изоляция admission, не процессов и памяти. Для crash recovery нужны leases или reconciliation; повтор release не допускается договором примера.

## LMX

```lmx
BulkheadMessage:
    int: used := 0
    return: int
    acquire:
        if: node\int\used = 1
            return: 0
        node\int\used := 1
        return: 1
    release:
        node\int\used := 0
        return: 1
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

Хост создаёт два разных BulkheadMessage, по одному на направление. acquire/release адресуются их почте. Длительная работа идёт в отдельных рабочих Message; только получивший разрешение освобождает его ровно один раз.

[Отдельный листинг](examples/lmx/040_bulkhead.lm3)

## Go

```go
type Bulkhead chan struct{}
func NewBulkhead() Bulkhead { return make(chan struct{}, 1) }
func (b Bulkhead) Acquire() bool {
    select { case b <- struct{}{}: return true; default: return false }
}
func (b Bulkhead) Release() int { <-b; return 1 }
// a := NewBulkhead(); b := NewBulkhead()
```

[Отдельный листинг](examples/go/040_bulkhead.go)

## C#

```csharp
sealed class Bulkhead {
    readonly System.Threading.SemaphoreSlim permit = new(1, 1);
    public bool Acquire() => permit.Wait(0);
    public int Release() { permit.Release(); return 1; }
}
// var a = new Bulkhead(); var b = new Bulkhead();
```

[Отдельный листинг](examples/csharp/040_bulkhead.cs)

## Сопоставление

LMX переносит владение разрешением к двум владельцам; Go и C# используют два независимых семафора. Один общий Message, исполняющий обе долгие операции, не обеспечил бы изоляции задержек.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 127 | 11 |
| Go | 238 | 7 |
| C# | 196 | 6 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Bulkhead](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) — Разделение лимитов одновременно выполняемой работы между независимыми направлениями.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
