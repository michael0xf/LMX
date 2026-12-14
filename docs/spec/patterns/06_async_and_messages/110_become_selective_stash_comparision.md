# 110. Become / Selective Stash

При смене режима обработчик может отложить только задания. Команды управления, запросы состояния и ответы должны по-прежнему доходить сразу.

## Пример

На паузе отправим `work(1 2)` и `work(2 3)`. В очереди всего два места, поэтому третье задание получит отказ. Запрос состояния покажет режим 0 и два отложенных задания.

После `become(1)` задания дадут **4** и **6** в порядке поступления. Если остановить обработчик раньше, он сразу примет команду `stop`, отклонит остаток заданий и очистит очередь.

## LMX

**Статус:** Историческая запись выбора вхождения: владелец и номера требуют проверки по ASTRA-OCC-1213. Этот LMX-пример не принят для нового P0.

Числа 0, 1 и 2 означают паузу, работу и остановку. В кольцевой очереди хранятся номера и значения заданий. Поле `head` указывает первое задание, `count` хранит длину очереди. Метод `pump` извлекает задание до обработки и посылает себе сообщение для следующего шага. Поэтому повторный вызов не выполнит задание дважды.

```lmx
# Historical square occurrence selection; owner and occurrence indices await review.
# Only queued work is deferred. Control, queries and replies keep their routes.
SelectiveMessage:
    int: requestId value mode
    @: selfAddress events
    int:
        phase := 0
        head := 0
        count := 0
    []int:
        ids := [0 0]
        values := [0 0]
    work:
        if: node\[3]int\phase = 2
            events\rejected(requestId 2)
            return
        if: node\[3]int\phase = 1 && node\[3]int\count = 0
            events\finished(requestId, value * 2)
            return
        if: node\[3]int\count = 2
            events\rejected(requestId 1)
            return
        int: index := (node\[3]int\head + node\[3]int\count) % 2
        node\[]int\ids[index] := requestId
        node\[]int\values[index] := value
        node\[3]int\count += 1
        if: node\[3]int\phase = 1
            post:
                ask:
                    selfAddress\pump()
    become:
        if: node\[3]int\phase = 2 || mode < 0 || mode > 1
            return
        node\[3]int\phase := mode
        if: node\[3]int\phase = 1 && node\[3]int\count > 0
            post:
                ask:
                    selfAddress\pump()
    pump:
        if: node\[3]int\phase != 1 || node\[3]int\count = 0
            return
        int:
            id := node\[]int\ids[node\[3]int\head]
            nextValue := node\[]int\values[node\[3]int\head]
        node\[3]int\head := (node\[3]int\head + 1) % 2
        node\[3]int\count -= 1
        events\finished(id, nextValue * 2)
        if: node\[3]int\count > 0
            post:
                ask:
                    selfAddress\pump()
    reply:
        events\replySeen(requestId value)
    query:
        events\status(node\[3]int\phase node\[3]int\count)
    stop:
        if: node\[3]int\phase = 2
            return
        node\[3]int\phase := 2
        while: node\[3]int\count > 0
            int: id := node\[]int\ids[node\[3]int\head]
            node\[3]int\head := (node\[3]int\head + 1) % 2
            node\[3]int\count -= 1
            events\rejected(id 2)
        events\stopped()
```

[Исходник](examples/lmx/110_become_selective_stash.lm3)

## Go

В Go ограниченный буфер дополняет канал, по которому обработчик узнаёт о следующем шаге. В Erlang ту же задачу выполняют список и сообщение самому себе.

