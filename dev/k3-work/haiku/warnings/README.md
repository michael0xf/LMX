# Warnings of the translator (haiku; for 223; base 80b4601155 = kernel 222 on main; 223 = 222 + admission 9dadf2646c + warnings d7c62cc1b4)

What the translator prints as `warning:` today, what a user can do with it, and what is counted. Earlier checks were on the tree of 18faae8e54 (generations equal). The 223 check is on clean 222 with the admission and the warnings on top, as the status below says.

## The table

| id | words (verbatim) | comes when | smallest program | row and check | can the user act on it? |
|---|---|---|---|---|---|
| W1 | `warning: an Array whose length is known only when the program runs goes into a place of N elements: the lengths are compared when it runs`, then `, in <method>` where the method is not the root | an Array whose length is known at run time goes into a place with written extents (`target :[2]int`, `target := source` with `source :[]int`); printed once per own product (kernel/walk.lm2, `state_array_lengths_to_int\warned`, four callers) | `programs/w1_array_length.lm2` (= tests/array_dynamic_fits.lm2) | row `array_dynamic_fits`, exit 7: PASS; words: `check_words.sh` | **On 223** (warnings/apply.py, the W1 blocks): `…: the lengths are compared when it runs: target in run`: the place's name, then the method. For an unnamed actual, the number of the actual in the call (not in the rows yet). |
| W2 | `warning: a number that is no literal comes to a pointer place and is taken as an address (LMX_semantics 11.3); the interpreter and L3 check it, native L2 does not`, then `, in <method>` | a number whose value is not known at translation (a variable, a `size_t` variable, a field value) comes to a pointer place and is admitted as an address; a literal is quiet (admission in admission/apply.py, block 3; on the kernel from 223 on, not in 222) | `programs/w2_pointer_number.lm2` (= admission `adm_var_warn`) | row `adm_var_warn`, exit 0: PASS, one warning; words: `check_words.sh` | **On 223** (warnings/apply.py, the W2 blocks): `…does not: p in run`: the pointer's name, then the method. The writer takes the name from its eight callers (and two `c_taken` calls inside the group): the declared name, the assignment target, the formal, the piece's result, or the actual's number where there is no name. |

Not translator warnings (run-time messages through `Platform\text\warn`, kept as they are): interpreter_post.lm2 (a Thread stops), sys.lm2 (`sys.priority`: memory, no operation of two arguments), stub.lm2 (the text input is not open), exchange.lm2 (`told`).

## Status (223)
- Chain on clean 222 (80b4601155): admission/apply.py applies 3 of 3 blocks; warnings/apply.py (d7c62cc1b4) applies 21 of 21 on top; a second run of each changes nothing.
- Generations on this chain (clean 222 + admission + warnings): equal; product 2 and product 3 C are both `54be2b21a1b42eaa` (5793950 bytes).
- The six cases on it: all PASS (`array_dynamic_fits`, `adm_var_warn`, `adm_size_t`, `adm_assign`, `adm_slip`, `adm_literal_refused`); `check_words.sh`: W1 ok, W2 ok.
- W2 line of each case: `adm_var_warn`, `adm_size_t` and `adm_assign` print `: p in run`; `adm_slip` prints `: pa in run`; `adm_literal_refused` prints none (quiet).
- Earlier, on 18faae8e54: the kernel's own translations (a/2, b/3, b/4) printed 0 warnings with the naming walk as well.

## Open (not done on 223)
- The name of an unnamed actual (the number of the actual in the call) is not in the words yet.
- Which W1 callers take a place name is read from the W1 blocks of warnings/apply.py; beyond the six cases, it is not re-checked here.

## Counts (item 3, earlier, on 18faae8e54)
- The kernel's own text: 0 warnings. Its three translations (generation products a/2, b/3, b/4) print none, both before and after the admission (the admission tree gives 0 as well).
- The rows I ran (33 cases on the tree of 18faae8e54 with the join and field blocks): 1 warning, W1 in `array_dynamic_fits` (expected). 0 elsewhere.
- Libraries and Mix: not counted (their translations were not run in this check; the whole table is one run at a time on a loaded machine, and the count follows it).
- Where nothing is wrong, the count is 0; W1 and W2 are printed only where the program has a dynamic length or a number that is not a literal, as the rule says.

## Files
- `programs/`: the two smallest programs.
- `check_words.sh OUTDIR`: checks the words of W1 (case folder `array_dynamic_fits`) and W2 (case folder `adm_var_warn`) in the acceptance output folder.
- `rows223.tsv`: the five W2 rows of the case table (the W1 row is `array_dynamic_fits`, already in the main table).
