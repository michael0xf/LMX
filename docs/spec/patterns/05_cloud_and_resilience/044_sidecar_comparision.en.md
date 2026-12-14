# 044. Sidecar

Support processing runs alongside the application in a separate process with a shared lifecycle.

## Example

The application sends record 7 to a local logging sidecar, which writes it to the sink.

**Result** — The sink contains one record, 7. Terminating the deployment closes both the application and the sidecar.

Deployment and the IPC codec are specified by the profile contract and are not implemented in the listing. Without a separate process, this listing describes a helper actor rather than a complete Sidecar.

## LMX

```lmx
AppMessage:
    record :int
    sidecar :@
    run:
        post:
            ask:
                sidecar\append(record(record :=))

LogSidecarMessage:
    record :int
    sink :@
    append:
        sink\write(record)
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

sink.write(int): void is a supplied append-only sink. sendLocal/post creates a message decoded by the sidecar. In LMX, the sidecar is a Message in another process and is addressed through a local HTTP endpoint. The Go channel and C# enumerable here are adapters for decoded IPC input, not proof of a separate process.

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

## Comparison

The main code is small in every language; the defining part of Sidecar is deployment: two processes/containers, a shared lifecycle, and an endpoint. A local child Message in one process has weaker isolation.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 134 | 12 |
| Go | 130 | 4 |
| C# | 204 | 5 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Sidecar](https://learn.microsoft.com/en-us/azure/architecture/patterns/sidecar) — Support processing runs alongside the application in a separate process with a shared lifecycle.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
