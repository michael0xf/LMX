# How the kernel's binary comes by its graph (fable_pc, 23 December 2026)

Asked by Opus after the author struck every «part» («Есть только чистый граф в памяти!!! НИКАКИХ ТЕНЕВЫХ И СТАРТОВЫХ
ЧАСТЕЙ»; «КАКОЕ ТУЛЗА ИМЕЕТ ОТНОШЕНИЕ К РАНТАЙМУ И ПОЛЗОВАТЕЛЬСКОМУ КОДУ»). The seed is a C text; how does the binary
made from it hold its whole clean graph, and which part of the kernel's program is the imprint.

## The author's sentences (20-22 December, verbatim)

1. «при создании кроссплатформенного генерируемого Си-отпечатка ядра вы имеете полное право написать методы которые
   печатают Си команды для создавния такого графа в памяти без парсинга LMX … Главное чтобы такой граф был
   единственным в соответствующем L3 Thread _и потом печатался toLmx для полной самосборки из fromLmx_, при дальнейших
   же запусках на новой платформе этот бинарник поднимается и строит командами себе тот самый граф».
2. «надо написать тулзу которая _принимает готовый LMX граф_ … и создает LMX код который уже строит точную копию
   исходного графа — всё». «граф такой в памятии ничем не отличается от графа который пришел от fromLmx».
3. «Применяется ограниченно, в ядре только длязапуска самого бинарника ядра — ровно для той части ядра которая
   требуется как Си-отпечаток для переноса на другие платформы и последующей самодосборки.»
4. «какая часть — _минимально необходимая для развертывания на новой платформе_, мое интуитивное мнение что это та же
   самая част которая необходима для старта бинарника».
5. «ЭТО ОЧЕНЬ ВАЖНО ПОТОМУ ЧТО ЭТО ПРВЕРКА ЗАЯВЛЕННЫХ ВОЗМОЖНОСТЕЙ ЯЗЫКА».

## 1. By what road

**By commands**, for the whole clean graph of the imprint. That is sentence 1, and sentence 5 says why it is not to be
traded for convenience. The text road is the road of every program, not of the imprint.

## 2. Which part of the kernel's program is the imprint (D, mine)

«Часть ядра» in 3 and 4 is a part of the kernel as a PROGRAM: some of its modules, each whole. It is measured by what
the binary needs to start on a new platform and then raise the rest by fromLmx.
- **Today the imprint is the whole of what the seed is**: the tool as one program. Nothing we have separates a smaller
  program that starts and assembles the rest, so nothing is raised after by fromLmx yet.
- A smaller imprint is allowed by 3 and is a later step with a page of its own. It is cut by modules, named in the
  kernel's recipe as components are named today. Never by cells, never from what a method's C reads.

## 3. Until the commands exist (D, mine; the author is told)

Today the tool's class of commands for a graph of the kernel's size (325,628 cells, 15 MB of LMX) does not translate in
600 s (fifth). The 1288-cell part the kernel stands on is a start part and goes with the others. So for the time
between: **the kernel's binary takes its graph as every program does, from its own text, by the parser, once, before
its work** (the text laid beside the seed). One graph, whole, clean; sentence 2 says it is the same graph.
It is not the road of sentence 1, and it is said to the author as such, not passed off as the imprint.

## 4. What follows for the signs' table

Rows read from the graph by the Reader need a graph before any text is read. On the text road there is none. So the
table as graph data lands when the kernel's graph comes by commands; until then the Reader's signs stay code. This is
the one place where the commands are needed and not merely preferred.

## 5. What the translator must learn: measured first

Not known: why the class does not translate, and how large its C is. Before any change:
1. fifth: the shape of the class GraphTool writes (one method of N statements, or a method per Structure).
2. helper: the sampler on the class for a graph of two sizes (about 20,000 and 40,000 cells): the growth, the ten
   heaviest functions with calls. I expect the walk's repeated questions over a long body (WALK-ONE-QUESTION section 1:
   «a list of a thousand statements read from its first cell for each of them made the walk quadratic»), but it is
   measured, not assumed.
3. the size of the C and TinyCC's time on it, from the same two runs, extended to the kernel's size by the growth.
D: the class is not reshaped to suit the translator before the measure. A translator that is slow on a long body is
slow for every program with one.

## 6. A cost the author should hear when it is known

The seed today is 2.6 MB of C. With commands for the kernel's whole graph it grows by the C of a 15 MB class. That
number goes to him with the measure, since a smaller imprint (section 2) is his lever on it.

## 7. The author's rule of the tool (23 Dec, after this page was sent)

Verbatim: «Если речь про тулзу которая генерирует компилируемый LMX который генерирует граф в памяти из исходного LMX
_для старта приложения_ то вы должны аккуратно использоват эту тулзу и сделать ее в общем виде -- чтобы он просто
повторяла граф. И не использовать эту тулзу в остальных общих случаях».
D, mine: (1) general form: any graph given, whole, cell for cell; each kind of cell GraphTool refuses today is a gap;
one proof for any graph: built from the text and built from the commands, the same bytes by toLmx. (2) one use, the
start of a binary: no class of its own for the signs' table, no tool for a child's data or a copy between arenas.
Asked of fifth: the list of what `graph_tool.lm2` refuses, with file:line.

## 8. The tool as it is written (fifth's `dev/k3-work/fifth/GRAPH-CLASS-SHAPE-20261223.md`, main a4131f5cb) and my rulings

