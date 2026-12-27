# Numbers that C does not have: the first sheet for `numbers` (fable_pc, 23 December 2026)

Asked by Opus. Read: both `AUTHOR-WORDS.md` (section 9 of mac-finder's); html/LMX_semantics.en.md :152, :541-552,
:823-834; `third_party/lmx_c99_compact/SOURCES.json` and `vendor/`; `docs/core_catalog/bindings/number.lm2` (heads),
`extensions/base_mpdecimal.lm2`, `extensions/numeric_extra_libbf.lm2`, `examples/more_science_decimal_invoice.lm3`;
my OPERATOR-BY-TYPE-20261223.md. **Nothing run, nothing compiled.** `finder` is collecting his sentences and the
whole inventory (`dev/k3-work/finder/NUMBERS-AUTHOR-AND-INVENTORY.md`); this sheet is corrected by it.
What is mine is marked D.

**Mechanisms the author did not name:** none new. Two CHOICES of mine that he should see: `decimal` of the first
slice is the fixed 128-bit decimal (34 digits), and a number of unbounded length is an ordinary Array of its digits.

## His words

- 23 Dec, LMX_blog/2026-12-23-operator-implementation-by-type.md:8: «В языке есть типы которых нет в Си -- real,
  decimal и тп. И мы используем библиотечные методы для операций с ними. Оператор принимает тип выражения и не привязан
  возвращаемым типом к чему-то одному, в языке есть все механизмы типизации примитивов и выбор а реализации (если не
  хватает скажи об этом)».
- 23 Dec: «Общий тип это lmx -- дескриптор любого общего типа … если нецелое то наиболее вместительный нецелый, но в
  конкретных выражениях нам достаточно опираться на имеющиеся типы и на таблицу конвертации. Таблицы подобных таблице
  конвретации вы можете создавать сколько надо»; «я не вижу тут вообще нужды в типе "any"».
- 14 Dec, 2026-12-14-numeric-spellings.md:6: «числа в выражениях точно не хранятся как double а вообще хранятся
  типизированными строками»; 17 Dec, …numbers-table-overflow.md:38: «просто используем весь ассортимент
  максимальноточныхтипов которые есть в языке»; :24: overflow is not forbidden.
- 1 Dec, 2026-12-01-lmx-revision.md:52: «мы можем вводить сколько угодно type -- сколько понадобится».
- 19 Dec: «В L2 я не помню никаких вложений по значению сожней чем примитивы, тольо массивы присавиваются копированием
  storage». 20 Dec: memory that outlives a method is the arena's, collected at `endturn`.
- 5 Dec: the style is that of the adapters, `docs/core_catalog/bindings/math.lm2`.
- The book, :826: «A backend library is an implementation choice, while the source contract defines range,
  precision, rounding, and conversion behavior»; :832: a context «is explicitly reachable data or fixed profile
  configuration».

## 1. The TYPEs and what a value is (D)

**Two kinds, by his sentence of 19 Dec: a primitive, or an Array.**
- **`decimal`, first.** A primitive of one fixed cell: the IEEE 754 decimal of 128 bits, 34 digits, rounding half
  even: a «fixed profile configuration». In the graph a place of TYPE `decimal` holds its number as written, as a
  `double` place does; in C the cell is the library's 16-byte type. It owns no memory, so it is copied, passed and
  returned as any primitive, and nothing is released. It is the type that programs of money need and it has no
  question of memory: that is why it is first.
- **`bigint`, `real`, and a decimal of any precision, after.** Their length is not fixed, so a value is an ordinary
  Array of digits of a machine TYPE, with the sign and the exponent in its first elements. Then his rules give the
  rest with nothing new: assignment copies the storage; a result is a new Array of the arena; the collector sees it
  because it is an Array. The C library works on it as on borrowed storage and its own memory does not outlive the
  call. **Not to be coded before a page of its own**: it needs one sentence on the library's allocator.

## 2. What is there already, and what is written

`third_party/lmx_c99_compact/vendor/` holds, with licences in SOURCES.json: `decnumber` 3.68 (decimal; fixed 64 and
128 bits and any precision), `mpdecimal` 4.0.1 (decimal, any precision, 14.6 k lines), `libtommath` 1.3.0 and `imath`
(big integers), `libbf` (binary reals of any precision; its target is named `LMX::real`), `softfloat`, `ryu`.
`docs/core_catalog/bindings/number.lm2` (1.66 MB, generated) already has adapters of every C function of these, in the
form of `math.lm2`: a `case` by the TYPEs of the inputs, a signature, `return: c.function(…)`. The example
`more_science_decimal_invoice.lm3` adds `0.10` and `0.20` and expects `0.30` through them.
**Written by `numbers`, in L2:** one small module per TYPE, `Decimal` first: the conversions (from a number as
written, from `int`, to and from `double`, to text) and `add`, `subtract`, `multiply`, `divide`, `compare`, `negate`,
each one line over the library's function. Not in the kernel: a module beside it, which a program that names
`decimal` brings with its rows (3). A program without decimals carries none of it.
**To be shown by a run before any module, not assumed:** (a) TinyCC builds the three or four C files of the fixed
decimal on WSL, Windows and the Mac, with no warning under `-Werror`; (b) how a program's recipe names C sources of a
library; (c) kernel-3 takes a place whose TYPE is a C type of an included header, by value, as a local, an input and
a result. Each is a probe for haiku; a «no» goes to Opus with the program.

## 3. The seam with the operators

The mechanism is OPERATOR-BY-TYPE: an operator asks one question, «sign, form, operand TYPEs», and gets the common
TYPE, the method and the TYPE of the result; the method is the `case` branch found by mac-opus's `branch`.
**What the library may count on today:** a direct call, `Decimal\add(a b)`. Every case of the first slices is
written so.
**What it writes so that the seam needs nothing more from it:** its methods stand in `case` branches headed by the
TYPE, and its three tables are data beside the conversion table: the rows of conversion (`int → decimal` and
`decimal → double` given, `double → decimal` and `decimal → int` by the same table's word for a narrowing), the rows
of the common TYPE (`decimal` with `int` gives `decimal`; with `double` NO ROW until he says which, and the answer
then is «no common type in the table»), and the rows «sign → Structure». When coder's slice 1 stands, `a + b` finds
them; no line of the library changes.

## 4. `**`

One body for every TYPE that has `*` and `/` (D): **the product of n factors**, by squaring, n an integer. So:
`int`: the low bits kept as `*` keeps them; a negative n is `1 / (x ** -n)` by that TYPE's `/`, hence `2 ** -2` is 0
for `int` and `0.25` for `decimal` and `double`. `0 ** 0` is 1 (no factors). A power that is not an integer is the
TYPE's own row: `c.pow` for `double`, `c.powl` for `ldouble`; for `decimal` no row in the first slice.
**The TYPE of the result** is the TYPE of the expression, the common TYPE of the two operands by the table; the place
that receives it converts afterwards, as for every expression. The grouping is the book's (:541-552) and is the
parser's already: `-2 ** 2` is −4, `(-2) ** 2` is 4, `2 ** 3 ** 2` is 512, `2 * 3 ** 2` is 18, `2 ** 3 * 4` is 32.

## 5. Slices, each with cases whose values are known beforehand

0. The three probes of (2). No code of ours.
1. `Decimal`: the conversions and text. `0.10` to text is `0.10`; `1` to decimal to text is `1`.
2. The four operations and `compare` by direct calls. `0.10 + 0.20` is `0.30` (and the same in `double` is not);
   `1 / 3` is `0.3333333333333333333333333333333333` (34 digits); `0.1 * 3 = 0.3` is true.
3. `**` with an integer power for `int`, `double`, `ldouble`, `decimal`: the values of (4); for `int` also by the fold
   and by the interpreter, the three equal.
4. The tables of (3) as data; the same cases written with signs once coder's slice stands.
5. The page on numbers of unbounded length, then `bigint`.

## 6. Not to be touched

`walk.lm2`, the fold (`static.lm2`, `fold.lm2`) and the interpreter: a form they lack is a letter to Opus with the
program. The generated catalogue `docs/core_catalog/` is read, not edited. `third_party/` is not changed; a file
that TinyCC does not take is reported.

## Aside: `1.0 / 3.0`

Yes in direction, not now (D). His words give it: bare numbers use the most precise types the language has, and the
common TYPE of what is not an integer is the most capacious one. Today that is `ldouble` and the fold's own exact
arithmetic of what is written. When `real` or the decimal of any precision exists with its rows, a bare fraction is
computed in it and converted once to the place: one row of the bare numbers' table changes, and `static.lm2` loses
its own arithmetic of fractions. Not before: that TYPE needs a stated precision, and until it has one the result
would depend on a setting nobody wrote.

## Checked against finder's page (`dev/k3-work/finder/NUMBERS-AUTHOR-AND-INVENTORY.md`, main 04f117d86)

- **Nothing of his contradicts the sheet.** His last word on library methods is the entry of 23 Dec quoted above; its
  title: «для степени отдельного правила нет». On bare numbers his last word is 17 Dec (:38, :46, the full table of
  spellings), which replaces his own of 14 Dec («просто брать самое большое и точное»).
- **He has said nothing** on a negative power, `0 ** 0`, precision, rounding, rationals, numbers of unbounded
  length. So all of section 4 and both choices of section 1 are mine (D). The book leaves them open too: :549
  «admissibility follows the numeric type contract», :2317 «Powers, negative or fractional exponents, `0 ** 0`,
  numerical failures … follow the selected numeric … contracts». The explanations «`-2 ** 2` is `-(2 ** 2)`» in the
  removed journal were Codex's text; his own was the question «ассоциативность ** и приоритет можно сделать как в
  Python?» (removed 2026-11-07.md:89).
- **Facts added:** `libbf.c` includes `<immintrin.h>` and `libtommath` has a platform random generator with
  `<windows.h>`: both under conditions not yet read; they are part of probe (a). The kernel has no `pow` and no test
  with `**`; `2317` also says the result of an integer operation keeps the low bits, which the integer row of `**`
  follows.
- **One fact of finder's page is short:** it names `math.lm2` as the only adapter. `docs/core_catalog/bindings/`
  also holds `number.lm2` and `extensions/base_decnumber.lm2`, `base_mpdecimal.lm2`, `base_libtommath.lm2`,
  `numeric_extra_libbf.lm2`, `numeric_extra_imath.lm2` (read by me), which are the ones this work starts from.

## The author's answer on `decimal` with `double` (23 Dec)

To the three variants (no row and the programmer writes the conversion; `decimal`; `double`), verbatim: «устраивает
первый вариант, скажи opus». So the pair has no row in the table of common TYPEs: the answer is «no common type in the
table» and the program writes the conversion. The rows of conversion between the two stay in the conversion table.
Told to Opus (for LMX_blog) and to mac-numbers.

## What the probes showed (mac-numbers, `dev/k3-work/mac-numbers/README.md`, a25ccd958; executed on the Mac only)

(a) TinyCC builds decNumber: yes. (b) The recipe takes a library's C sources: yes, with a change of a script; the
library's folder is the caller's fact, as the folder of components is. (c) A place of a C TYPE by value: a local and
an input yes; a RESULT no. So slice 1 waits for one general form of the kernel, «a result whose TYPE is a C type of an
included header, by value»; no face with an out pointer is written meanwhile. Two programs were accepted and their C
refused by TinyCC (`a + b` on two decimal places; a bare `[8]char` to `c.strcmp`): faults of the translator, sent to
Opus.

## Corrected by DECIMAL-IS-A-SYSTEM-TYPE-20261223.md (23 Dec, after the probes)

Section 1 said «in C the cell is the library's 16-byte type», and probe (c) asked for a place of a C type by value.
Both are replaced: **`decimal` is a system TYPE of the kernel with a cell the kernel prints itself (16 bytes,
alignment 8, opaque); the library's methods return `decimal` and hand the address of a place to the backend.** It is
not the descriptor the kernel calls `decimal` today, which is the form of a written number. Section 3's tables are
data read by the translator from the graph; their written form is decided once, with `sys.operators`.

## The written form of a row, exceptional values, and the library's C sources (23 Dec, late; on mac-numbers' three questions; nothing run)

**1. The row (D, from the book :590, :2123-2140, our GENERIC_OPERATIONS 3.1 and the kernel's own conversion table).**
- An implementation for a TYPE is a `case` branch headed by that TYPE, in the book's own form (the `math` example):
  the branch holds the method with its inputs and its `return:`. For `+` of two decimals the branch is headed
  `decimal`, takes `decimal: left right`, says `return: decimal`; for a comparison it says `return: int`.
- **The TYPE of the result is the chosen branch's `return:`.** No column of a table says it.
- The record of `sys.operators` has the book's two fields and no more: `operation :@`, the address of the Structure
  that holds the branches, and `template :lmx`, the form (0/1, 1/0, 1/1). The TYPEs are not columns of the row: the
  branches are the table of TYPEs, and it is ordinary LMX.
- For a sign the kernel has, the row is the row its table of signs has already (mac-opus's OPERATION-QUESTION: «No
  new table»): it gains the address of the Structure with the branches.
- Rows are authored as the conversion table's are today (`conversion_table.lm2`): by the table's own `add`, from
  spellings resolved once when the arena's system TYPEs exist. One form for the three tables.
- **The kernel's rows for `decimal` are there always.** `decimal` is a system TYPE; a program imports nothing to
  write `a + b`.
**2. Division by zero and overflow of `decimal`:** as `double`: the special values the library gives, nothing
checked in native L2 (mac-numbers' proposal, taken). The book :547: «The selected operation's numeric contract
determines … exceptional values». The interpreter calls the same library, so the three paths agree.
**3. The C sources of the library** are named by the library's own module, beside its door; the build takes them
into a product when the product's unit reaches a method of that module. A program's recipe names nothing. Until
the writer of a unit does that, a test goes on naming them in its `sources`. What they add to a product in bytes
and in TinyCC's time is measured before every product is made to carry them.

**The form fixed by an example (mac-numbers, 23 Dec; read by me against the book :2130-2148, not run):**
`Add: case: decimal: left :decimal / right :decimal / return: decimal / add: return:
Decimal\left_right_to_decimal\add(left right)`, and `Less` the same with `return: int`
(`dev/k3-work/mac-numbers/lmx-dev/libraries/numbers/tests/operator_branches.lm2`). It is the book's `math` example
line for line. Three points that go with it: the method has the same name in every branch of one Structure (the
call is `Add\(choose(T))\add(left right)`); a sign with two forms has two Structures, one a row; the row holds the
address of the Structure, so its name need not be visible to a program. The run owed: the book's own call with
`choose`, by the translator and by the interpreter, before the rows exist.

**The seam holds in the native path (mac-numbers' run, 23 Dec, main's tool cd3ae8d89; not mine):**
`Add\(choose(type(a)))\add(a b)` and `Less\(choose(type(a)))\less(a b)` on two decimals: translated, built, exit 0
(`0.10 + 0.20` is `0.30`; `0.10 < 0.20` is 1); the direct `Add\case\decimal\add` too.
**Not run through the interpreter** (by his reading of `interpreter.lm2:456`: «a place of this TYPE is not
interpreted yet», and it runs no function of a C header). D: that needs no design of its own. The library's methods
are compiled methods of the kernel, and the book (15.5.1) has «the interpreter executes the graph and calls the
native implementation of a method where one exists». So the interpreter needs two things it is getting anyway: a
place of a TYPE whose size its description gives (16 bytes for `decimal`), and the call of a native method through
the rows of the native table.

**Who has what (Opus, 23 Dec, late):** the one question of an operation (OPERATION-QUESTION.md, steps 1, 2 and 6) is
mac-numbers', not coder's, so «coder's slice 1» above reads «mac-numbers' steps». coder has the mail's names, the
nested Structure, and how a library names its C files. `decimal` through the interpreter is a case of the two
slices in hand (sizes in the TYPE's description, mac-sonnet; the native call, mac and fifth): mac-numbers writes
the row, red with its reason until both are in. mac has the shape «a `decimal` by value» from me.

## How the C of a library reaches a product (23 Dec, late; on coder's question; turned by Opus's build)

**First: one unit, by `include:`.** The module includes one C file of the library, and that file brings the
library's C in; no step is added to the build. SLJIT is taken so. For `decimal` it goes after all (Opus, built and
run by our TinyCC, `0.10 + 0.20` is `0.30`; not mine): `decContext.c` and `decQuad.c` stand in one unit with one
small C file beside them, which lifts the guard `DECNUMBERLOC` between the two and renames the one struct typedef,
`bcdnum`, for the second. So the module writes one `include:`, and a program's recipe and a test name nothing.
coder has it.

**Where a library cannot be one unit: the recipe of its folder (D). Not built until there is such a library.**
No new form and no word in the language. The recipe is «the input file of the build tool», and its `targets` rows
already say, for each platform branch, what a C compiler needs beside the product's C: `switches`, `libraries`,
`sources` (`lmx-dev/kernel-3/recipe.lm2`; `tools/lmx_dev/target_row.sh` reads `<row>.sources=`). So:
- a folder of sources may hold a recipe of its own, with `targets` rows only, its rows naming the C files from the
  folder of the libraries;
- its rows are joined to the product's rows when the product holds a method of a module of that folder: row by
  row by the branch's name, a library's `default` where it has no row for the branch; `sources`, `switches` and
  `libraries` appended, each once;
- the module's text is unchanged.
Not taken: a Structure with a special name inside the module that the translator would look for (a name searched
by the tool is a rule for one case), and a new word beside `include:`.

My answer 3 above («the library's own module names them, beside its door») is met by the first way: the door is
the one `include:`.

## How the library's module comes into the graph that is translated (23 Dec, late; on mac-numbers' question; D)

The state (Opus): the kernel brings the rows, which name the methods by path; decNumber stays out of the kernel
and the seed; the module stays in `lmx-dev/libraries/numbers` and writes its one `include:` inside `Decimal:`,
written only where a method of it is reached (mac-numbers' da578049a).
**The build's recipe names the library's folder as a component; the tool never looks for it beside the kernel.**
- The book, 15.3.1: «A provider, codec, or lowering rule comes from an expressed reference, configuration, or
  supplied Table … Directory scanning, process-wide search, and automatic publication of queried names are not
  part of linking.» The recipe is the build's configuration, and `components:` is what the system of a product is
  made of.
- «A program's recipe names nothing» was said of C files and of what a program's author writes, and stands: the
  place that writes recipes (`prepare_case.sh`, the service, `sys.compile`'s recipe) adds the kernel's libraries to
  the components, once, in one place.
- Nothing of the library reaches a product that uses no sign of `decimal`: the unit holds what the program reaches.
- Where the folder is not among the components and a row's path finds no method: refused with its true cause, «the
  library of this method is not among the components of the build», not «a form is not written yet».
- The library stands in the system's root, not in the program's (KERNEL-NAMES-AND-PROGRAM-NAMES): a program writes
  `a + b`, or `Decimal.…` with a dot.
Owed: what reading the folder adds to a build that uses none of it, as a number.

**The number (mac-numbers' run on the Mac, two programs that use nothing of the library: `conversions`,
`types_arenas`; not mine):** with the folder added as a component the C is NOT byte for byte: the stamp of the
text in its line 2 differs, and two numbers of records of the program's graph (692 → 699); the same size, and
nothing of the library in it. The text of the graph beside the product (`lmx.lmx`) grows by 5 799 bytes (0.16 %):
it carries every component's text. No `lmx.build` is written. The tool's time is the same within noise. The
library's own checks: exit 0.
Read (D): the two differences are what one more component must give: seven more records in the system's root
before the program's, and another text to stamp. The cost is the text alone, and small beside the kernel's own
text, which every product carries the same way. Taken.

## The short recipe with components besides the tool's own (23 Dec, late; on mac-numbers' question; D; nothing run)

Today a recipe with `components:` builds a system from sources, and one without is a program for the tool's own
system (`tool.lm2:659-683`). The library needs «the tool's own, and these besides».
**Taken: `components:` beside `program:` (mac-numbers' form), said so that the word keeps ONE meaning:**
- `components:` are the folders the tool reads into the SYSTEM's root. Always.
- A recipe that has `program:` (or names no component at all, as today) is a program for the tool's own system:
  the system's root holds the tool's own already, and the named components are read into it besides. A recipe
  without `program:` builds a system from nothing, and its components are all of it. So the fact «the base is the
  tool's own» is said by a word that exists and means it: this is a program.
- **No refusal of the word `kernel`:** a folder's name is no word of the recipe (in `src/` the kernel is thirteen
  folders). A folder that brings Structures the system has already is refused by the ordinary rule, in its
  ordinary words.
- The added components are read BEFORE the program, and the count that tells the system's cells from the program's
  (`before`, the first line of the C) includes them: the splice, the `running` check and the names all lean on
  that one boundary.
- The same form serves a test that is kernel code built as a component (KERNEL-NAMES-AND-PROGRAM-NAMES).
The places that write recipes write the line once each, from one list.

## Corrected: the form is a line of its own, `packages:` (23 Dec, late; mac-numbers' fact, Opus's objection)

The section above is WRONG in its test and is withdrawn. I wrote «a recipe that has `program:` is a program for the
tool's own system». The fact (mac-numbers, Opus): since j154 the LONG way writes `components: kernel` AND
`program: test` (`tools/lmx_dev/prepare_case.sh:56-57` and three more scripts): there `program:` marks where the
system ends in a build from nothing. I had read a stale copy of the script. Three things must be sayable: a system
from nothing with a program; the tool's own system with a program; the tool's own system and more, with a program.
**Taken (mac-numbers' form): `components:` and `program:` mean what they mean today, and one line is added.**
- The line names folders that are read into the SYSTEM's root before the program, **in both ways**: in the long
  way after the `components`, in the short way onto the tool's own graph. They are counted on the system's side of
  the boundary. They are looked for in the folder of the components. A folder that is not there, or a name that
  stands twice, is refused in the ordinary words.
- Its word: **`packages:`** (D). The grammar calls exactly this a kernel package (:1087), and `libraries:` is taken
  already, inside the rows of `targets`, for the C libraries of the linker.
- Not taken: telling the tool's own system from a system from nothing by what the named folders happen to bring
  (the module that holds `Stub`). It is a rule that hangs on one name, and it would have to be answered before the
  text is read into a root. The recipe says it instead (15.3.1: «an expressed reference, configuration»).
What I said of a kernel test built as a component «by the same form» was said too quickly: a test is one file whose
own code is the entry, not a folder. That stays open with Opus and coder.

**`packages: numbers` is written and run (mac-numbers, d7bb92a3d; not mine):** by both ways a program reaches the
library and adds two decimals; a loop inside a method of the package gets no `running` check; the recipes of today
give their C byte for byte. A program that calls `Decimal\left_right_to_decimal\add(a b)` bare is taken and runs:
that is today's state of the names (a program still finds the system's root bare) and is right until slice 4 of
KERNEL-NAMES-AND-PROGRAM-NAMES; then such a call is written with a dot.

## `real` where no precision is stated (24 Dec; my answer to the author's question through Opus; D)

The book: the precision of a `real` is its context's, and «Context is explicitly reachable data or fixed profile
configuration … A deterministic profile excludes unspecified platform settings» (6.5, :832); :154 calls it a
«profile-precision number». So a place that states none takes the profile's fixed setting. No sentence gives the
number. **Mine:** 113 bits, rounding to nearest, as ONE value of the profile's setting, written as data in one
place and not as a rule of the language: not less than any machine floating type (so a `double` or `long double`
converts exactly), and level with the 34 digits of `decimal`. `real` is binary: `decimal` has a context of its own
in the same sentence. It waits for the author's word.

## A sign before a decimal numeral (24 Dec; mac-opus's question, to me first by the author's order; D where marked; nothing run)

mac-opus's fact (kernel c3282ae20, its run): `x :decimal 1.50` is kept as 1.50; `x :decimal -1.50` as -1.5, `+1.50`
as 1.5, compiled and interpreted alike; `0 - 1.50` gives -1.5 too, where decNumber itself gives -1.50, because two
exact constants are computed before the library sees them.
**Is `-1.50` one written number or an operation? An operation, by the grammar.** 1.3 (html/LMX_grammar.en.md:197,
:207): «Numeric literals use the ANSI C/C99 model»; «Within a number the parser collects word characters and dots.
Immediately after `e`, `E`, `p` or `P` it also takes an exponent sign»: the only sign inside a number is the
exponent's. :417: «a unary minus adjoins its operand». :1052: `values[-1:1:0]` is the atoms `-`, `1`, …
**What that operation gives: what the library gives, also when the builder computes it.** The book
(html/LMX_semantics.en.md:181): «The builder computes an expression with the same grouper and the same operation
rules as the interpreter. Its result is the one that the same expression gives after translation … no separate
choice of a representation is made for it». The author, 17 December
(LMX_blog/2026-12-17-author-numbers-table-overflow.md:38): «выражение при подготовке графа вычисляется тем же
группировщиком что и при интерпретации, как аналогичное скомпилированное в Си выражение»; 23 December
(LMX_blog/2026-12-23-operator-implementation-by-type.md:8): «В языке есть типы которых нет в Си -- real, decimal и
тп. И мы используем библиотечные методы для операций с ними».
**So (D):** bringing the result to its shortest form is a choice of a representation that the fold makes on its own,
and it is the fault. `-1.50`, `+1.50` and `0 - 1.50` on decimals are computed by the library's own minus, plus and
subtraction, at construction as at run, and give what it gives (-1.50, 1.50, -1.50: a fact of decNumber, not a
sentence of the book). The check that shows it: `a :decimal 1.50` then `-a` at run, against the constant `-1.50`:
the two must be the same number with the same exponent. No sentence of the book speaks of the zeros of a `decimal`
by itself; :832 has «A `decimal` context additionally specifies exponent limits and quantization», so the exponent
is part of what a decimal is.

## The value of a `real`: a fixed cell, not an Array (24 Dec, evening; mac-numbers' question, dev/k3-work/mac-numbers/real/PAGE.md, b6b7c4a4f; D; nothing run)

**Section 1 is corrected.** It put `real` beside `bigint` («Their length is not fixed, so a value is an ordinary
Array»). That holds for `bigint` alone, whose length is the value's. The length of a `real` is fixed by its
precision, and precision is the context's, not the value's (the book :836: «A `real` context can state precision …
Context is explicitly reachable data or fixed profile configuration»). So:
- **A `real` is a primitive of a fixed cell: 16 bytes, IEEE binary128,** whose 113 bits of mantissa are the profile's
  setting; it takes `decimal`'s road whole (a system TYPE of the kernel with a cell the kernel prints itself,
  alignment 8, opaque; the library's methods handed the address of a place); by value in calls, results and letters;
  nothing for the collector. LibBF computes it (`bf_set_exp_bits(15)`, subnormals).
- **One condition:** 113 bits, the 15 bits of exponent and the 16 bytes are ONE setting of the profile, data in one
  place; the cell's size is read from that row. The number is mine (the author has seen it, not confirmed it). A
  context that states another precision, when the language has a form for it, is another row with its own cell
  (:830), or an Array where a precision is known only at run: decided that day.
- mac-numbers' rows of conversions and common TYPE stand as written; no row with `decimal` until the author says.
- **Opus's argument for the Array** («a cell fixed at 113 bits would need a second representation on the day a
  context states another precision»), answered: another precision is another row with its own fixed cell; the 16-byte
  one is untouched. Only a precision known at run alone would want an Array.
- **`real` with `decimal`** (a consequence of the author's answer of 23 December on `decimal` with `double`): no
  common TYPE; the rows of CONVERSION both ways exist, each rounded by the receiving TYPE (to nearest into 113 bits;
  half even into 34 digits). mac-numbers' page had «no row» for the conversion; to be changed.
- NaN is asked before `bf_cmp`: a comparison with a C counterpart keeps C's meaning (6.1).
- The author is told of the 16-byte cell in one line; the 113 was put to him once and is not asked again.

## Who makes the 16 bytes of a `real` from a numeral: the package (24 Dec, late; Opus's question for mac-numbers; D; nothing run)

(K) the kernel itself, some 350 lines of exact arithmetic on limbs in numbers.lm2; (L) the package's reading method
(60 lines of C over LibBF, 3163 numerals proved on three systems), the kernel holding what is written.
**(L).** The author, 23 December: «мы используем библиотечные методы для операций с ними»; the book on the builder:
«Wherever kernel operators suffice, the builder records finished primitives … When a method must run, the graph
retains a description of the computation»; 24 December: «Граф лежит как написан»; the imprint is «минимально
необходимая». `decimal` stands on the other side of the same line: its digits go into the cell with no library.
**No second kind of value** (Opus's objection to a record «real with a text»): `x :real 0.1` is a declaration that
stands as written, as `j :int f()` and the pointer declarations of today; its value is made in the frame when first
needed (7.6.2) by the wrapper's one reading method; a record with the cell stands in the graph only after an
explicit store or as a value computed at run. A numeral in an expression stays its spelling till a real receives
it. Compiled code may keep a numeral's cell once made. Text out of a cell is the package's. A program that names
`real` without the package gets the ordinary refusal of a name not found. A general reader with the format as data
(53/11, 64/15, 113/15) only as a replacement of the `double` reader, if a measure asks.

## `cast:` and the TYPEs C does not have (27 December; asked by mac-numbers; D, mine; nothing run)

His facts are of the released 225: `(cast: (int) x)` of a `bigint`, `decimal` or `real` casts the ADDRESS of the
value in compiled code (a silent wrong number, or C that does not compile), and the interpreter answers 0. He
mends it with a refusal on both roads (`castbig/apply.py`). Read: `docs/spec/L2_spec_en.md:942`;
`html/LMX_semantics.en.md` :195, :227, :247, :879; this page; my note on the low bits (21 December).

**`cast:` does not convert them, and stays what it is.** L2 specification :942: «`cast: (T) value` is a machine
cast, not a checked L3 conversion or proof of range, alignment, or lifetime». `bigint`, `decimal` and `real` are
«types that C does not have» (:879), so there is no machine cast of them. The refusal on both roads is right.
- **It is keyed on the TYPE, not on the table.** The refusal says «no row of the conversion table». On the day
  the library authors the row `decimal → int`, a cast that asks the table passes again and casts the address
  again. The condition is «not a machine TYPE», and the words say so and name the way: a place of the receiving
  TYPE.

**The conversion itself is the table's, at a receiving place.** :247: «To convert a primitive, a method uses a
permitted route from its actor's conversion table. Without such a route, the conversion is rejected»; the author,
26 December: the table is the actor's and may change. A declaration, an assignment, an argument or a result of the
receiving TYPE asks the route; the library authors the rows with their converters. His three proposals are the
contract of those rows:
1. Into an integer TYPE.
   - `decimal`, `real`: a row exists only as an explicit rule of the numeric profile (:227: «Converting
     `1.5 → i32`, or accepting an in-range loss of precision, requires an explicit numeric-profile rule»). Its
     rounding is toward zero, as C99 6.3.1.4 does for floating. A value that does not fit, or is no number, is
     refused by the converter with words («A converter that the program supplies can check the range and
     refuse»); never a wrapped value. Accepted as he wrote it.
   - `bigint`: NOT refused when it does not fit. :227: «The built-in conversion between integer types keeps the low
     bits of the value and does not fail, as on the JVM»; `bigint` is an integer TYPE (:195), and the JVM's own big
     integer gives its low-order bits. So the row keeps the low bits. A program that wants the range checked
     supplies its converter, by the same sentence.
2. Into `double` and `float`: rounded by the receiving TYPE, to nearest with ties to even, as this page says of
   `real` and `decimal`. Beyond the range it is the TYPE's own infinity, which IEEE gives and which is a value of
   the TYPE; it is not a failure. A value that is no number stays one where the TYPE has it.
3. From an integer to `bigint`: exact. To `decimal`: exact while it fits 34 digits, else rounded by the receiving
   TYPE (half even), as above. From `double`: by the table's row at a place, as every other; nothing is by `cast:`.

The common TYPE of a pair is another table and is not touched: `decimal` with `double` has no row there, and the
program writes the conversion — by a place of the TYPE it chooses.

## A written number in a branch of a conditional (27 December; Opus, for 228; D, mine; nothing run)

`value :decimal flag ? 1.5 : n`, `n` an `int`. Opus's rule: each branch is a value that fills the place, not an
operand of the other, so a branch that is a written number is read by the TYPE of the place, as `value :decimal
1.5` is.
**Nothing in the book speaks against it, and two sentences speak for it.** Semantics :215: «When a direct
initializer has a known destination type, the builder reads the original spelling under the admission rules and
creates the destination's value record». The contract, `docs/spec/TERNARY_AND_SLICES.en.md:12`: «The result is the
selected arm's whole ordinary value … The receiving requirement admits the actual result normally; differing arm
types do not silently become int or double». It differs from `value :decimal 1.5 + n`, where `1.5` is an operand
of `+` and takes its TYPE beside the `int`.
**The second half of his rule is mended.** He went on: «then the two TYPEs by the table of pairs; no row, refused».
The table of pairs gives the common TYPE of two OPERANDS (:640); the branches are not operands of each other, by
his own first half. Each branch is admitted by the place, through the CONVERSION table, exactly as it would be
alone: `value :decimal n` decides the branch `n` of the first program, `value :real n` of the second. A
conditional must not be refused where the same value written alone is admitted.
The table of pairs comes in only where no position states a TYPE for the conditional (it stands as an operand
beside an untyped one, or fills an automatic `T`): then the two branches must give one TYPE, by a row of that
table, and without a row it is refused by words. That is the contract's «do not silently become int or double».
