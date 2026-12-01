# Shared Trace in both LMX styles

The [procedural source](../examples/lmx/procedural/084_execute_around.lm3) includes the complete local Around helper. The [functional source](../examples/lmx/084_execute_around.lm3) calls the shared bracket implementation. Both sources reuse one `Trace\lib\eval` and one `Trace\lib\code` and are fully included in their separate comparison columns.

`Trace\lib` declares `x` and `failureMode`. Acquire calls `lib\code(1; 2)`, action calls `lib\code(2; 1)`, and release calls `lib\eval(3)`. The shared failure helper forwards its declared `x` with `eval(x)` before comparing the explicit `failureMode` against `Trace\mode`. The trace update reads and writes `Trace\events` explicitly. No callback-local free `x` or implicit replacement of the mode field supplies these inputs.

The success/action-failure/acquisition-failure observations remain 42123/−123/−1. Acquire/action/release order, the two failure handlers and the cleanup obligation are unchanged. No source is discarded by choosing the shorter style. The comparison does not add a second implementation of the kernel; the procedural helper is the complete direct client approach and the shared generic implementation stays in 098. Runtime LMX: NOT_RUN.
