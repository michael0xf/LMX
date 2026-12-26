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

## Items 6 and 7 (opus, 26 December 2026), on kernel 222

Patch: `dev/k3-work/mac-haiku/interp-forms/apply_catch_items.py` (scratch copy build/mac-haiku/f2/patched). One raiser `state_failure_to_int\raised(state rule)` with the rule's words kept in `state\failure_rule`; the twenty null sites and the integer division or remainder by zero call it; the root ends an uncaught `interpreter` failure with those words, so a run without catch keeps the old words (rows 17, 58, 74, 158, 159 stay unchanged). Catch places count a group's members on both roads (interpreter `state_container_place_to_ref_cell\of`; translator `state_container_number_to_ref_ref\place`).

Rows: `make_catch_test.py` adds eight rows to the interpreter check (catch: interpreter: for the division, the compound division, the division in a method, the null read and write, the index control; the group catch of the cloud-fable-3 letter and its control of two single declarations).

Base product (before): the catch rows that catch the failure fail with «an operation with no value»; the run exits 1 (build/mac-haiku/f2/rows-base.log).

### Status of items 6 and 7 (26 December 2026, evening): NOT closed
- Interpreter, patched copy (`apply_catch_items.py`, generations equal), interpreter check on the eight new rows, from the
  diagnostic runs (full output, not the truncated log): rows `catch: interpreter:` for the division (row 1), the compound
  division (row 2), the null read (row 4) and the null write (row 5) fail; the index control (row 6) fails too; the group
  catch `int: code extra` (row 7) fails; the two single declarations (row 8) pass. The division inside a method (row 3) passes,
  but the caller sets 0 itself, so it proves nothing.
- Translator road: the group catch (`int: code extra`) and two probes (one member `int: code` with one value; two members
  with one value) are refused with «a failure carries more values than its catch has places» (code 11). The group branch in
  `state_container_number_to_ref_ref\place` (walk.lm2) is not reached for them.
- Earlier statement that rows 7 and 8 passed came from `run_case_long.py`, which cuts the program output at 800 characters;
  `block-l2/run_case_full.py` keeps the whole output in `program.out`. Use it for counts.
- Base is now 223 (`b194e2387`, opus): the patch was made on 222 (`80b4601155`) and must be redone on 223.

## Measured flows, items 6, 7 and 10 (26 December 2026, late): what the runs show
Full output of the eight-row interpreter check (kernel 222; base = clean, patched = items 6-7 patch in a scratch copy):

| row (harness `one`) | base flow | patched flow | catch taken? |
|---|---|---|---|
| division `r := 1 / x` (x = 0) | 2 (refused) | 1 (returned) | no |
| `/=` by zero | 2 (refused) | 1 (returned) | no |
| null read `r := z@` | 2 (refused) | 1 (returned) | no |
| null write `z@ := 1` | 2 (refused) | 1 (returned) | no |
| index `r := xs[5]` (literal) | 1 (returned, value not 0) | 1 (returned, value not 0) | no |
| program `r:`, division in a called method | 2 (refused) | 1 (returned, caught in main) | yes |
| group catch `int: code extra` (program) | 2 (refused) | 2 (refused) | no |
| two single declarations (control) | pass | pass | - |

Reading: on base the division and null rows are refusals (flow 2), which never enter the catch loop. On the patch they return
normally (flow 1): the raised `thrown` is lost on the way from the operation to the statement loop, although the var@ branch
passes it on (interpreter.lm2, operated: var@ block, `if: flow != Interpreter\flows\next` then return). The index row returns
normally on base too, so the value -7 belongs to the interpreter in this shape, not only to the native binary.

Program road (`program-road/`, `make_program_rows.py`): the six implicit failures as main-rooted programs, the shape of the
cloud-fable-3 probe s1852_01b (which the record gives 0 on the interpreter). Run on both kernels, and p1 (literal index) on the
translator road for the native answer. Results to be recorded here.

Decisions from mac-opus (26 December): the book is the contract (1849-1852); the acceptance rows that wait for refusal words
stay (no handler there); the thrown flow must not be lost before the catch loop, one cause, not one fix per operation; (1)v++
and the group members go with their const check and their defaults (1861: a default works as in an explicit call, for a single
declaration and for a group member `int: code := 5, extra`).

Group (item 6): the grouped DATA `int: code extra` is a Frame (printer.lm2 frame :int 13), not Printer\field\group (group :int 5);
the place loop in walk.lm2 (state_container_number_to_ref_ref\place) tests only declaration and record, so the Frame is skipped.
The branch in apply_catch_items.py tests the group kind, which is why it never fired.

(1)v++ (item 10): the place test walk.lm2 ~14788 refuses a composite occurrence cell; `+=` takes the same route (infix rule
~16040), so the cause is shared. Constness is checked for bare names only (walk.lm2 ~8981 translator, interpreter.lm2 ~2374
interpreter), so a fix that opens (k)v must bring a const check for composites first.
