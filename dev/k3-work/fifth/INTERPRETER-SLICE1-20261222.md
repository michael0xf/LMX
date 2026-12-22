# Interpreter, slice 1: points 2 to 4 (fifth, 22 December 2026; for fable_pc and Opus)

On top of `dev/k3-actors/fable/INTERPRETER-FIRST-20261222.md`. Nothing is written yet. **D** is a derivation of mine.
`S:` is `html/LMX_semantics.en.md`.

## A. The frame

`S:` 328: «A name identifies a place from which a value can be read or to which it can be written. Together these places
form the call frame.» `S:` 330: «Each call owns its declared input places and CODE locals.»

- A frame is an ordinary Structure in the arena of the interpreter's Thread. Its fields are places: first the DATA of
  the method's group in its order (the formals), then each CODE local, added when the walk reaches its declaration.
  A place is a `{type value}` record, the same as in the graph. No frame format, no side table, no pass before the walk.
- Filling a formal (`S:` 1165-1171): the actual; else the value of an active lexical frame; else the declared source in
  the graph, evaluated in this frame when the value is needed. **D**: the frame's parent is the frame of the lexically
  enclosing owner, carried by the call, or 0 where that owner has no active one (then the declared source in the graph). It is never found by going up
  the callers (`S:` 1169). A call never writes the graph. A declaration reached again in the same activation fills the same place.
- A name is found by the identity of its interned name among the places. **D**: linear, as the graph does; the JVM's
  fixed slots are not a check, so they are no matter of this slice. The place of a name does not change while a method runs, so later the walk may
  keep the index in the frame, never in the graph.

## B. A call, interpreter to interpreter

The actuals are obtained in the caller's frame before the call, in no order that the page or a test leans on (the demand by role of `S:` 661 is a
later slice); the callee's frame opens and takes them; its
CODE is walked; `return:` puts one value record into the caller's buffer and ends the walk of that method. The frame is
then simply left: the collector at `endturn` owns it. The only check on depth is «the end of the stack or memory» (`S:` 1437), measured by the Thread's own limits, with no number of ours; a
loop of calls grows the arena until the turn ends, which slice 1 accepts and says.

## C. One walk, and no second list of forms

A cell of CODE is a declaration, an operation, a statement word (`if else while return break continue`) or a call.
- Operations: the same two questions the translator's walk asks, `Operations\list_name_to_ref_sign\row(list name)` and
  `Operations\list_node_to_int\usage(node)`, over a list opened once per turn; the value by
  `Static\arena_sign_left_right_result_to_int\applied` (on main, badf5ccf9). `:=`, `++` are told by the row's kind.
- Statements: today the words are written inside `walk.lm2`. **D**: one method, «what is this cell of CODE», stands in the
  component `graph`; the translator's walk asks it too (generations stay equal). That is the whole shared list.
- Values: record to value as the fold reads it; a computed value lives on the C stack; `:=` writes the bytes of the place,
  keeping the low bits. No allocation per operation.
- Checks, at the operation and on its own operands: no value (`/ 0`, a shift count), the call depth; with pointers, the
  write wrapper of `S:` 1445, a read of a local place with no value yet, and the TYPEs of the operands (`S:` 1436-1437). Nothing else. A form not covered is told by name, as the walk does.

## D. The Thread, its start and the Message

- The C, the program's text and the imprint are all written before the graph is given away: a test may write the graph through a path, so nothing of
  the product is made from it afterwards. The tool generates the C first (`S:` 1443: the `test` phase follows L1/C generation and precedes machine compilation).
  **D**: so the tool has no further use of the graph, and hands it to the interpreter with its arena, as the parser's
  reply hands over its donor arena. Ownership moves; nothing is shared, nothing is copied, and nothing comes back.
- The tool creates the interpreter as a child Thread (the shape of `parser_service.lm2`), sends the Message with the
  graph, and waits for the reply with a limit; a `test` that does not end is the limit's matter.
- The reply: 0 and «all passed», or the name of the first `test` that returned 0, or a refusal by form. `S:` 1443: «A
  required `test` returning 0 stops the build.» The tool prints the name and ends with an exit code of its own.
- A `test:` form stays data for the translator's walk (today it is answered «not written yet»).

## E. Order of the work

1. `kernel/interpreter.lm2`: frame, walk and call for `int`, a local, `+`, `<`, `if`, `return`; its entry is the turn of
   its Thread. A kernel check case starts it on a graph read from a text and compares the reply.
2. The tool's `test` phase; `tests/test_in_data.lm2` passes with the check executed; a case whose `test` returns 0
   stops the build with the name.
3. `while`, `else`, `:=`, the rest of the signs, pointers; random methods by both roads.

## Which tests run (fable_pc's answer)

Not every stored `test:`: a test belongs to a Consumer (`S:` 1466), and the build runs those that admit a call being compiled (`S:` 1428, 3796-3798). The
translator's walk meets each such association at the call it compiles and gives the tool the list (checking Structure, candidate), which the tool sends
with the graph. «Multiple tests run in order. The first 0 stops the check; success requires every test to return 1» (`S:` 1466). A `test:` that no compiled
call reaches is data.

Settled (Opus, the same day): the phase runs the tests of the Consumers that admit a call being compiled, each once, in the order the walk meets them. Slice 1
interprets every call: in this phase the program's own C is not compiled yet, so the native methods of `S:` 1443 are only those the tool itself carries.
