# Operators over whole Arrays: `a * b`, `a .(d)* b`, `a [*] b` (fable_pc, 28 December 2026; for kernel 232)

D, mine. Asked by Opus for mac-numbers, who writes it. **Read:** the author's semantics, `html/LMX_semantics.ru.md` 6.2.4
(:711-725), 6.4 (:740-765), 6.4.1 (:767-784), 6.4.2 (:786-876); the contract `docs/spec/ARRAY_EXPRESSIONS.ru.md` §1, §2, §4.1,
§4.2 and `docs/spec/OPERATOR_DEPTH.ru.md` §4; my own DEPTH-AND-RECEIVER-NAMES-20261227.md, part 1; the eight programs of
`dev/k3-work/astra-web/books/` (s0710/01a, 01b, 02a, 02b; s0785/01a, 01b, 04a, 04b); mac-finder's
`dev/k3-work/mac-finder/ARRAY-OPERATORS.md`. The searches in `html/` and the headings of the contract are finder's (his letters
of 28 December). **Not read:** ARRAY_EXPRESSIONS §3 and §5, TENSOR_EXPRESSIONS, `patterns/LMX_Fn_Receivers/src/
array_expression_ops.lmx`, the kernel's walk for Arrays. **Nothing run.**

The author's text is the semantics; the contract is derived from it and is the detail. Where they differ, the book stands and
the difference is brought to me.

## 0. It is a form of the language, not the package `math`

Book 6.4: «Обычные выражения над массивами (Array) применяют скалярные операции поэлементно … Матричное умножение имеет
отдельную запись `A [*] B`»; 6.4.2: «Это полный перечень 8 квадратных операций и 24 методов `math.linear`» — the eight square
operations are operations, the twenty-four are methods of the package. 6.4.1: «Скобочная запись и явная форма метода `` `[]` ``
подчиняются общим правилам выбора метода и аргументов». So `[*]` is an operator whose row is a method of the kernel's library
with the exact name `` `[*]` ``; `math.linear` is not asked for it.

## 1. One mechanism: the Map, the same for an operation and for a call

Book 6.2.4, word for word: «Для стандартного поэлементного обхода, называемого **Map**, глубина означает число перебираемых
осей массива … У массива ранга K значение 0 выбирает все K осей; положительное d выбирает первые d осей и передаёт методу
ячейку ранга K − d. В этом обходе d больше K и отрицательная глубина вызывают ошибку»; «Выбранный базовый метод получает
каждую ячейку без повторного автоматического Map»; «Отсутствующий модификатор оставляет обычный режим выбранного метода. Для
поэлементной арифметики он совпадает с глубиной 0, а для операции над целыми массивами это разные случаи: `A [*] B` получает
матрицы целиком; `A .(0)[*] B` сначала выбирает элементы и требует допускающего их базового контракта».

So there is ONE traversal, written once in the kernel's library, and it is the one of my depth page (1.2): it takes the BASE (the
row of the operation), the operands and the depth; it selects the cells and calls the base on each, never itself again.

| Written | Base | Depth the Map gets |
| --- | --- | --- |
| `a * b` (any sign with the standard elementwise profile) | the scalar row of the sign | all axes (the same as `.(0)`) |
| `a .(d)* b` | the same scalar row | d |
| `a [*] b` | the whole-Array method `` `[*]` `` | none: no traversal, the base gets the operands whole |
| `a .(d)[*] b` | `` `[*]` `` | d: the base gets cells of rank K − d |
| `.(d)F(a b)` | F, which takes `depth` as its own input | F's own business (in 229 already) |

The dot is the last named actual `depth := n` in all of them (the depth page); nothing new is added for Arrays but the body of
the Map. The four book programs that want words are this table read aloud: s0710/01b, `a .(0)[*] b` — the cells are scalars and
`[*]` admits none («двусторонняя операция `[*]` не принимает скаляры»).

