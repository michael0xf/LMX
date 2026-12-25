# Shared references in the first road: shared_ref_1, _2, _3, _5 (haiku, 24 December 2026; coder's request)

The four tests are written for a graph declared in the program itself: the root is this program's text, the target is set by path
(`Root\Holder\p := @(Root\X)`), the printing uses the arena of the CURRENT Thread (`Thread\item_to_ref_KernelArena\arena(me)`), and
the printed text is read back with `sys.fromLmx`. They are not in the kernel or in the acceptance table; the table's rows still name
the old files. Run on kernel 203 (`59632aa69`), Linux, the acceptance driver with the shared tool `bfdc87480…`/COMMIT 59632aa69.

## Results today

| test | was asked before (the old file) | is asked now (this folder) | result on 203 |
| --- | --- | --- | --- |
| shared_ref_1 | the graph read from a base string in a fresh arena; the old markup `Root: X(...) Holder(...)`; the second print equal to the first; the restored p and q one address, that of X | the same graph declared in the program; p and q aimed at X by path; the exact Writer form `X:`/`Holder:` with `p :@X @X`, `q :@X @X`; read back; the second print equal; the two places of the read graph hold ONE target, the read X | PASS (exit 0) |
| shared_ref_2 | the cycle from a base string, with the old markup `A(next :@B @(Root\B)) B(next :@A @A)` (the parentheses are open between fable_pc and the page); the restored cycle | the cycle declared in the program, both places aimed by path; read back; the second print equal; the read A's place reaches the read B, and the read B's place reaches the read A | FAIL, exit 4: `sys.toLmx` gives 0 (no text). See finding 1 |
| shared_ref_3 | the upward owner from a base string; the old markup `Root: Parent(Child(owner :@Parent @Parent))`; the restored owner is the Parent that holds Child | the owner declared in the program, aimed upward by path; the exact form `SharedRef3Parent:` / `SharedRef3Child:` / `owner :@SharedRef3Parent @SharedRef3Parent`; read back; the owner reaches the read Parent | REFUSED by the tool at translation (exit 15): "a pointer place takes a target of its Model's own layout: this one is not told to be one". See finding 2 |
| shared_ref_5 | the target outside the saved graph: `sys.toLmx` gives 0, and the refusal names the place p (by its cell) | the same two checks for a graph declared in the program: p aimed at a Structure of a second graph; `sys.toLmx` gives 0; the refusal names p | PASS (exit 0). Words: none. `sys.toLmx` prints nothing and returns 0; the refusal names the place by its cell and prints no text |

shared_ref_1 is the proof that the first road works for a pointer to a Structure written before it. Its checks: the exact text (return 5 if
it differs), the read back (6), the second print (7), the two places of the read graph (13 lost, 14 two targets, 15 not the read X).
A lost place prints `0` in the text, so it fails at 5 before the identity is reached.

## Findings (for opus and coder; kernel not changed)

1. **A pointer to a Structure written later is refused in a graph declared in the program.** Probes (`probes/`):
   - `sr_probe_2a.lm2`: A declared first, `A\next := @(Root\B)` (B written after A): `sys.toLmx` gives 0 (FAIL, exit 4).
   - `sr_probe_2b.lm2`: the same graph, only `B\next := @(Root\A)` (A written before B): the text prints
     `SrProbe2A:` / `    next :@SrProbe2B 0` / `SrProbe2B:` / `    next :@SrProbe2A @SrProbe2A` (PASS).
   So a backward pointer prints and a forward pointer does not. The old text route printed the forward pointer (old shared_ref_2 PASS).
   A cycle has one forward pointer in any order, so shared_ref_2 cannot print in the first road today.
2. **An upward pointer to the Structure that holds the place is refused in a declared graph.** `sr_probe_3i.lm2` (with `import: @layout` on
   the root, as `pointer_model.lm2` declares its Model) is refused the same way (exit 15, the walk's admission of the target to the place's
   model: `walk.lm2` admits the target by its Model, and a Parent whose layout contains the owner is not admitted). The old text route passed.
   This needs a rule from the book (how a recursive Model is admitted), not a change to this test.

The tests are not red by my own choice: each one asks the question it asked before, in the first road. Their red codes are the answer.

## Not done

- A mutation check for shared_ref_1 (one place left unaimed, which must give red) is not run here; the exact text already gives 5.
- The table rows still name the old files; they are not changed (coder: the kernel and the table are not touched).
