# own-name: a name that is a place of the group names no Structure further up (mac-opus, 25 December 2026; over b1a3a1c75, after ../block-path and ../entries)

Which places of its owners a group needs (its hidden inputs) is gathered from the names in its text: a name that finds a Structure whose methods need a place passes the need on. The finding looked for Structures alone, level by level upward, and passed over a PLACE of that name. By LMX_semantics 17.2 the nearer declaration hides the outer one («Adding `x :int` to `inner1` would shadow the outer declaration»), so an INPUT that bears the name of a group is the input.

It was a hidden input too many, never one too few: a wrong refusal, or a needless argument, and no wrong number. The commonest bearer is `lexical`, the input of every general signature.

**The change** (walk.lm2, `state_table_to_int` scan, one place): where a Structure was found, every level below its parent is asked for a declaration or a record of that very name; if one has it, nothing is found. Not looked at: names inside a modifier block and a method's locals; there it is as before.

**The case**: `own_name_hides`: a comparer with an input `left` beside a group `left`. Before: «method_ref_hidden order». After: 0.

**A package is written with the dot and nothing hides it** (the author, 25 December, LMX_blog/2026-12-25-package-with-the-dot-is-never-hidden.md). Tried over this change, `dotted/`: a place `toy` beside `toy.decimal\half`, an input and a local (`dot_shadow`: 0 compiled, 0 interpreted), and a call `box.inner\raise(…)` inside the package `box` from a method with an input `box`, where the called method needs a place of the package (`dot_inside`: 12 compiled, with this change and without it). opus's own case, package_dot_shadow, is not on main yet and was not run.

**The kernel's ready C moves**, and it is to be shown: twelve methods lose a hidden input, none gains one, and nothing but them, their calls, their rows and the shapes of the rows changes; the text of the graph is the same.

| Methods | Lose |
| --- | --- |
| `Collection\arena_thread_state_thread\…` | `lm_arena` |
| `L1EmitDecl\struct_name\write`, `text_put\add` | `lm_arena` |
| `L1EmitHeader\` `add\run`, `escaped\run`, `grow\ensure`, `put\run`, `refuse\run`, `say\run` | `lm_arena` |
| `L1EmitStmt\` `assign_at\find`, `else_follows\run`, `name_is\check` | `lm_refused_rule`, `lm_refused_node`, `lm_out`, `lm_used`, `lm_room`, `lm_failed` |

The programs of the table: 451 of the 898 were counted, in the order of the table, and the count was stopped, for it held three places of the window for an hour. Of them none changes its exit at translation and none gains an input; beside the twelve, `GraphDump\arena_structure\counted_fields` and `name_word_equals` and, in walk_random_gen, `WalkRandomGen\gen_call\build` lose some. `coder` knows (his one resolution of a name to a Structure).

PROOF (RP26, macOS, 25 December, over 214, 94b9d978d, by the short way; block-path, entries, own-name, entries-handed and cell-store together): generations equal, C db6d74ada03bc328; 289 cases asked, 289 passed. The text of main is the same; its C differs by the field `address` of the rows (../entries) and by the hidden inputs that ../own-name takes away.
