# examples: where I stand and what comes next (paused 23 December 2026 before a restart of the app)

Shared on main: `\`, `::`, block 71 (`type(name)`), the cast of a number at a pointer place, the places of TYPE `lmx`, the crash of
a number in a pointer record, and `x :S` refused by name. The files are in `kernel-3/kernel/` (`walk.lm2`, `l1_emit_expr.lm2`) over
the main of `BASE`; the cases in `kernel-3/tests/`, their rows in `ACCEPTANCE-ROW-*.tsv`.

State of `x :S` (opus's last wish): a local is refused «a place of the TYPE of a Structure» (15); an input and a field are refused
too, but with the older words «an input of the group has no TYPE text for the header of its functions» (15) — the wording is all that
is left; a result `return: S` was already refused (`call_result`). Generations equal; its acceptance was not run.

Next, in order:

1. `call_result` slice 2 (`dev/k3-work/texts/forms/1-CALL-RESULT.md`, pull first): blocks 69 and 70, one C function for each pair
   (method, T); then 74 (needs `nil` and `required` in CODE).
2. Slice A of `dev/k3-work/texts/forms/2-PATH-LEVEL.md` (the path `S\int\x`, blocks 23 and 67; a write by it refused by name).
3. Not rerun since the remarks of `texts`: the programs `e096`, `e098`, `e106`, `e107`, `r106_short`.
4. `TABLE.md`: the table of the 124 examples is of the tool of the morning (BASE `31a99de19`); rerun a portion only when `opus`
   names a new main.

How I work on this Mac: runs go through `dev/k3-work/texts/window/window.py` (no `--mib`); their outputs into `build/examples/`,
removed when the result is read; a tool of the current main is `sh dev/k3-work/examples/tool_from_seed_mac.sh build/examples/tool`
while the seed is older than main, then `LMX_TOOL=build/examples/tool/b sh dev/k3-work/examples/generations_mac.sh <out>`, then
`sh dev/k3-work/mac/mac_acceptance.sh <out> <acc> --jobs 3`. Simple parts of code tasks go to `mac-haiku`, searches to `mac-finder`.
