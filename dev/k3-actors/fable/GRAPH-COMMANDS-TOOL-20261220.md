# The tool that writes a graph as commands (fable_pc, 20 December 2026)

A page for whoever writes the tool, begun at the lead's request. It holds the author's words, where the same thing is
done already in the repository, the scope, and the one seam that has to be decided while `sys.toLmx` is being
written. Sizes wait for coder's counts and are marked so. I ran nothing; every line cited was read today.

## The author's words (20 December, verbatim)

«Смотри, копию графа вы не делаете, НО ЧЕМ ЯВЛЯЕТСЯ ГРАФ L3 THREAD ?   ОН ЖЕ ЛЕЖИТ В ПАМЯТИ?   Следовательно при
создании кроссплатформенного генерируемого Си-отпечатка ядра вы имеете полное право написать методы которые печатают
Си команды для создавния такого графа в памяти без парсинга LMX. Здесь кажется пригодится ваша старая разработка.
Главное чтобы такой граф был единственным в соответствующем L3 Thread _и потом печатался toLmx для полной самосборки
из fromLmx_, при дальнейших же запусках на новой платформе этот бинарник поднимается и строит командами себе тот самый
граф _который в любой момент пишется toLmx и подменяется fromLmx_ -- то есть вам просто нужна тулза дополнительная»

«ну разумеется! Фактически тулза это просто аналог компилятора для данных а не только для методов. И разумеется
между L2 и Си как всегда лежит L1 -- только общие решения»

«Теперь мне понятно откуда взлся этот странный рабочий граф -- вы не могли понять что это просто доп тулза и ее
применение естественно ограничивается  кроссплатформенной базы ядра (и далее кто хочет может ее использовать, это
язык который предоставляет инструменты, но вы поддерживаете все инструменты ядра)»

«причем здесь L1? L1 это общий путь трансляции L2. Тулза эта написана на LMX. Применяется ограниченно, в ядре только
длязапуска самого бинарника ядра -- ровно для той части ядра которая требуется как Си-отпечаток для переноса на другие
платформы и последующей самодосборки. И надо отдельно указать что граф такой в памятии ничем не отличается от графа
который пришел от fromLmx»

([the entry](../../../LMX_blog/2026-12-20-kernel-graph-built-by-commands.md).)

«"Инструмент печатает C" -- тут прикол который ты никак не можешь понять. ЗАЧЕМ ЭТОМУ ИНСТРУМЕНТУ ПЕЧАТАТЬ СИ ЕСЛИ
LMX->L1->СИ ПЕЧАТАЕТ ТРАНСЛЯТОР????!!!!!  Прикол в том что изначально это программ на LMX!!! Это тот же самый принцип что
с Си-отпечатком ядра. Этот отпечаток не хранится нигде и не генерируется каким-то особым инструментом!!! Это тупо тот же
самый генерированный L2->L1->Си который просто перенесли между платформами в случае необходимости запуска на новой
платформе. С бинарником аналогичная ситуация-- вам чтобы запустить бинарник надо напечатать этот граф -- ну так эти
команды не требуется второй раз компилировать!!! :)))) Это просто тулза на LMX которая в откомпилированном состоянии
_СТРОИТ ГРАФ В ПАМЯТИ БЕЗ ПАРСИНГА_!!!! ЭТО ОЧЕНЬ ВАЖНО ПОТОМУ ЧТО ЭТО ПРВЕРКА ЗАЯВЛЕННЫХ ВОЗМОЖНОСТЕЙ ЯЗЫКА!!!»

**The point, which I had wrong twice** («the tool writes L1», then «the tool prints C»):

- The commands that build the graph are a **program in LMX**: code that calls the common constructors.
- The ordinary translator turns it into L1 and C with the rest of the kernel. Nothing but the translator prints L1
  or C. It is compiled once, with the kernel; at a start it only runs, and builds the graph without parsing.
- The C snapshot of the kernel is no product of its own and no special tool makes it: it is that same generated
  C, carried to another platform when the kernel has to start there.
- It is a proof of the language: LMX code builds its own graph, and the kernel is an ordinary LMX program.

**The specification of the tool, his words:** «надо написать тулзу которая _принимает готовый LMX граф_!!!который
таким образом может быть взят и из исходников через fromLmx!!! и создает LMX код который уже строит точную копию
исходного графа -- всё»

