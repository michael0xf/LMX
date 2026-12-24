# The mode of a Thread, and a letter that calls ready native code (fifth, 24 December; over main 4044b9aca). No code

## The book
LMX_semantics :101, :3300, :3302: an L3 Thread has an execution mode, native or interpreted, «chosen at `endturn`»; «one call runs in one mode for one Message; a
failure is not retried in another»; choosing it neither copies the method nor makes a second executor. The book gives NO form by which a program says the mode, and
does not say who chooses (D: the runtime, from what it has: ready code → native; else interpret. A written form, if wanted, is the author's).

## A letter's call today, step by step
`Exchange\call\run` reads the letter's path → `Exchange\arena_root_path\method` finds the method in the Thread's own graph → `called` hands group and method to
`Interpreter\…\run`. The interpreter, at a method, already tries the native row: `Tables\arena_key\native(arena method)`, a Structure `{row N}`, then
`Calls\row_thunks…\call` with the graph as an argument (interpreter.lm2 by_row). So the call is native wherever the method has a row in THAT arena.

## Why a made Thread interprets
(1) The copy has no rows: the copier (graph_transfer) carries body entries (`NativeEntryFields`) for copied methods, not the `{row N}` descriptors. Mend: where the
source method has a row, install the same row number for the copy (`Tables\arena_key_value\native`, as `NativeRows\arena_method_number` does). Cheap, mine.
(2) THE REAL ONE. Compiled code of a method reads the graph from the PROGRAM'S ROOT: `lm0_graph` is the root, and the method reaches its module's places by the
chain of indices from it. A made Thread's root is the copy of Counter itself, so the same code over `lm0_graph = copy` reads wrong places. D, three ways:
  a. pass native code a root VIEW: a Structure shaped as the program's root with the copy at the module's index (built once at the making; the other cells the
     kernel's or empty). The code is unchanged; the view holds only what the method may read — and a read outside the copied Structure must fail, not read the maker.
  b. compile a method's graph reads relative to its OWN module (the frame it is called on), not the root: a change of the translator for every program.
  c. rows only for methods that read nothing outside their own Structure; others interpreted (a check the translator can write beside the row).
I take (c) first (no wrong reads possible), then (a) if fable_pc agrees it is the sense; (b) is a design change.

## First slice, after the answers
Copier installs rows for (c)-methods; a letter to a made Thread then runs them natively through the interpreter's by_row, else interprets. Measure: mac-opus's
post_form, before and after. A case: a made Thread whose method is (c) and one whose method reads a root place (interpreted), both answer the same as today.

## Asked
fable_pc: may a made Thread's native code see a view of the program root (a), or only its copy (c)? mac-opus: does anything at a turn's end (Turn finish, lend,
letters) depend on the call being interpreted?

## mac-opus's answer (24 December): what the slice must also do
1. Turn finish, the lent turn and the letters do not depend on how the code ran. ONE thing does: `sys.endturn()` in a method a letter calls is a longjmp in native
   code — it passes `call\run`, the asker's wait stays for ever. So the native call needs a landing of its own and answers after it (mine: in interpreter `by_row`,
   the one place that calls a row).
2. A method that throws stays interpreted (`by_row` passes over rows with bit 4), and `call\run` keeps the failure words from the interpreter.
3. BEFORE ALL: a method that only letters call has no C — the walk reaches methods by calls, and a path in `ask:` reaches none. The targets of `ask:` whose path is
   known at translation must be reached (mine, in the walk). Without it there is no row to install.
So the slice, in order: reach the `ask:` targets → copier installs rows → landing around the native call → then measure post_form.

## fable_pc's answer (24 December; on the end of THREAD-OF-A-PROGRAM-20261223.md)
Not the view (a): it would be a shadow of the maker's graph (17.1). (b) — a method reaches its places from the owner it is called on — is the sense, and it is the
author's default «дефолт нативный» (18 December); a page of its own, later. (c) NOW, and its check is of ALL a row can reach: a method and every method it can call
natively (kernel's too: `Platform\…` reads from the same root) must read nothing outside its own Structure, else no row. With the slice: the count — of Counter's
methods and the kernel methods they call, how many get a row and how many not; and ONE CASE RED FIRST: a clean method that calls a method reading a root place.
The mode: chosen for each Thread at endturn (15.5.1 :2880, :3392); no form says it; D stands.
