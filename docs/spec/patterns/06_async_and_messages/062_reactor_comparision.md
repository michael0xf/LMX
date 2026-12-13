# 062. Reactor

О готовности источника данных сообщает событие. Получив его, обработчик сам выполняет операцию ввода или вывода.

## Пример

Провайдер сообщает ready(fd=3); ReadReady(3) возвращает 2 байта, затем would-block=0.

**Результат** — первая готовность приводит к чтению и одному sink(2); would-block не завершает соединение.

Это не реализация epoll/kqueue и не zero-copy I/O. Буферы, edge-triggered drain, повторная регистрация и ошибки провайдера требуют расширения контракта.

## LMX

```lmx
ReactorMessage:
    int: fd
    @: io
    @: sink
    ready:
        int: n := io\readReady(fd)
        if: n > 0
            sink\write(n)
        if: n < 0
            io\unregister(fd)
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

io.readReady(fd:int):int — supplied nonblocking adapter: >0 количество байт, 0 would-block, −1 закрытие; unregister(fd):void отключает readiness. sink.write(int):void фиксирует число байт. Readiness demultiplexer принадлежит I/O-провайдеру и публикует письма owner, не запускает второй turn.

[Отдельный листинг](examples/lmx/062_reactor.lm3)

## Go

```go
func Reactor(ready <-chan int, readReady func(int) int,
             unregister func(int), write func(int)) {
    for fd := range ready {
        n := readReady(fd)
        if n > 0 { write(n) }
        if n < 0 { unregister(fd) }
    }
}
```

[Отдельный листинг](examples/go/062_reactor.go)

## Erlang

```erlang
reactor(ReadReady, Unregister, Write) ->
    receive
        {ready, Fd} ->
            N = ReadReady(Fd),
            if N > 0 -> Write(N); N < 0 -> Unregister(Fd); true -> ok end,
            reactor(ReadReady, Unregister, Write);
        stop -> ok
    end.
```

[Отдельный листинг](examples/erlang/062_reactor.erl)

## Сопоставление

У LMX событие готовности становится Message. Существенный признак Reactor сохранён: реальные байты читает handler после уведомления. Go/Erlang loops показывают тот же adapter boundary.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 100 | 10 |
| Go | 157 | 8 |
| Erlang | 168 | 8 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Douglas Schmidt — Reactor](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — Готовность дескриптора запускает обработчик, который сам выполняет неблокирующее чтение.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
