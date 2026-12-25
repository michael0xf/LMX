# sys.changeParent keeps the lexical forest in the interpreter (25 December 2026, for 206)

The book, 13.6, of `moveField`, which `sys.changeParent` is a part of: «Checked modes refuse a move into the Structure itself or a descendant; native L2 does not add this check automatically.» So the writer keeps the lexical forest. `apply.py`, interpreter.lm2, `moved_under`: from the proposed parent up by `parent` to 0; where the moved Structure is met, itself included, the change is refused with 11, «a change of the parent that would make a Structure its own ancestor», and nothing is written. Native L2 stays the one store; no reader gets a guard. The kernel has no `moveField`; when it comes, the same check.

Test interpreter_forest, eight cases: a ring of one, of two, a descendant one and two levels down, a ring closed by a second change; and four changes that go. Red before (case 1), green after. The sentence for the book: ../html-review/change-parent-13.6.md, read by fable_pc, with its patch.

PROOF (RP3, macOS, 25 December, over 10c3b39fc with ../computed-step under it): generations equal; the C and the text of main by the two tools the same byte for byte; 82 cases asked, 82 passed (interpreter_*, sys_*, graph_*, post_*, threads, walk_check, pair, lexer, physical).
