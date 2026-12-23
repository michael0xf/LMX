# 4. `throws:`, `throw:`, `catch:` (texts, 23 December 2026)

**Accepted by fable_pc**; its two wordings are in.

Blocks 96 and 98. 77 and 78 stop at the same word, but they need the matrix operators first. `S` is `html/LMX_semantics.en.md`. **D** is mine, not his. The kernel was read, not run.

**What he did not name:** hidden formals that carry a failure out of a method, the same means by which the kernel already passes the places of an outer owner. No unwinding of the stack, no record, no table at run.

## His sentences

- S:1673 «`throws` lists failure names, not exception types. For each declared name a caller provides a `catch` or declares outward propagation in its own `throws`; otherwise the call is rejected.»
- His own words on the same: «ЕСЛИ У B НЕТ throws и нет catch то это просто ошибка трансляции» (the journal removed on 2 December, 2026-11-01.md:19; found by mac-sonnet, whose check of this page is
  `dev/k3-work/mac-sonnet/THROWS-CATCH-quotes-20261223.md`: no sentence of his against it).
- S:1686 «The copied fields become its failure description; the written `copy` record remains in the graph.» S:1690 «Every selected operation exposes its finite list of recoverable failures at `target\throws`».
- S:1694 the arguments of `throw` «are evaluated before the current activation is exited under the cleanup rules. The call does not return its ordinary result. The selected catch container receives the payload in its DATA
  with the same argument mapping and checks used by an ordinary call.»
- S:1696 «Its named handler bodies are skipped on the initial straight-line pass. A delivered failure selects only the corresponding body; normal completion then continues after the entire catch container.» S:1700 «A
  handler before a call continues into the following region, so that call can be reached again as a new activation.»
- S:1703 «A block's handler covers calls in its nested statement bodies … it may be written after the call. … Automatic delivery has one handler for a given name at a block level, including across separate catch containers.»
- S:1705 «throwing the same name again from the selected handler proceeds to the enclosing calling context instead of re-entering that handler.»
- S:1723 delivery «enters the selected handler point without adding an ordinary call activation, preserving the surrounding `return`, `break`, and `continue` targets.»

## What the method takes and gives in C (D)

The header of C belongs to a group, so every method of a group that has one with `throws:` gets one hidden formal more, the last, `lm_f :@size_t`; a method that declares nothing is given `0` there. What is written into it: the number of the failure in the method's own list, from 1. For each value a failure carries it gets one more, the address of a place of the TYPE of that
value. `throw:` writes them and returns; the C result is then 0 and nobody reads it.

```c
int l_Greeting_checkedGreeting_<hash>(int value, size_t *lm_f, int *lm_f2_0) {   /* 1 RetryGreeting, 2 SkipGreeting(value) */
    if (value == 0) { *lm_f = 1U; return 0; }
    if (value < 0)  { *lm_f2_0 = value; *lm_f = 2U; return 0; }
    return value;
}
```

The caller has the places as locals (`lm_c`, one for the method), sets it to 0 before the call and asks it after. A value that goes into a place or is returned is held first (`lm_v1 := f(@lm_c)`, the questions, then `x := lm_v1`): a call that fails «does not return its ordinary result», so the place keeps what it held. A failure it handles is a jump to the handler; one it declares itself is written into its own `lm_f` under the number of ITS list, and it returns.
L1 has the label and the jump: `l1_label`, `l1_jump` (`l1_emit_stmt.lm2:751`). `Hello\run`, its first block:

```c
{   goto after_1;                              /* the straight pass goes round the handlers */
  retry_1: first = 1;
  after_1: ;
    lm_c = 0U; l_Greeting_checkedGreeting_<hash>(first, &lm_c, &lm_v2_0);
    if (lm_c == 1U) goto retry_1;
    if (lm_c == 2U) { badValue = lm_v2_0; goto skip_3; }   /* the outer block's catch */
}
```

The whole of `Hello\run` written so by hand in C and compiled here by TinyCC and by clang gives 12 with four calls, and for `first := -3` one call and `observed` −3.

## What is known at translation

- The list: the names under `throws:`, and for `copy(@X)` the fields of X, at any depth of such copies. X may be a list or the `throws` of a method.
- The TYPEs of the values: from the `throw:` statements of the method, and for a name that comes from below, from the method it calls.
- The handler of each name at each call: the `catch` containers of the block of the call, wherever they stand in it, then of the block around it, to the body of the method. A CALL inside a handler that fails with the handler's own name is looked for in the blocks around the handler's, not in the handler (S:1705). A `throw:` written in a handler leaves
  the method the handler stands in and goes to that method's caller, so the method has to declare the name.
- A `throw:` leaves its own method (S:1694), so the `catch` of the same body does not take it.

## Where in the kernel

