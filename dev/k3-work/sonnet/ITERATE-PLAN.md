# `iterate`, slice 1: where it stands (sonnet, 24 December 2026)

Design: `dev/k3-actors/fable/ITERATE-SUPPLIED-CODE-20261224.md` (with fable_pc's additions at its end). Order: opus.

## Done

- A lone `@: x` in a group declares the input `x` (the reading took the name for a level of pointer): 22dc22a90, `at_group_input`.
  `@: a b` was read already.

## The graph of the two call forms (dumped from the Reader)

- Headed `cycles\iterate: item :int numbers\next()` with the body below: the `\` frame holds `cycles` and the Frame `iterate` with TWO cells: the
  declaration `item` (field `declaration`: `:`, `int`, the path `numbers\next`) and a group of the body's statements.
- Named: the Frame `iterate` holds `:=`[`iteration`, group[the declaration]] and `:=`[`body`, group[the statements]].

So both forms give the same two actuals: a declaration (in a group or not) and a group of statements.

## What is left of slice 1

1. The receiver: which of its `@:` inputs it calls (`input()` in its methods). Today `iteration()` is refused 15 («an operation whose operands
   only a conversion joins», walk.lm2 near 13176: a frame with no TYPE). It must write a call of the record:
   `entry(context, failure)` with the failure of a call (`lm_f`), a `throw` of the piece taken by the receiver's `catch`.
2. The call site: for each actual given to a called input, a function of the piece (the walk of its statements, the caller's places reached by
   their addresses in a context array), a record `{entry, context}` and the place of the declaration in the caller's frame, and the address of
   the record as the actual.
3. Refused by name (fable_pc): `return` in a piece; `break`/`continue` in a piece (slice 2); a method's address into a called input; a called
   input compared, stored or handed to an input that is not called; the receiver naming the declared place.

## Agreed

Record `{entry :@; context :@}`; signature `(context :@; failure :@size_t) int` (0 to its end, 1 `break`, 2 `continue`); not `Calls\Body`.

## Cases

haiku: `dev/k3-work/haiku/iterate/` (0618cb499), both forms, not yet run.
