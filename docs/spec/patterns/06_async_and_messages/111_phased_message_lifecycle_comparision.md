# 111. Phased Message Lifecycle

Родитель завершает работу поэтапно. Ему нужно получить результаты дочерних задач и дождаться их остановки, пока он сам ещё принимает сообщения.

## Пример

Две дочерние задачи получают `drain` и начинают записывать оставшиеся данные. Пока идёт запись, они отвечают на запросы состояния. Каждая освобождает занятый ресурс и отвечает `drained`.

Родитель ждёт оба ответа и просит остановить дочерние задачи. Только после двух уведомлений `stopped` он отправляет **один итоговый результат** и завершает собственную работу.

## LMX

**Статус:** Целевая запись OCC ещё не проверена с новым P0; квадратные обращения дочернего Message сохранены исторически до проверки владельца и номеров вхождений.

Поле `phase` последовательно принимает значения 0, 1, 2 и 3. В фазах 1 и 2 родитель продолжает отвечать на `query`. Идентификатор ребёнка и номер поколения `epoch` не позволяют повторному или устаревшему уведомлению уменьшить счётчик второй раз. При ошибке записи ресурсы также освобождаются, а итог сообщает об отказе.

```lmx
# OCC target is unverified; child occurrence indices retain the historical square form.
# A live parent drains, requests child close, then closes itself safely.
PhasedParentMessage:
    int: childId
    i64: epoch
    int: ok
    @: first second lifecycle events
    i64: generation := 1
    int:
        phase := 0
        failed := 0
        pendingDrain := 2
        pendingStop := 2
    []int:
        drainedSeen := [0 0]
        stoppedSeen := [0 0]
    beginStop:
        if: node\(2)int\phase != 0
            return
        node\(2)int\phase := 1
        post:
            ask:
                first\drain(epoch := node\(1)i64\generation)
                second\drain(epoch := node\(1)i64\generation)
    drained:
        if: node\(2)int\phase != 1 || epoch != node\(1)i64\generation || childId < 0 || childId > 1
            return
        if: node\[]int\drainedSeen[childId] = 1
            return
        node\[]int\drainedSeen[childId] := 1
        if: ok != 1
            node\(2)int\failed := 1
        node\(2)int\pendingDrain -= 1
        if: node\(2)int\pendingDrain = 0
            node\(2)int\phase := 2
            lifecycle\requestChildrenClose(node\(1)i64\generation)
    stopped:
        if: node\(2)int\phase != 2 || epoch != node\(1)i64\generation || childId < 0 || childId > 1
            return
        if: node\[]int\stoppedSeen[childId] = 1
            return
        node\[]int\stoppedSeen[childId] := 1
        node\(2)int\pendingStop -= 1
        if: node\(2)int\pendingStop = 0
            node\(2)int\phase := 3
            events\finished(1 - node\(2)int\failed)
            lifecycle\requestOwnerClose()
    query:
        events\status(node\(2)int\phase node\(2)int\pendingDrain node\(2)int\pendingStop)

PhasedChildMessage:
    i64: epoch
    int: ok value
    @: parentAddress selfAddress native events
    int: childId
    i64: generation := 1
    int: phase := 0
    work:
        if: node\[3]int\phase != 0
            events\rejected()
            return
        events\value(value * 2)
    drain:
        if: node\[3]int\phase != 0 || epoch != node\[1]i64\generation
            return
        node\[3]int\phase := 1
        native\beginFlush(node\[1]i64\generation selfAddress)
    flushed:
        if: node\[3]int\phase != 1 || epoch != node\[1]i64\generation
            return
        native\releaseCompleted()
        node\[3]int\phase := 2
        post:
            ask:
                parentAddress\drained(childId := node\[2]int\childId, epoch := node\[1]i64\generation, ok := ok)
    query:
        events\childStatus(node\[2]int\childId node\[3]int\phase)
```

[Исходник](examples/lmx/111_phased_message_lifecycle.lm3)

## Go

Go отмечает поступившие ответы в массивах. В Erlang о завершении процесса сообщает монитор через `DOWN`. В LMX сведения о завершении приходят от службы, которая управляет временем жизни задач.

