# 044. Sidecar

Support processing runs alongside the application in a separate process with a shared lifecycle.

## Shared scenario

The application sends record 7 to a local logging sidecar, which writes it to the sink.

**Expected observation:** The sink contains one record, 7. Terminating the deployment closes both the application and the sidecar.

**Comparison boundary:** Protocol and ports. Deployment and the IPC codec are specified by the profile contract and are not implemented in the listing. Without a separate process, this listing describes a helper actor rather than a complete Sidecar.

## LMX

```lmx
AppMessage:
    int: record
    @: sidecar
    run:
        post:
            ask:
                sidecar\append(record := record)

LogSidecarMessage:
    int: record
    @: sink
    append:
        sink\write(record)
```

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. sink.write(int): void is a supplied append-only sink. sendLocal/post creates a message decoded by the sidecar. In LMX, the sidecar is a Message in another process and is addressed through a local HTTP endpoint. The Go channel and C# enumerable here are adapters for decoded IPC input, not proof of a separate process.

[Standalone listing](examples/lmx/044_sidecar.lm3)

## Go

```go
func App(record int, sendLocal func(int)) { sendLocal(record) }
func Sidecar(in <-chan int, write func(int)) {
    for record := range in { write(record) }
}
```

sink.write(int): void is a supplied append-only sink. sendLocal/post creates a message decoded by the sidecar. In LMX, the sidecar is a Message in another process and is addressed through a local HTTP endpoint. The Go channel and C# enumerable here are adapters for decoded IPC input, not proof of a separate process. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/044_sidecar.go)

## C#

```csharp
static void App(int record, System.Action<int> sendLocal) => sendLocal(record);
static void Sidecar(System.Collections.Generic.IEnumerable<int> input,
                    System.Action<int> write) {
    foreach (int record in input) write(record);
}
```

sink.write(int): void is a supplied append-only sink. sendLocal/post creates a message decoded by the sidecar. In LMX, the sidecar is a Message in another process and is addressed through a local HTTP endpoint. The Go channel and C# enumerable here are adapters for decoded IPC input, not proof of a separate process. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/044_sidecar.cs)

## LMX walkthrough

LMX: a structure with the Message suffix is a template for a separate executable Message. The host explicitly creates its Thread with its own arena; remote calls are allowed through post/the HTTP profile. Each handler runs in its owner's sequential lane. This is the handler core, not a complete runnable server. Shared scaffolding and its cost are described in MESSAGE_HTTP_PROFILE.md. sink.write(int): void is a supplied append-only sink. sendLocal/post creates a message decoded by the sidecar. In LMX, the sidecar is a Message in another process and is addressed through a local HTTP endpoint. The Go channel and C# enumerable here are adapters for decoded IPC input, not proof of a separate process.

## Comparison

The main code is small in every language; the defining part of Sidecar is deployment: two processes/containers, a shared lifecycle, and an endpoint. A local child Message in one process has weaker isolation.

### Asynchronous boundary

The application protocol runs in ordinary Message turns. post already provides addressed invocation, correlation, and handler delivery; a second scheduler is unnecessary. post does not implement this protocol's queue, transaction, cancellation barrier, or external I/O provider: explicitly declared ports retain their contracts.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 132 | 12 |
| Go | 130 | 4 |
| C# | 204 | 5 |

The count includes all displayed code and comments; only whitespace characters are excluded. This is the size of the listing, not its speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The primary sizes and ratios retain all the text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Auxiliary processing runs beside the application in a separate process with a shared deployment lifecycle.

**Scenario.** The application sends record 7 to a local logging sidecar, which writes it to a sink.

**Expected observation.** The sink contains one record 7. Deployment shutdown closes both app and sidecar.

**LMX.** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. sink.write(int): void is a supplied append-only sink. sendLocal/post creates a letter decoded by the sidecar. In LMX the sidecar is a Message in a separate process reached through a local HTTP endpoint. Go channel and C# enumerable represent decoded IPC input, not proof of process isolation.

**Comparison.** The core is small in every language; Sidecar is primarily deployment: two processes/containers, one lifecycle and an endpoint. A child Message in the same process provides weaker isolation.

**Scope and limitations.** Deployment and the IPC codec are specified by the profile contract and are not implemented by the listing. Without a separate process the listing describes an auxiliary actor, not a full Sidecar.

The shown application protocol runs on existing Message turns. post already supplies addressed invocation, reply correlation and handler delivery; it needs no second scheduler here. It does not supply this protocol’s queue, transaction, cancellation barrier or external I/O provider. Those explicitly declared ports retain their stated contracts; this listing is not a hidden implementation of an entire networking/storage library.

### Dependencies and execution boundaries

- **LMX:** LMX: a structure suffixed Message is a template for a separately created executable Message. The host explicitly creates its Thread and arena; addressed calls use post or the HTTP profile. Handlers run on the owner serial lane. This is a handler core, not a complete runnable server. Shared integration and its cost are documented in MESSAGE_HTTP_PROFILE.md. sink.write(int): void is a supplied append-only sink. sendLocal/post creates a letter decoded by the sidecar. In LMX the sidecar is a Message in a separate process reached through a local HTTP endpoint. Go channel and C# enumerable represent decoded IPC input, not proof of process isolation.
- **Go:** sink.write(int): void is a supplied append-only sink. sendLocal/post creates a letter decoded by the sidecar. In LMX the sidecar is a Message in a separate process reached through a local HTTP endpoint. Go channel and C# enumerable represent decoded IPC input, not proof of process isolation. This Go fragment uses supplied functions/interfaces; package and test entry are shared harness.
- **C#:** sink.write(int): void is a supplied append-only sink. sendLocal/post creates a letter decoded by the sidecar. In LMX the sidecar is a Message in a separate process reached through a local HTTP endpoint. Go channel and C# enumerable represent decoded IPC input, not proof of process isolation. This C# fragment uses supplied delegates; namespace and test entry are shared harness.

## Sources

- [Microsoft Azure — Sidecar](https://learn.microsoft.com/en-us/azure/architecture/patterns/sidecar) — Support processing runs alongside the application in a separate process with a shared lifecycle.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The LMX runtime is absent from the documentation archive; execution is not claimed. Applicable separate checks of the reference languages and source files are recorded in the [shared report](../VALIDATION.md).
