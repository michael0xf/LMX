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

1. **Waiting for a letter** (WAITING-FOR-A-LETTER-20261223.md, in force again by the author's words of
   23 December: «Если есть ходв с ввигрышем -- делайте именно их»): a wait that ends at a ring or at a limit.
   speed builds it. In time it comes after slice 2, which fifth has nearly done.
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

## What a turn of a made Thread runs (23 Dec, late; on fifth's question; D, from the book's general sentences)

fifth asked which of two: (1) the made Thread has no body, each turn runs the call of one letter; (2) Counter's own
entry code runs as each turn, like the root. **Both are one rule, the root's own, and a made Thread is no special
case:**
- «A parent equal to 0 … occurs at every Thread's R0» (:3420): the made Thread has its R0, the copy of Counter.
- The R0's own CODE is its main algorithm and «runs from its beginning as CODE» (:3415), at its first turn; «no
  Main wrapper or alternate root dispatch is inferred». A METHOD inside Counter is no entry: «A method description
  stored in DATA does not by itself become an entry point» (the same place). So in the example shown to the author
  (`Counter` with `count` and a method `run`) the Thread runs nothing until a letter calls `run`.
- A letter that carries a call is run in a turn of its own, the reached method with its own DATA: «received Messages
  use their reached method's actual DATA»; «The recipient executes the incoming call … each in its own serial turns»
  (15.11.3); «A turn consumes at most one admitted input» (15.5.1).
- `sys.endturn()` in the main algorithm asks for another turn at the entry (17.7). A main algorithm that returns, or
  that is empty, is complete and gets no further turn; the Thread lives on for its letters. This is the root's rule
  too: there the parent stub takes the file's exit value and closes the program.
- The Thread ends by `success := 1` found at a turn's end, or by `running = 0` (15.9). A return never ends a made
  Thread.
- With no letter and no turn of the main algorithm asked, it takes no turn and waits (WAITING-FOR-A-LETTER).
So (1) is what comes out for a Counter with no CODE of its own, and (2) for a Counter that has some.

**One thing the first case must show, not decided here:** a method of Counter that names a place OUTSIDE Counter by
a path from the program's root. The made Thread's graph is the copy of Counter and nothing else («Other data and
references … are supplied explicitly», 15.5; «Sharing a binary shares machine methods, while each Thread retains
its own graph and state», :3424), so such a path has no place in it and must never reach the maker's graph in
silence. What the translator and the run do with it today is to be reported by its name.

## Slice 3, `post:` with `ask` and `answer`: three points and one of order (23 Dec, late; on mac-opus's questions; D; nothing run)

The cut is mac-opus's, `dev/k3-work/texts/post/README.md`. What the book settles, by its general sentences:
1. **Which input of an answer takes the value: the ordinary call decides.** 15.11.1: the result «is sent to every
   explicitly prepared answer destination; each recipient then performs its own ordinary call»; 15.11: «map
   arguments and results» by «the common LMX rules». So the value is the ONE POSITIONAL ACTUAL of that call:
   `answer: Sink\accept` is the call `Sink\accept(R)`, and `answer: Sink\accept(from := 2)` is
   `Sink\accept(R, from := 2)`, bound exactly as those calls written by hand. No rule «the one input left without a
   value», and no refusal of its own. A destination with no input is lawful: «A no-argument handler is triggered by
   its exchange event» (15.11.3); it is called without the value.
2. **What the sender may check: what the declared TYPE of the reference says, as for every path through a
   reference.** `worker :@Thread` says nothing of Counter, so the check of the call is the recipient's, on its own
   lane: the book has a section for it, 15.10 «Checking an incoming operation». A refusal there is the book's
   `undelivered` (15.11: «Handle refusal to deliver an original request before execution»), with the original
   recipient and the actuals as they were formed. The sender checks its own side: the actuals, and that each answer
   can take one value. **No inference from a `sys.thread(@S)` that happens to be in sight:** one `post:` would be
   checked in two ways by where its Thread was made. Saying the Structure in the TYPE has a form already, the
   declared requirement of the place; whether what `sys.thread` gives is admitted at `:@Counter` is not decided
   here and is not needed for this slice.
3. **An `ask` with no `answer` is lawful** (15.11.1 «A no-result callable produces no synthetic reply»; 15.11.2 «A
   deliberate no-result call is not unanswered merely because no reply exists»). The general form of «no reply»: a
   reply is sent where the sender prepared a wait, and a wait is prepared where the post has any destination for an
   outcome of that ask: an `answer`, a `catch` of a declared exit, an `unanswered`. With none, the letter carries
   no wait and the recipient stages nothing.
