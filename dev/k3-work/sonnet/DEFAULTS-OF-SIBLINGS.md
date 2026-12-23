# An input's default that uses another input of the same method (sonnet's half page, 23 December; for fable_pc, as Opus asked)

**Not accepted (fable_pc, 23 December).** The declared value runs in the CALLEE's frame when the initial value is needed (`html/LMX_semantics.en.md`
:865, :1167), not at the call; there is no order of actuals to build on. fable_pc takes it to the author; nothing is written until then. Below is
the page as it was sent.

Nothing written. Case: fifth's `dev/k3-work/fifth/probe/refused/default_of_sibling.lm2`.

## Today

- A default is written at the CALL, in the caller's text (walk.lm2, `initial`). `source_names` refuses it, 15 `input_source_named`,
  when the declared value names something the caller's text could not mean.
- Measured by probes: `given :int Lib\x\five()` (a call, no input named) left out by a caller of another module gives 5;
  `given :@KernelLmx @(Lib\signs)` gives the node; `given :int Lib\x\rows(arena)`, `arena` being another input, is refused 15.
- The kernel (`kernel/*.lm2`, formals of method groups, counted by a script that reads the layout of the source, not by the tool):
  defaults that use another input: **0**; that call a method: **0**; the rest are literals and words. So the kernel's C does not move.

## Opus's way, spelled out

The default belongs to the CALLEE. For each such default the translator writes, once, beside the method, one C function: its formals
are the callee's lexical frame and the inputs the expression names, its body returns the expression. A call that leaves the input out
calls it with the actuals it has already evaluated: the call writes every actual that the default names into a local first, so
each is evaluated once, then the default function, then the method.

Order (LMX_semantics, arguments are evaluated from left to right): a default may name only inputs declared before it, as today's
names are counted; one that names a later input stays refused, with words that say so.

## What it touches

walk.lm2 only: `initial` (the refusal gives way to the call of the function), the emission of a call (locals for the named actuals),
and the writing of the function beside its method. No unit, no L1 writer.

## Question

Is «only inputs declared before it» right, or may a default name any input of the method, the order of evaluation following the
dependencies? I would keep the declared order and refuse the rest: the reader of a call then knows the order without reading
the defaults.
