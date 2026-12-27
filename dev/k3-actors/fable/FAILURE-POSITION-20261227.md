# Where a program stopped: the place of a failure at run (27 December 2026)

D, mine, for 228; asked by Opus; found by Astra-2 on the tree of 226
(`docs/com.mtk.map/lmx_commander/native/L2-GAPS.md`, «Координаты ошибки исполнения»): `return: 5 / n` with `n` 0,
run as a script, says «zero.lmx: an operation with no value»; the user needs line 5. No code.

Read: that section; the book, semantics 10.3.2, 10.3.4, :1849-1852, 15.9 (:3177), 15.15.2, 15.15.4 (:3395-3398);
the decisions «Исходник лежит в графе как написан», «Метка Mix внутри строки хранит номер символа» (8 December);
`kernel/builder.lm2`, the heads of `settle` and of the walk; my note of 23 December in AGENT-API («Positions would
be a superstructure of the reader»). I ran nothing.

## 4 first: what the book says a failure carries

- A recoverable failure carries its NAME and its PAYLOAD, the program's own data (10.3.2). An implicit one carries
  its name (`interpreter` for «an operation error in a correctly constructed graph», :1852); unhandled, it «reaches
  the executing Message's root and stops that object's execution» (:1849). A diagnostic is delivered «to the
  executing Message's diagnostic root» (10.3.4). «A stopped failure graph may be transferred to the parent without
  copying and retained as history» (15.9).
- No sentence gives a failure a line or a column.
- The book does name the place of an execution, once, in the result of a step (15.15.4): «an ordinary Structure
  containing the actual target, outcome, available position/continuation, produced value or diagnostic where
  present … It uses the same `toLmx`, not a second debugger-state language».
So by the book the place is a **position in the graph**, held in an ordinary Structure and printed as LMX, beside
the diagnostic. A line and a column are what somebody who holds the text makes of it.

## The design

**The interpreter hands out, with the words, the cell it stood at.** One address in the diagnostic, valid while
the stopped graph lives; its parent holds that graph (15.9). Nothing else is added, and nothing is kept while a
program runs well.

**The path is computed from the cell after the failure,** by its `parent` links up to the root: at each level the
number of the cell among its owner's and its name where it has one. Opus's first thought, taken; the path need not
be carried, only the cell.

**Two things can always be printed, from the graph alone:** the path by names (`Div\run`) and the statement itself
by `sys.toLmx` of the cell (`return: 5 / n`). They are exact also for a cell that stands in no text.

**The line and the column are made by whoever holds the text,** only after a failure: the text is read and BUILT
once more in an arena of its own, with the reader's line and column kept beside each cell it builds, and the same
path is followed in it. That is the author's own arrangement of 8 December: «Таблицу "адрес — якорь" ведёт
отдельный L3 Thread»; the graph of the program holds no position and pays nothing.

**A line is given only when it is certain.** The cell found by the path in the rebuilt text is printed by
`sys.toLmx` and compared with the print of the cell that failed. Equal: the line and the column. Not equal, or the
path leads nowhere: no line, and the message says the path and the statement. Never a guessed line.

    zero.lmx:5:16: an operation with no value
        in Div\run: return: 5 / n

## 1. Is the path stable where the builder changed the writing?

Against the READER's cells, no; against a second BUILD of the same text, yes.
- The builder joins and replaces cells: the pair of a declaration becomes one record under the declared name
  (`settle`), the atoms of an expression become one Structure headed by its sign, a pointer that waited becomes a
  record. So the number of a cell in the built graph is not its number among the reader's cells, and «count the
  same cells while reading» does not reach it.
- Reading and building are a function of the text alone, so a second build of the same text numbers its cells as
  the first did. The path is followed there. Where the builder joined several written cells into one, the place
  of the first of them is the cell's.
- It stops being true where the PROGRAM changed its graph on the way to the cell (a cell inserted, removed, a
  method made at run). The comparison above finds exactly those cases. «Якоря никогда не бывают строгими» (his
  word of 8 December) is why the line is an addition to the message and not its content.

## 2. A cell that came from another file, or by a copy

- **`include`, `import`:** the composition is of the frame, and the graph lies as written; the code that runs lies
  in the graph of its own file, and the path ends at the root of that file. The file names its root (the rule of
  25 December), so the owner's file is told, and its text is the one to build again.
- **`copy`, `merge` at run:** the cell is a new one and stands in no text. The message gives the path inside the
  copy and the statement. The line of the Structure it was copied from is NOT told: the graph keeps no «copied
  from», and must not begin to for this, since every program would pay for it. A reader finds the model by the
  method's name and the printed statement.
- **A method made at run from a text** (`sys.fromLmx`): the same, no line.

## 3. The compiled road

The same answer wherever compiled code stops BY WORDS, and none where native L2 does not check.
- A site of compiled code that raises words (a refusal of a kernel method it calls, a check the translator
  writes) is compiled from one cell. The translator hands that site its place as two constants in the call that
  raises: the row of the method and the number of the statement within it. They are operands of a cold call;
  there is no table and nothing is read until a failure. The path and the line are made from them as above.
- A machine fault of native L2 — a division by zero, a raw address — carries neither words nor a place: «Native
  L2 omits automatic checks without making invalid accesses meaningful». That is L2's contract, and this page
  adds no check to it. So for Astra-2's very example the two roads still differ in what they say; they do today.
- An abort (`Platform\text\abort`) takes the same two constants where it is raised from a compiled site.

## What is not done

No position in a cell of the graph; no table of positions kept for a program that runs well; no second graph
beside the first; no line taken from a count of written cells.

## The pieces, each with its judge

1. The interpreter's diagnostic carries the cell. Judge: rows where a failure of each kind (an operation with no
   value, an index out of range, a call that is refused) names the path and prints the statement; the whole table
   alike otherwise, since only the text of a failure's message grows.
2. The path from a cell, and the print of the statement: an ordinary method over the graph, written in LMX.
3. The build with places beside it, in its own arena, and the comparison: used by the Commander's `--run` and by
   the tool first. Judge: Astra-2's `zero.lmx` gives `5:16`; a program that inserts a cell before the failing one
   gives no line and the right statement; an included file is named.
4. Compiled sites that raise words pass their two constants. Judge: the same rows on the compiled road; the size
   of the C before and after.

## Not asked of the author

No rule changes: the place of an execution is the book's (15.15.4), the keeper of positions is his decision of 8
December. He is told that a line is printed only when certain.
