# An Array takes an Array: shape, the check in native code and its failure (fable_pc, 23 December 2026, second version)

For Opus, coder and sonnet. **The first version of this page is withdrawn**: it stood on an answer the author took
back the same day, and I had not read the book's own section on assignment. Read now: html/LMX_semantics.en.md
12.1.1-12.1.4 (:1910-2017), :1429, :1435, :1690, :1707-1712; LMX_blog entries of 2, 14 and 23 December; mac-opus's
list of places. **Nothing run.** What is mine is marked D.

**A mechanism the author did not name:** none.

## His words

- 23 Dec, to mac-opus's question «`u :[]int [1 2 3]`, длина не фиксирована, и ему присваивают массив из двух
  элементов. Станет ли его длина 2 или останется 3 с прежним третьим элементом?»: «присваивание это не какой-то
  merge. В данном случае длина меняется. И я дал ошибочный ответ про "такой же или больше" для массивов с
  фиксированной длиной. В книге написано должно быть что фиксированный тип не принимает другие фиксированные типы с
  другой длиной, отсюда вывод что невозможно присвоить массиву с фиксированной длиной массив с другой длиной (любой
  другой). Но там все еще сложней: надо повотрить поведение при инициализации массивов так как это фактически
  присваивание … вопрос надо изучить глубже»; and: «"запись с ;" -- это там просто способ помечать безымянные
  структуры, просто на этих примерах мы распиывали пвеоедение присваивания».
- 23 Dec, LMX_blog/2026-12-23-native-check-within-ten-percent.md: «тут нужно сдеат компромисс. Я ругался что ничего
  не проверяет потому что у вас проседала производительность когда вы проверяли всё вообще. В данном случае надо
  просто оенить стоимость проверки -- она должна быть в пределах 10%  от средней операции».
- 2 Dec: «присваивание массивов это именно копирование в storage, без изменения дескриптора того кому присваивают
  (иначе мы получим плохую ситуацию с length)».

## The book

- :1946 «A noninteger or negative extent, contradictory rows, violated explicit extent, or nonexact division is
  invalid. For example, `[][3]int: [1 2 3 4 5]` cannot be repaired by padding or truncation.»
- :1940 «One missing extent can be derived by exact division of the current length by the positive product of the
  known extents. Multiple missing extents remain unknown.»
- :1975-1979 `u :[]int [1 2 3]`, `b :[3]int [0 0 0]`: «`b := u` is not an error: length 3 matches `[3]int`. L3 and the
  L2 interpreter accept it. `L2 native`, compiled L2, does not check. Compilation of all three emits only a
  `warning`: a compiler message after which the program is still accepted.»
- :2004 «An input `[5]int` admits an evaluated `[n]int` when `n = 5` and rejects it when `n = 6`»; :2006 «Assignment
  checks the destination shape. The length of a flat six-element Array alone does not imply the shape `[2][3]`.»
- :1707 «Some language operations expose **implicit failures** whose lists need not be written by the programmer.
  They use the same named handler mechanism, but catching them is optional. An unhandled implicit failure reaches the
  executing Message's root and stops that object's execution (`running = 0`)»; :1710 the implicit name `interpreter`
  for «an operation error in a correctly constructed graph».
- **Where the book gives way to his words of today** (mac-opus's list for him, not a question): :1973 «It preserves
  descriptor, parent, TypeRef, length, and storage pointer … Resizing is separate» and :2013 «Array assignment
  changes only elements», for a receiver without a fixed length; :1977 «`L2 native`, compiled L2, does not check»,
  for this check.

## 1. The shape rule

- **Nothing is cut and nothing is filled up, anywhere.** An assignment is not a merge.
- **A receiver whose extents are all written** takes exactly the count its extents make. A source of another count
  is not admitted, fewer or more. **A flat Array of six IS admitted into `[2][3]int`; of five and of seven it is
  not.** The author, 23 Dec, correcting my first reading (through mac-opus): «к сожалению если в книге не написано
  что принимает плоский из шести, и нет примера то значит плохо книгу написали. У меня там были примеры -- как раз
  плоский из шести он должен принять, из 7 -- нет, из 5 нет». The book's :2006 («The length of a flat six-element
  Array alone does not imply the shape `[2][3]`») speaks of what a flat Array says of ITS OWN shape; the receiver has
  the shape written. I had read it the other way.