```go
type PhaseEvent struct { Kind, Child, Value int; Epoch int64; OK bool }
type ParentPorts struct {
    Drain func(int, int64)
    CloseChildren func(int64)
    CloseOwner func()
    Finished func(bool)
    Status func(int, int, int)
}
func RunPhaseParent(in <-chan PhaseEvent, epoch int64, p ParentPorts) {
    phase, drain, stop := 0, 2, 2
    failed := false
    var drained, stopped [2]bool
    for e := range in {
        switch e.Kind {
        case 0:
            if phase != 0 { continue }
            phase = 1; p.Drain(0, epoch); p.Drain(1, epoch)
        case 1:
            if phase != 1 || e.Epoch != epoch || e.Child < 0 || e.Child > 1 || drained[e.Child] { continue }
            drained[e.Child] = true; failed = failed || !e.OK; drain--
            if drain == 0 { phase = 2; p.CloseChildren(epoch) }
        case 2:
            if phase != 2 || e.Epoch != epoch || e.Child < 0 || e.Child > 1 || stopped[e.Child] { continue }
            stopped[e.Child] = true; stop--
            if stop == 0 { phase = 3; p.Finished(!failed); p.CloseOwner() }
        case 3:
            p.Status(phase, drain, stop)
        }
    }
}
type ChildPorts struct {
    Flush func(int64)
    ReleaseCompleted func()
    Drained func(int, int64, bool)
    Value func(int)
    Rejected func()
    Status func(int, int)
}
func RunPhaseChild(in <-chan PhaseEvent, id int, epoch int64, p ChildPorts) {
    phase := 0
    for e := range in {
        switch e.Kind {
        case 0:
            if phase != 0 { p.Rejected() } else { p.Value(e.Value * 2) }
        case 1:
            if phase == 0 && e.Epoch == epoch { phase = 1; p.Flush(epoch) }
        case 2:
            if phase == 1 && e.Epoch == epoch {
                p.ReleaseCompleted(); phase = 2; p.Drained(id, epoch, e.OK)
            }
        case 3:
            p.Status(id, phase)
        }
    }
}
```

[Исходник](examples/go/111_phased_message_lifecycle.go)

## Erlang

```erlang
phase_parent(A, B, Observer) ->
    RA = monitor(process, A), RB = monitor(process, B),
    phase_loop(A, B, RA, RB, Observer, 1, 0, #{}, #{}, false).
phase_loop(A, B, RA, RB, Observer, Gen, Phase, Drained, Stopped, Failed) ->
    receive
        begin_stop when Phase =:= 0 ->
            A ! {drain, self(), Gen}, B ! {drain, self(), Gen},
            phase_loop(A,B,RA,RB,Observer,Gen,1,Drained,Stopped,Failed);
        {drained, Id, Gen, _} when Phase =:= 1, is_map_key(Id, Drained) ->
            phase_loop(A,B,RA,RB,Observer,Gen,Phase,Drained,Stopped,Failed);
        {drained, Id, Gen, OK} when Phase =:= 1, Id >= 0, Id =< 1 ->
            D = Drained#{Id => true}, F = Failed orelse not OK,
            P = case map_size(D) of
                2 -> A ! stop, B ! stop, 2;
                _ -> 1
            end,
            phase_loop(A,B,RA,RB,Observer,Gen,P,D,Stopped,F);
        {'DOWN', Ref, process, Pid, _} when Phase =:= 2,
              ((Ref =:= RA andalso Pid =:= A) orelse
               (Ref =:= RB andalso Pid =:= B)) ->
            S = Stopped#{Ref => true},
            case map_size(S) of
                2 -> Observer ! {finished, not Failed}, ok;
                _ -> phase_loop(A,B,RA,RB,Observer,Gen,Phase,Drained,S,Failed)
            end;
        query ->
            Observer ! {status, Phase, 2-map_size(Drained), 2-map_size(Stopped)},
            phase_loop(A,B,RA,RB,Observer,Gen,Phase,Drained,Stopped,Failed);
        _ -> phase_loop(A,B,RA,RB,Observer,Gen,Phase,Drained,Stopped,Failed)
    end.
phase_child(Id, Gen, Observer, Flush, Release) ->
    phase_child_loop(Id,Gen,Observer,Flush,Release,0,undefined).
phase_child_loop(Id,Gen,Observer,Flush,Release,Phase,Parent) ->
    receive
        {work, Value} when Phase =:= 0 ->
            Observer ! {value, Value*2},
            phase_child_loop(Id,Gen,Observer,Flush,Release,Phase,Parent);
        {work, _} ->
            Observer ! rejected,
            phase_child_loop(Id,Gen,Observer,Flush,Release,Phase,Parent);
        {drain, From, Gen} when Phase =:= 0 ->
            Flush(Gen, self()),
            phase_child_loop(Id,Gen,Observer,Flush,Release,1,From);
        {flushed, Gen, OK} when Phase =:= 1 ->
            Release(), Parent ! {drained, Id, Gen, OK},
            phase_child_loop(Id,Gen,Observer,Flush,Release,2,Parent);
        query ->
            Observer ! {child_status,Id,Phase},
            phase_child_loop(Id,Gen,Observer,Flush,Release,Phase,Parent);
        stop when Phase =:= 2 -> ok;
        _ -> phase_child_loop(Id,Gen,Observer,Flush,Release,Phase,Parent)
    end.
```

[Исходник](examples/erlang/111_phased_message_lifecycle.erl)

## Вывод

Успешная запись и фактическое завершение — два разных события. В примере обе задачи живы в момент начала остановки и каждая заканчивает запись. Если процесс аварийно завершился, решение о перезапуске принимает [отдельный механизм надзора](089_supervision_tree_comparision.md).

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 1785 | 76 |
| Go | 1233 | 55 |
| Erlang | 1858 | 52 |

[Как считать символы](../COMPARISON_METHODOLOGY.ru.md)

## Источники

- [Erlang supervisor behavior](https://www.erlang.org/doc/system/sup_princ.html)
- [Go pipelines and cancellation](https://go.dev/blog/pipelines)

[Передача сообщений в LMX](../MESSAGE_HTTP_PROFILE.md)
