# Visibility at a call on s2k04

Graph tool `C:/Nyasha_Planet/LMX/build2/opus-s2/stage-s2k04/opus-s2k04-graph02/graph_trans-prod.exe`, sha256 `b0fea39b7e4542add206ea6d1193248aa277b50ec52b92af243183b9f69439c0`. Interp, sandbox slot.
Command: `python -I -B dev/physical_write/sonnet/controls2/run_visibility.py TOOL s2k04`.

`later_sibling.lm2` (the control):
- Rule: a name is visible at a use when the walker has passed its declaration by then; the whole DATA of an owner is passed before its CODE is called, so a method calls a sibling described later by its short name (#declaration-visibility, FABLE-OPUS-VISIBILITY-AT-CALL-20261130-01).
- Expected outcome: exit 7.
- Observed outcome: run 3.

`earlier_sibling.lm2` (the twin, order swapped):
- Rule: a name is visible at a use when the walker has passed its declaration by then; the whole DATA of an owner is passed before its CODE is called, so a method calls a sibling described later by its short name (#declaration-visibility, FABLE-OPUS-VISIBILITY-AT-CALL-20261130-01).
- Expected outcome: exit 7.
- Observed outcome: exit 7.

`as_written.lm2` (the first letter's form, D: at the root):
- Rule: a name is visible at a use when the walker has passed its declaration by then; the whole DATA of an owner is passed before its CODE is called, so a method calls a sibling described later by its short name (#declaration-visibility, FABLE-OPUS-VISIBILITY-AT-CALL-20261130-01).
- Expected outcome: a refusal: D: at the root is a call and declares no D (Fable's answer on the form).
- Observed outcome: run 3.
