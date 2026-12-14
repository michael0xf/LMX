# 111. Phased Message Lifecycle

A parent shuts down in stages. It must collect the results of its children and observe their termination while it can still process messages.

## Example

Two children receive `drain` and start flushing their remaining data. They answer status queries while the write is in progress. Each releases its resource and responds with `drained`.

The parent waits for both replies and requests shutdown of its children. Only after receiving two `stopped` notifications does it publish **one final result** and stop itself.

## LMX

**Status:** The OCC target has not been checked with the new P0; the child Message retains historical square selections pending owner and occurrence-index review.

`phase` advances from 0 through 1 and 2 to 3. In phases 1 and 2 the parent can still answer `query`. A child ID and a generation number, `epoch`, prevent duplicate or stale notifications from decrementing a counter twice. A failed flush still releases its resources and produces a failed outcome.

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

[Source](examples/lmx/111_phased_message_lifecycle.lm3)

## Go

Go records the replies in arrays. In Erlang a monitor signals process termination with `DOWN`. In LMX the service managing the children’s lifetimes reports their termination.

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

[Source](examples/go/111_phased_message_lifecycle.go)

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

[Source](examples/erlang/111_phased_message_lifecycle.erl)

## What the example shows

A completed write and a terminated child are two distinct events. Here both children are alive when shutdown begins and both flushes return. If a child crashes, a [supervision policy](089_supervision_tree_comparision.en.md) handles the restart decision.

## Source size

| Language | Non-whitespace characters | Nonblank lines |
| --- | ---: | ---: |
| LMX | 1785 | 76 |
| Go | 1233 | 55 |
| Erlang | 1858 | 52 |

[Counting rules](../COMPARISON_METHODOLOGY.en.md)

## Sources

- [Erlang supervisor behavior](https://www.erlang.org/doc/system/sup_princ.html)
- [Go pipelines and cancellation](https://go.dev/blog/pipelines)

[Message delivery in LMX](../MESSAGE_HTTP_PROFILE.md)
