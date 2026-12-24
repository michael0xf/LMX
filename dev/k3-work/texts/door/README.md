# The text door of a running application: the cut of the first slice (texts, 23 December 2026)

Plan 20; the author: «встроенное в любое запущенное приложение простое текстовое API для агентов»; the book 15.15; fable_pc's `AGENT-API-20261223.md`. For opus and fable_pc, before any code.

## The probe: it stands already

`probe.lm2`, on the kernel of today (0874be3b3 with my slices 2 and 3), **no line of the kernel changed**. A program counts; in the middle of its loop it is given texts:

| The text | What came |
| --- | --- |
| `return: Counter\n` | `3`, the count of that moment |
| `Counter\n := 100`, then `return: Counter\n` | `100`, and the program itself counts on: 101, 102, 103 |
| the same, cut short in the middle | refused by the reader, nothing changed |
| `return: Nobody\n` | not run, with the rule in words |
| `return: Twice\of()`, a method of the program | `200` |
| a loop of its own | `10` |
| `sys.toLmx` of the Structure `Counter` | `n :int 100`, `step :int 1` |

The way: `sys.fromLmx(text)`; `sys.changeParent(graph, root)`, so that the names of the text are looked up in the program; `Interpreter\…\run` on its one method; the value. Run on the Mac only, one Thread, the texts written in the program.

## What is missing, and whose ground it is

| Piece | State | Ground |
| --- | --- | --- |
| text to graph, graph to text | stands | — |
| the interpreter on the program's graph | stands for whole numbers; a value of another TYPE, an Array or a Structure as the answer: by `sys.toLmx` of its record, to be written | mine, with mac-sonnet |
| the reader's refusal with its line and words | stands in the kernel (`L1Graph\arena_bytes_count_refusal`), `sys.fromLmx` drops it | mine |
| ONE method of the kernel, a text in and a text out | to be written: the probe's `answer` | mine |
| reading a stream | written, 23 December (below) | texts |
| a lane that waits at the stream, so that the program does not | the lanes stand (`RunningLane`); the reader's body is new | mine |
| a mailbox of the Thread that is asked | **a written program has none**: `main` starts a bare Thread (stub.lm2) and it has ONE turn, all of its run | the question below |
| the mark that ends a document | open in fable_pc's page | the question below |

## It runs (23 December, 20:15): `programs/counts.lm2`, spoken with by `programs/talk.py` through a pipe

`door.lm2` here is ahead of the one in kernel-3: `Door\answered()`, the lane at the input, the gathering of documents. The reading of a line is a stand-in inside the program till platform.lm2 has it (mac). On the Mac, by the tool of RN8:

- the program counts by millions and answers a look in 0.5 to 2 ms, a refusal in 0.2 ms; a change to 5 is seen by the program at once; `Counter\n := -5` ends its loop, and it exits 0;
- blank lines and comments between documents are passed over; a line that begins no block is refused by itself, and the next document is right;
- an `end: inner` inside a block ends nothing; an input that ends in the middle of a document: refused as cut short, not run; with no input at all the program goes on;
- the first answer waits for the start of the program (about 1.4 s here: it reads its text).

Not tried: Linux, Windows, a program that ends while a document is on its way.

## A whole Structure as the answer (20:30): `programs/answers.lm2`

Over cd3ae8d89 with mac-sonnet's 0f5c0f9f5 (the interpreter returns double, float, ldouble and `lmx`) and examples' step 2, which it needs. `return: lmx` with `return: @Counter` shows the Structure under its own name with what it holds NOW, a change of the
same document included; an inner one by its path; `value :double 0.25`, `value :float 0.1f`. `lmx` that is 0 is refused with those words, and an address of anything else too («an address has no text; a Structure is shown by `return: lmx`»).
The writer spells a block of one Structure as `show: Counter(n :int 3, …)` and not as nested lines: its general way, one graph by the grammar; not asked of anyone whether an agent would like it otherwise.

## The whole door in the kernel (21:05), over f472c8b6b

`kernel-3/kernel/door.lm2`, `platform.lm2` (`bytes_count_to_longlong input`: the bytes of the standard input by read and ReadFile, not by the stream, whose lock the end of the program would wait for), `layout.lm2`. Three generations equal (C acecea08f1c668d1), main's C and
text byte for byte: a program with no `Door\answered()` pays nothing. 51 of 51 cases; new: door_input. By hand on the Mac, `programs/edges.py` with counts.lm2 made: a line of 100000 bytes, CR LF, a last line with no end, a text that comes byte by byte, two hundred documents at once, a NUL.
With mac-sonnet's 8eb345393 beside it: answers by a Structure and by floating values (`programs/answers.lm2`). Without it these are refused in words.
Not run: Linux, Windows.

