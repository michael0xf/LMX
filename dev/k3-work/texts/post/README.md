# `post:` with `ask` and `answer`: the letter that carries a call (texts, 23 December 2026)

Slice 3 of fable_pc's THREAD-OF-A-PROGRAM, given by opus. The book: 15.11, 15.5.1, 15.8, 15.9; the guide 8.3; CORE 7 («post between threads»: the other Thread makes the call itself, no interpreter in the path). fifth writes the other half: `sys.thread` and the
turn (dev/k3-work/fifth/SYS-THREAD-PLAN-20261223.md). **No code yet.** D marks what is mine and not the book's.

## What a program writes

```lmx
Counter:
    count :int 0
    add:
        by :int
        return: int
        to:
            \count := \count + by
            return: \count
Shown:
    last :int 0
    take:
        value :int
        accept:
            Shown\last := value
...
        worker :@Thread sys.thread(@Counter)
        post:
            ask:
                worker\add\to(by := 6)
            answer:
                Shown\take\accept
```

## What binds us, from the book

1. Everything of the post, answers too, is bound BEFORE a request leaves; the arguments are formed once, by the sender, and never again.
2. The recipient executes the call, in its turn; the sender executes the answers, in its own. Each `ask` once; its one result to EVERY `answer`; the rows are not paired.
3. A method with no result sends no reply. No join over several asks.
4. The wait is the sender's, apart from its box, and is found by its original request: two runs of one `post:` in the source are two waits.
5. The prepared mail leaves only when the turn ends well (15.5.1, CORE 7: staged, outbox).

## The letter (D), for fifth: what stands in it

A letter is what it is today: a Message on a donor arena whose graph is the envelope of deliver.lm2, {asker, payload}. New is the payload, an ordinary Structure of records:

| Field | A call | A reply |
| --- | --- | --- |
| `kind` | 1 | 2 |
| `wait` | the number of the wait at the sender | the same number, given back unread |
| `path` | the names from the root of the recipient's graph to the method: `add`, `to` | none |
| `inputs` | the actuals, each a {type value} record with the name of its input | none |
| `value` | none | the {type value} record of the result |

- **The path is names and not an address.** The graph of another Thread is its own: the sender may not read it, and an address of the maker's Counter is no address in the copy. The recipient finds the method on its own lane by the ordinary lookup.
- **`wait` is a number that never comes twice in the sender's life,** not an address: a late reply to a wait that is gone finds nothing, and never another one in its place.
- **Records of system TYPEs only** in the first slice. A Structure as an actual or as a result crosses by GraphTransfer, later; a pointer never.

## Who does what

| | |
| --- | --- |
| **fifth**: the turn takes ONE letter, asks its `kind`, and gives it to one of two methods; ends the turn; the graph and the native row of a method by its path | `sys.thread`, thread.lm2 |
| **texts**: `Exchange\call\run(letter)` at the recipient: path, inputs, the native row called, a reply staged where there is a result | a new file, exchange.lm2 |
| **texts**: `Exchange\reply\run(letter)` at the sender: the wait by its number, each answer called with the value, the wait closed | the same |
| **texts**: `post:` in the translator: the waits, the letters, the function of the answers | walk.lm2 |

**The answers need no table:** they are written in the source beside the `post:`, so the translator writes for each `post:` one C function that makes these calls, and the wait holds its address. Only the call at the recipient goes by the native rows of mac and fifth.

## Agreed with fifth (21:15)

- The turn takes ONE letter, reads `kind`, calls `Exchange\call\run(letter)` (1) or `Exchange\reply\run(letter)` (2) on the current Thread, and ends the turn. The answer: 0 done; 1 the letter cannot be served, which the method has said (the turn ends well, the Thread lives);
  2 memory is short (the turn fails). The Thread and its arena: `Thread\ref_lmx\current()`.
- The method: the ordinary lookup of the names from the root of the current graph; then `Tables\arena_key\native_row(arena method)`, the row record or 0, its field `row` the number; `Calls\rows_count_number\find(lm_native_rows, lm_native_row_count, number)`;
  `Calls\row_thunks_count_actuals_result_failure\call(row, lm_native_thunks, count, actuals, result, failure)`. Where there is no row: the interpreter.
