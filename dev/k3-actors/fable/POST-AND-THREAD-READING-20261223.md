# What stands against the book: `post:`, the turns, `sys.thread` (fable_pc, 23 December 2026; for Opus)

Read, not run: `exchange.lm2`, `turn.lm2`, `stub.lm2` whole and `thread.lm2` :14-83, :515-584, :890-947, in
`C:/Nyasha_Planet/worktrees/join164/lmx-dev/kernel-3/kernel` (f161abae8), against html/LMX_semantics.en.md 15.5 to
15.11 and 17.7. Findings only, the gravest first. What is known as «not written yet» (`timeout`, `undelivered`,
`unanswered`, `catch` of a post; the CODE of a made Thread) is named only where the code keeps silent instead.

## 1. An asker whose call is not made learns nothing, and its wait never ends

The book, 15.11.2: «Original request cannot be delivered | `undelivered` gets its original recipient and already
formed arguments»; 15.11: `undelivered` is to «handle refusal to deliver an original request before execution»;
15.10: the recipient checks, and «Execution … passes its result or declared failure to the next consumer».
The code: four ways in which a call is not made, and in each the only trace is a line on the output of the wrong
side, the wait stays in the asker's list for the life of its arena, and the answers are never called:
- the method is not found: `exchange.lm2:310-312` prints «a letter calls a method that is not there» at the
  RECIPIENT and answers `refused`; `call\run` `:341` replies only where the answer is `done`;
- the interpreter has not the form, or refuses the call: `:314-323`, the same;
- the result is of a TYPE a letter does not carry (a pointer): `:363-367`, «a value of this TYPE is not carried by a
  letter yet», after the method HAS run: the work is done and the asker is not told;
- the letter has no way to its Thread (the Thread has ended): `:418-423` prints at the sender, counts `lost`, and
  `:437` still marks the wait as sent.
And a fifth, the same in effect: **the asked Thread ends with letters in its box.** `thread.lm2:530-532`: once
`success` is set or `running` is 0 the Thread is entered no more; what is in its box is never served and nobody is
told. So to Opus's third question: a wait whose Thread ends is left for ever.
**What is short of the book:** every one of these is an outcome the book names. Until `undelivered:` is written,
the refusal must at least go back as a letter that closes the wait and is said on the ASKER's side.

## 2. A turn that is stopped from outside is taken for a turn that failed

15.8.2: «A successful boundary publishes them in staging order; a failed boundary discards unpublished staging.»
15.9: «During execution, `running = 0` may be a stop request».
`turn.lm2:27-29`: a turn is unsuccessful where `running` is 0 and `success` is 0. So a turn that ended well, in
which the Thread was asked to stop meanwhile, has its letters dropped (`:43-50`), the reply to an asker among them.
A stop request is not a failure of the turn.

## 3. The turns of the root are not the turns of other Threads

- **No supervision and no collection at the root's boundary.** The collector is called from one place,
  `turn.lm2:88`, and the poll of the children from `turn.lm2:80` and from the settling at the end. The root's turns
  go through `stub.lm2:65-91` and reach neither. A root that takes turns for an hour never collects and never
  clears its children's marks. (The author, 21 December: «в арене на endturn в любом случае должен запускаться
  сборщик мусора».)
- **Every boundary of the root publishes.** `stub.lm2:80` and `exchange.lm2:32-34` call the boundary with success 1
  whatever the turn was; `exchange.lm2:44` counts a letter-turn as good unless memory was short. For another Thread
  a body that fails drops the letters (`turn.lm2:40-41`).
- **A root with a turn to take sleeps a millisecond first:** `stub.lm2:89-91`, with the note of 17 December that the
  author has since set aside. Program 1 of the Thread page pays it at every `sys.endturn()`. It is slice 0 of
  WAITING-FOR-A-LETTER.
The order itself is by the book: CODE first, then one letter a turn (15.5.1 «A turn consumes at most one admitted
input»), CODE and letters by turns (`stub.lm2:83-88`), CODE at the entry (17.7).

## 4. A Thread a program makes is outside the mutual poll

15.9: «A child polls its parent and begins orderly closure after sustained lack of response.»
`thread.lm2:42` makes it with the limit `(ulong) -1`, so neither side ever judges the other (`turn.lm2:73-76`,
`thread.lm2` poll_children). With finding 3 it could not be otherwise today: the root never clears a mark. A made
Thread that hangs, or whose maker is gone, is not noticed.

## 5. Two ways out of a turn for letters

15.11.3: «`post`, `send`, and `receive` share one inbox and one publication/ownership mechanism.» 15.8.2: «in
staging order».
`turn.lm2:59-63`: the box publishes its own staged letters, and after it the list of the exchange
(`arena\leaving`, `exchange.lm2:394-399`) goes, «last, for a recipient may answer at once». Two lists: a `send` and
a `post` laid in one turn do not leave in the order they were laid.

