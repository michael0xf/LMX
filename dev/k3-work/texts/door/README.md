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
| reading a stream | **nothing**: no line of the kernel reads standard input | mac (platform.lm2), one method: a line, or the end |
| a lane that waits at the stream, so that the program does not | the lanes stand (`RunningLane`); the reader's body is new | mine |
| a mailbox of the Thread that is asked | **a written program has none**: `main` starts a bare Thread (stub.lm2) and it has ONE turn, all of its run | the question below |
| the mark that ends a document | open in fable_pc's page | the question below |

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

1. `Door\text\answer`: a text in, a text out, on the owner's lane; every TYPE as the answer; the refusal with line and rule. Cases: the seven rows of the probe and a cut text.
2. `Platform`: a line of the standard input, on the three systems (mac; haiku for Windows).
3. The lane that reads, the mark, `Door\answered()`. It is opened by the first call of `answered`, so a program that has no door pays nothing.
4. The case: a program fed by a pipe, its answers compared.

**Who may use it:** the door is open to whoever started the application and holds its standard input, and to nobody by the network. Rights are the item of libsodium. Not here: SQLite, MCP, a socket, the launch text (item 19).