## The two questions

**1. When does the owner answer?** The book says on the owner's lane, in its own turn; opus says the turn is lent. A Thread with turns can lend one (`turn_lent`). But a written program today is one turn from its first line to its last,
so its boundary comes when it is over, and an application that counts in a loop would never be asked.
- **A. The program opens its door itself:** it calls `Door\answered()` where it is ready to be asked, in its loop. Documents that have come whole are run there, on its own lane, between two operations of its own. Nothing of the turn changes. The
  program must be written so.
- **B. The boundary of a turn,** for a Thread that has turns and a mailbox: the letter lends its next turn to the interpreter. Right by the book, and without a line in the program. It needs a program whose R0 has turns.
- **C. The check of `running` in the loops** answers too. Every program is asked, none is rewritten. But it changes the program's data between two of its operations without its knowledge: a value it read a moment ago is old. I would not take it without the author's word.

I propose A for the first slice, B as the second when written programs have turns. «Any running application» is met by neither alone: A needs one line, B a program with turns.

**2. What ends a document?** The book's own example closes with `end: insert`. So: a document is one named block at the first column, and `end: <its name>` at the first column ends it. It is the language's word and no new sign; a text cut short has no such
line and is never run. A line that is no such block is refused with its number.

## The form of an answer

A document too, which the reader reads back: `<name>:` with `value :TYPE …` (nothing where the method gives none), or with `refused` and its words, and for the reader's refusal `line` and `column`; then `end: <name>`. A text the reader refused has no name yet and is
answered under `document`. A document and what it made stay in the program's arena until it ends: known and left, for a document may put an address of its own into the program's data.

## Decided (fable_pc, 23 December)

1. **A now, B when written programs have turns; C never by itself for a document that changes anything.** The program's one line must not change between A and B, so the method hides HOW a document is run: in place today, by the lent turn later.
   Later, with the knock: a document that only LOOKS (15.15.1 parts inspection from execution) could be answered where `running` is read, in any application with no line in it. It needs a way to know that a document only looks.
2. **The end of a document is `end: <its name>` at the first column.** The name is the block's own, so an `end:` inside the block ends nothing.
3. The reader's refusal with its line comes first after the stream: it tells an agent how to mend its text.

## The program

```lmx
Counter:
    n :int 0
count:
    return: int
    run:
        while: Counter\n < 1000000000
            Counter\n := Counter\n + 1
            Door\answered()
        return: 0
count\run()
```

```text
look:
    return: int
    run:
        return: Counter\n
end: look
```

```text
change:
    return: int
    run:
        Counter\n := 0
        return: Counter\n
end: change
```

The answers are texts on the standard output, one document each: `look:`, the value, `end: look`; a refusal the same way with its rule and line. `Door\answered()` with nothing come costs one read of a flag.

## The order

1. **Written and proved, 23 December** (`kernel-3/kernel/door.lm2`, case door_text, 13 documents byte for byte): `Door\arena_root_source_count\answer`. Answers of the integer TYPEs and characters; double and `lmx` wait for the interpreter's return (mac-sonnet). As planned: `Door\text\answer`: a text in, a text out, on the owner's lane; every TYPE as the answer; the refusal with line and rule. Cases: the seven rows of the probe and a cut text.
2. `Platform`: a line of the standard input, on the three systems (mac; haiku for Windows).
3. The lane that reads, the mark, `Door\answered()`. It is opened by the first call of `answered`, so a program that has no door pays nothing.
4. The case: a program fed by a pipe, its answers compared.

**Who may use it:** the door is open to whoever started the application and holds its standard input, and to nobody by the network. Rights are the item of libsodium. Not here: SQLite, MCP, a socket, the launch text (item 19).

## Run on Linux and Windows (haiku, 23 December, 7ff5a2c0a; dev/k3-work/haiku/door/RESULT.md)

Linux: 6 of 6 of edges.py. Windows: the same words in all six, exit 0, but the answers end in CR LF where the script waits for LF: the text mode of the C library. **Next touch: standard input and output of the door are set to binary on Windows** (`_setmode`), not the script loosened: an agent reads one text on every platform, (the input is read by ReadFile and was bytes already). DONE by `apply_binary.py`: Platform output_to_int binary, asked when the door opens; platform.lm2, door.lm2; to be run on Windows by haiku. Not done by anybody: a document typed by hand in a Windows console.
