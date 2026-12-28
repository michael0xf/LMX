# Pause, step, the calls with their names, a write by the owner: the interpreter (fable_pc, 27 December 2026; for 230)

D, mine; asked by Opus for plan item 43 and the LMX IDE (`docs/tasks/LMX_IDE.ru.md`). No code. I ran nothing.
Read: the book, semantics 15.15 whole (:3310-3420), 15.10–15.11.3, 17.5–17.8, 10.3.2; the task; `kernel/layout.lm2`
:875-1010 (`InterpreterState`, `InterpreterFrame`), :488-515 (`ThreadFields`); `kernel/interpreter.lm2` :1-60 and the
loop over statements :8285-8330; `kernel/exchange.lm2` :1-100; `kernel/thread.lm2` :578-585; the first comments of
`turn`, `running_lane`, `schedule`; my page SUSPENSION-20261226.md. Not read: how a letter is put into a box
(`post.lm2`, `deliver.lm2`), how `Exchange\call\run` chooses machine code or the interpreter, the Writer on a frame's
places.

Everything that is not a quoted sentence is mine. What is new as a NAME is marked «name, mine» and listed at the end.

## The book's sentences this stands on

- 15.15.4: «The target is a particular Thread or continuation. `debug` and `next` are operation values. A step reaches
  a supported observation point, not necessarily the next text line. Native calls may be indivisible; debugging
  neither clears native nor silently changes the mode of a Thread. Other Threads are not automatically paused.
  Longer scenarios can be ordinary LMX programs using this operation.»
- «The result is an ordinary Structure containing the actual target, outcome, available position/continuation,
  produced value or diagnostic where present, and requested graph observation. Absence is not replaced by zero. It
  uses the same `toLmx`, not a second debugger-state language.»
- «Control requests are serviced by the owner or its driver without concurrent adapter writes into the active
  arena. An observation pause does not publish outgoing mail or set success, and is not endturn. A timeout cannot
  interrupt arbitrary native instructions.»
- 15.15.2: «A node key is valid only within its authorized owner view and snapshot; live operations resolve actual
  references or places.» 15.15.1: «Mutation requires a real PLACE and its owner, not a global object ID or a
  portable interpretation of a raw RAM address.»
- 17.5: «Write to an established frame place | Changes that place and its actual aliases.» 17.6: «Neither DATA nor
  CODE frame values are automatically published into the graph.»
- 15.15.1: «`insert` and `interpreter` are application operations expressed through ordinary LMX methods.»

## 1. The observation point

**It stands before each statement of a list, where the interpreter takes it.** The place exists: the loop over the
statements of a list asks there whether its Thread still runs (interpreter.lm2 :8315, «between the operations of the
program the interpreter reads for itself whether its Thread still runs»). The same place asks one cell more: whether
a control call waits. A position is what `yield` already uses: the list and the number of the statement in it
(`yield_list`, `yield_at`).

What `next` means follows from it, with no case of its own:
- **A statement that holds lists has no further point of its own; its lists have theirs.** At `if: c` the point is
  before the `if`. `next` asks `c` and stops before the first statement of the list taken, or before the statement
  after the `if` where none is taken. At a loop the point is before the loop; then before each statement of the
  body, in each turn of the loop; the condition asked between two turns has no point.
- **A call of an interpreted method: the next point is the first statement of the callee.** `next` goes in. «A step
  reaches a supported observation point, not necessarily the next text line».
- **A call of machine code is indivisible.** The next point is the one after it. An interpreted method called from
  inside that machine code has its points, and the list of calls says where machine code lies between (section 3).
- No point inside an expression.
- Over a call and out of a call are not kernel actions in the first slice: «Longer scenarios can be ordinary LMX
  programs using this operation». The client repeats `next` and reads the numbers of the calls.

Cost where nobody debugs: one load of a flag a statement, beside the load of `running` that stands there.

## 2. How the Thread stands

**It stands where it is, inside its turn, on its own stack, and serves control calls from its box.** It cannot be
unwound and led back as a `yield` is: machine code may lie under the interpreted calls, and it is indivisible.

