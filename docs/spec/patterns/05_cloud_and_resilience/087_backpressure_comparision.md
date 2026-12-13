# 087. Backpressure

Потребитель сообщает, сколько элементов он готов принять. Каждое разрешение на один элемент называют единицей кредита.

## Пример

Потребитель готов принять один элемент. Производитель пытается отправить 7, затем 8. После нового разрешения он повторно отправляет 8.

**Результат** — число 7 отправлено. Первая попытка отправить 8 возвращает 0, вторая проходит успешно. Одновременно в пути находится не больше одного элемента.

Здесь сообщения доставляются надёжно и по одному разу. При повторном подключении пришлось бы восстановить число разрешений и отличать новые сообщения от повторных. Для остальных очередей тоже нужны ограничения размера.

## LMX

```lmx
ProducerMessage:
    int: value
    int: credit := 0
    @: consumer
    return: int
    grant:
        node\int\credit += 1
        return: node\int\credit
    offer:
        if: node\int\credit = 0
            return: 0
        node\int\credit -= 1
        post:
            ask:
                consumer\accept(value := value)
        ---
        return: 1
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

После обработки элемента потребитель освобождает место и посылает `grant`. Это разрешение на одну успешную отправку через `offer`. Операция `accept` или `send` принимает один элемент.

[Отдельный листинг](examples/lmx/087_backpressure.lm3)

## Go

```go
type Producer struct { credit int; send func(int) }
func (p *Producer) Grant() int { p.credit++; return p.credit }
func (p *Producer) Offer(value int) bool {
    if p.credit == 0 { return false }
    p.credit--; p.send(value); return true
}
```

[Отдельный листинг](examples/go/087_backpressure.go)

## C#

```csharp
sealed class Producer(System.Action<int> send) {
    int credit;
    public int Grant() => ++credit;
    public bool Offer(int value) {
        if (credit == 0) return false;
        credit--; send(value); return true;
    }
}
```

[Отдельный листинг](examples/csharp/087_backpressure.cs)

## Сопоставление

Так потребитель регулирует скорость отправки до того, как его очередь переполнится. Для этого приложение ведёт собственный счёт разрешений.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 187 | 17 |
| Go | 194 | 6 |
| C# | 166 | 8 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Reactive Streams — asynchronous backpressure](https://www.reactive-streams.org/) — Производитель передаёт элементы только в пределах явно выданного потребителем кредита.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