- **Not said by him, and not decided:** a source that has written axes of its own which differ, with the same count
  (`[3][2]int` into `[2][3]int`, or into `[][3]int`). His sentence refuses a fixed type «с другой длиной», and here
  the length is the same; the book's «contradictory rows» is said of rows written in an initializer. mac-opus is
  looking for his old examples in the book's history. Until then the translator answers this one case «not written
  yet», by name, and neither refuses it by a rule nor accepts it.
- **A receiver without a fixed length takes an Array of any length, and its length becomes the source's.** His
  answer to that very program, an established Array. The descriptor is the same record (his 2 Dec); `length` in it
  changes as `sys.resize` changes it, by the same method. One open axis beside written ones (`[][3]int`) takes its
  extent by exact division; a remainder is invalid.
- **Filling a place** (a declaration with its value, an input filled by an actual) follows the same rule: it is what
  the examples of 12.1.2 describe, and assignment repeats it.
- Where both shapes are known when the program is translated, the answer is given then and no code checks.
- Where the source's length is known only when the program runs: the `warning` of :1979 at compilation, and the
  check of section 2.

## 2. What native code checks, once

By his word of today the check stands in compiled code where it is cheap. **Once for an assignment, never for an
element:**
- a receiver whose extents are all written: ONE comparison, the source's length against the receiver's, a constant
  of its TYPE;
- a receiver with one open axis beside written ones: one remainder, the source's length by the product of the
  written extents;
- a receiver with no written extent: nothing to check; it takes the length;
- the elements are then copied with no test of any of them; their TYPE is settled at translation.
The copy into a fixed receiver is by the receiver's own count, so native code never writes past it, with or without
the check.

## 3. What a failed check does (D, from :1707 and :1710)

