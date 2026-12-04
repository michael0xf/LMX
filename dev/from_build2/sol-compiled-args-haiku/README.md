# arg_rename_probe.lm3 — ARG-MUTATION probe (SOL-HAIKU-ARG-MUTATION-20261204-23)

Temporary standalone input for step 404 on commit 38c6cde1f. Not built, not run, no tracked edits.

Run each entry as a separate run (`run arg_rename_probe.lm3 1 ENTRY`): Plain, Positional, NamedX, NamedY.

| Entry | Question | Reads |
| --- | --- | --- |
| Plain | control: positional and named x before any replacement | before, entries |
| Positional | after pick[0] := other[0], does a positional call reach the body, and what does the body read through x | after_positional, reached, entries |
| NamedX | after the replacement, is the original name x accepted | after_x, entries, attempts |
| NamedY | after the replacement, is the changed live name y accepted | after_y, entries, attempts |

Interpretation of the markers (each run prints the Seen dump):
- attempts 1, entries 0, after_* -1: bind refusal before the frame (the answer code says which);
- attempts 1, entries 1, after_* -1: the frame was entered and no result was stored (frame failure, where it can be separated);
- attempts 1, entries 1, after_* set: accepted.

Caveat: a refusal at translation (before any run, as in named_assign_positional_after_refused.lm2) would refuse the whole file for every entry. If that happens, the answer says so (no Seen dump at all); then the NamedY question must be rerun from a copy of the file that keeps only that entry. Creating such a copy is a further step and is not done here.

Predictions from the norm, not observations: after the replacement the destination slot keeps the name binding x (LMX_semantics.en.md 1068: "a subsequent named access follows the destination's existing slot-name binding to its current target"), so NamedX should be accepted and NamedY refused by name. These are hypotheses for the probe to confirm or refute, not expectations fitted to a run.
