# 089. Supervision Tree

A parent monitors its direct child and restarts it after failure within a defined limit.

## Common scenario

The child fails on the first run and succeeds on the second. One restart is allowed; a further failure stops recovery.

**Expected observation:** Two distinct child identities are created; a successful child is not restarted.

**Comparison boundary:** Protocol and ports. Budget policies differ: LMX/Go allow one restart over the lifetime of the example, while OTP allows one per 60 seconds. The scenario runs within this window. Recovery of external effects and job retries are separate concerns.

## LMX

```lmx
SupervisorMessage:
    int: failed
    int: restarts 0
    @: template
    @: lifecycle
    @: child 0
    stopped:
        if: failed = 0
            return
        if: node\restarts >= 1
            lifecycle\reportExhausted()
            return
        node\restarts += 1
        node\child := lifecycle\startChild(template)
```

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. lifecycle.startChild(template):MessageAddress explicitly creates a new direct child with a copy of the template and its own arena; reportExhausted():void reports failure to the parent. The lifecycle provider delivers stopped once, only for the current child and after its complete termination; events from earlier generations do not reach this handler. child is an application reference, not an alternative membership registry. The Erlang excerpt consists of callbacks for a -behaviour(supervisor) module; WorkerModule supplies start_link/0.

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

## LMX analysis

LMX uses separate executable Message instances, each with its own arena and sequential turns. The host explicitly launches the templates; addressed calls use the common post mechanism, and the remote profile uses the described HTTP transport. The complete integration contract is in MESSAGE_HTTP_PROFILE.md. This is an author-provided protocol/core example, not a runtime fixture checked by the parser. lifecycle.startChild(template):MessageAddress explicitly creates a new direct child with a copy of the template and its own arena; reportExhausted():void reports failure to the parent. The lifecycle provider delivers stopped once, only for the current child and after its complete termination; events from earlier generations do not reach this handler. child is an application reference, not an alternative membership registry. The Erlang excerpt consists of callbacks for a -behaviour(supervisor) module; WorkerModule supplies start_link/0.

## Comparison

LMX uses the standard direct-parent relationship; the restart strategy remains application logic. Erlang OTP provides a mature supervisor; the Go example implements a short, bounded controller.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed calls, correlation, and handler delivery; no second scheduler is required. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their own contracts.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 205 | 14 |
| Go | 181 | 10 |
| Erlang | 269 | 6 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A parent monitors its direct child and restarts it after failure under a bounded policy.

**Scenario.** The first child launch fails and the second succeeds. Allow one restart; a second failure stops recovery.

**Expected observation.** Two distinct child identities are created; a successful child is not restarted.

**LMX.** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. lifecycle.startChild(template):MessageAddress explicitly creates a new direct child with copied template and its own arena; reportExhausted():void reports exhaustion to the parent. The lifecycle provider delivers stopped exactly once for the current child and only after full termination; stale notifications from prior generations do not enter this handler. child is an application reference, not an alternative membership registry. The Erlang fragment supplies callbacks for a -behaviour(supervisor) module; WorkerModule provides start_link/0.

**Comparison.** LMX uses ordinary direct parenthood; restart strategy remains application policy. Erlang OTP supplies a supervisor; the Go example implements a small bounded controller.

**Scope and limitations.** Budgets differ: LMX/Go permit one restart over this example lifetime, OTP one per 60 seconds. The scenario runs within that window. External-effect recovery and job redelivery are separate.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX uses separate executable Messages with their own arenas and serial turns. Templates are explicitly launched by the host; addressed calls use post and remote delivery uses the documented HTTP transport. MESSAGE_HTTP_PROFILE.md defines shared integration. This is an original protocol/core example, not a parser-validated runtime fixture. lifecycle.startChild(template):MessageAddress explicitly creates a new direct child with copied template and its own arena; reportExhausted():void reports exhaustion to the parent. The lifecycle provider delivers stopped exactly once for the current child and only after full termination; stale notifications from prior generations do not enter this handler. child is an application reference, not an alternative membership registry. The Erlang fragment supplies callbacks for a -behaviour(supervisor) module; WorkerModule provides start_link/0.
- **Go:** Go fragment; imports are included where needed; package/harness is separate. lifecycle.startChild(template):MessageAddress explicitly creates a new direct child with copied template and its own arena; reportExhausted():void reports exhaustion to the parent. The lifecycle provider delivers stopped exactly once for the current child and only after full termination; stale notifications from prior generations do not enter this handler. child is an application reference, not an alternative membership registry. The Erlang fragment supplies callbacks for a -behaviour(supervisor) module; WorkerModule provides start_link/0.
- **Erlang:** Erlang functions for one module; -module/-export and the test harness are separate. lifecycle.startChild(template):MessageAddress explicitly creates a new direct child with copied template and its own arena; reportExhausted():void reports exhaustion to the parent. The lifecycle provider delivers stopped exactly once for the current child and only after full termination; stale notifications from prior generations do not enter this handler. child is an application reference, not an alternative membership registry. The Erlang fragment supplies callbacks for a -behaviour(supervisor) module; WorkerModule provides start_link/0.

## Sources

- [Erlang — Supervisor Behaviour](https://www.erlang.org/doc/system/sup_princ.html) — A parent monitors its direct child and restarts it after failure within a defined limit.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
