# The computed step of a path (25 December 2026, over 10c3b39fc)

LMX_grammar, Paths, computed steps: «A computation Structure in a slot evaluates in the current frame and must return the pointer for the next transition.» The kernel had `choose` alone. So `p\(E)\x` is the path `(E)\x`, and `p\(E)` the place `(E)@`; `p\@f` and `p\field@` are the same with the brackets that the table puts.

`apply.py KERNELFOLDER` (by words):
- operations.lm2: `computed_step`, the position of the last step that is a computation, and `running`, whether a step before it runs something. One question for the walk and the interpreter.
- walk.lm2: the TYPE and the C of such a path are those of the path that goes on from the step. A path that BEGINS with an expression giving a pointer to a Structure of the program, `(pick())\n`, was translated into C that did not compile (`->n` on a KernelLmx); now it reads the field through the pointer.
- interpreter.lm2, layout.lm2: the same, nothing allocated.

Refused: 11 where the step gives no pointer or a null one; 15 where a step before it runs (`f()\(E)`): it would run for nothing.

`records.py TESTSFOLDER`: two records of walk-own-reference.txt, and the checker's printing of such a step.

Tests: computed_step (compiled, 9 questions; the call runs once), interpreter_computed_step (12), two refusals. The calls of a whole translation: 2965.5 M before, 2972.9 M after (+0.25 %, counted on the Mac).

Seen, not of this part: in the code of the KERNEL (`import: @layout`) a path through a pointer field of the graph, `S\link\n`, is translated into C that does not compile; in a program it works (root_through).

PROOF (RP2, macOS, 25 December, over 10c3b39fc): generations equal, C b7cf697ab4187815; the C and the text of main by main's own tool and by the new one the same byte for byte; 204 cases asked, 204 passed, walk_check, pair, lexer, physical and interpreter_check among them.

Beside others: ../forest lies after it; examples' interp-groups before it, once its step with no name is mended (their `reached` reads the name of the last step but one, and `S\(E)\n` has none).
