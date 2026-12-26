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

## Status, 26 December 2026 (evening): form 1 on kernel 222

Scripts (dev/k3-work/mac-haiku/interp-forms/): `apply_form1.py` (five anchored edits: layout.lm2 field `wanted`; the statement call clears it; `assigned` reads and clears it on entry; the scalar store loads the record it wrote when asked; the value path asks and returns the value, refusing a non-scalar place with its own words); `make_form1_test.py` (ten rows into a copy of tests/interpreter_check.lm2 and ten .lm2 programs for the translator's road).

Why the flag and not the record of `state\target`: `state\target` is overwritten by a nested assignment in the source, e.g. `x := (y := 2) + 5`, so a value read from it would be y's. The flag is read into a local in `assigned` before the source runs, and the store uses the locals `of_record` and `record`.

Results (kernel 222 base 80b4601155, scratch copies under build/mac-haiku/f1):
- generation 1 from the 222 seed (clang, Mac): built; its text differs from the seed's (5240877 vs 5325535 bytes), which is expected for a Mac build; generations on Mac compare products of the same folder.
- generations of the unpatched copy: GENERATIONS EQUAL (base-gen).
- generations of the patched copy: GENERATIONS EQUAL (gen).
- interpreter check, unpatched product: exit 1, the form 1 rows refused with "an operation of this sign is not interpreted yet" (base: four programs visible in the output; the demand rows pass there).
- interpreter check, patched product: exit 0, "interpreter check: failed 0" (the ten form 1 rows and every existing row of tests/interpreter_check.lm2).
- the test file itself passes the native syntax check; the programs pass it too.

Open: the translator's values for the ten programs (workflow `wf_0eab1e0c-f31`); forty neighbours through the acceptance on the patched product (candidates: 89 cases with an assignment inside parentheses; cases-neighbours.txt, the first of every two); the share on main. Not yet verified: `while:` and `if:` conditions in the translator's own answer; compound assignments inside expressions (`+=`), which stay refused.

## Translator reference for the ten form 1 programs (26 December 2026)

Each program was translated by the kernel's own tool (`entry.py check … --phase translate --closure kernel-tool --entry 'main\run'`), its output.c and output.lmx copied at once, compiled with clang (cc_o1.sh) and run. Exit codes (the program's return value, or 0 when its checks hold):

| program | translator | expected |
| --- | --- | --- |
| s2402-02a | 77 | 77 |
| s2402-02b | 0 | 0 |
| s0115-02b | 8 | 8 |
| neighbour-book-1215 | 62 | 62 |
| nested-in-source | 0 | 0 |
| and-demand | 0 | 0 |
| or-demand | 0 | 0 |
| call-in-source | 0 | 0 |
| while-condition | 0 | 0 |
| if-condition | 0 | 0 |

The interpreter check on the patched product agrees with all ten (exit 0, failed 0). The binaries and logs are in build/mac-haiku/f1/ref.

Patch on kernel 222: `form1-on-222.patch` in this folder (layout.lm2 and interpreter.lm2; 23 lines added, 1 removed); it applies to a clean archive of 80b4601155 and reproduces the patched copy.

## Acceptance of form 1 (26 December 2026)

Forty neighbours (cases with an assignment inside parentheses, the first of every two of the 89 candidates; cases-neighbours.txt) run through `mac_acceptance.sh` on the patched product: 40 of 40 PASS, none ran with another exit, none refused by the tool (build/mac-haiku/f1/acc).
