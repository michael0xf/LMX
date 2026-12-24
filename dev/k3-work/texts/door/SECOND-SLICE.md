# The API for agents, the second slice (plan 20; texts, 24 December; for opus and fable_pc; nothing run)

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

## Questions

1. The launch word that opens the door: its name, and whether it is the author's to give.
2. May a document change the program at ANY boundary of a turn, with no line in the program? fable_pc wrote «the boundary of a turn … the book's way»; I read it as yes.
3. An application whose door is open can be read and changed by whoever holds its standard input. For slice 2 that is who started it, and nobody else.