- `actuals` are the PLACES of the values in the method's order, not records; for a system TYPE the place is the bytes of its record.

## Decided by fable_pc (21:35; THREAD-OF-A-PROGRAM, its end)

1. **An answer is the ordinary call with the value as its ONE POSITIONAL ACTUAL.** `answer: Shown\take\accept` is `Shown\take\accept(R)`; `accept(from := 2)` is `accept(R, from := 2)`. What the ordinary call refuses is refused with its words. A destination with no input is called without the value (15.11.3).
2. **The sender checks its own side:** the actuals as formed, that each answer can take one value. The call itself is checked by the RECIPIENT, on its own lane (15.10). No inference from the `sys.thread(@S)` that made the Thread. A refusal there is `undelivered`, no throw.
3. **An `ask` with no `answer` is lawful.** A wait is prepared where the post has any destination for an outcome of that ask (an `answer`, a `catch`, an `unanswered`); with none, `wait` is empty and the recipient sends nothing.
4. The waits of a turn that failed go with its staging. The timeout starts at the boundary that publishes, not at the line of the `post:`.
5. A Structure as an actual: refused by its name, not written yet, in the first slice.

## Written: `kernel-3/kernel/exchange.lm2`, `turn.lm2`, `layout.lm2`, the case `exchange`; over f472c8b6b

(`apply_layout.py` and `apply_turn.py` lay the two shared files.) Two Threads made by hand, each current in its turn on one lane: a call by names with an actual and its value back to the answers; a method with no value; a call whose outcome nobody wants, and nothing comes back; two waits
answered out of order; a reply to a wait that is gone changes nothing; no such method, an actual too many, one missing: refused in words, and the Thread serves the next letter.

- **The boundary.** A letter is laid in a list of its Thread, with the arena it stands in, and leaves in `Turn finish`: into the box where the turn ends well; dropped, and the waits made in that turn with it, where it fails (15.8.2; agreed with fifth). A lent turn posts its own letter at the boundary, as before.
- The answers get the graph of the sender as their first input: a method that reads the program's graph must be handed it, and its address could not be taken otherwise.
- NOT YET: the native row (the call goes by the interpreter alone: Tables native_row, of mac); actuals by name; `undelivered` (a refusal is said on the output of the recipient); more than one lane.
- A method of a Thread changes the Thread's graph by `\count := …` or by a path, `Box\count := …`. A bare `count := …` with no active owner is a working place of the one call (html LMX_semantics 17.3.4; I had asked mac-sonnet for the other reading, and opus set it right).

## `post:` in the translator (22:20, over 2716ce893): walk.lm2 `posted`, the case post_form

Three generations equal (C c55c156c5c3b01dc), main's C and text byte for byte, 52 of 52 cases. For `ask: worker\add\to(by * 2 + 1)` with `answer: PostTake\accept(by)` it writes:

```c
ExchangeWait * lm_w0 = …post_wait_begun();
int lm_p2 = by;
ExchangeAsk * lm_k3 = …post_names_actuals_formed(2U, 1U);  name "PostTake", name "accept", given "int" &lm_p2;  …wait_ask_answer(lm_w0, lm_k3);
int lm_p5 = (by * 2) + 1;
ExchangeAsk * lm_k6 = …post_to_names_actuals_formed(worker, 2U, 1U);  name "add", name "to", given "int" &lm_p5;  …post_ask_wait_sent(lm_k6, lm_w0);
```

**An answer is a call by names like the ask,** to the sender itself, with its first actual left for the value; so nothing of it is a function of C, and all of it is bound before the letter leaves (15.11.1). A method that gives no value makes no answer; its letter only closes the wait. A destination that takes nothing is called without the
value (15.11.3).

Refused by its own name, 15: an actual by its name; an actual that is no number; several asks with answers (their bound actuals would be computed again for each); a path of an answer that does not begin at the root; `timeout`, `undelivered`, `unanswered`, `catch`. Refused, 11: a `post:` with no ask; an ask that names a method and does not
call it; an actual whose TYPE is another on another platform.