- **What is a control call.** A call carried by a letter whose target is the kernel's operation `interpreter` and
  whose `target` is this Thread. It is an ordinary call of 15.11: found, checked and executed by the recipient on its
  own lane. The one thing that differs is WHEN: the recipient serves it at an observation point of the turn that
  runs, or in a turn of its own where no turn runs.
- **How the running interpreter learns of it.** The delivery that puts such a letter into the box counts it in a
  cell of the recipient's Thread record, of the kind `running` is (`ThreadFields`, read by `Memory\flag\load`). The
  box and that cell are what another lane may write; the arena is not touched («without concurrent adapter writes
  into the active arena»).
- **The stand.** At a point where the cell is not 0, or where the Thread bears the mark of a `pause` or a `next`
  that the owner has taken, the interpreter stands:
  it takes the control calls of its box one after another and serves each. Every other letter stays in the box, in
  its order, and is served after the turn, as it would be after any long turn («Manual and protocol processing
  cannot consume one letter independently twice»). Where no control call lies there, the Thread waits on the bell
  of its box. It leaves the stand by an action that says so, or when `running` becomes 0; then the run ends as that
  of a stopped Thread does today (`flows\ended`).
- **What leaves and what does not.** The reply of a control call is that call's own and leaves when the call is
  served. Nothing the standing turn has laid leaves; `success` is not set; the collector does not run; it is no
  `endturn`. The waits of the standing turn's own posts are not judged while it stands: their handlers are the
  sender's serial turns, and this turn has not ended.
- **Other Threads go on.** Nothing is global: the cell, the stand and the bell are the Thread's own.
- **A stand has no time limit of its own.** It ends by a control call or by the Thread being stopped. A client that
  detaches sends `continue` first; the parent of the Thread can always stop it.
- **A Thread that runs machine code** has no point until interpreted code is reached. The control call waits in the
  box and the client's own wait may run out: «A timeout cannot interrupt arbitrary native instructions». Nothing
  makes the Thread interpreted: «debugging neither clears native nor silently changes the mode of a Thread».
  (Completed 28 December: a kept control call is answered at the first of two — a point, which is the stand, or the end of
  the letter's call that ran after it was kept, which is `finished` with the value, and the call is spent. While machine code
  runs with no such end it waits, as said here. See the last section.)

## 3. What is shown

**The frames of the run as they are; no table is made for the client.**
- An activation is `InterpreterFrame`: its group, and `places`, «an ordinary Structure, each slot a {type value}
  record named in the table» (layout.lm2 :968). So the names of a call with their TYPEs and values are the print
  of that Structure by the Writer that `toLmx` uses: `rate :double 0.75`, a line a place. The first probe of the
  slice shows that the Writer prints a frame's places so; I have not read it.
- **Absent is not zero.** The frame knows it: `unmade` at the number of a place says 0 «it holds its value», 3 «it
  was declared with none», 4 «left out and not read». A place with no value is printed with its TYPE and no value.
  A place of a block that was left (`level` 0) is not printed.
- **The active calls** are the chain `state\frame`, then `caller`, to the first activation of the run. Where the run
  «was begun by machine code that another run called» (`within`), the chain ends there, and the list says so by an
  entry of its own: machine code lies here, and the calls below it are not shown in this slice. «Truncation does not
  establish absence».
- **For each call:** its method by its path in the graph; the statement it stands at, as the numbers of the cells
  from the method's Structure down to the statement; its places.
  The frame needs two facts it does not hold today, and both are facts of the activation and not a second table:
  1. **where it stands:** the list and the number of the statement that runs in it. The innermost has them at the
     point; a caller's is the statement whose call is in progress, stored when the call is made;
  2. **its number:** each activation of a Thread gets the next number of a counter of that Thread, never given
     twice. Two calls of one method with the same local name are two numbers; a call that ended and is made again
     has a new one. An address does not do this: a later frame may take it.
- The text is the client's matter. The numbers of the cells are exact, since `length` counts every cell, comments
  included; the client has the text it launched, or asks `toLmx` of the method for the edition that runs.