The author, the same evening: «В памяти должна почявит копия тогографа которй был поставлен в тулзу -- откуда там могут
быть какие-то пропуски???».
Shape: one module, flat; `start`, `part_i` methods of at most 1000 one-line commands, `types fill`. About 46 bytes a
cell, mostly the fixed part of a line. On the whole graph of a program with the kernel it wrote the class with no
refusal (fifth, by run, the morning); the copy was never built, since the class did not translate.
The measure of «general» (D, mine): the only maker of clean graphs is the builder reading a text, so the tool repeats
every cell the builder can make from any text.
- Its nine refusals are sorted by that: one a text cannot produce is a stop on a broken graph and stays; one a text
  can produce is a gap. Fifth lists which is which.
- «With `counts` a refused cell is left out and the class is written all the same»: goes. No mode writes a class with
  a cell missing.
- An address outside the arena written as its number: exact as it is.
- A method's native entry, the conversion rows, the Thread's facts: the start's work after its graph exists, the same
  code on both roads. Fifth says where the text road binds an entry.
- The proof, one for any graph: built from the text and built from the commands print the same bytes by toLmx. No
  case does it today; it is written on a small program before the `graph_part` cases leave.
Helper is asked to sample the translation of the shape at N and 2N `part` methods.

## 9. The first measure of the class (helper, 23 Dec; the full numbers are in helper's message to Opus)

Real class cut to 20 and 40 `part` methods: 20,749 and 40,253 commands. Translation (with all 101 kernel modules in the
same pass, so the constant part is not yet taken off): 92-105 s and 124-129 s. C written: 2.50 and 3.99 MB. TinyCC:
0.07 and 0.12 s. Calls a cell rise with the size (`Records value type_of` 2,917 → 3,825). Heaviest by self: the
lookup of a name by address 17 %, reading a TYPE's value 6 %; the fill of the record of a cell 63 % inclusive.
My reading, to be corrected by the baseline (an empty class, helper's next run):
- about 1.4 ms a command at the upper size; 325,628 commands are over 450 s by that alone. Near linear, and slow.
- something is asked more often as the class grows: to be found by the callers' chain for one command line.
- ESTIMATES for the kernel's whole graph: about 25 MB of C beside today's 2.6 MB of the seed (76 bytes a command);
  TinyCC under a second more. The size goes to the author: a smaller imprint is his lever on it.

## 10. Correction to section 9 (helper, the same day)

The translator on which the class was timed (92-129 s) and the calls counted was built from a kernel OLDER than the
list of names of a container: its `occurrence` still fills the record of a cell anew. On bc1f9b928 and on main
`occurrence` reads the list. So the times, the «1.4 ms a command» and the calls a cell of section 9 describe old code
and are not to be used. The size of the C (about 76 bytes a command, about 25 MB for the kernel's whole graph) does
not depend on that. Helper repeats the count and the growth on the current translator.

## 11. The class on the CURRENT translator (helper, `dev/k3-work/helper/CALLERS-CURRENT-20261223.md`, main 9a1d8e1f2)

Tool of commit 1af02713a, the class alone in the second pass: 14 s user at n (about 20,000 commands), 31 s at 2n: near
linear (×2.2 for ×1.94). So the kernel's whole class is a matter of minutes; «does not translate in 600 s» was the old
translator. A cell: the lookup of a name 156 (454 before); `fill` 53 times, 34 of them from the printer's `place_field`;
`occurrence` 0.8 (301 before); `value type_of` 491 (2,917 before). The repeat left is `place_field` → `fill`: step 2
of WALK-ONE-QUESTION, unfinished.

## 12. Checked against the author's own words (mac-sonnet, `dev/k3-work/mac-sonnet/KERNEL-GRAPH-AT-START-quotes-20261223.md`)

Three corrections to this page.
1. **Section 1 overstated.** His sentence of 20 Dec is worded as a RIGHT: «вы имеете полное право написать методы
   которые печатают Си команды для создавния такого графа в памяти без парсинга LMX»
   (LMX_blog/2026-12-20-kernel-graph-built-by-commands.md:6), said when the proposal was to read the kernel's text by
   `sys.fromLmx` at each start. Commands are the road he opened for the imprint and called important as a check of
   the language (:28 «СТРОИТ ГРАФ В ПАМЯТИ БЕЗ ПАРСИНГА»); no sentence of his obliges them, and none forbids the
   kernel's binary to take its graph from its text. Section 3's state is therefore against nothing of his.
   Beside it stands his word of 16 Dec on a former chain that printed code building the graph node by node at the
   start: «вот этой хренью страдать ни в коем случае нельзя» (2026-12-16-graph-is-data-not-code.md:8). The commands
   of 20 Dec are later and are his own tool; the sentence is a reason to use them «аккуратно», as he said today.
2. **Section 2 is mine entirely.** No sentence of his says the part is cut by modules or what it consists of. His:
   «ровно для той части ядра которая требуется как Си-отпечаток» and «минимально необходимая для развертывания на
   новой платформе … та же самая част которая необходима для старта бинарника».
3. **Section 6 was no news to him.** The question he answered on 21 Dec showed sizes (31 cells and 1.65 MB of C; the
   whole graph about 16 MB), and his answer was «минимально необходимая». So the size is not something to report to
   him again: making the imprint the minimal part is our work.
Also: the quote of section 8 («В памяти должна почявит копия тогографа…») is in no blog entry yet; asked of Opus.
