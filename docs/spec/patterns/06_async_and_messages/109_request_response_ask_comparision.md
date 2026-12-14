# 109. Request-Response / Ask

Клиент отправляет запрос и продолжает принимать сообщения. Что произойдёт, если ответ придёт уже после истечения срока ожидания?

## Пример

Срок первого запроса истёк. Клиент начал второй запрос и только теперь получил ответ на первый. Во время ожидания запрос состояния `query` по-прежнему должен получать ответ.

У каждого запроса свой номер `token`. Ответ с номером 1 уже опоздал, а ответ с номером 2 содержит нужное значение **12**. В итоге первый запрос получает один отказ по времени, второй — один результат.

## LMX

**Статус:** Выбор вхождения OCC требует поддержки нового P0; этот LMX-пример ещё не принят на новом синтаксисе.

Таймер посылает `expire(token)` отдельным сообщением. Ответ службы попадает в `received`. Оба обработчика сверяют номер с активным запросом. В `finished` код 0 означает успех, 1 — истечение срока. Во втором случае поле значения читать не нужно.

```lmx
# OCC occurrence selection requires new P0 support; not yet validated.
# Handle one pending business request. Ordinary post owns transport correlation.
AskReply:
    i64: token := 0
    int: value := 0

AskClientMessage:
    int: value
    i64: token
    @AskReply: response
    @: service timer selfAddress events
    int: active := 0
    i64:
        next := 0
        current := 0
    start:
        if: node\(1)int\active = 1
            events\rejected(1)
            return
        if: node\(1)i64\next = 9223372036854775807
            events\rejected(2)
            return
        node\(1)i64\next += 1
        node\(1)i64\current := node\(1)i64\next
        node\(1)int\active := 1
        timer\schedule(node\(1)i64\current selfAddress)
        post:
            ask:
                service\compute(token := node\(1)i64\current, value := value)
            answer:
                selfAddress\received
    received:
        if: node\(1)int\active = 0 || response\i64\token != node\(1)i64\current
            return
        node\(1)int\active := 0
        events\finished(response\i64\token 0 response\int\value)
    expire:
        if: node\(1)int\active = 0 || token != node\(1)i64\current
            return
        node\(1)int\active := 0
        events\finished(token 1 0)
    query:
        events\status(node\(1)int\active node\(1)i64\current)

AskServiceMessage:
    i64: token
    int: value
    return: @AskReply
    compute:
        @AskReply: result := (i64: token := 0; int: value := 0)
        result\i64\token := token
        result\int\value := value * 2
        return: result
```

[Исходник](examples/lmx/109_request_response_ask.lm3)

## Go

В Go ответы и события таймера попадают в цикл чтения каналов. В Erlang их получает процесс клиента, а `send_after` планирует сообщение об истечении срока.

```go
type AskReply struct { Token int64; Value int }
type AskEvent struct { Kind int; Token int64; Value int; Reply AskReply }
type AskPorts struct {
    Compute func(int64, int)
    Schedule func(int64)
    Finished func(int64, bool, int)
    Rejected func(int)
    Status func(bool, int64)
}
func RunAsk(in <-chan AskEvent, p AskPorts) {
    var next, current int64
    active := false
    for event := range in {
        switch event.Kind {
        case 0:
            if active { p.Rejected(1); continue }
            if next == 9223372036854775807 { p.Rejected(2); continue }
            next++; current = next; active = true
            p.Schedule(current)
            p.Compute(current, event.Value)
        case 1:
            if active && event.Reply.Token == current {
                active = false
                p.Finished(current, false, event.Reply.Value)
            }
        case 2:
            if active && event.Token == current {
                active = false
                p.Finished(current, true, 0)
            }
        case 3:
            p.Status(active, current)
        }
    }
}
func DoubleReply(token int64, value int) AskReply {
    return AskReply{Token: token, Value: value * 2}
}
```

[Исходник](examples/go/109_request_response_ask.go)

## Erlang

```erlang
ask_client(Service, Observer, Delay) ->
    ask_loop(Service, Observer, Delay, 0, 0, false).
ask_loop(Service, Observer, Delay, Next, Current, Active) ->
    receive
        {start, _} when Active ->
            Observer ! {rejected, 1},
            ask_loop(Service, Observer, Delay, Next, Current, Active);
        {start, _} when Next =:= 9223372036854775807 ->
            Observer ! {rejected, 2},
            ask_loop(Service, Observer, Delay, Next, Current, Active);
        {start, Value} ->
            Token = Next + 1,
            erlang:send_after(Delay, self(), {expire, Token}),
            Service ! {compute, self(), Token, Value},
            ask_loop(Service, Observer, Delay, Token, Token, true);
        {computed, Current, Value} when Active ->
            Observer ! {finished, Current, false, Value},
            ask_loop(Service, Observer, Delay, Next, Current, false);
        {expire, Current} when Active ->
            Observer ! {finished, Current, true, 0},
            ask_loop(Service, Observer, Delay, Next, Current, false);
        query ->
            Observer ! {status, Active, Current},
            ask_loop(Service, Observer, Delay, Next, Current, Active);
        stop -> ok;
        _ -> ask_loop(Service, Observer, Delay, Next, Current, Active)
    end.
ask_service() ->
    receive
        {compute, From, Token, Value} ->
            From ! {computed, Token, Value * 2}, ask_service();
        stop -> ok
    end.
```

[Исходник](examples/erlang/109_request_response_ask.erl)

## Вывод

У клиента может быть один активный запрос. Пока он занят или если исчерпаны номера, новый запрос отклоняется. Повторное событие не создаёт второго результата. Истечение срока завершает ожидание клиента, но служба может успеть выполнить свою работу. При перезапуске нужен новый адрес получателя, чтобы старые ответы не попали к нему.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 1099 | 51 |
| Go | 799 | 38 |
| Erlang | 1024 | 33 |

[Как считать символы](../COMPARISON_METHODOLOGY.ru.md)

## Источники

- [Go specification: channel and select](https://go.dev/ref/spec)
- [Erlang gen_statem: asynchronous requests](https://www.erlang.org/doc/apps/stdlib/gen_statem.html)

[Передача сообщений в LMX](../MESSAGE_HTTP_PROFILE.md)