- Fields of a Structure and elements of an Array are printed to the depth the request names; a deeper part is asked
  by a further request. «A summary, ellipsis, or hidden depth limit is not a complete result»: where the print is
  cut, it says so.
- Nothing is called to show a value. A place whose declared value is not computed yet (`unmade` 1) is shown as not
  computed.

## 4. A write

**It is an assignment that the owner executes at a stand, into a place of a live call.** The book has the
operation: «Write to an established frame place: changes that place and its actual aliases». It publishes nothing
into the graph.

The request names: the stand it was observed at; the number of the call; the place (a name of the call, then steps
by a written field or a literal index; no call and no computed step); the value it saw; the new value. The owner
checks, in this order, and at the first that fails answers by words and changes nothing:
1. **The stand.** Each stand of a Thread has the next number of a counter. A request that names another stand than
   the present one is refused: its keys are of an earlier view. This is the book's «A node key is valid only within
   its authorized owner view and snapshot». The client keeps its own rows across stands and matches them to a new
   observation by the number of the call.
2. **The call lives:** a frame of that number is in the chain.
3. **The place is there and holds a value.** A place with no value is not written by this request.
4. **The version:** the place holds the value the request says it saw. Where it differs, the answer carries the
   present value. The task's «версию значения» and its Ctrl+Z are this one comparison: an undo is a write whose
   «seen» is what the edit wrote.
5. **The right:** a `const`, an `immutable`, a protected branch are refused by the checks an assignment in the
   program meets there.
6. **The TYPE** (corrected on 28 December, see the last section): the new value goes into the place by the owner's
   own assignment, `place := value`, through the owner's conversion table, which is the actor's and may have
   changed. The debugger adds no check of its own. Between integer types the built-in route keeps the low bits and
   does not fail (the book, 2.6: 300 into a `char` is 44); where the table has no route the write is refused by
   words (a fraction into an `int`, a text into a number); a converter the program supplied may check and refuse.
The answer of a write that was made carries the former and the new value.

Left to the slice of the task's acceptance 3, and named here so that nobody settles it in passing: how the client
learns that an OBJECT reached through a reference is another one than at an earlier stand («удалить массив и создать
другой под тем же именем»). What is certain: a key never outlives its stand, so a write by the old key is refused
already; and within one turn nothing is collected, so the owner can tell one record from another during it.

## 5. What the client sends and gets

An ordinary `post` with `ask` and `answer`; across processes the same letter over the transport. The call is the
book's:

```text
interpreter:
. target: worker
. mode: debug
. action: next
end: interpreter
```