- `Builder\arena_word_to_int\statement` tells the words of statements: `throw`, `throws`, `catch` join them. Today `throws:` is walked as a call, and the refusal is `call_method throws`.
- `walk.lm2` `statement` (`:3458`): `throws:` writes nothing; `catch:` writes the jump, the bodies with their labels and the end; `throw:` the stores and the return.
- The call: the hidden formals stand after those of the owners (`hidden`, `:9212` for the call, `:5143` for the header).
- **Where a call that can fail is written first** (the order of the work, not a rule of the language: such a call may stand anywhere): a statement of its own; the whole right side of `:=`, of `x :T …` and of `return:`; an arm of a `?:` in one of these. There nothing is computed after it, so one question after the
  statement is enough. Inside a larger expression (`5 / f()`, `f() + g()`) the rest would be computed with a result that is none: not written yet. The general form it will take: the call is taken out
  into a statement of its own before the statement that holds it (C gives the operands no order, so the order the translator takes is a lawful one); under the right side of `&&` or `||` and in an arm of `?:` it goes into the `if` that
  keeps it unreached where C would not reach it.
- The interpreter: a flow `thrown` beside `broken` and `returned` (`interpreter.lm2:13`); the state holds the name and the values. `state_structure_to_int\walked` looks among its own cells for the handler, fills the places of
  its `catch`, runs the body and goes on with the cell after the container; without one the flow goes outward, through `called` too.

## Refused by name

By his sentences, `errors`: a name of the called method that the caller neither catches nor declares; a `throw:` of a name that is not in the method's `throws`; two handlers of one name at one block level; more values than the
`catch` has places. Not written yet, `unwritten`: `throws expression`, as above; `throws pointer`, a call through a pointer, whose TYPE does not say the list; `throws entry`, a method with `throws` as an entry of the unit (what nobody handles ends, by his word, «обычным путем выброса из L3 Thread», `LMX_blog/2026-11-23.md:158`, said of the interpreter;
native code has to say it here);
`throws payload`, two `throw:` of one name with values of different TYPEs, or a named value; `throws operator`, the list of an operator (77, 78); `catch call`, `C\catch\Name(args)`; `finally`; the implicit failures.

## Cases

| Block | What | Value |
| --- | --- | --- |
| 96 | `LazyConditional\run()` | 42 |
| — | the same with the condition 0, the caller catches `NotChosen` | the handler runs, once |
| — | the same, the caller neither catches nor declares it | refused, `errors` |
| 98 | `Hello\run()` changed to give `first * 10 + second` | 12: each handler once, each call twice |
| — | the same with `first := -3` | `observed` is −3; the second block is not reached |
| — | a handler written after the call; one with `break` in a loop (S:1204, `Stop`) | goes on after it; leaves the loop |
| — | a handler that throws its own name again | goes to the caller, not into itself |
| — | all of them interpreted | the same |

42 is the book's; the rest is mine from his rules. **Two programs are not right:** `e096` calls `LazyConditional\run()`, which declares `NotChosen`, and neither catches nor declares it, so by S:1673 the call must be rejected; it needs a
`catch`. `e098` compares nothing.

**The gate:** no source of the kernel has these words as statements, so its C stays byte for byte.

## Slices

1. `throws`, `throw` and the outward path, without values: 96. 2. `catch`: 98 without `SkipGreeting(value)`. 3. The values: 98 whole. Each native and interpreted together.

**Slice 3 as written** (23 December): the formals of the values belong to the group, as `lm_f` does: `lm_f_1`, `lm_f_2`, one for each pair of a failure and the number of its value, in the order of the methods and of their lists; a call gives `0` for a failure the method called does not declare.
The caller takes them into locals `lm_q<call>_<n>`, and on the way to the handler they are converted into `lm_p<handler>_<n>` of the TYPE of the place; a handler begins with the places of its `catch` that it names. One failure with values of different TYPEs in one group stays 15. By his sentences 11: more values than places, and a handler that reads
a place the failure gives no value to («`required` and actual use determine the obligation», 10.3.3).

**A failing call inside an expression needs nothing of slice 3** (asked by opus, 23 December: `x := read() + 1` is what people write first). It is slice 4 and comes right after 3. The call is written into a statement of its own before the statement that holds it,
`lm_v1 :T read(@lm_c)` and its questions, and `lm_v1` stands in its place; calls inside its arguments go out before it. This covers every operand that is always computed: the right side of `:=`, of a declaration and of `return:`, an argument, the condition of an `if:`.
Still 15 after it: the right side of `&&` and `||`, an arm of a `?:` inside a larger expression (each needs an `if` around the call), and the condition of a `while:` (it is computed again on every round).
The tests of both slices: `4-THROWS-VALUES-TESTS.md`.

**Slice 4 as written** (23 December): the statement is written as before; only where a call that can fail is met inside a larger expression, what was written is taken back, the call goes out (`Walk\state_root_slot_unsure_indent_text_to_int\taken_out`, those of its arguments first) and the statement is written again with `lm_v<n>` in its place. A program without such a call costs nothing.
`refused_throws_expression` of main (`return: 1 + Failing\fail()`, neither caught nor declared) is refused with 11 now, by his sentence S:1673, and no longer with 15: the row changes. The interpreter needed nothing: its flow leaves an expression by itself.
Known gap of the interpreter, not of the failures: two places of one name in sibling blocks of one method («a second place of one name in one method is not interpreted yet»); native code takes them.
