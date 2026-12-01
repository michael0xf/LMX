# Shared catch DATA and ordinary handler calls

The canonical LMX source is
[`catch_shared_handlers.lmx`](../../docs/spec/examples/catch_shared_handlers.lmx).
Its exact mirror and the separate negative fixture are tracked in
[`pending.json`](pending.json). Both are DATA fragments: an already running R0
or test handler loads the graph and makes the recorded ordinary LMX call.
There is no special host-selected entry or invented parser output.

All production parser, admission, build and runtime observations are **NOT_RUN**.
`check_sources.py` checks bytes, hashes and literal source anchors only. It does
not parse, compile, interpret or simulate LMX.

## Ordinary calls

The `Read`, `Double` and `Chain` CODE nodes share their actual parent,
`SharedHandlers\run\catch`. Their one input is `int: value 0`, and their common
result description is `return: int`.

`CatchExamples\ordinary()` explicitly calls `Chain(3)`. That call's local
`saved` is 3. The nested `Double(value + 1)` receives 4 in the same active DATA
place, retains its own CODE-local `saved = 4`, changes the DATA value to 8 and
returns 12. `Read()` receives no new actual and sees that retained 8. The outer
CODE-local remains 3, so the specified result is **23**. This checks ordinary
argument admission over reused DATA as well as separate CODE-local places.
Calling these paths does not execute the containing `SharedHandlers\run`.

`CatchExamples\omitted()` is a **separate fresh-context observation**: no active
`SharedHandlers\run\catch` DATA may be retained by its caller. `Read()` then
obtains its default 0; the caller's ordinary, unmarked CODE-local `value = 100`
does not override it. This is not a promise to reset DATA between arbitrary
calls. `reference()` checks the same parent/result contract through an ordinary
reference, with specified result **12**. `initialPass()` calls the containing
`run` itself and specifies **41**, with all three handler bodies skipped;
erroneously entering `Read` would return 0 instead.

## Failure delivery

`CatchDelivery\run` resets the explicitly initialized graph place
`CatchDeliveryState\trace`, calls `CatchSignal\raise` and has one catch with
three named handlers and shared input `int: value 9`. Every delivered payload
is 1. `First`, `Second` and `Third` append 1, 2 and 3 respectively to the trace.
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

## No implicit CODE-local capture

`src/no_code_local_capture.lmx` is a separate negative source. `secret` is a
local of `NoCapture\run`, not DATA of `Probe` and not `dynamic`. The explicit
call of `NoCapture\run\catch\Probe()` cannot read that caller local through
a hidden lexical closure. Its expected property is rejection of the
unresolved ordinary name in that call's checking/execution path, never a
successful result of 7. No exact diagnostic text, parser refusal, exit code
or implementation stage is fabricated.

Run the source-only check from the project root:

```sh
python tests/catch_groups/check_sources.py
```