Actions (`next` is the book's; the rest are names, mine):

| action | what the owner does | when its reply leaves |
| --- | --- | --- |
| `pause` | stands at the nearest point | when it stands; at once where it stands already |
| `next` | goes on to the next point | when it stands again, or when the run ends |
| `continue` | goes on with no stand until a `pause` | at once |
| `observe` | nothing; answers the observation | at once, at a stand |
| `write` | section 4 | at once, at a stand |

`pause` served by a Thread that runs nothing leaves its mark on the Thread: the next run stands at its first
statement. That is how a program is started stopped: `pause`, then the call of its entry.
A `pause` or a `next` whose reply waits for a stand is the one call the Thread keeps for that; a second one sent
meanwhile is refused by words. It is a cell of the Thread, not a list.

The reply is one Structure, printed by `toLmx` (field names, mine; the book lists their meaning):
`target`; `outcome` — `standing`, `running`, `finished`, `failed`, `refused`; `stand` and `position` where it
stands; `value` where the run ended with one; `diagnostic` where it failed or the request was refused; `calls`,
the observation of section 3. A field that has nothing to say is absent, not zero.

## 6. The first slice: the author's example

A program reads 0.75 from a file into `rate :double` and returns `rate * 100.0`.

In the slice: the point and its cell; the stand with `pause`, `next`, `continue`, `observe`; the list of calls with
the number, the method, the position and the places of each; a write into a numeric place of a live call with the
six checks. Not in it: the depth of an observation beyond scalars; objects reached through references; several
executions of one Thread and a continuation as a target; over and out; machine code between two runs shown as more
than its entry.

**No IDE is needed to judge it.** The judge is an ordinary LMX program: a parent that makes a child whose method the
interpreter runs, posts the control calls and reads the replies. (Corrected 28 December: I had written «starts the child
interpreted»; no such start exists in `sys.thread`. Today the interpreter runs a method that has no row in the copy, for
example one that takes the graph. See the last section.)

Rows:
1. The example. `pause`; the call of the entry; `next` until the position is the `return`; the observation shows
   `rate :double 0.75`; `write` 0.8 with 0.75 seen; `observe` shows 0.8; `continue`; the child answers 80. The data
   file and the source are byte for byte what they were.
2. A write that names an earlier stand: refused; the value stands.
3. A write whose «seen» differs: refused, with the present value.
4. 300 into a `char`: written, 44, as `c := 300` of the program gives; a fraction into an `int`, a text into a
   number: refused by words; the value stands.
5. A write into a `const` and into an `immutable`: refused.
6. Recursion with one local name: two numbers; a write into one leaves the other; after the inner call ended, a
   write by its number is refused, and the same method called again has a new number.
7. A place declared with no value is printed with no value.
8. `next` over a call of a compiled method is one step.
9. A letter the child laid before the stand has not arrived while it stands and arrives after its turn; `success`
   is not set at a stand.
10. The parent stops the child while it stands: the run ends as a stopped Thread's.
11. An ordinary letter posted to the child while it stands is served after the standing turn.
12. Nobody debugs: speed's count of instructions of an interpreted row before and after.

## Names that are mine, told to the author

The book gives `interpreter`, `target`, `mode: debug`, `action: next`, and the meaning of the result's parts. Mine,
for him to turn: the actions `pause`, `continue`, `observe`, `write`; the inputs of a write (`stand`, `call`,
`place`, `seen`, `value`); the fields `outcome`, `stand`, `position`, `value`, `diagnostic`, `calls` and the five
outcomes; that a write is an action of `interpreter` and not an operation of its own. And two rules: a key is of
one stand; a write is the owner's own assignment, with the program's conversion and no check of the debugger's.

## The first probe of section 3 (fifth, on the released 228, by letter, 28 December; his run, not mine)

The Writer (`sys.toLmx` of `state\frame\places`) prints a place as section 3 says: `rate :double 0.75`,
`name :[]char "abc"`. By itself it does not do two things, both of which section 3 asks:
1. a place the run has not reached yet is printed as an empty cell (a `,` line for each);
2. a place declared with no value is printed with 0 (`unused :int` gives `unused :int 0`): the frame keeps absence
   in its marks (`unmade` 3), not in the record, so the Writer cannot see it.
**So `observe` writes the places one by one, and that is within the design**, on three conditions:
- each place is written by the Writer's own method for a field, not by a second formatter: one spelling of a value
  for `toLmx` and for the debugger («by the same `toLmx`», 15.15.4);
- a place with `unmade` 3 or 4 is written as its declaration with no value (`unused :int`), which the Reader reads
  back as typed absence («Absence is not replaced by zero»); a cell not yet declared and a place of a block that was
  left are not written at all;
- the whole answer for a call is still one text of LMX: `sys.fromLmx` of it gives a Structure with exactly those
  fields in the order of their declarations. That is a row of the slice: print, read back, compare the names, the
  TYPEs and the values, with one place unmade and one not reached.
**Not this slice, noted as the natural end:** an unmade place of a frame holding the absence record of 2.2 (the
TypeRef of an absent `int` and no value bytes) in place of a record with zero bytes and a mark; then the Writer
prints a frame right by itself, and one mark of the frame goes.

## Section 5 completed: what letter the client's `post:` makes, and to whom (mac's question, 28 December; D, mine; read, nothing run)

Read for it: the book 15.15.1, 15.15.4, 15.15.5, 15.11; mac's dev/k3-work/mac/control/DESIGN.md (its border with
fifth: `Control\letter\take`, `wait`, `Control\letter_answer\reply`, the cell `ThreadFields\control`).