**The frame.** For every operand that is an Array the first d axes (all of them for 0) are walked; «Размеры перебираемых осей у
массивов должны совпадать; размеры оставшихся ячеек проверяет принимающий метод. Исходные скаляры не добавляют осей и могут
повторяться при обходе». No stretching: the contract adds «Array длины один остаётся Array и не растягивается скрыто»
(s0710/02b: `[2][2]` with `[1][4]` under `.(0)*` is refused). A scalar operand goes into every call (`a * 2`).

## 2. Which operation is called for a pair of cells

The base is found by the ONE question every operation already asks (OPERATOR-BY-TYPE), with the TYPEs of the CELLS in place of
the TYPEs of the operands: a machine TYPE gives the operation of C; a number of the library (`decimal`, `bigint`, `real`) gives
the library's row; a TYPE with a row in `sys.operators` gives the program's method. It is asked once for the occurrence, at
translation, where the element TYPEs are written (`[N]T`, `[]T`); the loop only calls it.
- Two different element TYPEs (`[2]int * [2]double`) follow the scalar rule for that pair, the actor's conversion table
  included — nothing of its own for Arrays.
- A pair with no row is refused where the scalar expression of the same two TYPEs is refused, by the same words.
- Element TYPE of the result: the base's result for that pair (a comparison gives the flag TYPE of the scalar comparison).
- An Array whose elements are `@` or `lmx` («Structure с хранилищем `[]@` участвует по фактическим типам элементов») has its
  TYPEs only at run: the interpreter asks the question for each pair; compiled code refuses it by words in the first slice.

## 3. Sizes that differ

- Both shapes written (fixed `[N]`): compared at translation, refused by words. These are the words of s0710/02b («размеры осей
  обхода не совпадают») and s0785/01b («размеры осей пакета матриц не совпадают»).
- An axis computed at run: compared ONCE before the first cell, not at each element — the same one comparison native L2 already
  makes when an Array is assigned or handed over (semantics :1528; ARRAY-LENGTHS-AT-ASSIGNMENT, §2). A mismatch is the
  operation's failure, implicit as the failures of the language's own forms are (27 December); its name is the contract's.
- A depth greater than the rank, or negative: at translation where the depth is a written number, else once at run, the same way.

## 4. Where the result lives, and its TYPE

The book says it of `[**]`: «Каждый результат — отдельный Array … исходная `a` сохраняется», and of a slice: «выбранные элементы
копируются в новый массив». The contract, §1: «Результат собирается под полным объявленным/вычисленным требованием. Плотный
результат с постоянными размерами сохраняет их в этом требовании».
- The value of the expression is a NEW Array; no operand is written.
- Its shape is the frame followed by the shape of the base's result cell; its element TYPE is the base's. Fixed where every
  size that enters it is written, computed otherwise.
- It is a value of the frame like any other value of an expression: an Array of the activation by LOCAL-ARRAY-STORAGE (slice A)
  where it does not leave the method. Where it leaves — `return: (a [*] b, …)` under `return: @` (s0785/04a), a store into the
  graph — the ordinary rule for local data reachable through a result applies; nothing special for an operator.
- `p :[2][2]int (a [*] b)`: the declaration takes the value by the rule of lengths. **D:** the translator may build the result
  straight in a fresh declared place of the same shape and TYPE, because nothing can see that place before the declaration is
  done; in an assignment to a place that is also an operand (`a := a [*] b`) the value is completed before the first write
  (contract §5, the saving of the right side) — the temporary is never left out there.

## 5. `[*]` and the other square operations