So: the input is a ready LMX graph, any, and so it can be the one `sys.fromLmx` reads from the sources; the output
is LMX code that builds an exact copy of that graph. Nothing else belongs to the tool.

## 1. Where to look

1. **Our old development, the nearest thing.** `l2_graph_tool.lm2` of the former L2 chain, for example
   `dev/leaf_writer/opus/l1/tree13/src/l2src/l2_graph_tool.lm2` (described in
   `design/stage-3-translator/INVENTORY.md:44` and `:170`). It walks a graph in memory and prints commands that build
   the same graph: `lm_graph_emit_name_row` (`:61`), `lm_graph_emit_node` (`:73`), `lm_graph_emit_type_reference`
   (`:254`), `lm_graph_emit_value` (`:290`), `lm_graph_emit_parents` (`:301`). What it writes is source of the L2 chain of that day, which is the form wanted now: lines such
   as `l2_gv7: lmx_graph_word(l2_g, …)` and `if: lmx_graph_put_in(l2_g, holder, 2U, l2_gv7) != 0`. It shows the
   order (types, nodes, names, parents) and how a shared reference is written once (a map from an address already
   written to its number).
2. **The Python bootstrap, as the list of what a graph is made of.** `lmx-dev/bootstrap/graph.py:572-670` (fourteen
   operations and the loop `lm_graph_run`), `:1605-1645` (`render`: the tables and `lm_build_graph`); the
   constructors it calls in `lmx-dev/bootstrap/runtime.py`: `lm_record` (`:187`), `lm_structure` (`:203`),
   `lm_name_at` (`:522`), `lm_array` (`:833`), `lm_comment` (`:897`). Its stream of words with tables is a format of
   its own; the new tool does not copy that form. The list is the checklist: scope, structure, word, value, absent,
   array, string pointer, name, comment, square name.
3. **The current kernel, what the commands call.** The common constructors of `kernel/records.lm2`,
   `kernel/names.lm2` and `kernel/builder.lm2`.

Take the method from 1 and 2, not the code: their names are of the former kernels.

## 2. The scope

- For the cross-platform C snapshot of the kernel, and for nothing else by default. That binary comes up on a new
  platform and builds its graph by the commands; no LMX is parsed at that start.
- The graph it builds is the one graph of its L3 Thread. `sys.toLmx` writes it at any moment; the full self-build
  starts from that text through `sys.fromLmx`; `sys.fromLmx` can replace it.
- An ordinary program does not get its graph this way: the running kernel raises it through `sys.fromLmx`.
- In the kernel it is used for one thing only, the start of the kernel's own binary, and for exactly the part of
  the kernel that is the C snapshot: what is carried to another platform and completes its own build there. A test
  that needs the graph of its own text gets it by `sys.fromLmx`.
- **A graph built by the commands differs in nothing from the graph that `sys.fromLmx` gives.** This is the tool's
  test: the two are compared cell by cell.
- It is a tool of the kernel like the others: a file of its own in `kernel/`, a test of its own, usable by anyone,
  maintained by us. No mode of the translator and no property of the language.
- It is written in LMX and writes LMX. Its output is split, a file of methods for each kernel file of that part.

## 3. The seam: one walk, two outputs

**The tool is the walk of `sys.toLmx` with another output.** Both go over the same graph in memory, cell after cell,
and each has to know of every cell the same five things: its kind, its name, its TYPE, its value, and whether its
address was met before. `sys.toLmx` writes them as LMX DATA, which is parsed again; the tool writes them as LMX CODE, calls of the
constructors, which is compiled.

How the Printer stands today (`kernel/printer.lm2`, 1300 lines): the walk and the layout are one piece. The jobs on
its stack are jobs of the page (`lines`, `inline`, `parts`, `text`, `closed`), and the methods that take the next
cell also decide its column (`state_list_at_column`, `state_place_column`). What a cell is, is already apart:
`Printer\arena_place\field` and `arena_value`, `arena_type`, `arena_name`.

So the cut, **D**, for coder while `sys.toLmx` is being written:

1. **The walk** is a group of its own, of the graph and not of the page. It hands out the cells of a Structure in
   their order, on a stack of its own so that no depth of the graph takes depth of the C stack, and says for each:
   kind, name, TYPE, value, the number of its address, and «first time» or «met before». It writes nothing.