**Two layers, which the page had left as one.**
- The book's block `interpreter: . target: … . mode: debug . action: next end: interpreter` is a command DOCUMENT of
  the application («`insert` and `interpreter` are application operations expressed through ordinary LMX methods»;
  «the command method parses and prepares it … and the interpreter driver controls a real continuation»). It is text
  for `sys.fromLmx`; an application's own LMX program turns it into the call below. Nothing of the kernel reads it.
- What the kernel serves is one operation of its own, called by a letter.

**The letter.** An ordinary `post` of 15.11 whose ask is addressed to the Thread that is to stand:

```lmx
post:
    ask:
        worker\sys.interpreter(mode := "debug", action := "next")
    answer:
        Client\result\take
```
1. **To whom:** the Thread the ask names. The `target` of the book's document is the addressee of the letter, and the
   box is that Thread's own («Control requests are serviced by the owner or its driver»; here the owner). `target` is
   no actual of the call; the reply says it.
2. **The path:** the one step `sys.interpreter`, the kernel's operation by its dotted name. Mine, and told to the
   author: a new operation of the kernel goes into `sys` (his rule of 7 December; `sys.thread`, `sys.endturn`), and
   a name with the dot can never be a method of a program, so recognising the letter takes no name from programs: a
   worker may have a method of its own called `interpreter`. mac's «a path that begins with `interpreter`» becomes
   «the path is the one name `sys.interpreter`», compared by the address of the interned name.
3. **The actuals** are named and are the fields fifth takes: `mode`, `action`, and for a write `stand`, `call`,
   `place`, `seen`, `value`. `mode` and `action` are written as texts in a program and as bare words in the
   document (mine).
