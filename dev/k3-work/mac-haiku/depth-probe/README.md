# Depth-call probes for examples (27 December 2026)

> **Superseded (27 December).** The inputs of these pairs sit inside the method bodies (`f:` then `x :int`), so a call with an argument is refused for the probe and for the twin alike. examples rewrote the pairs with the inputs as group fields before `return:`, as in `operator_depth/003`: see `dev/k3-work/examples/depth-call/probes`. The files here are kept as the first pass.


Requested by examples (`dev/k3-work/examples/depth-call`). Each probe writes the call with a depth prefix; its twin writes the same call as the named argument `depth := 2`. Nothing is run here, as asked. The twin is the oracle: the two answers must match. No value is asserted in the files.

| pair | what it checks | probe call line | twin call line |
|---|---|---|---|
| 1 | f reads the root field `k` (set above, `k := 9`); the caller `Caller\go` has its own `k` of the same name | `.(2)Probe\Callee\f(1)` | `Probe\Callee\f(1, depth := 2)` |
| 2 | f takes `k` as a `context:` input; the caller declares `context: k :int 3` | `.(2)Probe\Callee\f(1)` | `Probe\Callee\f(1, depth := 2)` |
| 3 | owner record: `Owner` calls `Stranger\call`, which calls `Owner\f` back under depth; f reads the owner's place `n` | `.(2)Probe\Owner\f(x)` | `Probe\Owner\f(x, depth := 2)` |
| 4 | throws, caught: f declares `throws: NotChosen`; `Caller\go` catches it after the call | `value := .(2)Probe\Callee\f(1)` | `value := Probe\Callee\f(1, depth := 2)` |
| 5 | throws, not caught: `Caller\go` declares `throws: copy(@(Probe\Callee\f\throws))` and does not catch | `return: .(2)Probe\Callee\f(1)` | `return: Probe\Callee\f(1, depth := 2)` |
| 6 | the depth call inside a `while` loop | `step := .(2)Probe\Callee\h(i)` | `step := Probe\Callee\h(i, depth := 2)` |
| 7 | the depth call as the first actual of another call | `Probe\Pair\add(.(2)Probe\Callee\h(1), 5)` | `Probe\Pair\add(Probe\Callee\h(1, depth := 2), 5)` |

Pairs 1 to 5 are the four required pairs of the second message (1, 2, 3 and the two throws pairs 4 and 5), and pairs 6 and 7 are the optional loop and nested-call probes of the first message. The `sys.endturn` probe is not written.

**Checks made.** `make_probes.py` writes each pair and asserts that the probe and its twin differ in exactly one line, the call line. All seven pairs pass that check. The files are not parsed or run.

**Forms and sources.**
- The depth prefix is written without a space, `.(2)f(a)`, as in `docs/spec/examples/operator_depth/003` (`.(1 + 9)DepthProbe\apply(right := 5)`). If your probes need a space, say so: only the probe line changes, and the generator writes it.
- The named argument `depth := d` is as in `operator_depth/004` and `OPERATION_FORMS.md:84`.
- `context:` inputs are as in `lmx-dev/kernel-3/tests/context_two_in_group.lm2`.
- `throws:`, `throw:` and `catch:` are as in `dev/k3-work/mac-haiku/models-to-lmx/f3-ternary-slices/programs/f3_03b.lm2`.
- Method return types are written before the method name, as in the same file.