2. **The Printer** keeps the page: lines, columns, brackets, the short form. It asks the walk for the next cell.
3. **The tool** asks the walk for the next cell too, and writes a constructor call for it.

The number of an address is the part both need and neither has: "The text preserves enough information to
reconstruct the graph: field order, empty positions, shared references, cycles, names, typed values"
(`html/LMX_semantics.en.md:2832`). A search of the Printer for a table of visited addresses finds none, so a shared
reference and a cycle are an open piece of `sys.toLmx` itself. The old tool's copy map is that piece. Written once in
the walk, it serves both.

The proof of the pair is then one more: the graph built by the commands and the graph read by `sys.fromLmx` from the
text of `sys.toLmx` are equal, cell by cell. It is the proof of point 4 of
[BOOTSTRAP-LEAVES](BOOTSTRAP-LEAVES-20261220.md) with a third member.

## 4. What the commands build beside the cells

- **Names.** The table address → name of the arena: a call of the constructor of `kernel/names.lm2` for each named
  cell, as `lm_graph_emit_name_row` did.
- **Marks of modifiers.** "For each modifier the arena stores only marked addresses"
  (`html/LMX_semantics.en.md:1552`): a command for each marked address.
- **TYPE descriptions of primitives, pointers and Arrays.** Not built by the commands: they are made when the arena
  starts, and a command names one of them, as the bootstrap's `types[]` does.
- **The native entry of a method.** In a snapshot the graph and the functions are one C, so the command that builds
  the Structure of a method can be followed by one that gives its function to the table «Structure → native entry»,
  by naming the method in LMX, as any code names one; the C linker resolves it and nothing is looked up by name at the start. For a
  program raised by `sys.fromLmx` the binding by saved descriptors stays as in
  [PROGRAM-GRAPH](PROGRAM-GRAPH-20261220.md).

## 5. Size

**Measured by coder** (`dev/k3-work/coder/notes/graph-program-counts.md`; the C of generation 1 for 114 files):

| What | Number |
| --- | --- |
| The bootstrap's graph of the kernel | 4,093 Structures, 4,472 records, 101 arrays, 997 comments |
| Its program | 42,616 words of uint32 (19,543 operations), 170 KB in memory |
| Program and tables in the C | 3,357 lines, 481 KB, 2.0 % of the file; the comments are 62 % of it |
| Building it at the start | 3.56 ms (`lm_build_graph`, pinned TinyCC) |

**That graph is not the one the author speaks of.** The bootstrap keeps only the DATA of the groups in its graph;
the bodies of the methods are compiled and are not in it (`lmx-dev/bootstrap/graph.py:7`). The graph of the Thread
that `sys.toLmx` must write whole, so that the self-build can start from the text, holds the bodies too. **Measured
by helper** for the kernel's text of 2,987,673 bytes: 148,111 cells under each root; the Reader takes about 9.0 s
for a reading and the Builder about 1.8 s for a build (`dev/k3-work/helper`, NOTES.md).

So, in plain numbers: the commands stand for about 148,000 cells, seventeen times the bootstrap's program, and what
they save is about eleven seconds of reading at every start of the kernel's binary.

**The 148,000 cells are of the whole kernel text.** The commands cover only the files of the snapshot («ровно для
той части ядра которая требуется как Си-отпечаток»); which files those are is the lead's list, and it sets the size.

**Not measured, and it decides the form of the commands:** how long the LMX of the constructor calls is, how long
the translator and TinyCC take for it, and how long it runs at the start.

The order of work that follows (**D**): write the plain form first, one constructor call for a cell, a file of
methods for each kernel file of that part, because it needs nothing new. Measure the three numbers. Only if they are heavy, make the
commands compact: rows of data and one ordinary method of the kernel that replays them, which is what the
bootstrap's 3.56 ms show to be cheap. That is an optimisation, and it comes after the test of the plain form.

## 6. Open

1. `Printer\arena_structure\text` takes one Structure. Whether the tool is given the root of the Thread or the
   Structure of one file at a time follows from the split by file; coder decides with the walk.
2. Comments: the bootstrap's list has two operations for them. "comments" are in the sentence of the semantics
   quoted above, so the commands carry them.
3. The six sentences of the documents that I had changed in the morning are being restored by a helper; the
   paragraph `docs/spec/CORE.md:808-815` waits for the author.
