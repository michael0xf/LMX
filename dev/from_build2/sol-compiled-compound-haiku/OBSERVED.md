# Observations: compound pointer ABI inputs (SOL-HAIKU-COMPOUND-ABI-20261204-25)

Binary: `build2/opus-lw/stage-s5-held-nested-call-20261204-044131/opus-s5-held-nested-call-20261204-044131-graph02/graph_trans-prod.exe` (accepted stage). Read-only `check` and `run` through `lmx-dev sandbox-build`. No build, no tracked edits. Logs: `runs/<name>/output.log`. Expectations: `EXPECTED.md` (written before the runs).

## Results

| Input | Run | Expected | Observed | Verdict |
| --- | --- | --- | --- | --- |
| lazy_pointer_default.lm3 | check | ok | ok | match |
| | Default (`take()`) | computed 1, entries 1, before 7 | answered 3; computed 0, entries 1, before -1 | **mismatch** (frame failure: body entered, default not computed, read of `\p` refused) |
| | Explicit (`take(@Inputs\second)`) | computed 0, entries 1, after_explicit 13 | ok; computed 0, entries 1, after_explicit 13 | match (explicit value skips the default) |
| | Edited (`take[0] := changed[0]`; `take()`) | edited 1, computed 1, after_default 7 | answered 3; computed 0, entries 1, edited 1, after_default -1 | **mismatch** (same frame failure after the edit) |
| | EditedExplicit (edit, then `take(@Inputs\second)`) | edited 1, computed 0, after_explicit 13 | answered 3; computed 0, entries 1, edited 1, after_explicit -1 | **mismatch** (after the live edit the body is entered and fails; the reference Trial in compiled-reference-argument-baseline shows the same frame-failure shape: after 0, entries 1) |
| incompatible_address_refusal.lm3 | check | ok | ok | match |
| | Good (`take(@Inputs\first)`) | after_good 7, entries 1 | ok; after_good 7, entries 1 | match |
| | Bad (`take(@Box)`) | refused at admission, entries 0, after_bad -1 | answered 4; entries 0, after_bad -1 | match (bind refusal before the body) |
| | target after Bad | Inputs\first 7, Box\item 9 | first 7, item 9 | match (target preserved) |
| control_int_computed_default.lm3 | Default (`dflt()` reads x, `tick()` default) | computed 1, entries 1, before 40 | ok; computed 1, entries 1, before 40 | match: a computed default that is read works for int |
| pointer_default_unread.lm3 | Call (`take2()`, body does not read p) | computed 0, entries 1, before 1 | ok; computed 0, entries 1, before 1 | match: the pointer default is admitted and not computed when unread |

## What this shows

1. **Explicit actual skips the default** (Explicit, EditedExplicit before edit): the computed default `addr_first()` does not run when an explicit pointer is given. Matches the norm (L2_spec_en.md 676–680).
2. **Bind refusal is separate from frame failure**: Bad is refused before the body (`entries 0`); the pointer read failures in Default, Edited and EditedExplicit happen after the body was entered (`entries 1`).
3. **Divergence, not fitted**: a pointer formal whose value comes only from a computed default fails when the body reads it (`\p`), and the default is never computed (`computed 0`). The same shape with an int default works (control_int_computed_default: `computed 1`). The norm says a computed initializer "remains a description until its contract requires it" (L2_spec_en.md 676–680), so a read through `\p` should have required it. This is recorded as a divergence to be decided by the author/Codex.
4. **Live edit with a compatible pointer record** (EditedExplicit): the body is entered and the read through the replaced slot fails. This matches the reference shape (`pointer-formal.lm3` Trial: `before 7`, `after 0`, `entries 1`). The reference used an int record; this input used a compatible pointer record, and the same failure shape appeared, so the failure is not caused by the type mismatch alone.

## Not established

- Why the read of a pointer formal does not compute its computed default (divergence 3). A candidate cause is that an `@: int`-returning default is not lowered as a pointer default at read time; this run does not isolate that cause.
- The meaning of answer code 3 and 4 for these refusals is not in the norm; the codes are recorded as observed.
- The `check` mode does not refuse Bad; the refusal is at run.
