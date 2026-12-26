# Warnings of the translator (haiku; for 223; base 18faae8e54 until 222 is on main)

What the translator prints as `warning:` today, what a user can do with it, and what is counted. Checked on the tree of 18faae8e54 with the join and field blocks (generations equal), and the admission tree (generations equal).

## The table

| id | words (verbatim) | comes when | smallest program | row and check | can the user act on it? |
|---|---|---|---|---|---|
| W1 | `warning: an Array whose length is known only when the program runs goes into a place of N elements: the lengths are compared when it runs`, then `, in <method>` where the method is not the root | an Array whose length is known at run time goes into a place with written extents (`target :[2]int`, `target := source` with `source :[]int`); printed once per own product (kernel/walk.lm2, `state_array_lengths_to_int\warned`, four callers) | `programs/w1_array_length.lm2` (= tests/array_dynamic_fits.lm2) | row `array_dynamic_fits`, exit 7: PASS; words: `check_words.sh` | **Yes now** (apply.py, block 1-3): `…: the lengths are compared when it runs: target in run`: the place's name, then the method. For an unnamed actual, the number of the actual in the call (not in the rows yet). |
| W2 | `warning: a number that is no literal comes to a pointer place and is taken as an address (LMX_semantics 11.3); the interpreter and L3 check it, native L2 does not`, then `, in <method>` | a number that is not a literal (a variable, a computed number, a `size_t`) comes to a pointer place (admission in admission/apply.py, block 3; not yet on the kernel) | `programs/w2_pointer_number.lm2` (= admission `adm_var_warn`) | row `adm_var_warn`, exit 0: PASS, one warning; words: `check_words.sh` | **Yes now** (apply.py, blocks 1-21): `…does not: p in run`: the pointer's name, then the method. The writer takes the name from its eight callers (and two `c_taken` calls inside the group): the declared name, the assignment target, the formal, the piece's result, or the actual's number where there is no name. |

Not translator warnings (run-time messages through `Platform\text\warn`, kept as they are): interpreter_post.lm2 (a Thread stops), sys.lm2 (`sys.priority`: memory, no operation of two arguments), stub.lm2 (the text input is not open), exchange.lm2 (`told`).

## Status (223)
- W1 names its place and method through one method, `state_warning_place_to_int` (apply.py over the admission walk). Checked: six cases on the tree, generations equal; all PASS; `array_dynamic_fits` prints `: target in run`.
- W2 names its place through the same method (eight callers of the admission writer, not six: walk lines 8558, 8853, 8956, 9152, 9216, 14910, 24026, 27153, plus two `c_taken` calls). Checked: six cases on the tree, generations equal, all PASS; `adm_var_warn`, `adm_size_t`, `adm_assign` print `: p in run`, `adm_slip` prints `: pa in run`, the literal prints nothing.
- Counts: the kernel's own translations (a/2, b/3, b/4) print 0 warnings with the naming walk as well.

## What the user cannot act on, and the plan
Both W1 and W2 have no name of the place. A refusal in the same walk names it (`... in <method>` after the words, and the place's name in the words). The name is at hand at some callers: W1 at walk 2600 (`state_place_name_to_ref_lmx\of(state cell)` is read after the call); the other three callers (walk 3346, 7597, 23889) need reading before the name can be passed. W2 needs the pointer's declared name at the opening writer. Not done yet: each change is a kernel change, with its generations and rows. I propose to do W1 and W2 together for 223, after Opus's word.

## Counts (item 3)
- The kernel's own text: 0 warnings. Its three translations (generation products a/2, b/3, b/4) print none, both before and after the admission (the admission tree gives 0 as well).
- The rows I ran (33 cases on the tree of 18faae8e54 with the join and field blocks): 1 warning, W1 in `array_dynamic_fits` (expected). 0 elsewhere.
- Libraries and Mix: not counted (their translations were not run in this check; the whole table is one run at a time on a loaded machine, and the count follows it).
- Where nothing is wrong, the count is 0; W1 and W2 are printed only where the program has a dynamic length or a number that is not a literal, as the rule says.

## Files
- `programs/`: the two smallest programs.
- `check_words.sh OUTDIR`: checks the words of W1 and W2 in the acceptance output folder (case folders `array_dynamic_fits`, `adm_var_warn`).
