# What a program writes to have a second Thread of its own (fable_pc, 23 December 2026; for Opus)

Sources: finder, `dev/k3-work/finder/THREAD-OF-A-PROGRAM.md` (2d44011bc); the book's 15.4-15.11 and 17.7, read by
me; docs/spec/LMX_semantics.en.md :3294-3298 (ours), read by me; both journals searched. **Nothing run yet:** the
three programs at the end are with haiku. D marks what is mine.

## The finding first

**The book does not say how a program makes a Thread.** It says that it is done by an operation and never names it:
- the book, :2869: «Receiving it does not start execution: a separate operation creates a new Thread.»
- our contract, docs/spec :3294: «Launching a separate child requires an explicit operation.»
There is no block of code in 15.4-15.11 at all (finder: 0), no form `lmx_thread`, `lmx_message` or `receive` in the
grammar, and the only code with `send:` is the root telling its parent the result (the guide :1463). Neither the
current journal nor the removed one has a word of the author's for that operation (searched by finder and by me).
A complete example, a client and a Message that answers, exists only in OUR patterns (docs/spec/patterns
`061_active_object.lm3`), which the book does not have.
**So «by the book's forms alone» the page cannot be finished: one form is the author's to give.**

## What the book does give (the forms that are written)

| Part | The book | What a program writes |
| --- | --- | --- |
| what a Thread is | 15.4 «A Message owns an isolated graph. A **Thread** is a Message that executes» | a Structure: its DATA and methods are the Thread's own graph |
| what it is given | 15.5 «Other data and references … are supplied explicitly when creating `lmx_message` or `lmx_thread`» | actuals of the creating operation |
| its box | 15.5.1 «An executing Message has FIFO mail and at most one active turn» | nothing: it comes with the Thread |
| a turn | 15.5.1 «A turn consumes at most one admitted input»; 15.11.3 «The recipient executes the incoming call» | the method that the letter calls |
| a call to it | 15.11: `post` with `ask`, `answer`, `timeout`, `undelivered`, `unanswered`, `catch` | `post:` with `ask: worker\method(…)` and `answer: place\method` |
| mail by hand | 15.11.3 «`post`, `send`, and `receive` share one inbox … its `0` end marker» | `send`, `receive` |
| the end of a turn | 17.7 `sys.endturn()`; «If another turn is scheduled, it begins at the ordinary entry» | `sys.endturn()` |
| its end | 15.9 «only user code sets `success` … `success = 1` is sufficient to stop the Thread at the end of the turn» | `success := 1` |
| a stop from above | 15.9 «`running = 0` may be a stop request» | the parent's act |
| its children | 15.5.2 «listed in the reference Array `Thread.children`» | read by the parent |

## The one form that is missing, and what I would put to the author (D, a proposal, not a decision)

By his own rule new operators go into `sys` (7 December). So: an operation of `sys` that takes the Structure which
is to be the new Thread's graph and what the child is given, makes the Thread with a copy of that Structure as its
isolated graph, adds it to the maker's `Thread.children`, and answers the reference by which `post` addresses it.
Its name and the spelling of its inputs are his. Nothing else is asked of him here: the rest is in the book.

## What the kernel takes today (finder's reading; the three programs will say the rest)

- `sys.endturn()` is taken by the translator and the interpreter (six tests).
- Threads, boxes and letters exist, but only through the kernel's own methods (`Thread\arena_graph_limit\create`,
  `Calls\arena_graph_body\put`, `Thread\arena_parent_child\add`, `RunningLane\arena_schedule\start`,
  `ThreadMail\…\accept`): `tests/turn_lent.lm2` makes two Threads that way. No test writes `post:`, `send:`,
  `receive`, `timeout:` as a form of a program.
- The words `post`, `send`, `receive`, `ask`, `answer` are not among the forms the translator names as «not written
  yet». What it does with a `post:` block in a method's body could not be told by reading.
- A written program is one turn on a bare Thread with no box (`stub.lm2`).

## Three small programs (with haiku; each translated and interpreted; the answer or the refusal by its name)

1. **Turns of the root.** Root code adds 1 to a place of its graph and calls `sys.endturn()` until the place is 3,
   then returns it. By the book the turn after `endturn` begins at the entry, so the answer is 3. It tells whether a
   written program gets a second turn at all.
2. **A `post` in a method's body.** `post:` with `ask: Service\compute(value := 6)` and `answer: Sink\accept`, both
   Structures of the same graph. It tells what the translator does with the form.
3. **`send` to the parent,** the guide's own example: `send: exit(exit_code: a; stdout: ""; stderr: "")` with a = 7.

## The slices, as far as they can be named before the form is given

