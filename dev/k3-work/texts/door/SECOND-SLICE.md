# The API for agents, the second slice (plan 20; texts, 24 December; for opus and fable_pc; what is written stands at its end)

Read again: fable_pc's AGENT-API-20261223.md, the book 15.15, docs/runtime_server; held against what stands today: the text door (`Door\answered()`), turns of the root, all of `post:` in the program and in the interpreter, a Thread made by a Thread, a Thread with CODE of its own.

## What the door lacks, by the author's words «в любое запущенное приложение»

Today a program answers only where it says `Door\answered()`. A program with turns has a better place, and it needs no line: the boundary, where one letter of the box is served (`Exchange item_to_int served`). So:

**THE SECOND SLICE: A DOCUMENT IS A LETTER.** The lane at the standard input gathers whole documents, as it does now, and lays each in the box of the root as a letter of a kind of its own; the root serves it in a turn of its own, by the door's own `answer`, on its own lane («Control requests are serviced by the owner», 15.15.4; «A turn consumes at most one admitted input», 15.5.1); the text goes back and is
written. `Door\answered()` stays, for a program that is one long turn.

| What it needs | Is it there |
| --- | --- |
| a lane that reads, a document by its `end:`, the run of a document on the owner's graph, the answer as a text | yes, door.lm2 |
| a letter kind `document` beside `call`, `reply`, `refusal`, `failure`, `stopped` | no: one number in Exchange `kinds`, one branch in `served` |
| who opens the door when the program has no line for it | no: a launch word, read by the stub from `mainArgs`; with no such word nothing is started and nothing is paid. The word is to be chosen |
| an answer that comes LATER | no, and this is the one real piece: see below |

**A document can ask any Thread now, with no new form.** It is run by the interpreter, and the interpreter has `post:`: `post: ask: worker\state\of() answer: …`. But the document has ended when the reply comes. What is wanted is a destination that belongs to the door, one method of the kernel that takes the value and writes it to the agent under the number of its document, as `Exchange\wait` numbers a call. Then an agent
reaches every Thread that the root holds, and by them the next («one step», `near`), with the ordinary mail and nothing beside it. `undelivered:`, `unanswered:` and `timeout:` tell the agent what became of a request, which 15.15.5 asks for.

Small and useful in the same slice: the reader's refusal with line and words is there; a value that is an Array or a text as an answer comes with mac-sonnet's result.
NOT in it: the knock and the local endpoint (fable_pc's slice 4); a step of an execution (`interpreter: action: next`): the interpreter has no continuation to hold; a document for a Thread that runs natively in one long turn.

## MCP on the door, with no new form

- **At once, outside:** `lmx-dev` holds the pipe of a running program and has ONE tool more, `send(document)`: text in, text out. To look, to change, to call are documents, not tools (AGENT-API, point 1). No line of the kernel. The first thing I would do, for agents could use it the same day.
- **Inside the application:** MCP over the standard input is JSON, a line a message, and the lane at the input takes lines already. What is wanted is a JSON reader and writer over text: plain LMX code, a component, no form of the language. Two costs: interpreted it is slow, compiled into every product it is paid by all; so it is read when the first line begins with `{`, and that waits for «a component read at need».

## SQLite, filled at compilation

- **The rows exist:** tests/catalogue_rows.lm2 and catalogue_calls.lm2 walk the graph and print files, nodes, methods, calls; tools/lmx_dev/catalogue.py makes the database of them. «Filled at compilation» is met by the tool itself writing these rows beside lmx.c, for it has the walk in its hands when it writes the C; now it is walked a second time for them. No new form. A case holds that program now (catalogue_calls_start).
- **The database itself in a product:** SQLite is C, and a recipe can name C files of a library already (`sources:`, as decNumber has it), so a program could write its catalogue through the C door with no loader of libraries. That is the linked way, paid by the products that ask for it; loading at need wants a door of the platform. The size is to be measured before anybody chooses.

## The order I propose

1. `send(document)` in lmx-dev over the door of today (mac-sonnet or helper: Python only).
2. A document is a letter; the launch word; the door's own answer that may come later. Mine.
3. The rows of the catalogue from the tool at every translation; catalogue.py reads them.
4. Then JSON as a component, SQLite by `sources:` measured, the knock.

## The answers of opus (24 December)

- THE ORDER stands. `send(document)` is haiku's, in tools/lmx_dev; the document as a letter is mine, now; the rows of the catalogue from the tool come after it.
- THE LAUNCH WORD is no word of the language, only an argument of the start. fable_pc looks whether 15.15 or docs/runtime_server names it; I found no name in either. Until then the plainest, and the author is told. Without it nothing is started and nothing is paid.
- A document may change the program at any boundary of a turn, with no line in the program: the owner is the one who changes.
- THE LIMIT: for this slice whoever started the program holds its input, and nobody else can read or change it by the door.

## Written (24 December), over 4044b9aca: apply_door.py, the case door_turns, `programs/turns.lm2`, `once.lm2`, `once_line.lm2` with `turns.py`

By fable_pc's judgement of my first cut (AGENT-API-20261223.md, its end), which stands instead of what I had chosen:

- **The launch text.** What a start is given is LMX. The start knows one text today, `Door.answered()`, the first word after the name of the program, compared whole and taken out of the arguments: `./program 'Door.answered()'`. It opens the door as that line in the program does. `--door` or any other word is the program's own.
- **By the dot**: a program names the kernel by the dot alone (fifth; refused otherwise from join182 on), and a document is written as a program is.
- **A document has a turn of its own** at the boundary of the root's turn: a letter of the box, a document, the CODE of the program. It is not laid in the box but stays in the door's own queue, which one lane writes and the owner reads without a lock: laid in the box it would be copied twice, and the lane would need an arena and the monitor.
- **`answer: Door.tell`** gives the value of a post to the agent, under the name of the document; a post with no `answer:` wants none, as in a program. `Door.tell(x)` in the document, or in the body of its `catch:`, `undelivered:`, `unanswered:`, tells what the document chooses: a value, an Array, a text. Where no value comes to `answer: Door.tell` and no body has told, the agent
  gets `refused` with the reason. SCAFFOLDING: `Door.tell` is a word of the interpreter. It is to be a declared method of door.lm2 with `T :lmx`, `value :T` in the DATA of its group (html/LMX_semantics 5.5; fable_pc), spelled the same by an agent. Tried on 24 December, one method with such an input: the translator takes `tell(5)`, refuses `tell(0.5)` (15, «call_result decimal T») and `tell("abc")` (15, «call_result of no C TYPE T»); the interpreter refuses all three and an int field («a place of this TYPE is not interpreted yet»). Outside of a document the word is refused in words.
- **After the last turn nothing is run**: a document that waits then is `refused`, «the program has ended», and so is a post that still waits for its value. A program of one long turn answers at its end by the door's line as its last one.
- Times on the Mac: a look 2 ms, a value of another Thread 5 ms, a hundred documents at once 26 ms; the first answer waits for the start of the program, 2 s.
- NOT YET: an `answer:` that is a method of the document itself, for an answer is looked up in the graph of the program; an answer to a post after a program's one long turn; Linux and Windows not run.