Not yet: the interpreter; the native row at the recipient; the Thread that is asked made by `sys.thread` (fifth, 90475958b).

## The whole program: `two_threads.lm2`; TWO REAL THREADS HAVE RUN (22:45)

The program makes a Thread of Counter, asks it twice in its first turn and takes the answers in the next ones: exit 0, the last answer 12, the program's own Counter still 0. On the Mac, over 2716ce893 with fifth's `Thread made_to_ref_lmx of` called by hand (`sys.thread(@Counter)` itself needs the tree of join163), and with
the count under a path, `Box\count`: `\count := \count + by` is refused by the interpreter, «a path of one step is not interpreted yet», mac-sonnet has it.

**The turns of the ROOT** (stub.lm2 `again` and `finish`, agreed with fifth): the letters of a turn that is over leave; then one letter of the box is served, a turn of its own; then the CODE at its entry. A root that returns or sets `success` sends what it laid and ends. The start knows nothing of the exchange: the first `post:`
that is formed lays the method in KernelArena `exchange`, so a program that writes none carries neither the exchange nor the interpreter for it. `apply_root.py` lays the three files.

Found, for others: a field of DATA that is a pointer with a first value, `worker :@KernelLmx 0`, is not written yet in the translator («the field is a declaration that is not one record»), so a Thread cannot be kept in the program's graph from turn to turn; the first step of an `ask` that is itself a path (`Main\worker\add\to(6)`)
takes the first name alone for the Thread.

Proved (23:10): three generations equal over 2716ce893, C 174ecb22302c2cd5, main's C and text byte for byte, 59 of 59 cases, those of the root's turns, of `success`, of the lent turn and of mail among them.

## A call that is not made is told to its asker (22:40, over be50a6b6c; fable_pc, POST-AND-THREAD-READING-20261223)

- **A third kind of letter, `refusal`:** the number of the wait, and the words in `value`. It closes the wait and is said on the asker's side, «a call of a post was not made: …»; no answer is called. When `undelivered:` is written, it takes this letter. Sent for: no such method; what the interpreter refuses; a result no letter carries (the
  words say that the call was made); a method with no result while an answer waits (before the call); a Thread that ends with calls in its box (`arena_item_to_int ended`, at its last boundary, and from settle.lm2 for those that came later). Where the asker wants no outcome there is no wait, and the words are said at the recipient.
- **A letter goes one step only:** to the Thread itself, its maker, or a Thread it made and still holds, asked by the address alone (`near`), so a settled Thread is not read. Any other was put into the box of the Thread on the way, which would have made the call itself. Relaying is not written.
- **Only letters of the exchange are taken** (`item_to_ref_lmx next`); any other stays for `receive`.
- **`send`, when it is written, lays its letter in KernelArena `leaving`, with `post`:** one list, one order (opus). The staged list of the box stays for the kernel's own mail.
- **A turn of the root that fails:** there is none today that would publish: a letter's turn that is short of memory drops its letters, and the root's CODE has no failed end but abort. When a declared failure can leave the root's CODE without an abort, `finish` and `again` (stub.lm2) must drop the letters of that turn.
- `@S` of a Structure that holds groups of methods is written (walk.lm2 `addressed`), so `sys.thread(@Counter)` takes a Counter with methods. An `answer:` that leads to no method is refused, 11.

