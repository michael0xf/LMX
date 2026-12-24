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

## A Structure of a method's body called by its name (opus, 24 December: mine; before the pieces)

`run: total :int 0; bump: total += 1; bump()` is 15 `call_method bump` today, with `return: int` in `bump` too.

- The lookup of a bare callee asks the method's group and above (walk.lm2 ~11071-11084), never the method's body: that is the 15.
- A method's group is taken to be its parent, and the group's declarations are the formals of the call (43 sites in walk.lm2, 14 in
  unit.lm2). A body Structure's parent is the body itself: taken so, `total` would be a formal of `bump`, a copy, against the book :3761.
  For the addresses opus asks (`lm_x[0]`), `bump` must be its own group with no formals, its owners starting at its parent (the writer of
  hidden places at a call takes `callee\parent\parent`, walk.lm2 ~12822, and must take `callee\parent` there).
- A simpler projection, not taken without opus: write the Structure's statements out at each call in a block of the same function (the
  places are the activation's own with no addresses; `return` becomes a jump to the end of that block; a self-call is refused).

## State, 24 December, morning

The receiver's side is in main (0b3e55819): `x()` on an `@:` input calls the record {entry, context} (Calls\piece_record_failure); test
piece_call. group_of is in main too. Failure numbers (opus, fable_pc): one list per receiver, the names of its `catch:` containers in
written order, each once; later its `throws:` names after them; a name in neither refused where the piece is written. A body declares no
Structure (opus): iterate's pieces are the only code handed over.

Next, the caller's side. Where it goes: the actuals of a call are written at walk.lm2 ~12665 (`values[at]` by
state_slot_text_to_int\node), after binding (~12618-12657; a second writer ~13840-13960). A declaration or a group given to a called
`@:` input must there become the record's address, with the piece function and the record written before the call statement; then the
receiver's catch dispatch for failures.
