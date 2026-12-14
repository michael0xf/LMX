# Shared catch DATA and ordinary handler calls

The canonical LMX source is
[`catch_shared_handlers.lmx`](../../docs/spec/examples/catch_shared_handlers.lmx).
Its exact mirror and a separate lexical-access fixture are tracked in
[`pending.json`](pending.json). Both are DATA fragments: an already running R0
or test handler loads the graph and makes the recorded ordinary LMX call.
There is no special host-selected entry or invented parser output.

All production parser, admission, build and runtime observations are **NOT_RUN**.
`check_sources.py` checks bytes, hashes and literal source anchors only. It does
not parse, compile, interpret or simulate LMX.

## Ordinary calls

The `Read`, `Double` and `Chain` CODE nodes share their actual parent,
`SharedHandlers\run\catch`. Their header declares one input, `value :int 0`,
and a result, `return: int`. Each call owns its input and CODE locals.

`CatchExamples\ordinary()` calls `Chain(3)`. The local `saved` in `Chain` is 3.
`Double(value + 1)` receives 4, saves 4 locally, doubles its own input to 8 and
returns 12. Back in `Chain`, both `value` and `saved` still hold 3. The omitted
input of `Read()` takes its value from the active `Chain` frame. The result is
**12 + 3 + 3 = 18**. These calls leave the source initializer
`SharedHandlers\run\catch\value` at 0 and skip the enclosing `run`.

`CatchExamples\omitted()` calls `Read()` with no active frame for that header.
Its default is **0**. The caller's unrelated CODE local `value` holds 100.
`reference()` takes a reference to `Double` and calls it with 4, yielding **12**.
`initialPass()` calls the enclosing `run`, skips the three handler bodies and
returns **41**.

## Failure delivery

`CatchDelivery\run` resets the explicitly initialized graph place
`CatchDeliveryState\trace` and calls `raise(selected)` directly. Each method
gets its own `selected` input from the common `CatchDelivery` header. The
three handlers share the input declaration `value :int 9`. Every delivered
payload is 1. `First`, `Second` and `Third` append 1, 2 and 3 respectively to the trace.
Only the selected body executes; after the **whole catch**, the following
ordinary statement adds 100. The four specified observations are:

| Ordinary LMX test call | Failure | Specified result |
| --- | --- | ---: |
| `CatchExamples\noFailure()` | none | 100 |
| `CatchExamples\firstFailure()` | `First(1)` | 101 |
| `CatchExamples\secondFailure()` | `Second(1)` | 102 |
| `CatchExamples\thirdFailure()` | `Third(1)` | 103 |

The default 9 differs from the delivered actual 1. It also makes accidental
execution of a handler on the no-failure path observable in the trace.

These serial scenarios reset a graph observation explicitly. They do not claim
concurrent sharing of that graph place. Failure delivery selects the named
handler in its enclosing block and preserves that mode's continuation. An
explicit ordinary call instead returns to its own caller; it does not perform
failure selection, unwind a throwing call or enter a landing-pad continuation.

## Free lexical access while the owner frame is active

`src/no_code_local_capture.lmx` retains its historical filename, but its
current expected result is **7**. `secret` is a local of `NoCapture\run`;
`Probe` has no declaration that would shadow it. The ordinary nested call
therefore reads the active lexical owner's local. No `context` modifier or
special closure rule is required. A CODE reference by itself does not retain
a completed frame. The former refusal contradicted the common lexical rule
and is not carried forward as an expected error.

Run the source-only check from the project root:

```sh
python tests/catch_groups/check_sources.py
```