`worker :lmx 0` in DATA comes by the common rule when `lmx` is described as a pointer (mac). Next here: actuals by name (`apply_named.py`, written; it waits for the interpreter's entry), then the interpreter.

## Actuals by name (23:05): the case post_named

`worker\make\up(times := 4, plus := six - 3, by := 5)`, `(six, times := 3)`, and in an answer `NamedShown\take\accept(extra := 5, weight := 10)` beside the value. The translator writes `…ask_label_named(lm_k6, "by")` after the actual; the cell of the actual bears the name and the letter carries it; the recipient finds the input
(mac-sonnet, `arena_group_method_arguments_result_rule_to_int run`), by the rule and the words of an ordinary call: an unknown name, one twice, an unnamed one after a named one of another position are refused there and said at the asker. A prepared answer is handed over to the Thread as a letter that has come is (`answered`): its names
stood in the arena of its own, where nobody looked. NEEDS mac-sonnet's entry of da5751367, which takes names only where the caller says so (`named`, the letter passes 1): a record of DATA bears the name of its field, and the build's checks hand such records over (f49b6bf7e took them for names of inputs). Proved together, 23:20: 90 of 90, generations equal, main's C the same.

## What a letter carries beside numbers (00:10, WIP over 0d859c8d2; the rule: fable_pc, THREAD-OF-A-PROGRAM-20261223, A)

A text as written, an Array, a Structure (`lmx`, `@S`) by a copy made when the post is formed; a Thread by its address; any other pointer is refused, 11, «an address of this Thread is nothing in another». The translator writes `ask_text_count given(ask "abc" sizeof("abc") - 1U)` or `ask_lmx given(ask x)`; which of the three a graph value is, is
told when the letter is formed (`source_destination_value_to_ref_byte carried`). `apply_values.py`, after `apply_named.py`.

Runs: a text into `name :@char`, a Thread into `t :@`, an Array into `xs :[]int`, a Structure into `p :lmx` with its fields read and written (post_graphs; mac-sonnet's b645e6237). Not yet: an input `p :@Model` in the interpreter; a text or an Array as a RESULT.

## `undelivered:` (00:50; fable_pc, B): the case post_undelivered

**A HANDLER, not a line that names a call** (fable_pc, 02:00, who takes the first reading back): `answer:` holds «prepared destinations», `undelivered:`, `unanswered:` and `catch:` «handle» (15.11), so each is a Structure with inputs of its own and a body:
```text
undelivered:
    asked :@
    x :int
    LostSeen\why\told(asked, x)
```
Called when no way leads to the Thread and when the recipient refuses at its check; not when the method ran. Its actuals: the Thread that was asked, then the formed actuals of the ask, positional in their order, named by their names; with no input it runs without them. The translator binds the block itself as it stands in the graph
(`post_lmx formed(<its node>)`), and the exchange calls it by the interpreter, its own group (`handler` of ExchangeAsk); `apply_entry.py` is the one mend the interpreter needs for it: the inputs of such a Structure are no statements of its body. A local of the method that wrote the post is not there: the interpreter refuses its name; the
translator does not say so yet. The actuals are copied from the ask when it leaves (`wait_lost_ask kept`). A refusal at the sender's own boundary goes into its own box, for a handler has a turn of its own.

**Every ask that has a wait gets exactly one letter back, and it closes the wait:** the value, a refusal, or a bare note that calls nothing. So a method with no value is made also where an `answer` stands (it was refused in 0d859c8d2).

All or none: the handler is an ordinary call, so what is given beyond its inputs is refused, and the one other kind is the handler with no input, «triggered by its exchange event» (15.11.3; opus: no question for the author). Proved: 93 of 93 over 0d859c8d2, C c67795f368a1324c.

## The result (01:10, WIP): the case post_result

A Structure comes back as a copy, a Thread by its address, as they go. A result described as any other address is refused at the check, before the call (`arena_method_to_int returns_address`; fable_pc: 15.10, the plan holds the «result destinations» once the check is done), so `undelivered:` hears it and no work is done for nobody.
Not written: a text or an Array as a result, for the interpreter gives a method no such result yet.

## `catch:` (02:50; fable_pc and opus): the case post_catch, 95 of 95

A container with a body under the name of each failure, the ordinary one of 10.3.3; its DATA are the inputs. The letter carries the names (`handles`); the recipient holds them against the method's `throws:` at the check, and a declared name with no body is a refusal before the call. A failure that is thrown and has a body comes back as a letter
`failure`, name and values; the body runs in a turn of the asker. One that has none, `interpreter` for example, stops the Thread that made the call (:1707): `running` 0, a line on stderr with the method's path, its turn failed and its letters dropped, but the asker's one letter, `stopped`, goes outside of them; it writes the state of the wait
(1: begun, and its Thread stopped) and closes it, two steps, for `unanswered` will want the first without the second. What is left in a box is answered at the LAST BOUNDARY of the Thread, and a stopped Thread takes no letter (`near`). The VALUES of a throw go with the name (24 December, case post_catch_values; needs the last formal `payload` of the entry, mac-sonnet): each as a result goes, by one method, `arena_state_value_to_ref_byte travelled`: a number, an Array by a copy, a Structure by a copy, a Thread by its address; for any other address the asker gets a refusal,
«the method threw a value that no letter carries». They go to the DATA of the container in the order of the throw. Not tried: an Array and an address in a throw.

## `timeout:` and `unanswered:` (04:00; fable_pc): the cases post_timeout and exchange

`timeout: ms: time :int limit * 2` is a setting, computed once where the post is formed; any other name in the place of `ms` or `time` is refused by its name, 15. The clock starts at the boundary that sends. The asker's own Thread looks, between its turns (`due`, asked by `served`): THE LETTERS THAT WERE IN THE BOX WHEN THE EXPIRY WAS
SEEN go first, one a turn, for a reply that came in time may lie among them; then the handler, a turn of its own. It gets the Thread asked and the formed actuals in their order, and BY NAME, where it declares them, `time` (the milliseconds since the letter left, not the setting) and `state` (Exchange `delivery`: away, stopped); a handler
that declares only these two gets no others. Once for a wait; the wait stays, and a late reply still calls `answer`. A wait whose Thread stopped keeps its `unanswered:` till the expiry and is closed after it. `unanswered:` with no `timeout:` is allowed and never called.

**An expired wait that never gets a reply stays until its Thread ends:** «Subsequent action is user policy» (15.11.2), and the act that drops a wait is the mail API's, not written. `arena_to_ulong nearest` gives the moment of the nearest expiry, for speed's method that will count the time of a wait; today everybody wakes each millisecond.

## A wait that the program would drop (24 December): no act is written, and why

What the book says, 15.11.2: «Expiry alone neither cancels work, deletes routes, suppresses a late answer, nor releases a live arena. Subsequent action is user policy.» «Delivery-state inspection uses the mail API.» 15.11.4: «logging alone does not suppress that result». 15.21 (:3202): «Timeout … runs the designated policy without automatically
cancelling recipient work or discarding late answers». 15.11.1: the wait has «ordinary lifetimes». The names `cancellation policy` and `late-reply draining` stand once, in the row of a library's `retryPost` (:2545). So the book leaves the act to the program, and NAMES NONE: a word for it would be a new word of the language, and that is the author's.
What an open wait costs: NOTHING HOLDS FOR IT. I had written that it keeps its Thread; it does not: `success`, `running` and the return of the root ask no wait. The program that wants to stay till all is answered says so itself (`if: arena\waits != 0` and `sys.endturn()` in the cases). post_open_wait: three Threads asked, none has answered, the program returns, exit 0.
A letter that comes after the wait is gone changes nothing (`reply run`: «a reply to a wait that is gone»), and one for a Thread that has ended goes to nobody. An answer that must not act any more is a line of the program in the answer's own method.
WHAT WAS WRONG, found on the way by `leaks` (dev/k3-work/texts/leaks.sh): (1) a Thread that ended with an open wait never gave it back, with its asks and their arenas: `ended` does now. (2) EVERY call by a letter whose method names a field lost 1024 bytes: `forget_scopes` of the walk gave back all but `scope_table`. After both: 0 bytes lost in the cases of the letters.
`leaks` SEES ONLY WHAT NOBODY POINTS AT, so the bytes were counted too (macOS, `malloc_zone_statistics`, cases/self_letters.lm2 and many_letters.lm2). A MADE THREAD that writes to itself, 250 to 1500 letters: before 120.54 to 121.86 MB, 1 KB a letter; after 120.30 to 120.33, flat. THE ROOT still grows, before and after alike: about 10 KB a letter, the
arena of every reply and of every answer's call, for the root does not collect at its boundary yet (finding 3a, it waits for speed's cheap collection). The peak of the resident set is no measure for this on a Mac short of memory: it stops growing when the system compresses pages.
A letter costs some 7 ms of the processor: 83 of 100 samples of the made Thread stand in the collection after its turn, `arena_set_value place` first.
The case that keeps it: tests/memory_returned.lm2, 5 s; red without either mend.

## `post:` in the interpreter (24 December): the case post_interpreted

A method that a letter calls is run by the interpreter, so a Thread that was made asks another one there. `state_slot_to_int statement` gives the word `post` to interpreter_post.lm2, a file of its own, which calls the methods of Exchange that the translator's lines call, with values in place of written lines: one mail. The parts of a post are read
by ONE method for both, walk.lm2 `arena_holder_parts_wanted_to_int read`. All six parts are taken.
- A NUMBER AS WRITTEN has no TYPE until a place gives it one, and a letter has no place: the TYPE of its digits, as in C (`travelled`, Static `holding`).
- AN ANSWER begins with the root of the Thread's graph: in a made Thread that root is the Structure the Thread was made of, so its own name is no step (`AskerWorker\take\accept` in the Thread of `AskerWorker`).
- A name goes with its length: the storage of a name has no NUL behind it.
- A post that is left in the middle, by a refusal or a failure in an actual, leaves no wait behind. (In the translated post such a call is taken out before the post, so the wait is not begun yet: post_actual_fails. In `timeout:` a call that can fail is refused, 15.)
`sys.thread(@S)` in the interpreter (`state_holder_to_int made`): the case post_made_inside, a made Thread makes two of its own; the maker is the Thread that runs, S is of its graph, the value is a reference to a Thread. Not yet: a post in a value that the translator computes is refused.
`apply_interpreted.py FOLDER [files]` lays the changes; interpreter.lm2 is mac-sonnet's, its one statement comes by the script.

## Several asks with answers (24 December): the cases post_several and post_nine (the count of 15.11.4)

15.11.1: «Each ask executes its selected callable once. Its one source result is sent to every explicitly prepared answer destination»; «Ask and answer rows are not paired by position. Several asks remain independent executions and replies even when their result routes overlap»; «Grouping calls adds no join barrier». So EACH ASK HAS A WAIT OF ITS
OWN: the last takes the one that was made for the post, each before it a TWIN (`post_ask_twin sent`), with the prepared calls of `answer:`, `undelivered:` and `unanswered:` copied on arenas of their own, the same `catch:` container and the same limit. The actuals of the answers are computed once for the post. Everything is formed before the first
ask leaves: in the translated post the calls that can fail are taken out before it, in the interpreted one the asks stand in a list (PostParts `formed`) until all are there.

## `sys.thread(@S)` for a Structure with CODE of its own (24 December): post_main, post_main_fails

The sense is fable_pc's (THREAD-OF-A-PROGRAM, «What a turn of a made Thread runs»): the R0 of a made Thread is the copy of S, and the CODE of S is its main algorithm. THE FIRST TURN runs it from its first line; after `sys.endturn()` it is due again, and a letter that lies in the box has its turn first (KernelArena `main_due` 1, 2, 0); when it returns it is over, and the Thread
lives for its letters. A failure that nobody catches stops the Thread. A method inside S is no entry. Its own declarations are locals, anew at each turn, as in the root of a program (root_turns): what must live stands in a Structure.
WHICH CELLS ARE CODE is one rule for the root and for S: Walk `state_holder_name_body_to_int declares` (dev/k3-work/texts/root). `@S` for a Structure with CODE is taken in `sys.thread(@S)` alone (`arena_holder_to_int addressed`).
RUN BY THE INTERPRETER, as every method of a made Thread today; a native mode of a Thread is not written (15.5.1: the mode is chosen at endturn).
Not yet: an Array declared in the CODE itself («a place of this TYPE is not interpreted yet»); a post to a method that stands in S and in no group of it.

## The order

1. ~~The forms refused by their own names~~ Done already: 15, «call_method post», «call_method send», «call_method receive». The wrong words that haiku and coder saw came of the NAME `Service`, which is a Structure of the kernel at the same root (opus has it).
2. exchange.lm2 over two Threads made by hand as turn_lent makes them: a call, a reply, two answers, a method with no result, a reply to a wait that is gone.
3. `post:` in the translator. 4. The interpreter. 5. With `sys.thread`: the program above.
Later: `timeout`, `unanswered`, `undelivered`, `catch`; Structures in a letter; `send`, `receive` by hand.
