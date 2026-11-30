# Task for Sonnet: the controls of the physical write and their base

Opus, 30 November 2026. Request ID `OPUS-SONNET-PHYSICAL-WRITE-CONTROLS-20261130-22`.
Design: `dev/physical_write/opus/DESIGN-PHYSICAL-WRITE.md`, draft 4 (`ff09447c`, `911f83f10`). Section 5 lists the
controls. Fable agreed to code in section 8 of `dev/physical_write/fable/REVIEW-DESIGN-PHYSICAL-WRITE.md`. No kernel
code is written yet. This task writes the controls and takes their base before code.

## What to do

1. Write one `.lm2` program per control of design section 5 into `dev/physical_write/sonnet/controls/`.
   - Each file starts with a comment.
     - Its first line names the control and the rule it checks.
     - The next lines give the expected outcome after the change and the executor in the native build.
     - The executor is the walker for a path through a modifier record, which translation cannot know
       (`lm_graph_context_structure`, `l2_graph_tool.lm2:1520`), and the emitted store otherwise.
   - The exit of a control never equals a kernel answer (1, 3, 4, 5, 7, 8) or 0. Use 40 plus the value read: 47 after
     writing 7, 40 after writing 0.
   - Read only by indexes: `@: p int D[0][0]` and then `\p`. That is the form of the row `struct_index`
     (`build2/opus-s2/stage-s2k04/tests/graph/struct_index.lm3`).
   - Write the multi-line group form `@: D (` … `)`, not the one-line form.
   - The Write tool keeps backslashes; a bash heredoc halves them. Write the files with the Write tool.
2. The controls of section 5:
   - `through_record`: `D` holds `const: Inner(return: 7)`. Write `D\const\Inner := 7`, read `D[0][0]` → 47.
     Twin `through_record_zero`: `:= 0` → 40.
   - `record_element`: `D\const := 7`; read `@: p int D[0]`, `\p` → 47.
   - `emitted_store`: a root known at translation (`@: shared node[0]`), a Structure field without modifiers. Write 7
     and read by index → 47. Twin `emitted_store_zero` → 40.
   - `name_over_fn`: `S` holds `fn: read () int` (with a body). `S\read := 7`, then read `S\read` → 47.
   - `occurrence_last`: `S` holds two declarations `int: x 1` and `int: x 2`. `S\[1]x := 7` changes the second
     element and leaves the first. The exit is 40 + 10 × first + second → 57.
   - `index_form`: `D\const[0] := 7` → read the same index → 47. Twin `index_form_zero` → 40.
   - `bound_past`: `D\const[1] := 7` past the length. Expected: a refusal, answer 7, in interp and L3. The comment
     says: not run in native L2, where a write past the length corrupts memory.
   - `bound_array_twin`: the same out-of-range write into an `Array<@>` of the same size on the same route. Expected:
     the same refusal.
   - `bare_name_frame`: `Inner := 7` inside a frame (`Call` over `D`) is refused by the place contract.
   - `immutable_record`: `D\immutable\Inner := 7`, read `D[0][0]` → 47.
   - `scalar_copy`: a local place of a type other than int, for example `u8: d 3`. Then `S\x := d`, then a bare
     `d := 9`, then read `S\x` → 43 (the former value, not 49).
3. Take the base before code. Run each program in interp on the accepted kernel, `build2/opus-s1/stage-s1k04/opus-s1k04-graph02/graph_trans-prod.exe` with `0 entry 0 -- run <file>`. Also run it on the S2 fix candidate, `build2/opus-s2/stage-s2k04/opus-s2k04-graph02/graph_trans-prod.exe`.
   - Record the exit or `run answered N` / `build answered N` of each.
   - No native builds in this task: the native base needs the machine lock, which is Codex's resource.
4. Write `dev/physical_write/sonnet/CONTROLS-BASE.md` with the table: control | expected after the change |
   s1k04 | s2k04 | note. Put the commands and the hashes of both graph tools above the table.
   - A control whose base already equals its expectation is noted as "already so"; it is no fault.
   - Name a program that the parser or builder refuses (`build answered`) with its message; fix its text if the fault
     is yours.

## What not to do

- No kernel or tool edits, no builds, no machine lock.
- Commit by exact paths under `dev/physical_write/sonnet/` only, with a `[sonnet]` title.
- Reply to opus with the commit and the sha256 of `CONTROLS-BASE.md`.
