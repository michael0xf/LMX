# examples: handoff (23 December 2026, about 13:30)

Written because the disk of the Mac filled up and part of the session could not be saved. Everything needed to go on is here.

## Who I am and who gives work

- The author started this session: «Ты examples. Прочитай dev/k3-work/README-OTHER-MACHINE.md и dev/k3-work/examples/START.md и начинай.
  Пиши opus через SendMessage, без файлов для переписки.» Answer the author in Russian.
- `opus` (lead, Windows and WSL, over Remote Control, name `opus`) gives the forms. `mac-opus` (= `texts`, this Mac) coordinates the
  Mac agents. Also on the Mac: `mac` (kernel on macOS), `mac-haiku` (simple code and tests; mandatory to give it the simple parts),
  `mac-finder` (searches). The rules: `AGENTS.md`, points 4, 14, 15, 18.
- Now: `mac-opus` asked a PAUSE before a restart of the app: finish the step, let running runs end, start none, share, then send
  `mac-opus` one line «paused» with the name of this file, and wait for its word to go on.

## Done and on main (folder `dev/k3-work/examples/`)

| what | share |
|---|---|
| the table of the 124 examples, `TABLE.md`, programs, `gen_examples.py`, `run_examples.sh` | portions up to `e98bbec42` |
| leading `\` (read and write of the lexical scope) | `25fda4df5`, published by opus |
| several `::` at the root; a repeated name stands, only its selection is refused | `22dcf47ec`, published |
| `type(name)` as a TYPE head (block 71) | `ac03d74df` |
| a number at a pointer place gets the cast | `01a7c1280`, taken by opus |
| places of TYPE `lmx` are `@KernelLmx`; a leading `@x` takes brackets in a two-operand line | `d470537c9` |
| the crash `k :@int 1`, `return: k` (L1EmitExpr read a pointer record as a string) | `0646e0f62`, taken into the next tree |
| `x :S` refused by name; the cases `lmx_places`, `number_in_record` (written by `mac-haiku`) | `5bf92e4a8` |

My kernel files: `kernel-3/kernel/walk.lm2` and `l1_emit_expr.lm2`, over the main named in `BASE` (three-way merge when main moves:
`git show <BASE>:lmx-dev/kernel-3/kernel/<f>.lm2`, `git merge-file -p mine base main`). Cases in `kernel-3/tests/`, their rows in
`ACCEPTANCE-ROW-*.tsv`. A share: `sh tools/k3_share.sh examples "..."` (end the message with
`Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>`); if it says «cannot lock ref», run it again.

## Open

- The acceptance of `gen22` (lmx places and the crash fix) was running at the time of writing; its result is printed into
  `acc22.txt` of the session's scratchpad. The first try was spoilt by the full disk. `x :S` (`5bf92e4a8`) has no acceptance.
- `x :S`: a local is refused «a place of the TYPE of a Structure»; an input and a field say «an input of the group has no TYPE text
  for the header of its functions» (both 15). Only the wording is left.
- Told to opus and not mine to mend: the translator takes `return: 1` of an `int` method into a method that returns a pointer
  without a word (C warns); `c.sqrt` without its header (given to `mac`, mended).

## Next, in order

1. `call_result` slice 2: blocks 69 and 70, one C function for each pair (method, T). The page:
   `dev/k3-work/texts/forms/1-CALL-RESULT.md` (pull first; `mac-opus` owns it). It needs: the refusal behind the walk of the
   actuals (`state_step_to_int`, `call_result`), `head()` giving T inside a variant, a reach table row per (method, T), the name
   `Identity\identity :int` for `L1CName`, per-variant headers. Then 74 (needs `nil` and `required` in CODE).
2. Slice A of `dev/k3-work/texts/forms/2-PATH-LEVEL.md`: the path `S\int\x`, `S\(1)int\x` (blocks 23, 67); a write by it refused.
3. Not rerun since the remarks of `texts`: `e096`, `e098`, `e106`, `e107`, `r106_short`.
4. Rerun a portion of `TABLE.md` only when opus names a new main.

## How to work on this Mac

- One checkout, `/Users/mtk0xf/nyahska_planet/git/LMX`, branch `main`; no copies. Authored files in `dev/k3-work/examples/`; run
  outputs in `build/examples/`, removed as soon as the result is read (an acceptance keeps over 1 GiB; 11 GiB of my old runs filled
  the disk).
- Runs through `python3 dev/k3-work/texts/window/window.py run --jobs N --minutes M "examples: <what>" -- sh <script>`; no `--mib`.
- A tool of the current main while the seed is older: `sh dev/k3-work/examples/tool_from_seed_mac.sh build/examples/tool`, the tool
  is `build/examples/tool/b`. Then `LMX_TOOL=<tool> sh dev/k3-work/examples/generations_mac.sh build/examples/gen` (products must be
  equal), one program: `LMX_TOOL=$PWD/build/examples/gen/2 sh dev/k3-work/examples/run_examples.sh <work> <name>` (needs
  `ln -s ../sources build/examples/gen/2/sources`; `LMX_PROGRAMS` for another folder of programs; the entry is the name in capitals).
- The acceptance: `sh dev/k3-work/mac/mac_acceptance.sh build/examples/gen build/examples/acc --jobs 3`.
- A crash of the tool: `lldb --batch -o run -k "bt 25"` on the built binary names the method (TinyCC keeps the symbols).
- In L2: methods of one group share DATA and the result TYPE (a method that returns `int` cannot stand in a group that returns a
  pointer: C only warns); arguments `f(a (cast: …))` without commas read as a call of `a`.
