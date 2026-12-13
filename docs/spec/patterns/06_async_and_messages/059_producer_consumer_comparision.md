# 059. Producer-Consumer

Производитель передаёт данные потребителю через буфер. Его вместимость ограничивает число элементов, ожидающих обработки.

## Пример

Один producer отправляет 1,2,3, затем finish. Consumer суммирует значения.

**Результат** — после finish получен 6; каждый элемент принят один раз в данном безаварийном локальном сценарии.

Одинаков итог, но не поведение перегрузки: для ограниченного LMX/Erlang пути нужен credit/capacity protocol, показанный отдельно в 87.

## LMX

```lmx
ProducerMessage:
    @: consumer
    run:
        post:
            ask:
                consumer\accept(value := 1)
                consumer\accept(value := 2)
                consumer\accept(value := 3)
                consumer\finish()

ConsumerMessage:
    int: value
    int: total := 0
    @: sink
    accept:
        node\int\total += value
    finish:
        sink\write(node\int\total)
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

sink.write(int):void — supplied result sink. Хост запускает два Message и связывает consumer. Все четыре письма идут от одного отправителя к одному получателю; публикация и admission сохраняют их порядок. Между разными отправителями finish требует явного barrier.

[Отдельный листинг](examples/lmx/059_producer_consumer.lm3)

## Go

```go
func ProducerConsumer() int {
    items := make(chan int, 2)
    go func() { for _, v := range []int{1, 2, 3} { items <- v }; close(items) }()
    total := 0
    for v := range items { total += v }
    return total
}
```

[Отдельный листинг](examples/go/059_producer_consumer.go)

## Erlang

```erlang
producer_consumer() ->
    Parent = self(),
    Consumer = spawn(fun() -> consume(0, Parent) end),
    Consumer ! {item, 1}, Consumer ! {item, 2}, Consumer ! {item, 3},
    Consumer ! finish,
    receive {total, Total} -> Total end.
consume(Total, Parent) ->
    receive
        {item, V} -> consume(Total + V, Parent);
        finish -> Parent ! {total, Total}
    end.
```

[Отдельный листинг](examples/erlang/059_producer_consumer.erl)

## Сопоставление

LMX и Erlang выражают consumer владельцем состояния; Go показывает канал между producer goroutine и вызывающей goroutine. Буфер Go ограничен двумя; базовый mailbox не получает такой предел автоматически.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 225 | 17 |
| Go | 154 | 7 |
| Erlang | 276 | 11 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Go — Pipelines and cancellation](https://go.dev/blog/pipelines) — Производитель и потребитель связываются очередью, сохраняя порядок одного отправителя.
- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — Производитель и потребитель связываются очередью, сохраняя порядок одного отправителя.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
