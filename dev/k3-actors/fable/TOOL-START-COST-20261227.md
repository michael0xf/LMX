# The tool reads its whole graph at every start: the choice (fable_pc, 27 December 2026; for 230)

D, mine; asked by Opus on speed's measure (`dev/k3-work/speed/circle229/README.md`, e3c118132). No code.
I ran nothing. Read for it: speed's two pages (circle229, phases); cloud-fable-4's `DESIGN.md`; my pages
THE-START-20261224.md and BUILDER-PASSES-AT-A-START-20261227.md; `docs/DECISIONS.md` (the entries on the start, the
graph tool, «Граф — данные, а не код»); the contract `docs/spec/kernel-implementation.en.md` :128-170 and
`#start-modes`; `kernel/stub.lm2` :176-262; `kernel/l1_graph.lm2` :91-120; the heads of `kernel/builder.lm2`,
`kernel/graph_tool.lm2`, `kernel/graph_put.lm2`; `kernel/tool.lm2` :86-132 and the head of `list_road`;
`tools/lmx_dev/acceptance_by_tool_wsl.sh` (the lines that start the tool); fifth's
`GRAPH-CLASS-SHAPE-20261223.md` (head); coder's README :585-592. Not read: the bodies of the Reader and of the
Builder's steps, the body of the graph tool, the scripts of the daily run.

## 1. Who pays, and how much

| Who | What | Source |
| --- | --- | --- |
| the tool, every translation | 8.1 G instructions, 5.2 s for an empty program; `Stub load_graph` 62 % (5.0 G), the Reader 43 % (3.5 G); of the whole, the lookup of a name 20 %, `record_bind` 11 % | speed, candidate of 228 |
| the acceptance | about 2700 starts a night; one start of the tool a row | speed; `acceptance_by_tool_wsl.sh` :191-193 |
| a product in the full mode, at every start of its process | the same reading: 3.4–5.1 s and 143 MB, against 0.01–0.02 s and 3 MB of a start by its own text | plan item 31, kernel 216 |
| the text read | `seed/linux/lmx.lmx`, 6,211,116 bytes; the C beside it 7,146,607 | the checkout, released 227 |

Both published builds are full (DECISIONS, «Два варианта для каждой платформы»). So holding several cases in one
start helps the table of the acceptance and nothing else; a product is helped only by a cheaper start.

**The list road is not used.** The tool has it (`tool.lm2` :117-126: one start, each case a fork of the parent that
has read the graph). No script of `tools/lmx_dev` calls the tool with a list; the acceptance starts it once a row.

## 2. What is decided already, and is not chosen here

- **Two modes, whole or none**; no part, none read when first named (`DECISIONS#kernel-start-has-two-modes`).
- **The end state of the full mode stands in the contract** (kernel-implementation :153-161): the author's tool
  «creates LMX code that builds an exact copy … compiled, it calls the common constructors and builds the graph
  without parsing LMX … It is kept for the start of the kernel's own binary in its full mode, which is to build its
  whole graph by this code once the class of that size translates. Until then the kernel starts as every program
  does: the text of its graph … is read by the parser once». So «a form laid down without being parsed» is not a new
  question. It is his tool of 20 and 23 December, and the kernel has it: `graph_tool.lm2`, `graph_put.lm2`.
- **«Граф — данные, а не код»** (16 December): output that grows with the graph is not made for each program; the
  kernel's start is its one lawful use.