**Order:** 15.8.2 «Outgoing letters remain staged during a turn. A successful boundary publishes them in staging
order; a failed boundary discards unpublished staging. Already performed graph mutations remain.» It holds for
`post:`. The waits of a failed turn go with its staging, so nothing is `unanswered` for a request that never left;
and the timeout's start («when the original letter is sent», 15.11.2) is the boundary that publishes (D).

## A correction to the second program's result (mac-opus, 23 Dec, late; its run, not mine)

What I concluded from program 2 was wrong. `post:` was not misread. The program had a Structure named `Service`,
and `Service` is a Structure of the kernel (`service.lm2`) at the same root: the program's own became a second of
that name, and the walk took its definition for code; hence the refusal 11 «the local is read before anything
gives it a value». With other names the translator answers honestly, 15, «a form is not written yet: call_method
post». **So the small slice «the forms of the mail are refused by their own names» is not needed and is struck.**
What the program uncovered instead is larger: 96 names of the kernel are taken from every program (Opus has it).
The book's sentence that this breaks, html/LMX_grammar.en.md :1087-1089: «Every kernel package separates its first
field with one dot and later steps with `\`: `math.cephes\sqrt`, `sys.c\layout` …» and «An ordinary user Structure
with the same name retains its own paths, such as `net\layers`.»

## What a letter carries, and `undelivered` (23 Dec, late; on mac-opus's questions; D where marked; nothing run)

**A. What a letter carries.** The ground: 15.4 «A Message owns an isolated graph»; 15.6 «Every Message owns one
logical arena of mutable data»; 15.8.1 the storage of a letter joins the recipient's arena; 15.8.2 «To mutate one
value safely, send its owner the complete operation»; 15.11.1 «formed actuals». So a letter carries VALUES, copied
when the post is formed into the letter's own arena. The same for the result that comes back.
1. An Array (`[]int`, `[]char`, a text as written): its elements with its length; the input gets an Array of its
   own. Right.
2. A Structure (`@S`, an `lmx`): a deep copy with one map and a zero parent, as `merge` copies (14.3.3) and as
   `sys.thread` copies its Structure; the recipient gets the address of ITS copy. A branch that is both
   `independent` and `immutable` keeps its reference (15.7.1), which the copier has already.
3. `:@char` from a variable: no case of its own. It is a pointer, see 5. A text as written is an Array of its
   characters and goes by 1, whatever the TYPE of the input; the recipient binds it by its ordinary conversion.
4. A Thread: the one address that goes as it is. It is an addressee: 15.8 «Admitted local Message operations use
   physical memory addresses»; «An explicitly supplied delivery service resolves an address». That it may be stale
   is the delivery's to find, as `undelivered`.
5. Any other pointer: refused at translation, as a rule and not as «not written yet»: an address of one arena is
   nothing in another.

**B. `undelivered`.**
- **Which events.** 15.11: it handles «refusal to deliver an original request before execution». So both: no way
  to the Thread, or the Thread ended; and a request the recipient refuses at its check before it runs anything
  (15.10): no such method, actuals that do not fit.
- **A method that ran and whose value no letter carries** is not `undelivered`: 15.11.2 «An already computed answer
  cannot reach one destination | That answer delivery's rules apply; the source call does not become an undelivered
  request.» And it need not arise from a TYPE: the recipient knows the result's TYPE of its method before it runs
  it, and 15.10 has «the plan retains the selected implementation, arguments and result destinations» after the
  check. A result that no letter can carry is found at that check, so it is a refusal before execution (D).
- **Its actuals.** The book: it «gets its original recipient and already formed arguments» (15.11.2); the handler
  «sees the original formed x/y» (15.11.4); «A no-argument handler is triggered by its exchange event» (15.11.3).
  D, by the pattern of `answer`: an ordinary call; the recipient the first positional actual, then the formed
  actuals of the ask as they were written, positional in their order and named by their names; a handler with no
  input is called without them. **The book has no example and no further word:** whether a handler that takes
  fewer inputs than the ask had actuals is lawful is not said.
- **Which method was asked:** no word in the book; nothing is passed for it (D). The handler stands in one `post:`.
- **The words of a refusal:** not the program's. 15.11.2: «Delivery-state inspection uses the mail API, and
  diagnostics do not reevaluate original argument expressions». The cause is a state of the wait, to be read by
  the mail API when that is written; until then a line said, on the asker's side.

## `catch` under a `post:`, and a correction: `undelivered` and `unanswered` are HANDLERS (23 Dec, late; D; nothing run)

**The book's words tell two kinds apart, and I gave mac-opus the wrong pattern for one of them.**
- `answer` is «Prepared destinations for the calls' results» (15.11): lines that name a call.
- `undelivered`, `unanswered` and `catch` «Handle» their events (the same table), and the book calls them
  handlers throughout: 15.11.3 «the sender executes answer calls and outcome handlers, each in its own serial
  turns. A no-argument handler is triggered by its exchange event»; 15.11.2 «A handler's input `time` and the
  setting `timeout\ms\time` remain distinct sources»; 15.11.4 «Q2's handler sees the original formed x/y … the
  handler logs». **A handler is a Structure with inputs of its own and a body.** So `undelivered:` is not a line
  that names a call, as I said «by the pattern of `answer`»; it is a body, and what it «gets» (its original
  recipient and the formed arguments) comes to its inputs by the ordinary mapping of a call.
**`catch` under a `post:` is the ordinary catch container** (15.11.2 «The associated ordinary catch receives its
name and payload»): 10.3.3 «A catch container is ordinary DATA for its named CODE children. Declare shared inputs
once directly inside it … Each handler body is a child Structure»; 10.3.2 «The selected catch container receives
the payload in its DATA with the same argument mapping and checks used by an ordinary call».
**How it comes a turn later:** by the handler's CALL, which the book has beside its delivery, 10.3.3: «`C\catch\Name(args)`
explicitly calls its named CODE. Each such call has its own inputs and locals … It creates no separate hidden
environment and does not extend the frame's lifetime.» That is the old sentence «an expired stack frame cannot
become a handler environment» kept: the handler is called in a turn of the sender, with the payload as its
actuals; a local of the method that wrote the post is not there.
**An unhandled declared failure cannot arrive (D).** 10.3: «For each declared name a caller provides a `catch` or
declares outward propagation in its own `throws`; otherwise the call is rejected»; a post cannot propagate
outward, its turn being over; 15.11.1: «declared exits are checked» before sending. So the letter carries the
names the post handles, the recipient's check (15.10) holds them against the method's `throws`, and a declared
name with no handler is a refusal before execution: `undelivered`.
**The implicit failure `interpreter`.** Most arise at the check of the call and are refusals before execution.
One that arises while the method runs: :1707 «They use the same named handler mechanism, but catching them is
optional. An unhandled implicit failure reaches the executing Message's root and stops that object's execution».
So a handler named `interpreter` in the post's catch receives it; with none, it is the RECIPIENT that executes,
and the recipient that stops. That one bad call can stop a worker is the book's sentence read plainly; Opus is
told, in case the author is to see it.

## The asker's letter when the call began and its Thread stopped (24 Dec; on mac-opus's question; D; nothing run)

The case: a letter's method runs, an implicit failure arises, the post has no handler `interpreter`, the recipient
stops (Opus, by :1707). The call was begun, so it is no `undelivered`; no value, so no `answer`; no handler, so no
`catch`.
- **Not `unanswered` at once.** The book ties it to time: «Handle expiry of a reply wait» (15.11); «Wait expires |
  `unanswered` receives the original request's data, timing, and state» (15.11.2); its handler has an input `time`.
  A wait whose Thread has stopped has not expired, and a post with no `timeout` has no expiry at all.
- **Now, while `timeout` is not written:** the bare note, which calls nothing, closes the wait, and its words are
  said on the asker's side (mac-opus's proposal). Right.
- **When `timeout` is written (D):** the note sets the wait's delivery state, «begun, and its Thread stopped»
  (15.11.1: a wait holds its delivery state). A wait that has an `unanswered` is KEPT until its expiry and then
  gets its handler, which «receives the original request's data, timing, and state»: the state is how the program
  learns why. After that it is closed, for no late answer can come from a Thread that is gone. A wait with no
  `unanswered` is closed by the note at once, as now. So the note is not built as the last word on such a wait.
- **Outside the turn's list:** yes. 15.8.2 drops what the failed turn had staged, and that is the turn's own work.
  This note is the mail's act at the end of the Thread, as the refusals are for the letters left in its box: those
  never began and are `undelivered`; this one began.
The book keeps the five apart, 15.15: «Parsing failure, admission refusal, execution error, lost reply, and
still-running work remain distinct.»

## `timeout` and `unanswered` (24 Dec; on mac-opus's four points; D where marked; nothing run)

The book: 15.11 `timeout` «A separate setting for how long to wait», `unanswered` «Handle expiry of a reply wait»;
15.11.2 «Wait expires | `unanswered` receives the original request's data, timing, and state»; «The timeout starts
when the original letter is sent. Expiry alone neither cancels work, deletes routes, suppresses a late answer, nor
releases a live arena. Subsequent action is user policy»; «In DATA, `timeout: ms: time :int 500` gives the path
`timeout\ms\time` … A handler's input `time` and the setting `timeout\ms\time` remain distinct sources»; the guide
8.3 «with a threshold of 500 ms, a reply may be observed at 512 ms, but the threshold remains 500. Such a late
reply is not automatically discarded»; 15.15 «A timeout cannot interrupt arbitrary native instructions».
1. **`timeout` is a setting, DATA of the post,** read at `timeout\ms\time`, computed once when the post is formed,
   with the rest of the description («bound before requests are published»). **Only `ms`:** it is the one the book
   writes; another name there is refused by its name until written, so that a slip is not a post with no expiry.
   **`unanswered:` with no `timeout:`** is lawful and is never called: «A deliberate no-result call is not
   unanswered merely because no reply exists»; no refusal of its own, no default expiry (the book gives none).
2. **Its inputs:** the Thread asked and the formed actuals positional, as for `undelivered`; **timing and state by
   NAME,** `time` and `state`: the book itself names the handler's input `time`. That is an ordinary call with
   positional and named actuals. `time` is the time that has passed since the letter was sent, in milliseconds,
   not the setting («remain distinct sources»; «observed at 512 ms, but the threshold remains 500»). `state` is
   the wait's delivery state; its values are named in one place of the mail, not written as bare numbers. An ask
   whose own actual is named `time` gives that name twice: the ordinary refusal. Whether a handler may take fewer
   inputs is the question already with the author; this example goes with it.
3. **After the handler the wait stays** and a late reply still calls `answer`; `unanswered` is called once for a
   wait. A wait whose Thread has stopped has it at its expiry and is closed then. A reply, a refusal or a failure
   before the expiry closes the wait, and no `unanswered` comes. An expired wait that never gets a reply stays
   until its Thread ends: «Subsequent action is user policy», and the act that drops a wait is the mail API's, not
   written.
4. **The clock starts at the boundary that sends the letter.** **The asker's own Thread looks, between its turns;
   no timer thread.** Its wait for a letter ends at the nearest expiry at the latest: one more time given to the
   wait (WAITING-FOR-A-LETTER). One expiry is one turn. **A letter before an expiry, and exactly (D):** the letters
   that were in the box when the expiry was seen are served first, then the expiry is acted on if its wait is
   still open. So a reply that had come in time is never called unanswered, and letters that keep coming cannot
   hold an expiry back for ever.

## Native code in a made Thread: from where it reads the graph (24 Dec; on fifth's half page; D; nothing run)

fifth (dev/k3-work/fifth/THREAD-MODE-HALFPAGE-20261224.md): a made Thread's root is the copy of Counter; compiled
code reads the graph by a chain of indices from the PROGRAM's root (`lm0_graph`), so over the copy it reads wrong
places. Three ways: (a) hand native code a VIEW shaped as the program's root with the copy at the module's index;
(b) compile the reads relative to the method's own owner; (c) rows only for methods that read nothing outside
their own Structure, the others interpreted.
**The sentences.** 17.1 (:3425) «Sharing a binary shares machine methods, while each Thread retains its own graph
and state»; (:3420, :3429) a parent equal to 0 «occurs at every Thread's R0», «R0 has no enclosing lexical scope»;
15.5.1 (:2880) «In an interpreted Thread the interpreter executes the graph and calls the native implementation of
a method where one exists. Native code never enters the interpreter». The author, 18 December
(LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md:7, :27, :39): «делайте прямые вызовы и дефолт
нативынй»; «интерпретатор это сам отдельный L3 Thread … очевидно он не может одновременно с native использовать
тот же граф»; «нативная откомпилированная часть не должна о нем ничего знать».
**Not (a) (D).** The view is a Structure made to look like the maker's root, standing in a Thread whose graph is
its own and whose R0 has no parent: a shadow of another Thread's graph, kept only so that an address by the wrong
base goes on working.
**(b) is the sense (D).** One machine method is shared by Threads whose roots differ, so it cannot reach a place
from «the root»: it reaches it from what is the same in every Thread that can run it, the owner it is called on.
It is also what the author's default asks: a made Thread is native by default, on the binary's own methods over
its own graph. It changes the C of every program, so it has a page of its own before any code; it meets slice 5
of KERNEL-NAMES (the kernel's places from the kernel's root, one for the process and sealed).
**(c) first, and its check is of all that the row can reach.** A native method calls other compiled methods
directly, and those read by the same chain: the kernel's among them (`Platform\…`), for the kernel's cells are
reached from the same root. So «reads nothing outside its own Structure» is asked of the method AND of every
method it can call natively; one that fails it has no row in the copy and is interpreted. A read outside the copy
fails; it never reads the maker.
**Who chooses the mode at `endturn`:** beyond fifth's lines there are 15.5.1 (:2880), :3044 and 16.x (:3392) «In an
interpreted Thread a call whose target has no native entry is interpreted. Nothing is compiled implicitly …
endturn alone does not compile», and the author's words above. None gives a form by which a program says the
mode. fifth's D (ready code: native; else interpreted) is his «дефолт нативынй» with the book's :3392; no form is
to be added.
