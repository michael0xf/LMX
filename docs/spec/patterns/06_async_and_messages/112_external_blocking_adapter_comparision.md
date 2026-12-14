# 112. External Blocking Adapter

Если метод внешней библиотеки надолго занимает поток, его можно вызвать в отдельном исполнителе. Тогда основной обработчик продолжит принимать сообщения.

## Пример

Обработчик принимает задание и отвечает на запрос о состоянии. Затем приходит `beginClose`. Новые задания уже отклоняются, но активное задание ещё выполняется.

Поле `active` остаётся равным 1 до получения сообщения о завершении. Обработчик принимает **ровно один результат**, освобождает адаптер и закрывается. Сообщение с устаревшим номером ничего не меняет.

## LMX

**Статус:** Выбор вхождения OCC требует поддержки нового P0; этот LMX-пример ещё не принят на новом синтаксисе.

Метод `submit` сразу возвращает 1, если задание принято, или 0 при отказе. Исполнитель копирует входные данные и удерживает нужные ресурсы, пока работает с внешней библиотекой. Освободив их, он посылает `completed`. Поле значения учитывается только при успешном завершении.

```lmx
# OCC occurrence selection requires new P0 support; not yet validated.
# Method submit is nonblocking. The physical blocking call belongs to native L2.
BlockingClientMessage:
    int: value
    i64: token
    int: ok
    @: native selfAddress lifecycle events
    int:
        phase := 0
        active := 0
    i64:
        next := 0
        current := 0
    submit:
        if: node\(2)int\phase != 0 || node\(2)int\active = 1
            events\rejected(1)
            return
        if: node\(1)i64\next = 9223372036854775807
            events\rejected(2)
            return
        node\(1)i64\next += 1
        node\(1)i64\current := node\(1)i64\next
        node\(2)int\active := 1
        int: admitted := native\submit(node\(1)i64\current value selfAddress)
        if: admitted != 1
            node\(2)int\active := 0
            events\rejected(3)
    completed:
        if: node\(2)int\active = 0 || token != node\(1)i64\current
            return
        node\(2)int\active := 0
        events\finished(token ok value)
        if: node\(2)int\phase = 1
            finishClose()
    beginClose:
        if: node\(2)int\phase != 0
            return
        node\(2)int\phase := 1
        if: node\(2)int\active = 0
            finishClose()
    finishClose:
        if: node\(2)int\phase != 1 || node\(2)int\active != 0
            return
        native\releaseIdle()
        node\(2)int\phase := 2
        events\closed()
        lifecycle\requestOwnerClose()
    query:
        events\status(node\(2)int\phase node\(2)int\active)
```

[Исходник](examples/lmx/112_external_blocking_adapter.lm3)

## Go

Go передаёт вызов отдельной горутине и принимает ответ через канал. В Erlang отдельного процесса недостаточно для блокирующего вызова машинного кода. Здесь нужен порт или специальный планировщик для долгих внешних операций.

```go
type BlockingEvent struct { Kind, Value int }
type BlockingResult struct { Token int64; OK bool; Value int }
func RunBlocking(in <-chan BlockingEvent, call func(int) (int, error),
    emit func(string, int64, bool, int), releaseIdle func()) {
    done := make(chan BlockingResult, 1)
    var next int64
    active, closing := false, false
    finish := func() { releaseIdle(); emit("closed", 0, true, 0) }
    for {
        select {
        case e, open := <-in:
            if !open { in = nil; closing = true; if !active { finish(); return }; continue }
            switch e.Kind {
            case 0:
                if active || closing { emit("rejected", 0, false, 1); continue }
                if next == 9223372036854775807 { emit("rejected", 0, false, 2); continue }
                next++; active = true
                go func(token int64, value int) {
                    result := BlockingResult{Token: token}
                    defer func() { if recover() != nil { result.OK = false }; done <- result }()
                    v, err := call(value)
                    result.OK, result.Value = err == nil, v
                }(next, e.Value)
            case 1:
                closing = true
                if !active { finish(); return }
            case 2:
                emit("status", next, active, map[bool]int{false:0,true:1}[closing])
            }
        case result := <-done:
            if !active || result.Token != next { continue }
            active = false
            emit("finished", result.Token, result.OK, result.Value)
            if closing { finish(); return }
        }
    }
}
```

[Исходник](examples/go/112_external_blocking_adapter.go)

## Erlang

```erlang
blocking_client(Call, ReleaseIdle, Observer) ->
    blocking_loop(Call, ReleaseIdle, Observer, 0, false, false).
blocking_loop(Call, ReleaseIdle, Observer, Token, Active, Closing) ->
    receive
        {submit, _} when Active; Closing ->
            Observer ! {rejected, 1},
            blocking_loop(Call,ReleaseIdle,Observer,Token,Active,Closing);
        {submit, _} when Token =:= 9223372036854775807 ->
            Observer ! {rejected, 2},
            blocking_loop(Call,ReleaseIdle,Observer,Token,Active,Closing);
        {submit, Value} ->
            Next = Token+1, Parent = self(),
            spawn(fun() ->
                Result = try Call(Value) of V -> {true,V}
                         catch _:_ -> {false,0} end,
                Parent ! {completed, Next, Result}
            end),
            blocking_loop(Call,ReleaseIdle,Observer,Next,true,Closing);
        {completed, Token, {OK, Value}} when Active ->
            Observer ! {finished, Token, OK, Value},
            case Closing of
                true -> ReleaseIdle(), Observer ! closed, ok;
                false -> blocking_loop(Call,ReleaseIdle,Observer,Token,false,false)
            end;
        begin_close when Active ->
            blocking_loop(Call,ReleaseIdle,Observer,Token,true,true);
        begin_close ->
            ReleaseIdle(), Observer ! closed, ok;
        query ->
            Observer ! {status, Closing, Active},
            blocking_loop(Call,ReleaseIdle,Observer,Token,Active,Closing);
        _ -> blocking_loop(Call,ReleaseIdle,Observer,Token,Active,Closing)
    end.
```

[Исходник](examples/erlang/112_external_blocking_adapter.erl)

## Вывод

Согласие принять работу и её завершение происходят в разные моменты. В этом примере вызов возвращает значение или сообщает об ошибке. Если исполнитель аварийно исчезнет, потребуется отдельно сообщить об отказе или о том, что исход операции неизвестен.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 1035 | 49 |
| Go | 1031 | 37 |
| Erlang | 1109 | 33 |

[Как считать символы](../COMPARISON_METHODOLOGY.ru.md)

## Источники

- [Erlang native functions: dirty schedulers](https://www.erlang.org/doc/apps/erts/erl_nif.html)
- [Erlang ports](https://www.erlang.org/doc/system/c_port.html)
- [Go pipelines and cancellation](https://go.dev/blog/pipelines)

[Передача сообщений в LMX](../MESSAGE_HTTP_PROFILE.md)