```go
type StashEvent struct { Kind, ID, Value, Mode int }
func RunSelective(in <-chan StashEvent, emit func(string, int, int)) {
    phase := 0
    queue := make([]StashEvent, 0, 2)
    wake := make(chan struct{}, 1)
    pump := func() { select { case wake <- struct{}{}: default: } }
    for {
        select {
        case event, open := <-in:
            if !open { return }
            switch event.Kind {
            case 0:
                if phase == 2 { emit("rejected", event.ID, 2); continue }
                if phase == 1 && len(queue) == 0 {
                    emit("finished", event.ID, event.Value * 2); continue
                }
                if len(queue) == 2 { emit("rejected", event.ID, 1); continue }
                queue = append(queue, event)
                if phase == 1 { pump() }
            case 1:
                if phase != 2 && event.Mode >= 0 && event.Mode <= 1 {
                    phase = event.Mode
                    if phase == 1 && len(queue) > 0 { pump() }
                }
            case 2:
                emit("reply", event.ID, event.Value)
            case 3:
                emit("status", phase, len(queue))
            case 4:
                if phase == 2 { continue }
                phase = 2
                for _, item := range queue { emit("rejected", item.ID, 2) }
                queue = queue[:0]
                emit("stopped", 0, 0)
            }
        case <-wake:
            if phase != 1 || len(queue) == 0 { continue }
            item := queue[0]; queue = queue[1:]
            emit("finished", item.ID, item.Value * 2)
            if len(queue) > 0 { pump() }
        }
    }
}
```

[Исходник](examples/go/110_become_selective_stash.go)

## Erlang

```erlang
selective(Observer) -> selective_loop(Observer, 0, []).
selective_loop(Observer, Phase, Queue) ->
    receive
        {work, Id, _} when Phase =:= 2 ->
            Observer ! {rejected, Id, 2},
            selective_loop(Observer, Phase, Queue);
        {work, Id, Value} when Phase =:= 1, Queue =:= [] ->
            Observer ! {finished, Id, Value * 2},
            selective_loop(Observer, Phase, Queue);
        {work, Id, _} when length(Queue) =:= 2 ->
            Observer ! {rejected, Id, 1},
            selective_loop(Observer, Phase, Queue);
        {work, Id, Value} ->
            case Phase of 1 -> self() ! pump; _ -> ok end,
            selective_loop(Observer, Phase, Queue ++ [{Id, Value}]);
        {become, Mode} when Phase =/= 2, (Mode =:= 0 orelse Mode =:= 1) ->
            case {Mode, Queue} of {1, [_|_]} -> self() ! pump; _ -> ok end,
            selective_loop(Observer, Mode, Queue);
        pump when Phase =:= 1, Queue =/= [] ->
            [{Id, Value}|Rest] = Queue,
            Observer ! {finished, Id, Value * 2},
            case Rest of [] -> ok; _ -> self() ! pump end,
            selective_loop(Observer, Phase, Rest);
        {reply, Id, Value} ->
            Observer ! {reply_seen, Id, Value},
            selective_loop(Observer, Phase, Queue);
        query ->
            Observer ! {status, Phase, length(Queue)},
            selective_loop(Observer, Phase, Queue);
        stop when Phase =/= 2 ->
            [Observer ! {rejected, Id, 2} || {Id, _} <- Queue],
            Observer ! stopped,
            selective_loop(Observer, 2, []);
        terminate -> ok;
        _ -> selective_loop(Observer, Phase, Queue)
    end.
```

[Исходник](examples/erlang/110_become_selective_stash.erl)

## Вывод

Во всех трёх решениях отложена только работа. Если поместить в ту же очередь команду снятия паузы, обработчик не сможет возобновить работу. В примере очередь живёт в памяти, а входной канал Go остаётся открыт до завершения остановки.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 1364 | 65 |
| Go | 936 | 43 |
| Erlang | 1120 | 36 |

[Как считать символы](../COMPARISON_METHODOLOGY.ru.md)

## Источники

- [Erlang gen_statem behavior](https://www.erlang.org/doc/system/statem.html)
- [Go specification: select](https://go.dev/ref/spec)

[Передача сообщений в LMX](../MESSAGE_HTTP_PROFILE.md)
