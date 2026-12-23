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
