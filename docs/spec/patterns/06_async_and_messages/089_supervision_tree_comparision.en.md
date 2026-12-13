# 089. Supervision Tree

A parent monitors its direct child and restarts it after failure within a defined limit.

## Example

The child fails on the first run and succeeds on the second. One restart is allowed; a further failure stops recovery.

**Result** — Two distinct child identities are created; a successful child is not restarted.

Budget policies differ: LMX/Go allow one restart over the lifetime of the example, while OTP allows one per 60 seconds. The scenario runs within this window. Recovery of external effects and job retries are separate concerns.

## LMX

```lmx
SupervisorMessage:
    int: failed
    int: restarts := 0
    @: template
    @: lifecycle
    @: child := 0
    stopped:
        if: failed = 0
            return
        if: node\int\restarts >= 1
            lifecycle\reportExhausted()
            return
        node\int\restarts += 1
        node\@\child := lifecycle\startChild(template)
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

lifecycle.startChild(template):MessageAddress explicitly creates a new direct child with a copy of the template and its own arena; reportExhausted():void reports failure to the parent. The lifecycle provider delivers stopped once, only for the current child and after its complete termination; events from earlier generations do not reach this handler. child is an application reference, not an alternative membership registry. The Erlang excerpt consists of callbacks for a -behaviour(supervisor) module; WorkerModule supplies start_link/0.

[Standalone listing](examples/lmx/089_supervision_tree.lm3)

## Go

```go
func Supervise(run func() error) error {
    for attempt:=0; attempt<2; attempt++ {
        done := make(chan error, 1)
        go func() { done <- run() }()
        err := <-done
        if err == nil { return nil }
        if attempt == 1 { return err }
    }
    return nil
}
```

Go excerpt; imports are listed where needed; the package/harness is omitted. lifecycle.startChild(template):MessageAddress explicitly creates a new direct child with a copy of the template and its own arena; reportExhausted():void reports failure to the parent. The lifecycle provider delivers stopped once, only for the current child and after its complete termination; events from earlier generations do not reach this handler. child is an application reference, not an alternative membership registry. The Erlang excerpt consists of callbacks for a -behaviour(supervisor) module; WorkerModule supplies start_link/0.

[Standalone listing](examples/go/089_supervision_tree.go)

## Erlang

```erlang
start_link(WorkerModule) -> supervisor:start_link(?MODULE, WorkerModule).
init(WorkerModule) ->
    Flags = #{strategy => one_for_one, intensity => 1, period => 60},
    Child = #{id => worker, start => {WorkerModule,start_link,[]},
              restart => transient, shutdown => 5000, type => worker},
    {ok,{Flags,[Child]}}.
```

Erlang functions for a single module; -module/-export and the launching test are omitted. lifecycle.startChild(template):MessageAddress explicitly creates a new direct child with a copy of the template and its own arena; reportExhausted():void reports failure to the parent. The lifecycle provider delivers stopped once, only for the current child and after its complete termination; events from earlier generations do not reach this handler. child is an application reference, not an alternative membership registry. The Erlang excerpt consists of callbacks for a -behaviour(supervisor) module; WorkerModule supplies start_link/0.

[Standalone listing](examples/erlang/089_supervision_tree.erl)

## Comparison

LMX uses the standard direct-parent relationship; the restart strategy remains application logic. Erlang OTP provides a mature supervisor; the Go example implements a short, bounded controller.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 205 | 14 |
| Go | 181 | 10 |
| Erlang | 269 | 6 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Erlang — Supervisor Behaviour](https://www.erlang.org/doc/system/sup_princ.html) — A parent monitors its direct child and restarts it after failure within a defined limit.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
