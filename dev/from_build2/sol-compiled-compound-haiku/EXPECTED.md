# Expectations written before any run (SOL-HAIKU-COMPOUND-ABI-20261204-25)

Binary: build2/opus-lw/stage-s5-held-nested-call-20261204-044131/opus-s5-held-nested-call-20261204-044131-graph02/graph_trans-prod.exe (accepted stage; no build).
Each entry is one `run FILE 1 ENTRY`. `check FILE` (no entry) is recorded separately.

## lazy_pointer_default.lm3

| Entry | Expected markers | Basis |
| --- | --- | --- |
| Default (take()) | computed 1, entries 1, before 7 | a computed initializer runs when the contract requires it (L2_spec_en.md 643, 676-680) |
| Explicit (take(@Inputs\second)) | computed 0, entries 1, after_explicit 13 | an explicit value replaces its default source, so the default does not execute (L2_spec_en.md 676-680) |
| Edited (take[0] := changed[0]; take()) | edited 1, computed 1, entries 1, after_default 7 | same compatible default is kept by the replacement; default computed once for this call |
| EditedExplicit (after the same edit, take(@Inputs\second)) | edited 1, computed 0, after_explicit 13 | explicit value still skips the default after the live edit |

Uncertain: whether a replacement with a record that carries the same default is accepted at all; this is what the run decides. A refusal at the edit is an observation, not a fitted value.

## incompatible_address_refusal.lm3

| Entry | Expected | Basis |
| --- | --- | --- |
| Good (take(@Inputs\first)) | after_good 7, entries 1 | compatible address to an @int formal |
| Bad (take(@Box)) | refused at admission (answer code recorded), entries 0, after_bad -1 | incompatible address refused before the body; the same admission rule as bind refusals in this repo |
| Target | after Bad, the dump shows Inputs\first 7 and Box\item 9 | refusal does not write the target |

check: not expected to refuse Good; Bad may be refused at check or only at run. Recorded as observed.
control_int_computed_default.lm3 Default: expected computed 1, entries 1, before 40 (written before run)
pointer_default_unread.lm3 Call: expected computed 0, entries 1, before 1 (written before run)
