# admission: an integer that is not known at translation, into a pointer place, with one warning (haiku, for 222; Opus's ruling, fable's section 58)

BASE: main with `bare-step/apply.py` applied (that share is 222's walk base). Apply with `python apply.py <kernel folder>`: three anchored blocks in `kernel/walk.lm2`; each new text is checked first; a second run changes nothing (checked: equal to the verified walk, second run no change).

## What it does
- Block 1 (routing): a value that is NOT a written literal (`written_number = 0`) with an integer TYPE is admitted into a pointer place (it was refused by the conversion table). Written literals keep their path.
- Block 2 (opening): such a value is written with `(cast: (uintptr_t) ...)`, then to the pointer, and the warning is printed once.
- Block 3 (one door): `state_admission_warn_to_int` prints one line that names the place: `warning: a number that is no literal comes to a pointer place and is taken as an address (LMX_semantics 11.3); the interpreter and L3 check it, native L2 does not, in <method>`; no warning for the second walk of an own product (as the Array warning's door). Verdict, exit and C are not changed by it.

## Result (tree of main + bare-step + this)
- Generations EQUAL (the guarded walk).
- Rows (results.txt): 9 of 10 PASS. adm_var_warn (0, one warning), adm_size_t (0, one warning: size_t is not quiet), adm_assign (0, one warning), adm_slip (0, one warning: fable's slip `pa :@longlong @Rec\y`), adm_literal_refused (`p :@int 16384`: 0, NO warning: the literal is as before), bare_step, f04_k1_s1406_01a, va_y2, va_w1 PASS. field_unwritten_called: 15 (the join; the row's expectation is Opus's to change, as agreed).
- The kernel's own text: 0 admission warnings in the kernel's translations (generation products a/2, b/3, b/4: run.out/run.err). Mix: not counted.

## Conflicts and gaps (please read)
- Literal rule: Opus's message says "a literal that is no 0 stays refused", but the tree today ACCEPTS `p :@int 16384` quietly (exit 0), and fable's section 58 lists `p := 16384` as quiet. I kept literals exactly as they are. If the literal must be refused, that is a separate rule and a different change.
- The six rows: I could not find them in the files I can read (dev/k3-work/opus/next/acceptance_cases.tsv has no admission rows; the candidates `number_to_pointer` and `cast_places` have no program on disk). The rows here are my five (adm_*) and the neighbours. Please send the six names or their files; I run them the same way.
- Not done: the count over Mix; the count over the whole table (only the rows above were run); the neighbours with pointers beyond the ones listed; the two-axis row.
- The first run of the same walk printed each warning twice (the second walk of the own product). The guard fixed it; the results file is from the guarded run.

## Files
- `apply.py`: the three blocks.
- `rows.tsv`: the ten rows run.
- `programs/`: the five admission programs.
- `results.txt`: the run's lines.
