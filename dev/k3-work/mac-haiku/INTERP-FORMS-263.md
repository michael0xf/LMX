# Interpreter forms from the 14-program list (opus, 26 December 2026): form 1

Base: kernel 222, commit 80b4601155. `lmx-dev/kernel-3/kernel/interpreter.lm2` on origin main has had no commit since 222, so the 222 file is the one on main. Work over 223 starts when it is out (opus).

## Form 1: an assignment inside an actual expression

Words of the list: «an operation of this sign is not interpreted yet» (LISTS-263.md, part B).
Programs (`dev/k3-work/astra-web/books/`):
- `s0115/02b.lm2`: `result :int 1 && (x := 8)`; returns x = 8.
- `s2402/02a.lm2`: `y :int (x := 7)`; returns 10 * x + y = 77.
- `s2402/02b.lm2`: `y :int (x := 0)`; returns 0.

Cause (222): `interpreter.lm2` lines 4943–4944 (the operated branch of the value path) refuse when `code = Static\operators\none`. `Static\arena_name_to_int\operator` (`static.lm2`, the `operator:` method at line 57) has no entry for `:=`, so the embedded assignment gets `none`. The `&&` in the first program is not the cause: `&&` maps to `logical_and` and is already interpreted (lines 4960–4964).

The statement path already exists: the `what = Builder\cells\operation` branch returns `assigned()` for a name that ends in `=` (222: line 4729 area). The closure `assigned:` (222: lines 6196 onward) checks the holder (`length(holder) = 2U`), the place (const, frozen, targeted), evaluates the source with `Interpreter\state_slot_to_int\computed(state cells + 1U)` into `state\answer`, and stores with `Interpreter\state_type_record_value_to_int\stored(state of_record record came_now)`.

Book: `docs/spec/LMX_semantics.en.md` line 1215, «Assignment inside an actual expression»: an embedded assignment writes its place and contributes its value to the enclosing expression; `1 + (v := 2) + 3` is 6 and writes 2 (table after the demand rules, line ~1210).

Plan:
1. In the value path, before the refusal at line 4943: when the name is `:=` and `length(holder) = 2U`, call the statement closure `assigned()` (same checks, same single evaluation of the place and of the source).
2. When it returns `Interpreter\flows\next`, load the stored record's value into `state\answer` with `Interpreter\state_type_record_value_to_int\loaded`, using `state\target` for the record and its TYPE from `Records\value\type_of`. The place is not evaluated again.
3. Any other flow from `assigned()` is returned unchanged (its re-entry is the statement's).
4. Rows: the three programs on the interpreter's road, and `1 + (v := 2) + 3` (6, writes 2) as a neighbour. Calls in the source (`(c := getchar())` in the book) need their own rows: the re-entry of `assigned()` from the value path has to be checked.

Open: whether `assigned()` re-enters correctly when its source makes a call, when called from the value path; and the TYPE of the expression's value when the place is narrower than the source.

Questions (sent to opus and mac-opus): s3320/03a (is it right on 223?); where the book is needed for forms 2 to 5.