- **A ready image in a file beside the tool was refused on 26 December** (cloud-fable-4's table): a second stored
  form, one for each platform, and the check against a forged image eats the gain. That stands. A table of records
  with offsets, checked by the text's hash, in a FILE is that image.
- **A table that is copied into memory and only relocated** (no constructor called) is refused too, wherever it
  lies: the tool's code «calls the common constructors», and the commands' own head says «The cell is made by the
  constructors of the kernel alone». It would be the arena's layout written a second time, in the generator.

## 3. Where the 5 G go: not into the parsing

- speed's split of the start on 25 December: **names 41 %, memory 20 %, scanning 13.5 %.**
- 5.0 G for 6.2 MB is about 800 instructions a byte. The graph had 325,628 cells on 23 December (fifth), at a
  text of 4.2 MB; today's count is larger and speed has it. That is on the order of ten thousand instructions a cell.
- The lookup of a name is 1.6 G of the 8.1, and by speed «its cost is the number of asks and the cache misses, not
  the table».

**So the price is the number of times a cell is asked and a name is bound, not the reading of characters.** And
this part is common to every road: the graph tool's commands call the same constructors — a record made, a spelling
interned, an address bound to its name. A form without parsing removes the scanning and the Builder's passes; it
does not remove what costs most. The first lever is therefore the same whichever end state is taken, and it changes
no rule, no stored text and no C of a product.

## 4. The choice: three roads, in this order

### A. The asks and the binds a cell (speed's circle; 229 and 230; no word needed)

A count first, inside `Stub load_graph` on an empty program: cells made; named cells bound; spellings interned and
how many are distinct; calls of `Names\arena_slot\lookup`, of `Printer\arena_place\field`, of `record_bind`;
allocations; and the split Reader / Builder by step / rows of machine code. From it, three numbers a cell: asks,
binds, allocations.

What I would look at, by reading and not by measure:
1. **A name passes twice.** The Reader reads a spelling; the Builder's walk then turns it into «the one spelling of
   this arena, the slot renamed to it» (the Builder's first step). One interning, where the name is read.
2. **The table of addresses over the sealed chain.** While the kernel's text is read, records are given in the
   sealed chain one after another. If their addresses only grow there, a bind is an append and not an insert, and
   the room is known from the text's length (`Names\arena_names_reserve\address_table` takes it already). speed
   judges whether the addresses do grow.
3. **Each cell asked once by the Builder**, and `continued` by the list of the cells that wait: sections 2 and 3 of
   my page of 27 December. speed says what of it is in 228.

My estimate, to be corrected by the first count and not a promise: an order of magnitude, 5.0 G to about 0.5 G.
It rests on 13 bytes of text a cell and on what one constructor has to do.
Judge: the stored text and the tool's C byte for byte as before; generations equal.
**Size of a product: unchanged.**

### B. Fewer starts (229; no word needed)

**B1. The acceptance through the list road.** It is written; the table does not use it. At today's cost that is
about 2700 × 5 G a night; after A it is less, and still free. The script prepares every case, writes the list and
starts the tool once for a group of places. Judge, once: every row's product by the list equal to its product by a
single start — the C, the text beside it, the exit, the words. Kept as they are: the limit of a case; Windows,
where the tool refuses a list (no fork) and single starts remain. A simple part for Haiku or helper.
**Size of a product: unchanged.**

**B2. Not now: the translator that takes cases as letters in one process** (cloud-fable-4's B as he drew it: a case
a turn, the program's cells collected at the turn's end, the root back to the kernel's items). A page in the
browser and Windows need it, having no fork; the Commander has it by itself, one start a session. It belongs with
plan item 42, where the launch and the exit are Messages; its form comes to me before code.

### C. The whole graph by the graph tool's code (the contract's end state; NOT built in 230; judged by A's numbers)

- **What blocks it is its size**, as the contract says. The tool writes one command a cell and one line a command:
  15 MB of LMX for 325,628 cells, «the size follows the number of commands, not the data» (fifth, 23 December).
  That is two to three times the kernel's own text to translate at every build of the kernel, and as much C in
  every full product.
- **The shape that could make it bearable:** the same commands as DATA — a literal table in the class and one
  method that walks it and calls the same `GraphPut` commands. It is still «LMX code that builds an exact copy …
  calls the common constructors … without parsing LMX», and it is the graph as data and not as code. Counts to have
  before anybody weighs it, none of them kernel code: the commands of today's graph by kind (the tool's census);
  the bytes of such a table; what the translator, gcc and TinyCC take for a literal Array of that size. To be read
  on fifth's page first: the class is made FROM the graph and is no part of the graph it repeats.
- **Its gain over a fast reader is bounded by section 3:** the scanning and the Builder's passes. So C is weighed
  after A. If A brings the start near 0.5 G, C is worth what a product's start needs beyond that, and no more.
- **Sizes.** A full product: its C and its binary grow by the table (to be counted; the code form is 46 bytes a
  cell), and the kernel's 6.2 MB of text is no longer read at its start. Whether that text still lies beside it is
  then a decision of its own: the binary writes it by `sys.toLmx` at any moment. A compact product: nothing, it
  holds no graph of the kernel. The seed: `lmx.c` grows by the table.
- **Rule.** No new word is needed: it is the contract's sentence. The author is told the order, not asked.

## 5. What speed is asked to measure

1. The count of section 4.A on the candidate of 228, an empty program.
2. The split of `Stub load_graph`: the Reader; the Builder by step; `continued` for the program's lines; the rows.
3. For B1, after the script exists: the table by the list and by single starts on one tree — instructions or CPU
   seconds, the wall time at eight places, the peak of memory — and the products compared.
4. For C, only when A's numbers are in: the three counts named there.
5. One full product (the Commander built with `start: full`): seconds and memory of its start, the size of its
   binary and of the text beside it. It is the figure C would be judged against.

## Not asked of the author

Nothing here changes a rule, a stored form or a product. A and B1 are work inside the kernel and the scripts. C is
his own tool and the contract's own sentence, and is not built now. He is told: the order A, B1, then C by numbers;
and that a ready image, in a file or copied into memory without the constructors, stays refused.

## Road C by numbers (28 December; speed, dev/k3-work/speed/roadc/README.md, b8100058e, kernel 230; my judgement, D)

speed's four counts, none of them kernel code: **586 738** `GraphPut` commands for today's graph (35.6 MB as LMX code; 34
kinds; `put_count_name` 282 891, `put_name` 117 533, `put_name_text` 96 003); a literal table of them **7.0 to 9.4 MB and
1.67 MB of words** (34 446 distinct); the compilers on a literal Array of that size (10.1 MB of C): **gcc -O1 13 to 18 s and
207 MiB, TinyCC 1.2 s and 19 MiB, clang 14.7 s and 334 MiB**, the binary **+9.4 MB**; the walk **estimated, not measured, at
1.4 to 1.8 G against 5.37 G** of today's start — the test that would time it (`graph_tool_run.lm2`) does not translate by
230: «a cast TYPE that is not one system TYPE name is not written in this slice». Memory of the start: 194 MiB resident,
199.5 MB in 3.76 M allocations — the names' rows about 72 MB, the name table reserved at the start 33.6 MB, the Reader's
lists 31 MB, the records' descriptions 28 MB; «no plain waste».

**Two of my own sentences corrected by these numbers.** Section 3 said the price is «not the reading of characters»: by
today's split the reading, scanning and the Builder's passes are 3.66 G and 1.21 G of the 5.37 G, and what is common to both
roads (records, binds, allocations, interning) is the 1.4 to 1.8 G that remains. And my estimate for road A, «5.0 G to about
0.5 G», did not come: the start is 5.37 G on 230.

**The judgement.**
1. **The table form is lawful and bearable.** It is the contract's own end state (kernel-implementation :153-161), it is the
   graph as data and not as code (16 December), it calls the common constructors, and no image is kept. Every compiler takes
   it; the build of the kernel pays 13 to 18 s with gcc once, a full product 9.4 MB of binary, the seed about 10 MB of C. A
   compact product pays nothing.
2. **It is not built on an estimate.** First the measure: the timing test must translate — the cast to a TYPE of the program
   is a general debt already given out (mac-sonnet) — and then ONE number on the graph of the kernel of that day: the start by
   the table's walk against the start by reading, instructions and resident memory.
3. **The bar:** at 2 G or less (two and a half times or better) road C is built for the full mode, as the contract says, in
   the table form; under that it is not, and the circle of road A goes on. The reading road stays in both cases — it reads a
   program's own text and is the fallback.
4. **Memory to be measured with it:** the walk needs no Reader's lists (31 MB) and knows the number of words and of records
   beforehand, so the name table can be reserved exactly (33.6 MB today, by the text's length).
5. **Road A does not stop:** what remains after C is A's ground on either road.
Told to the author: the numbers, the bar, and that a full product grows by 9.4 MB if it is built. Not asked.

**Corrections from Opus (28 December):** B1 is done — the acceptance gives the rows to the tool as lists in portions of 300
since 27 December (tools/lmx_dev/acceptance_by_tool_wsl.sh :385-391, LMX_LIST=1); the judge of section 4.B1 (every product by
the list equal to its product by a single start: the C, the text, the exit, the words) has no record yet — asked on a sample
(haiku). And `graph_tool_run.lm2` is no file in git: it is the second build of tests/graph_tool.lm2 by speed's page; speed
makes it a row so that the refusal on the cast is seen. Plan item 49 carries the bar.