**It is the same failure the interpreter gives for the same operation: the implicit failure `interpreter`.** A
program must not behave one way interpreted and another way compiled where both check; a second name would do
exactly that to its `catch`. No method has to declare it (:1707 «need not be written by the programmer»). Unhandled,
it reaches the root of the executing Message and stops it (`running = 0`), which for a program of one Thread is its
end with the failure named.
What exists today: native code ends a run with a named refusal already (the stub's path that answers 134). So the
first slice: the failed check ends the run by that path, naming the operation and the two lengths. A `catch` of
`interpreter` around an Array assignment in a COMPILED program needs native delivery of an implicit failure through
methods that declare none; that is «not written yet», told at translation where such a handler covers such an
assignment, and is a slice after mac-opus's throws.
A growth that cannot be had, in a receiver without a fixed length, answers exactly as `sys.resize` does, being the
same method (today a return code with no name, arrays.lm2:197-255); a name for it is decided for both at once.

## 4. How the cost is told (haiku)

One measure, two builds of the same program: the assignment of an Array with the check and without it, for 1, 2, 4,
16 and 256 elements of `int`, the source's length known only at run time, a loop long enough to time, in a quiet
window. Reported: nanoseconds of one assignment with and without, the difference, and the difference as a share of
the assignment itself at each size and of a plain `int` assignment and of a call of an empty method as two
yardsticks. Which of these is «средняя операция» I do not decide: the table goes to the author with the shares side
by side if they fall on both sides of ten per cent.

## 5. Named, not decided

Where else a check would pass the same measure. The index of an element is the first (:2029: L3 and interpreted L2
check the final index once); a write through a pointer and a division by zero are of the same kind. Each is its own
measure and its own word of the author.

## The simple parts (to pass down at once: haiku, helper, mac-haiku)

- The measure of section 4.
- Cases with values known beforehand: `[3]int` from `[3]int`; from a `[]int` of 3 at run time (accepted, a warning
  at compilation); from a `[]int` of 2 and of 4 at run time (the failure, named); `[2][3]int` from a flat Array of
  six (admitted, the elements in order), of five and of seven (not admitted); from `[3][2]int` («not written yet»); `u :[]int [1 2 3]` then `u := [7 8]` (length 2, elements 7 8)
  and from five elements (length 5); `[][3]int` from six (extent 2) and from five (invalid).
- The sentence and the example the book lacks on a flat six into `[2][3]int` (mac-opus prepares the text).
Not simple: the check and the copy in the emitter, the shared method with `sys.resize`, and the failure's path.

## Superseded in part (23 Dec, later)

The rule of SHAPE is now in ARRAY-SHAPE-ALGORITHM-20261223.md, written on the author's order: one check for
initialization and assignment, the limits by `size_t`, elements of another TYPE. Where the two pages differ, that one
stands. What stays from this page: the native check once per assignment and its measure, the failed check as the
implicit `interpreter`.

## The extents of an Array inside a method (27 December; asked by mac-numbers for 228; D, mine; nothing run)

His page: `dev/k3-work/mac-numbers/extents/PAGE.md` (f91154bb1); his probes on the released 225, not mine. Read:
that page; `html/LMX_semantics.en.md` 12.1.2 (:2079-2099), 12.1.5 (:2181-2189), 12.2 (:2235-2256), :1970;
`docs/core_catalog/types/array_descriptors/README.ru.md` and `receivers.lmx`; `arrays.lm2:606-618, :825-849`;
the decision of 23 December above.

**(a) The formula and the one check are right; where the strides come from is the TYPE of the Array that is
indexed.** 12.1.5: `k = (...((i0 * d1 + i1) * d2 + i2)...)`, checked once against `0 <= k < length(array)`, never
each coordinate; «Missing, underdetermined dimensions produce the ordinary diagnostic when coordinate access needs
them». The strides need every extent but the first. Two cases, and they differ:
1. **A formal that is an Array** (`m :[][3]double`). The place has the TYPE its declaration writes, and the strides
   come from that TYPE, so they are known at TRANSLATION: `d1` is 3 for any actual, and nothing is read at run. A
   formal `m :[][]double` has two extents missing; «Multiple missing extents remain unknown» (12.1.2), so `m[i][j]`
   is the ordinary diagnostic, given at translation. The book says of such a place, filled even from written rows,
   that the rows «neither become persistent shape metadata nor specialize the type. … To retain both extents, write
   `[2][3]int`», and 12.2: «Unspecified axes stay unspecified; observing initializer rows does not create
   per-object type metadata». Filling an input follows the rule of filling any place. So a matrix handed by value
   into `[][]` keeps its elements and its count and loses its shape. The shape is kept by writing it: `[][3]`, a
   computed `[n][n]` with `n` an input (an extent is a VALUE, :2099), or a pointer.
2. **A formal that is a pointer** (`m :@[][]double`, or a bare `@`). The Array is the caller's own, and its TYPE is
   the TARGET's: «`type@` can report a different target type» (12.2), «A matrix has rank two whether it is accessed
   directly or through a pointer» (:1970). Here the strides are read at run from the target's description, once at
   the access, and an unknown `d1` is the diagnostic at that access. It is the rule of WALK-NOTES section 65,
   «completed»: an index through a pointer is the index operation of what the pointer designates.
The one check is made where the road checks a single index today; this page adds none and removes none.

**A fact of his page to probe before code.** He read in `arrays.lm2:608-615` that an input of open extents «takes
the ACTUAL's description», so that `m :[][]double` given `[2][3]double` would have the TYPE `[2][3]double` while
the method runs. That method's own comment calls it the value of a group assignment, and he did not run it. By
case 1 the place of an Array formal has its DECLARED TYPE. Two programs say which the kernel does, on both roads:
`type(m)` inside the method against `type(a)` outside; and `v :[]int` given a `[3]int`, then `sys.resize(v 5)`,
which a `[3]int` refuses and a `[]int` takes. If the kernel hands the actual's description to the place, that is
the thing to mend, not a ground for the rule.

**(b) Neither a method hidden from programs nor a new word: every program may ask already.** 12.2:
`sys.descriptor(type(m))` «returns the canonical type description itself», and «That description contains the
primitive or element storage contract, rank, written axis constraints, and compatibility relations»; through a
pointer, `type@`. The type pages name the ordinary receivers over it: `ArrayRank\get`, `ArrayAxis\get` (a pair
known / extent), `ArrayExtent\get` («Записанный размер или единственное выводимое значение; отказ при
неоднозначности. TYPE не сужается»), `ArrayDenseStride\get`. `math.linear` asks through those, as any program
does. A method of the kernel that reads the TYPE and is «not visible to programs» would put a fact of the graph
where a program cannot see it; the description is an ordinary Structure and a TYPE is its address. What is owed:
that the description's axes can be read today (a probe), and their field names fixed in the contract if they are
not (mac-opus).

**(c) A `[6]` actual to a `[][]` formal is NOT refused at admission.** 12.1.2: «A flat `[][]int: [1 2 3 4 5 6]` is
valid without guessing a rectangle. Flat operations remain available; only an operation needing unknown axes
diagnoses missing shape». The author, 23 December: a flat six is taken by `[2][3]int`. A flat Array is admitted
wherever its count fits, and a receiver with no written extent takes any count. Today's admission is right; the
refusal belongs to the coordinate access.

His point 2 (a raw address is no Array: no record, no TYPE, no `length`; refused, with better words) stands.

**Told to the author, as a consequence he may turn:** a matrix handed by value into a `[][]` input loses its shape
inside the method; `[][3]`, `[n][n]` or a pointer keep it.

**The two probes, run by mac-numbers on the released 225 (his page, fe8bb8a12; not mine): the roads differ, and
the compiled one is to be mended.**
1. `type(m)` inside a method, `m :[][]double` given a `[2][3]double`: the interpreter answers the formal's
   `[][]double`; compiled code answers the ACTUAL's TYPE.
2. `v :[]int` given a `[3]int`, then `sys.resize(v, 5)`: the interpreter gives 5; compiled code ends the run with «a
   fixed Array cannot be resized». Given a `[]int` both give 5; an own `[3]int` is refused on both.
So the interpreter does what the book says, and the translator hands the actual's description to the place. The
mend: the place of an Array formal keeps its declared description and takes the actual's elements and count only.
The two programs are its rows. After it the strides of `m[i][j]` are the formal's, known at translation, and a
`[][]` formal is diagnosed there (accepted by mac-numbers).
**Owed for (b), corrected by mac-numbers after he ran it (a8ef2d0be):** `sys.descriptor` is written on NEITHER
road, of a TYPE or of the Array itself: the translator says «sys operations are not written in this slice», the
interpreter «not one method of the program», and two rows of the acceptance (f04_k2_s2113_04a, s2207_01a) expect
that refusal. That is the released 225. In the tree of 226 `sys.descriptor(TypeRef)` of a SYSTEM TYPE is written on both roads
(fifth, 6d172a92e; `records.lm2`, `described_to_ref_lmx`, which I read: «the canonical system description itself;
a value of TYPE lmx that is no system TYPE stops by words»). What is still owed there: the header's addresses of
an instance, and the description of an Array's TYPE, which is what holds the axes. So no program reads an axis
yet, and that remainder is the piece before `math.linear` (mac-numbers writes it over 226).

## What a program reads in a TYPE description (27 December; mac-numbers' FIELDS.md, d66eefae1; D, mine; nothing run)

Read: his page; `docs/spec/ARRAY_STORAGE.ru.md` :246-248, :398-424; `docs/core_catalog/types/array_descriptors`
(README, `ports.lmx`, `receivers.lmx`); `kernel/layout.lm2:32-42`; the book 12.2. His facts are of the tree of 226.

**(a) The four names are not made public, and the author is not asked to name them: the contract decides.**
ARRAY_STORAGE :408: «Новые публичные имена полей или обязательная большая схема метаданных не предписываются»;
:411 «Постоянное описание принадлежит системе и доступно только для чтения»; :248 «Пользовательские имена `rank`
и `capacity` не получают системного смысла»; the type pages: «Публичная физическая схема системной Structure не
выдумывается: provider использует уже существующий граф и его служебные связи». The book 12.2 hands the
description to a program and names no field in it.
What a program has is the QUERIES the contract names (:418-421): the actual TYPE of the target, the rank, a written
axis, a derivable extent, the dense stride — `ArrayActualType\get`, `ArrayRank\get`, `ArrayAxis\get`,
`ArrayExtent\get`, `ArrayDenseStride\get`. They answer everything `math.linear` asks. The element's TYPE and its
size a program has already (`type`, `sizeof`).
**How they are written — accepted from his page, with one change of place.** Three lines of LMX each, no port: the
input `port :@ArrayDescriptorPort` of the catalogue's draft goes, since the kernel is written in LMX and reads its
own record. They stand in the kernel's own library and read the record by the kernel's model (`KernelTypeFields`),
as the kernel does everywhere; a product carries their machine code by reach and needs no graph of the kernel. So
the names `axes`, `target`, `bytes`, `alignment` stay the kernel's, as they are.
Accepted too: no name `rank` (the rank is the count of the axes); the cell `rank` marks a COMPUTED rank and may be
called `computed_rank` when that file is next touched. A source that is no Array is the queries' declared failure,
not a rank of 0 (:53 «не вводит rank=0»).

**(b) A written axis is told from an unwritten one by the pair the type pages fix,** `ArrayAxisConstraint`: `known
:int`, `extent :size_t` — «known=0 means unspecified; extent is then not consumed. Zero with known=1 is an exact
empty axis». Not `(size_t) -1`: «Частный SIZE_MAX sentinel старого selfbuild не переносится в язык». How the
kernel marks an unwritten axis inside its record is its own business and is seen by no program.

**(c) The model has no public name.** A program holds the description as a value of TYPE `lmx` (12.2:
`savedType :lmx type(obj)`, `typeInfo := sys.descriptor(savedType)`); it does not write `d :@TypeDescription`.

**If the author wants a program to read the description by names,** those names are words of the book and he gives
them; nothing of today needs it. He is told, not asked.

## A matrix handed by value that keeps its shape: `math.linear\slogdet(A)` (27 December, late; Opus, by mac-numbers; D, mine; read, nothing run)

Asked: does an input `A :[][]double` take the extents of its axes from the actual, «as the count of `[]int` is»,
held where the strides read them at run. **No. The way the book gives is the automatic TYPE input: `T :lmx`,
`A :T`.** Read: semantics 12.1.2, 12.2, :440-448, :642-644, :1598, :2139; TENSOR_EXPRESSIONS 7.6 and 7.42 (:757-766,
:1311-1326); the section above and the algorithm of 23 December.
- **An open extent of a declared Array TYPE is not filled into the place.** 12.1.2: the rows of a `[][]int` «neither
  become persistent shape metadata nor specialize the type … To retain both extents, write `[2][3]int`»; «Multiple
  missing extents remain unknown»; 12.2: «Unspecified axes stay unspecified; observing initializer rows does not
  create per-object type metadata». The algorithm of 23 December, step 7, which the author took («да всё так потому
  что это общее правило»): «The receiver's TYPE does not change … One open extent is derived by the division; several
  stay unknown»; and an input of a call is one of its four places. The count of a `[]int` is no counter-example: it
  is the LENGTH of the instance, which every Array has in its header; an extent is of the TYPE. Extents «held where
  the strides read them» beside a `[][]` instance would be the per-object metadata the book refuses.
- **The book's own way to take «whatever TYPE the actual has».** :642: «Suppose it has an input `T :lmx`. If another
  input in the same DATA uses `T` as its type, as in `left :T` … the method receives the type descriptor
  automatically. This also works for an ordinary call. An automatic input takes no argument position»; :448: «T's
  value describes the type of arg and the result». So `slogdet` writes `T :lmx`, `A :T`, and the call stays as the
  contract writes it, `math.linear\slogdet(A)`: `A` has the actual's whole TYPE, `[2][2]double`, rank and both
  extents. TENSOR 7.6: «Форма и адресация поступают через обычный договор Array … Все требуемые размеры должны быть
  доступны до использования соответствующих координат».
- **Inside it, what is owed** (Opus: «nothing can be asked of it inside»): `A[i][j]` takes its strides from the
  description `T` when the method runs, once for the activation, since `T` is an input and does not change — the
  road mac-numbers wrote for a pointer's target (807bb39c6), with `T` in the place of `type@`; a missing extent is
  the ordinary diagnostic at that access. And the shape is ASKED by the receivers over the description, point (b)
  above: `ArrayRank\get`, `ArrayAxis\get`, `ArrayExtent\get`. A matrix that is not square is the method's own
  failure, after it has read the two extents.
- **Native L2 too.** 15.1: «These operations support runtime-constructed requirements … Native execution implements
  the same dynamic contract». Where the actual's TYPE is constant at the call, the translator may write a variant
  with the strides as numbers («The number of C functions made from one LMX method is not limited»); that is a
  matter of speed, with the same answer.
- **Copied.** :1598: «An Array formal receives copied elements; a pointer formal retains a shared target». With `A :T`
  and `T` an Array TYPE the formal is an Array: a copy. A method that wants the caller's own Array takes a pointer,
  and the caller writes `@A` («адрес это адрес», the author, 25 December).
- **`m :[][3]double` and an actual of another second extent: refused, by the algorithm of 23 December, step 3**
  («sizes written on both sides that differ»; his «А вот [3][2] уже не принимает [2][3]»): at translation where both
  are constant; once at the call, in compiled L2 as well, where the actual's extent is known only then.
- **`A :[][]double` itself is no diagnostic.** 12.1.2: «A flat `[][]int: [1 2 3 4 5 6]` is valid without guessing a
  rectangle. Flat operations remain available; only an operation needing unknown axes diagnoses missing shape». The
  declaration, the call, `length(A)` and `A[k]` are right; `A[i][j]` is the diagnostic. If the kernel refuses the
  formal or the call, that is to mend.

**Rows, both roads.** (1) `T :lmx`, `A :T` called with a `[2][3]double`: `A[1][2]` is the element; `type(A)` inside
equals `type(a)` outside; a store into `A` leaves the caller's Array. (2) The same method with a `[3][2]double`:
`A[2][1]`. (3) `m :[][3]double` given `[2][3]`: taken; given `[3][2]`: refused at translation; given a `[][]double`
of 6: taken, of 7: the implicit `interpreter` at the call. (4) `m :[][]double` given `[2][3]`: `length(m)` 6, `m[4]`
the fifth element, `m[1][2]` the diagnostic. (5) The contract's own: `A :[2][2]double [2 0; 0 -3]`,
`math.linear\slogdet(A)`: `sign` -1, `logAbsDet` ln 6; and the `0×0` case.

**Not asked of the author.** Every sentence is the book's or his of 23 December.
