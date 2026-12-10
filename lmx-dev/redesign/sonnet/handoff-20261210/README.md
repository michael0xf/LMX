# Handoff: P5 lowering and the P3 binder, Sonnet, 10 December 2026

Written at the pause the author asked for (relayed by Opus). Everything verified is on main. **Nothing in this folder is applied to the tree.** The design and the open decisions are in
[P5-LOWERING.md](../../../../design/stage-3-translator/P5-LOWERING.md) (sections 7.1, 7.4 and 7.5); the running status is in [../lowering/STATUS.md](../lowering/STATUS.md).

## Pushed on main

| commit | what |
|---|---|
| `0873c2bd9` | the draft's own translator lowers `DraftChecks\run` (`base`), the printers write it, gcc compiles it, it prints `kernel base: PASS`; typed Arrays, constants of value groups, texts as casts, printer gaps H11 to H14 |
| `230a454cc` | bootstrap receiver `sys\bindNatives(arena)` (binds nothing in the bootstrap) |
| `c02970cc0` | binding: `sys\X` is an ordinary step where the program holds a module `sys` |
| `11799af2d` | references to methods (`@M` is `e->methods[k]`, bridges, rows, loader, call through a reference, `@M` defaults of DATA places), `fnptr:` names and callable pointer variables in the L1 binder, B2 for an unknown `sys` word, TYPE paths read by `shape` |
| the commit of this folder | handoff |

## Verified on the tree of `11799af2d` (Windows, affected cases, before the merge of `c60149745`)

`lower` (60 cases), `lower_run` (19 probes compiled with gcc and run: all agree with the norm; three of them are references: 82, 82, 7), `l1_unit` (a function pointer unit), `binding` (four new
cases), `binding_draft` (the draft's own binder binds all methods), `expression_draft`, `typing`, `expression`, `lower_draft` (census: **2041 methods lowered, 7 refused**: `array_element` 4,
`saved_type` 1, `array_form` 1, `B1` 1 at `PlacesCheck\x\read` of `places.lm2`), and `lower_case` on `base`: the C (379 KB) compiles and `kernel base: PASS`, exit 0, with one stub appended to the C,
`void lmx_callback_release(void *p) { (void)p; }`, the carrier that Haiku prints. Mutations, each killed by its case: `referred` returns 0; the context left out of the init call (two probes);
the groups of the references not written; `fnptr:` items unknown to the binder; a pointer variable not callable. The merge of `c60149745` (RunningWork join, Haiku) came after; I did not rerun anything on it.

## Not verified and not applied

1. **`patches/reference-signature.patch`**: the refusal `reference_signature` (a place with a description that receives `@M`, as a typed local or as a DATA default, must have the places and the result of
   the description). It applies cleanly to main (`git apply --check`); it was **not translated and not run**. Three by-hand refusal cases are still to write in `lmx-dev/redesign/sonnet/lowering/lower_samples.py`
   (the form of `refuse_constant_written`: `(source, "reference_signature", "")`), the same source each time with a `Wide` that differs from `Shape(int a, int b) -> int`:
   `Wide` with three places (`int: c` added), `Wide` with `char: a`, `Wide` with `return: char`; and a fourth with the address as a DATA default (`Table:` with `@S: add @Wide\sum`). Regenerate
   `tests/lower-reference.txt` with `python -I -B lower_samples.py ../../../kernel-draft/tests/lower-reference.txt`. Mutation: make `compared` return 0.
2. **`patches/runner-lowered-step.patch`**: `check_kernel_draft.py --lowered NAME` (the case `lower_case` runs first; then it is run again with `LMX_LOWER_ENTRY` and `LMX_LOWER_OUT`, the C is compiled and run
   with the expected exit of the case). Written; never completed in the service: the last service run (10 Dec 11:56) stopped when `base` was still refused. It needs `--target-os win --data-model llp64`
   on Windows. `base` will pass in the service only when the carrier is printed (the stub above).
3. **`dev-only/`**: my development tools, not for main: `lower_dump` and `lower_forms` (cases that print grouped nodes, P3 facts and printed forms), their references and generators, and
   `runner-and-acceptance-dev-full.patch` (the registrations of the two tools in `acceptance.lm2` and `check_kernel_draft.py`, with the runner step).
4. **The carrier of section 7.4** (`lm_ctx_child`, `lm_ctx_reset`, `lm_ctx_free`, `lm_callback_maker_make`, `lm_callback_packet_enter`, `lm_callback_packet_read` as `external:` groups, written when the lowering
   meets `sys\c\callback`): agreed with Haiku and Opus, **no code**. The drivers (`lower_case.lm2`, `lower_run.lm2`) must add every member of every `external:` group to the work (today only `lmx_probe`).
   Haiku's `carrier-plan.md` says the printed wrappers are mine; his message to me said he prints them in P2 and I generate the routines: please settle which.
5. **The loader call**: `sys\bindNatives(arena)` at the end of both `start` methods of `types.lm2` (`Types\arena_to_int\start` and `Types\arena_canonical\start`) is not in the draft. Without it a call through a
   reference in a built program finds no bridge.

## Known gaps in what is on main

- A group whose frame has an `@M` default and which is the entry of a unit reads 0 (the entry makes the frame before the loader runs): probe `ref_default_in_the_entry`.
- A description place with a default value is ignored in a call through a reference (the description's frame is a zeroed local).
- Texts as values are written `cast: (@char) "text"` (section 7.3, a deviation from the author's ruling of 9 Dec); constants of value groups are a stage limitation until P6; `ldouble` literals wait for Haiku's reader.
- Rows of the loader are put per arena at `Types\start`: not measured (threshold 1 %).

## How I run a case on Windows

`tools/affected_wt.sh OUT case...` exports `HEAD` and the changed files of the worktree, translates the draft with the bootstrap for the entry of each case (`tools/cases.py` reads the table of
`check_kernel_draft.py`), compiles the C with gcc (MinGW) and runs it under the machine lock (`tools/locked.py`, `tools/verify_run.sh`). The paths at the top of the scripts are those of my scratchpad: set `S`,
`PY` and `WT` first. `MUTATE="python -I -B tools/mutI.py r1" bash tools/affected_wt.sh OUT lower` applies a mutation to the exported copy only. For the lowered `base`:
`LMX_LOWER_ENTRY='DraftChecks\run' LMX_LOWER_OUT=OUT/base.c bash tools/affected_wt.sh OUT lower_case`, then append the stub to `OUT/base.c`, `gcc -std=c99 -O0`, run (set `LMX_KERNEL_TEST_ROOT`).
`lower_run`: `bash tools/affected_wt.sh OUT lower_run`, then `python -I -B lmx-dev/redesign/sonnet/lowering/run_probes.py OUT/lower_run.out WORK`.

Traps: the groups of the bootstrap keep one frame (a method that can be reached from inside a call chain that calls another method of its own group with a different job goes into a group of its own: `pending`
did, `LowerRef\job_to_int_pending`); a place may not be named `node` or `sizeof`; method names avoid modifier words; delete scratch run directories after reading (about 125 MB each).

## Next three steps, in order

1. Apply `reference-signature.patch`, write the four refusal cases, run `lower`, `lower_run`, `binding_draft`, the mutation; commit.
2. Put `sys\bindNatives(arena)` at the end of both `start` methods; apply the runner patch; translate the clean cases of the census one at a time with `lower_case` (`base` first, on WSL with the full cycle).
3. Write the `external:` groups of the carrier (section 7.4) and make the drivers add their members to the work; Haiku's wrappers follow; the stub of `lmx_callback_release` then goes.
