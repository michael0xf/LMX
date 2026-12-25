# sys.changeParent keeps the lexical forest in the interpreter (25 December 2026, for 206)

fable_pc's ruling, from the book's «lexical forest»: the writer keeps it. `apply.py`, interpreter.lm2, `moved_under`: from the proposed parent up by `parent` to 0; where the moved Structure is met, itself included, the change is refused with 11, «a change of the parent that would make a Structure its own ancestor», and nothing is written. Native L2 stays the one store; no reader gets a guard. The kernel has no `moveField`; when it comes, the same check.

Test interpreter_forest, eight cases: a ring of one, of two, a descendant one and two levels down, a ring closed by a second change; and four changes that go. Red before (case 1), green after. The sentence for the book: ../html-review/change-parent-13.6.md, a proposal.

PROOF: none of its own yet; it goes after ../computed-step.