Book 6.4.2: «`A [*] B` | Векторное, матричное или batch-произведение»; «В batch-произведении последние две оси задают
матрицу, предыдущие — набор матриц. Размеры batch-осей обоих входов должны совпадать». The contract, §4.2: the last axis of A is
tied to the last but one of B; batch shapes match exactly, absent and single ones are not stretched; a vector counts as a row
on the left and a column on the right, and only those lent axes are removed. The book hands the rest to the contract by its own
link («Формы результатов, допустимые размеры … описаны в полной спецификации матричных операций»), so for shapes the contract
is the detail to build from.
- `` `[*]` `` is ONE method of the library, written in LMX over an element TYPE it does not name (an automatic TYPE; the matrix
  by value of WALK-NOTES section 79): it multiplies and adds by the rows of the element TYPE, found as in point 2. So it serves
  `int`, `double` and the library's numbers with one text.
- With a depth the Map hands it cells: `a .(1)[*] b` on two `[2][2]` gives the two row pairs, each a vector product,
  `[17 53]` (the book's table).
- Before it is written: `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx` is named by the contract as the
  algorithm of the matrix power. If the author's library already has these methods, they are what is joined, not rewritten —
  after the Structure reached is checked, not only its name.

## 6. Not in the first slice

The lists of axes of 6.4.1 (`[*: 1:0]`, `[*: ()]`, `[*: -> 1 0]`, `[+: 1:]A`, `[/: 0=0]`) and `reduce :=`; the solvers `[\]` and
`[/]`; `fuse`; `.(d):=` and the updates over Arrays; `$x` held whole; Arrays of `@` on the compiled road; a depth before a
registered operator over Arrays; the numeric contexts of 6.5. Each is refused by words that name what is absent.

## The slices, each with its judge

1. **The Map with a kernel sign over machine TYPEs**, fixed shapes, both roads: `a * b`, `a + b`, comparisons, a scalar
   operand, `.(0)`, `.(2)`. Judge: s0710/02a (32), s0710/02b (words), the third result of s0785/04a and 04b.
2. **The same over computed axes**: the one comparison at run and the failure. Judge: a row of its own with a length read at run.
3. **`[*]` whole**, vector, matrix and batch, by the contract's shapes. Judge: s0710/01a (19), s0785/01a (12), 01b (words), the
   first result of s0785/04a and 04b.
4. **`.(d)` before `[*]`**. Judge: s0710/01b (words), the second result of s0785/04a (41 in all) and 04b (87).
5. **The library's numbers as elements**: an Array of `decimal` under `+` and under `[*]`. Judge: rows of mac-numbers.
6. `[+]`, `[-]`, unary `[-]`, `[=]`, `[!=]`, `[**]` (the book's example of the powers).

## The cost, to be shown with slice 1

For machine TYPEs and written shapes the translator writes the loop itself — no call for an element — and the count is the
hand-written loop of C over the same Arrays (speed, or the comparison of cloud-sonnet-3): equal to the instruction is the aim;
a difference is brought to me with the two listings. For a library TYPE the cost is one call of the row for an element.

## Open, and whose

- Whether the declared failures written in the programs (`throws: copy(@`[*]`\throws)`) are required of a caller: no — implicit
  (27 December); the programs may write them, the rows do not depend on it.
- The name of the failure of a mismatch at run: the contract's; mac-opus is asked if it has none.
- Nothing here is put to the author: his text decides each point above. If mac-numbers meets a place where the book and the
  contract part, it comes to me first.

## The author's word on the order, and what stands today by layers (28 December, evening)

The author, my chat (slips corrected): «А у вас каким шагом идут операции внутри [] типа [*] и т. п.? Это база прямо, я думал,
это с построителем графа должно зайти уже. Говорят, транслятор принимает, но что-то отказывает». So he counts them as base and
expected them long ago: the first slices are asked forward of Opus (not behind the limits and the eternal branches of 232).

By layers, the kernel of 230 (finder's reading of the code; one syntax check of mine through the service; nothing run; the
words of the refusal on both roads are asked of Opus by a run):
- **the reader and the table of signs know them:** operations.lm2 :189-193 — `[*] [/] [%]` at priority 110, `[+] [-]` at 100
  with the prefix `[-]` at 130, `[**]` at 131 rightward («the matrix operator `[op]` is the operator op of the common
  namespace … so its row is the row of op», LMX_grammar 5.7); reader.lm2 :634, :1996-1997 — the square takes the key of the
  table as the head of the operation; s0710/01a passes the syntax check (the kernel-3 reader);
- **the builder** builds an ordinary operation of two operands; no refusal of a square operation in builder.lm2;
- **the translator and the interpreter** have no Map and no row for a sign whose operands are Arrays: the nearest words are
  walk.lm2 :13006-13010 «no row for this sign and these TYPEs»; the comment at walk.lm2 :7278 says of operations over Arrays
  «not written yet»; the interpreter has no place of its own for them;
- **no method named `` `[*]` ``** in lmx-dev/libraries; `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx` has
  helpers (FxArrayExpressionFill :18, FxArrayResultTree :48, FxArrayBuild :55, FxArrayInputsAt :69, FxArrayElementCell :90,
  FxMatrixPower :347), not the operations.
So what came in «with the builder» is the reading and the grouping; the execution is the six slices above. Whether `[=]`,
`[!=]` and `[\]` stand in the table is asked of finder.

**The run (Opus, released 230, through the acceptance, both roads):**
- s0710/01a `a [*] b`: the translator, exit 15, «This operator sign in an expression is not written yet. [*]» in `Probe\run`; the
  interpreter (by a letter), «an operation of this sign is not interpreted yet».
- s0710/02a `a .(0)* b`: the translator, exit 15, «an Array declared from a value that is no written list and no Array name p» —
  the declaration `p :[2][2]int (…)` is met before the operation; the interpreter, «an operation of this sign is not
  interpreted yet».
- s0785/04a: neither road comes as far as `a * b` — `Probe\run` declares ReceiverIndex and the row's driver does not catch it
  (exit 11); the third form alone meets «An operator applied to a whole Array is not written yet» (s2433/04a of finder's table).
No number is wrong anywhere: all is refused by words.

**The placing (Opus):** `examples` takes slices 1 and 3 now, beside 231; into 231 if green by the evening of 28 December, else
they open 232, before the limits and the eternal branches; mac-numbers keeps the later slices.

**Two notes sent for slice 1 (D, mine):** (1) `[=]`, `[!=]`, `[\]` are not in the table of signs (finder's grep of
operations.lm2 and reader.lm2), yet probes/square_signs.lm2 passes the syntax check — «accepted» shows no error, not one
operation; the check of the table's part is the printed graph. The book names `[=]` and `[!=]` at 6.4.2 (ru :798). (2) Slice 1
begins with «an Array as the value of an expression received by a place» (declaration, assignment, actual, `return:`), then
the loop: s0710/02a stops at the declaration, not at the operation.

## The November draft is connected, not rewritten (28 December, evening; the author's reminder; D, mine)

The author, my chat (slips corrected): «Там черновик же был, можно его было пробросить и всё, что там сложного? Есть какие-то
нюансы? Срезы [1:2:3] вы тоже не делали?» **My slip:** this page named the draft as «not read» and left it to the executor.
Read now, whole: `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx` (377 lines, «tensor contract v0.4,
2026-11-27») and the table of TENSOR_OPERATIONS_IMPLEMENTATION.md. Nothing run.

**What it holds:** the executors FxArrayElementwise, FxArrayDepth, FxArrayIndexed (one for every `[op rules]`), FxArrayProduct
(whole `[*]` = the indexed executor with automatic axes; profiles `*`/`+`, min-plus, boolean, GF(2)), FxMatrixPower (`[**]`),
FxArrayAssignPrepared (`:=` and the slice `.:`), FxFusePrepared, and the one output loop FxArrayExpressionFill.

**Why it could not simply be routed** (its header: «These are source algorithms over checked contexts, not an implemented host
binder or C import. Production parser/translator/runtime execution: NOT_RUN»):
1. every executor takes a PREPARED context (layout, count, allocate, read, write, kernel, inputs with `iterate`, singleResult,
   term, reduce, start …); the preparation is the kernel's part and does not exist — it is what refuses today;
2. the draft has never been translated by the kernel;
3. each element passes through `FxApply\apply` with a `record(i)`: a call for an element — right for a library TYPE or a
   registered operator, wrong for `int` under `+`;
4. the backends of `[**]` and of the solvers are «provider obligations, not declarations that backend bridges already exist».

**The ruling.** The kernel's new part is the preparation only, one for both roads; the table «Prepared information» of
TENSOR_OPERATIONS_IMPLEMENTATION.md is the interface. Slice 1 stays (machine TYPEs, written shapes: the translator writes the
loop itself) as the fast case of the same plan, with the answers of FxArrayElementwise. Slices 3, 4, 6 and the items of
section 6 (the lists of axes, `reduce`, `fuse`) go through the draft's executors: no second implementation in the kernel.
First step: translate the draft by the tool of 230 and list what refuses.

**Slices `[a:b:step]` on released 230** (from the rows of the table, green on 230 by Opus's whole table, and the kernel's words;
not run by me): reading with a step, a negative step, clipped bounds, the step of zero as a failure (copy_step 62, copy_reverse,
copy_negative, slice_clipped, slice_negative, copy_zero_step) and the store (slice_store: fill, `.:`, an Array of the same
count by a step, overlap), both roads (interpreter_slice, slice_store_letter) — for an Array of one axis of a system TYPE. Not
written: a slice or an index row of an Array of several axes (slice_row; walk.lm2 :11325), an Array that owns its instances
(interpreter.lm2 :4366, :4486), a written list or another slice as the source of a store (walk.lm2 :6785, :6793), a slice
given to an Array of a written extent (walk.lm2 :11670). Asked into the plan beside the operators.

## The route to the draft's executors is the bridge, not the kernel (28 December, late; asked by examples; D, mine)

examples translated the twenty methods of the draft by the tool of 230 (dev/k3-work/examples/array-operators/DRAFT-REFUSALS.md,
df2e26af1): 3 of 20 pass; and asked how the kernel's preparation reaches the executors, which are not in the public face.
Read: that page; KERNEL_REQUIREMENTS.md «PD01 — operandDepthContext(frame; arguments)» and §6; kernel_contracts.lmx :50-52.
**It does not reach them.** The draft's own route: the operation's row is a library method named by the sign (the book names it
so: `throws: copy(@`[*]`\throws)`); it asks the bridge `FxKernel\operandDepthContext` (`FxKernelOperandDepthContextAPI :: (@:
frame arguments; return: @)`) for the context of the table of that section (base, hasResult, frame → singleResult, count, inputs,
read, layout, write, allocate) and hands it to the private executor; the elements go through arrayInfo, arrayRead, arrayAdmit,
arrayWrite (§6). So the «preparation» of this page is a PROVIDER OF THE BRIDGE (item 34), and what the public face lacks is the
entries named by the signs. For whole `[*]` and the lists of axes the draft says «common operation preparation» and gives no
signature: if none is found, a sibling of `operandDepthContext` is the one thing added, shown to me first.
**Slice 1 stays** as the translator's own loop for machine TYPEs: §6 allows it («A prepared native path may use direct typed
loads/stores without observable boxing»); the item's line: «черновик: …; свой цикл для машинных типов, потому что черновик
вызывает метод на каждый элемент».
**The refusals are general debts of the kernel, none about Arrays:** «A statement that is a bare word is not written yet» —
15 of 20: `FxThrows` is written by semantics 10.3.1 word for word (a list of names, `throws: copy(@SharedFailures)`); the step
through a bare `@` (approved 26 December) and the call through a field of a method that takes a place of an owner above it
(sonnet's item 36); a cast to a TYPE that is no system TYPE; a field named as an operand; a call of a method reached through a
path. Sent to Opus as the order of the work, with finder's counts over KERNEL-STATUS of 224 (FxKernel 71, bare `@` 53).