4. **The reply** goes by the ask's ordinary `answer` route and is the Structure of section 5; it leaves when the call
   is served, not at the end of the standing turn (mac's `reply`).
**The translator's side, and it is small:** the writer of `post` in the walk and the `post` of the interpreter take
an ask whose step after the recipient is `sys.interpreter`: no method is looked for in the recipient's graph; the
actuals are admitted by the operation's own inputs, which are declared once in the kernel as an ordinary group; the
letter is formed as for any call. Who writes it is Opus's to say. Until it is in, the rows of the slice cannot be an
ordinary LMX program, so it belongs to the first slice.
**Not in this slice:** who may send a control call (15.15.5, «Inspection and mutation obey the same access/export
rules»); a driver that is another Thread than the target.

## Check 6 corrected: a write has no admission of its own (Opus, by fifth's measure on the released 228; 28 December)

fifth, both roads, the released 228: `c :char 300` gives 44; `n :int 3000000000` the low bits; `n :int 2.5` is
refused («no route from a written number with a fraction to int»). My check 6 and row 4 said that 300 into a `char`
is refused «as the written value of a declaration is». That was wrong on both ends:
- a declaration's written value is admitted so: 2.5 (:217) «When a direct initializer has a known destination type,
  the builder reads the original spelling under the admission rules and creates the destination's value record», and
  2.6 (:227) «The built-in conversion between integer types keeps the low bits of the value and does not fail …
  A converter that the program supplies can check the range and refuse. Converting `1.5 → i32` … requires an explicit
  numeric-profile rule». It is what I had said to the author on 26 December of every receiving place (a declaration,
  an assignment, an input, a result), and his answer was only that the table is the actor's and changes;
- so there is ONE rule for every way into a place, and the debugger's write is one more way: the owner's `:=`.
**Nothing changes in the language or in 228.** `c :char 300` is 44 and is right; no refusal is owed at a declaration,
and no count is needed. Three passages of this page are rewritten above (check 6, row 4, the last of «Names»). A
number that fits NO numeric TYPE is another thing (the grammar, 1.3: an error where a number is required).

## A kept control call on a Thread whose letter runs machine code (fifth's find, 28 December; D, mine; read, nothing run)

fifth, joining the three halves: a letter's method with a native row runs by `by_row`, no point is met, and a `pause` kept on the
Thread is never answered — not even `finished`, because only the interpreter's end of a run says it. mac's probe stands only
because its method takes the graph and is interpreted on a child Thread.

The book: 15.5.1 (ru :3077) — the mode is chosen for each Thread at `endturn`; «В интерпретируемом Thread интерпретатор исполняет
граф и вызывает нативную реализацию метода там, где она есть»; «Вызов выполняется один раз в режиме своего Thread». 15.15.4 —
«Native calls may be indivisible; debugging neither clears native nor silently changes the mode of a Thread».

1. A marked Thread's letter does not move to the interpreter's road: that would be debugging that clears native. A `pause` asks
   for a stand at the next point, not for a change of the mode.
2. A turn that runs only machine code has no point; the stand is not owed. The reply is: it belongs to the Thread's turn, not to
   the interpreter's run. A turn that ends with a control call still kept and no stand made answers it `finished`, with the value
   where the call gave one, and the call is spent. The same on both roads.
3. Cost when nobody debugs: one read of the Thread's cell at the end of a turn that came by a letter; row 12 gets a letter by row.
4. A stand before a letter's native call (its entry as a point) is not in the first slice.
5. Rows that step inside a method use a method the interpreter runs (mac's shape), and say why in a comment. A new row: a `pause`
   kept, a letter whose method has a row — `finished` with the value, on both products.

**Not decided:** the form by which a program asks for an interpreted Thread. 15.5.1 says «при `endturn`» and no more that I have
read; asked of finder (books, contract, DECISIONS, my pages). No form → a design after the slice, shown to the author.

**The same day, from finder's search (books, contract, DECISIONS; opened by me).** docs/spec/CORE.md :339-351, the author's words
of 18 December: «The interpreter is its own L3 Thread; the mode is chosen at `endturn`» … it starts «many independent copies of
itself, one for each interpreted actor» … «The native part stays clean: it carries no API and no provision for the interpreter or
for any future extension … the compiled native part knows nothing of it» … choosing the interpreter or native code at every method
«broke the actor architecture and is withdrawn». So point 1 above is the contract's, and point 2 is bounded: the read of the kept
call sits in the Thread module's end of a turn, never in a method's machine code nor in the call by row.

**A gap, established:** no sentence of the books or the contract gives the FORM by which a program gets an actor run by the
interpreter — no argument of `sys.endturn`, no field, no operation, no default named (semantics 15.5.1 :3077, :3589, :3987;
17.7's table of `sys.compile` and `sys.endturn`; editing the graph does not clear native entries, :3386, :4026; no operation that
takes machine code off a method). It does not block the first slice (rows keep the shape of a method the interpreter runs). It is
a design owed by me for the IDE (plan item 43), to be shown to the author as a proposal, not asked bare.

**Where the read sits (fifth, 28 December; accepted).** In `Exchange`'s one call of a letter
(`arena_method_inputs_value_words_thrown\called`), after `by_row` or the interpreter returned there: mail code, common to both
roads, with the value at hand; not in `item_end\turned`, which is the end of the Thread, where the mail's own rule for calls left
answers. Rows: debug_finished (a `pause` kept, a letter whose method has a row → `finished` with 42) and its control (the same
letter with no call kept gives the ordinary answer only).

## The gap is not a gap: the interpreter has clones (the author, my chat, 28 December)

To the sentence «it remains unclear how a program asks to run an actor by the interpreter and not by machine code; the books have
no such form» the author answered (slips corrected): «а что тут неясного? У интерпретатора могут же быть свои клоны?»

It is his sentence of 18 December in the contract (docs/spec/CORE.md :339-351): the interpreter «is itself a separate L3 Thread,
even when it starts many independent copies of itself, one for each interpreted actor». I had read it and still looked for a form
on the actor that is made (an argument of `sys.thread` or of `endturn`). There is none because none is needed.

**What follows — D, mine, said back to him:** an interpreted actor is a clone of the interpreter that executes the graph of the
given Structure. A program does not switch a made Thread's mode: it hands the Structure to the interpreter, an ordinary actor,
which makes a clone of itself for it; the clone's address is the address of the interpreted actor, and letters to it are run by
interpretation. `sys.thread(@S)` stays as it is. No new form of the language; what is owed is the ordinary operation by which a
program hands a Structure to the interpreter, and that operation is the kernel's to name in `sys`.
Asked of finder (kernel, reading): where the kernel already makes Threads that interpret a graph (interpreter.lm2 `asker`,
`service`; the parser service; the tool), which names reach the interpreter from a program, where a letter's road is chosen.
The design of the operation follows that reading; it is not a proposal to the author any more, only a thing to tell him.

**No actor is unclonable (the author, my chat, 28 December, slips corrected):** «То есть у нас не должно быть каких-то неклонируемых
акторов, заодно просмотрите код Астры — я у неё просил убирать все локи за пределами почты, она там додумалась в микросервисе
что-то лочить». Two things. (1) A rule: every actor can be cloned, the kernel's own included — the interpreter, the parser
service, the tool's service; none is a single instance held by a state outside its graph and arena. The operation that gives a
program an interpreted actor is therefore the ordinary making of a clone, with nothing special for the interpreter. (2) A task:
Astra's code is read for locks outside the mail (DECISIONS: «Почта — единственная синхронизация: замков вне почты нет»; CORE.md
:731). The search is with finder (where her code lies; every lock in it; what she and the author wrote of it); I judge what
comes back and write to her through her file.

**What finder read of the kernel (join229, reading, his):** a letter whose method has no row is interpreted by a call of
`Interpreter\arena_group_method_arguments_result_rule_to_int\run` on the lane of the Thread that took the letter (exchange.lm2
:1088-1092), no other Thread is made there; the Threads that interpret a foreign graph are made by the kernel's own parts only
(interpreter.lm2 :11885 `asker`, :11913 `service`; parser_service.lm2 :46; tool.lm2 :2084-2086), each a child of its maker; no
system name reaches the interpreter from a program in that tree; the rows interpreter_* all use the one inner entry `run`.

**A singleton complains by itself (the author, my chat, 28 December, slips corrected):** «Если актор склонировали, а он спроектирован вот прям как железный синглтон — он должен ругаться сам, по своей внутренней логике». So the kernel neither forbids nor
guards a clone: cloning is always possible, and an actor that is meant to be the only one notices its second copy by its own
logic and refuses by words. No flag «unclonable», no list of singletons in the kernel. For the reading of the kernel's own actors
the question becomes: which of them are singletons by design, and does each say so itself when made twice — or does it break in
silence, or is it kept single by a guard outside it.

## The kernel's own actors read against «every actor can be cloned» (sonnet's table, 28 December; D below is mine)

`dev/k3-work/sonnet/KERNEL-ACTORS-TWICE-20261228.md` (ef835174d; kernel 229, reading, the statics found by finder). Each actor
answers one of three: stands twice; a singleton that says so itself; kept single from outside or breaking in silence (the fault).
- The root, the checks' interpreter, the tool's Threads, the letter's Thread, `sys.thread`: stand twice. A second Thread on an
  arena that has one is refused by words — the general rule of one Thread an arena. Outside graph and arena: the TLS key and the
  table of the environment; neither names an actor.
- **The parser service, the one fault:** a second `start` on the same context silently writes itself into `roots\parser`
  (parser_service.lm2 :55); the first lives on unasked, and its late answer is dropped in silence (:318). Ruled: not a refusal
  of `start` (that would make a singleton with no reason). `start` makes the parser, returns its address and fills the cell only
  when it is empty; the cell is the context's reference to its default parser; a second one is asked by whoever holds its
  address. The branch at :318 refuses by words. A row: two parsers on one context, each answers.
- **Beside it, a fault of another kind:** the tool's checks Thread writes its verdict into a cell of the tool's graph by address
  (`verdict_at`). One arena, one writer; another Thread is reached by `post` only. The verdict goes by a letter; placed by Opus.