1. ~~Waiting for a letter~~ **withdrawn** (the author, 17 December: no waking mechanism; a Thread looks and sleeps
   shortly; LMX_blog/2026-12-17-waiting-endturn-short-sleep-no-wake.md). What is done instead is small and is
   speed's: the short sleep made truly short on Windows, and a few looks with a yield before the first sleep.
2. **The root has turns and a box:** `main` starts the root as an ordinary Thread; `sys.endturn()` leads to a next
   turn; `success := 1` ends it; the end of the program is the end of the root Thread (program 1).
3. **`post` with `ask` and `answer` between two Threads that the kernel's methods made** (as `turn_lent` makes
   them): the program's forms over the mail that exists.
4. **The creating operation,** when the author has given its form: a program with a second Thread of its own, by
   the language alone. The agents' door then needs no line in the program.
5. `timeout`, `undelivered`, `unanswered`; `send` and `receive` by hand.

**Simple parts (haiku, helper, finder):** the three programs; the list of the kernel's methods that `turn_lent`
calls to make a Thread, with their inputs (it is what the creating operation will do inside); our patterns that use
`post` sorted by which forms each needs.
Not simple: slices 2 and 3.

## The three programs, run (haiku, main 403527b99, the tool of generation 3; `dev/k3-work/haiku/fable_three/`; not mine)

1. **Turns of the root:** translated and built; it ends at the FIRST `sys.endturn()` with exit 0 and the place
   holding 1, where the book gives 3. The interpreter answers 0. So a written program has one turn, and a turn that
   is ended without `success` is reported as a program that ended well.
2. **`post` in a method's body:** the translator refuses with code 11 and the words «the local is read before
   anything gives it a value», naming `value`, «in the root of the file». That is not the cause: it has walked the
   lines inside `post:` as ordinary calls and met `Sink\accept` with its input left out. **The form `post` is not
   known and is not named as unknown.** The interpreter: «a call of what is not one method of the program is not
   interpreted yet».
3. **`send` to the parent:** the translator refuses honestly, code 15, «a form is not written yet: call_method
   send». No message with exit_code 7. The interpreter: the same sentence as in 2.

What they add to the slices:
- to slice 2: after `sys.endturn()` the root gets its next turn; and the end of the program is the end of the root
  Thread, by `success := 1` or by a stop, not by the end of its first turn;
- a small one before slice 3: `post:`, `ask:`, `answer:` are refused by their own names («not written yet») until
  they are written, so that no program is refused for a cause it does not have.

## The form is given (the author, 23 Dec, in mac-opus's session; word for word)

«opus предлагает worker :@Thread sys.thread(@Counter) -- ok, только там еще почтовый менеджер передавался но можно
считать что дефолтный»

So a program makes a Thread by **`worker :@Thread sys.thread(@Counter)`**: an operation of `sys` that takes the
Structure which is the new Thread's graph and answers a reference of TYPE `@Thread`. The mail manager is an input of
the making as well; where it is not given it is the default one. The name and the writing of that second input he
did not say; it is not needed for the first slice, which takes the default.
The finding at the head of this page is closed by it; slice 4 has its form. What `sys.thread` does inside is what
`tests/turn_lent.lm2` does by hand today: a Thread on an arena with a copy of the Structure as its graph, its body
put, the child added to its parent, its lane started.

## How the root ends: a correction (23 Dec, late; on fifth's question)

I wrote above «the end of the program is the end of the root Thread, by `success := 1` or by a stop, not by the end
of its first turn». That said too much. The book, the root entry (:3414 and on): «The root's last evaluated
expression supplies the file's exit value. R0 itself declares no result, so return at that entry is bare.» So:
- a turn of the root that RETURNS ends the program with that value, as every program of today does;
- a turn ended by `sys.endturn()` gets a next turn at the entry (17.7), at once where the box is empty (15.5.1);
- the root stops also where `success = 1` is found at a turn's end (the exit value is 0 for now; the book's way to
  report a result from such a root is `send: exit(…)` to its parent, when `send` is written), or by `running = 0`.
What a returning body means for a Thread that is NOT the root is not decided here; it comes with `sys.thread`.

**A correction to the three results (haiku, 23 Dec, late):** all six runs went by the long walk: the tool of j156
carries its own kernel beside it while the programs' kernel was main's, so the translator said each time «every
method is walked, for: the kernel of the graph is not the program's own». The three answers above are therefore
answers of that walk, not of a whole translation by the current tree. haiku repeats all three, with the
interpreter, on a tool that has main's kernel as its own (j159). And «turns: 0» is main's kernel; on fifth's slice
of the root's turns the same program should give 3. **Until the repeat, read the three results as provisional.**