## 6. A letter that is no call and no reply is taken and dropped

15.11.3: «Manual and protocol processing cannot consume one letter independently twice. Receiving a letter as data
does not execute its contents.»
`thread.lm2:62-69` and `exchange.lm2:35-43`: the turn takes whatever letter is first; one whose kind is neither is
taken out of the box and nothing is done with it. When `send` and `receive` exist, a letter meant for the
program's own `receive` is lost here in silence.

## 7. A reply is made for a method that gives no value

15.11.1: «A no-result callable produces no synthetic reply or application ACK.»
`exchange.lm2:341-342, 361, 370`: where the asker waits, a letter goes back also with no value, to close the wait
(`:456-460`). No call of the program is made by it, so nothing is seen; but it is the synthetic reply the book
rules out, and the wait it closes is the one that `timeout` would close.

## Not found in these four files (to look at in `walk.lm2`)

15.11.1: «Before sending, arguments, signatures, result routes to answer and declared exits are checked»; the
guide 8.3: «All answer recipients are prepared before ask is sent.» In the runtime an answer's destination is
looked for only when the reply has come (`exchange.lm2:486, 501-503`); if the translator does not refuse a
destination that is not there, the recipient works and the answer is then «a method that is not there».

## Right by the book, so that nobody mends it

The letter carries names and values, never an address of the sender's graph (`:1-3`); the actuals are formed once
(`:69-70`); each ask once, its value to every answer, one refused answer does not stop the others (`:464-470`); a
late reply to a wait that is gone changes nothing (`:453-454`); the waits of a failed turn go with it
(`:430-435`); a destination with no input is called without the value (`:486-491`).

## `Thread` in `worker :@Thread` as a TYPE (D)

It is found as `int`, `lmx` and `decimal` are found: by its spelling among the system TYPEs of the arena
(`types.lm2`), which a TYPE position asks and which is no name of any root. The book calls it a TYPE: 15.5 «a
Thread is admitted wherever a Message is required; accessing its additional execution fields requires the Thread
type»; and the kernel has the description already, the one its Thread records carry and `is_thread` reads. So:
the spellings `Thread` and `Message` are given to those two descriptions; «a Thread where a Message is required»
is a row of admission; `sys.thread` answers that TYPE. The kernel's Structure `Thread`, the group of its methods,
is another thing: a program reaches it with a dot, as the book writes `Thread.children`.
Not opened: a program's own Structure named `Thread` in a TYPE position. It is the question of a Structure named
`int`, and has one answer for both.

## After Opus's reading (23 Dec, late)

- Findings 1 and 2 checked by Opus in the book: both hold. To 2, for the mend, :1707: an unhandled implicit failure
  too «stops that object's execution (`running = 0`)», so `running` alone tells neither a stop from a failure: the
  failure must come by the body's status, and a turn with status 0 publishes though a stop was asked.
- Given out: 1, 5, 6, 7 and 3b to mac-opus; 2, 3a and 3c to speed; 4 to fifth, after 3a.
- `Thread` as a TYPE: accepted, but NOT as a spelling of the closed set, which the last section above says and I
  withdraw: it is a name the language gives every program, the program's own name first. The reasons are in
  KERNEL-NAMES-AND-PROGRAM-NAMES-20261223.md, slice 1a.

## Finding 7 is withdrawn in its form: the note that closes a wait is delivery state (23 Dec, late; on mac-opus's question; D)

mac-opus's case: `post:` with `undelivered` and no `answer`. The sender keeps the wait with the formed arguments,
for a refusal may come; when the call IS made nothing tells it, and the wait stays for the life of its arena.
**A note from the recipient's exchange that carries no value, calls nothing of the program and only closes the wait
is inside the book.** 15.11.1: «Every wait refers to its original Message, prepared destinations, formed actuals,
send timestamp, and delivery state»; 15.11.2: «Delivery-state inspection uses the mail API». The wait holds a
delivery state, so the mail must tell it. What 15.11.1 rules out, «no synthetic reply or application ACK», is
something the PROGRAM receives: an invented value for an answer, or a call of its code. The note is neither.
So finding 7 above called by a wrong name what the code does for a method with no value: that letter is this note.
What stands of it: it must call nothing and be seen by the program only through the inspection of delivery state.
**The rule in one sentence (D): every ask that has a wait gets exactly one letter back, and it closes the wait:**
the value where there is one, the declared failure where the call threw, the refusal where the call was not made,
and else the bare note. An ask with no wait gets none. A wait that no letter can close any more, because its
Thread has ended, falls with that Thread (finding 1, the fifth way).
The other way, «nothing is sent and the wait falls at its `timeout`», does not free it: 15.11.2 «Expiry alone
neither cancels work, deletes routes, suppresses a late answer, nor releases a live arena».
