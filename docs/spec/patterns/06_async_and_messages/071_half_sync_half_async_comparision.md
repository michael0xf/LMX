# 071. Half-Sync / Half-Async

Одна часть программы принимает события по мере поступления, другая последовательно обрабатывает задания. Очередь связывает эти два режима.

## Пример

Ввод доставляет frame 3 и 4; worker синхронно вычисляет квадрат; writer получает 9 и 16.

**Результат** — обработка не выполняется внутри I/O callback; результаты 9,16 переданы writer.

Сама арифметика намеренно коротка; полезность проявляется при blocking/CPU work. Capacity и backpressure должны быть согласованы, иначе очередь только переместит перегрузку.

## LMX

```lmx
IngressMessage:
    int: frame
    @: worker
    received:
        post:
            ask:
                worker\process(frame := frame)

WorkerMessage:
    int: frame
    @: writer
    process:
        int: result := frame * frame
        post:
            ask:
                writer\write(value := result)
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

Входной I/O adapter посылает уже выделенный frame:int в IngressMessage и не выполняет process на I/O callback. writer.write(int):void — поставленный выходной adapter; в LMX это отдельный Message. Хост явно запускает ingress,worker,writer. Контрольные версии получают decoded frames и Write.

[Отдельный листинг](examples/lmx/071_half_sync_half_async.lm3)

## Go

```go
func HalfSync(frames <-chan int, write func(int)) {
    jobs := make(chan int, 2)
    done := make(chan struct{})
    go func() {
        for frame := range jobs { write(frame * frame) }
        close(done)
    }()
    for frame := range frames { jobs <- frame }
    close(jobs); <-done
}
```

[Отдельный листинг](examples/go/071_half_sync_half_async.go)

## Erlang

```erlang
half_sync(Frames, Write) ->
    Parent = self(),
    Worker = spawn(fun() -> sync_worker(Write, Parent) end),
    [Worker ! {frame,F} || F <- Frames], Worker ! stop,
    receive drained -> ok end.
sync_worker(Write, Parent) ->
    receive
        {frame,F} -> Write(F * F), sync_worker(Write, Parent);
        stop -> Parent ! drained
    end.
```

[Отдельный листинг](examples/erlang/071_half_sync_half_async.erl)

## Сопоставление

Разделение ролей выражается самостоятельными Message и почтой. Go канал соединяет async-facing слой и sync worker; Erlang отделяет процесс worker от отправителя.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 174 | 15 |
| Go | 205 | 10 |
| Erlang | 259 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Douglas Schmidt — Half-Sync/Half-Async](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — Асинхронный ввод отделён очередью от синхронной обработки и выдачи результата.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
