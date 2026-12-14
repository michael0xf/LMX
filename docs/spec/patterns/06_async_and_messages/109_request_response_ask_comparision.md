# 109. Request-Response / Ask

Клиент отправляет запрос и продолжает принимать сообщения. Что произойдёт, если ответ придёт уже после истечения срока ожидания?

## Пример

Срок первого запроса истёк. Клиент начал второй запрос и только теперь получил ответ на первый. Во время ожидания запрос состояния `query` по-прежнему должен получать ответ.

У каждого запроса свой номер `token`. Ответ с номером 1 уже опоздал, а ответ с номером 2 содержит нужное значение **12**. В итоге первый запрос получает один отказ по времени, второй — один результат.

## LMX

**Статус:** Публикуемые поля имеют прямые пути. Изменённый пример ещё не проверен исполнением: LMX runtime NOT_RUN.

Таймер посылает `expire(token)` отдельным сообщением. Ответ службы попадает в `received`. Оба обработчика сверяют номер с активным запросом. В `finished` код 0 означает успех, 1 — истечение срока. Во втором случае поле значения читать не нужно.

```lmx
# Published state fields have direct paths; revised runtime remains NOT_RUN.
# Handle one pending business request. Ordinary post owns transport correlation.
AskReply:
    token :i64 0
    value :int 0

AskClientMessage:
    value :int
    token :i64
    response :@AskReply
    @: service timer selfAddress events
    active :int 0
    next :i64 0
    current :i64 0
    start:
        if: \active = 1
            events\rejected(1)
            return
        if: \next = 9223372036854775807
            events\rejected(2)
            return
        \next += 1
        \current := \next
        \active := 1
        timer\schedule(\current selfAddress)
        post:
            ask:
                service\compute(token := \current, value := value)
            answer:
                selfAddress\received
    received:
        if: \active = 0 || response\token != \current
            return
        \active := 0
        events\finished(response\token 0 response\value)
    expire:
        if: \active = 0 || token != \current
            return
        \active := 0
        events\finished(token 1 0)
    query:
        events\status(\active \current)

AskServiceMessage:
    token :i64
    value :int
    return: @AskReply
    compute:
        result :@AskReply (token :i64 0; value :int 0)
        result\token := token
        result\value := value * 2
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
| LMX | 897 | 50 |
| Go | 799 | 38 |
| Erlang | 1024 | 33 |

[Как считать символы](../COMPARISON_METHODOLOGY.ru.md)

## Источники

- [Go specification: channel and select](https://go.dev/ref/spec)
- [Erlang gen_statem: asynchronous requests](https://www.erlang.org/doc/apps/stdlib/gen_statem.html)

[Передача сообщений в LMX](../MESSAGE_HTTP_PROFILE.md)
