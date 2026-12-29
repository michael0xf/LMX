# The one check of an Array's shape, for initialization and for assignment (fable_pc, 23 December 2026)

> **READ FIRST (29 December 2026).** The premise of this page is wrong and the book's own sentence answers it. The author's text of 12.1.4, as it stood before our commit 6f79a698a of 23 December and as Opus restored it word for word (771ede25c): «Compatibility when passing a pointer does not guarantee that the Arrays can be assigned to each other. A parameter of type `@[]int` can point to a `[2][3]int` Array, which retains both axes. Assignment checks the destination shape. The length of a flat six-element Array alone does not imply the shape `[2][3]`.» Our commit had replaced the last sentence by its opposite. His «плоский из шести» of 23 December was said of his examples, written LISTS, some of them parted into groups by `;` — «Причём цитируемый-то список с безымянными структурами ещё и явно разделён на группы!!! А вы его сделали принятием плоского типа [6]int». A list has no TYPE; an Array has one and the TYPEs are compared. What stands of this page is in its LAST sections; the table of cases with typed sources of another rank is void.


A design the author asked of me. Sources: finder, `dev/k3-work/finder/ARRAY-SHAPE-CHECK.md`; mac-finder,
`dev/k3-work/mac-finder/AXES-LIMITS-20261223.md`; html/LMX_semantics.en.md 6.4, 12.1, 13 (:699, :1902-2017, :2346),
read by me; `kernel/admission.lm2:156-347`, read by me; LMX_blog of 29 Nov, 1, 2 and 23 Dec; Astra's review,
`lmx-dev/review/astra/23-Dec-2026/findings.md`, section 3. **Nothing run by me.** D marks what is mine.

**A mechanism the author did not name:** none. The check exists: it is the book's check of an initializer, which the
kernel has in `admission.lm2`. It becomes the check of every assignment, with his limits in it.

## His words

- The task, 23 Dec: «изначально обговаривали именно такую странноватую проверку для инициализации и она целиком
  должна уйти в присваивание. Пускай fable разработает алгоритм -- суть его в том что более "свободное" присваивание
  должно быть однозначным , все неоднозначности отвергаются, _но если есть однозначное соответствие то надо
  принимать_, и заодно проверьте что не пропала проверка на число осей и их максимальный размер (там были строгие
  формулы зависимости от size_t)».
- 23 Dec, on the cases, after it: «да всё так потому что это общее правило (почему интересно [][3] принимает 6 а
  [2][3] не принимает. А вот [3][2] уже не принимает [2][3] -- все логично и в общем виде»; «ну а как он может
  принять если явно указаны другие разщмеры? Я же сказал что любые неоднозначности отверагются».
- 23 Dec, later, on what is asked when the program runs: «[][3] принимает [2][3], а [2][3] уже должен проверять что
  у [][3], принцип не более 10% штрафа на runtime проверки даже на L2 нативном я уже передал opus (раньше было что
  вообще ничего не проверяется но это я сделал правило из-за того что вы проверяли слишком много, running следует
  тому же правилу 10%)».
- 23 Dec, on `[2][3]int` from `[][]int`: «ну тут очевидно что проверка runtime та же что и для [][3] в чем
  разница-то?».
- 23 Dec, on the ten per cent itself: «это средний предел , для типичной операции, то есть тут нет строгого правила,
  одно лишь понятно: проверки должны быть дешевы».
- 23 Dec: «присваивание это не какой-то merge. В данном случае длина меняется»; «невозможно присвоить массиву с
  фиксированной длиной массив с другой длиной (любой другой)»; «как раз плоский из шести он должен принять, из 7 --
  нет, из 5 нет»; «"запись с ;" -- это там просто способ помечать безымянные структуры».
- 29 Nov: «`[2][3]int` это одномерный массив в памяти, какие проблемы?».
- The limits, LMX_blog/2026-12-23-array-axes-and-size-limits.md: the largest number of axes is
  `sizeof(size_t) * CHAR_BIT - 1`; the product of the extents is at most `SIZE_MAX / sizeof(T)`, tested before each
  multiplication by division; «Ось нулевой длины даёт массив из нуля элементов».
- The book, 12.1.2: «Written row boundaries check rectangular input and flatten it»; «One missing extent can be
  derived by exact division … Multiple missing extents remain unknown»; «only an operation needing unknown axes
  diagnoses missing shape»; «A noninteger or negative extent, contradictory rows, violated explicit extent, or
  nonexact division is invalid».

## The rule, in general form

**The elements always go in the order of memory** (the book :1906, the last index fastest). **What is checked is that
the source's own grouping does not contradict the receiver's written extents.** A source that says nothing of its
grouping contradicts nothing: the receiver's extents part its elements, if they divide them exactly. A source that
says «three groups» to a receiver that says «two» has sizes written on both sides that differ, and is refused.

The grouping of a source is: for a written list, its nested groups (rows by «;» or by `[…]`: the same thing); for a
typed Array, what is KNOWN of its axes: an extent that is written, or the one open extent that the count gives by
exact division. An extent that is not known says nothing, so it contradicts nothing; what is asked of such a source
is its count, when the program runs (his: «проверка runtime та же что и для [][3]»). So a `[3][2]int` value is checked exactly as the list
`[1 2; 3 4; 5 6]` is. No case below is a rule of its own: all come out of these sentences.

**Three answers** (his): taken by the TYPES (`[][3]` from `[2][3]`); refused by the TYPES (sizes written on both
sides that differ); **asked when the program runs** (`[2][3]` from `[][3]`: does it hold six), in compiled L2 as
well.

## The steps, in order

Receiver: axes r1 … rn, each WRITTEN or OPEN. Source: levels s1 … sm (the number of groups at each level, the same in
every group of a level), and its count N.

0. **The limits** (below), before any multiplication.
1. **The source is rectangular:** groups of one level are as many as each other; a group holds groups alone or
   elements alone. Else refused («contradictory rows»). A typed Array is rectangular by its TYPE.
2. **The count.** K is the product of all the receiver's written extents. All written: N = K, else refused. Some
   open: K > 0 and N divisible by K with no remainder, else refused; K = 0 needs N = 0.
3. **Level by level from the outside, while both have a further level:** where the receiver's extent is written and
   the source's number of groups at that level is known, the two must be equal, else refused («violated explicit
   extent»). An open extent of the receiver takes any.
4. **Where either runs out of levels** (the source has elements alone, or the receiver is at its last axis; deeper
   groups of the source then only part the stream): the elements of one group of the source at this level, where
   known, equal the product of the receiver's written extents from here on, or divide by it exactly where an axis is
   open. **A number of groups that the source does not know** (two or more open axes) is neither guessed nor a
   reason to refuse: steps 3-4 pass it, and step 2 asks the count.
5. **The elements are admitted** by the two element TYPES, by the same table as a single value (the book :699
   «Ordinary Array expressions reuse scalar operations element by element … assignment `:=`», :1975 «copies admitted
   elements»). The same TYPE: a copy of the block. Another TYPE with a row in the conversion table: each element
   converted as a single value is. No row: refused at translation. Never the bytes of one TYPE read as another.
6. **All of 0-5 for every pair of a group assignment before the first store** (:2346, :1975).
7. **Taken.** The receiver's TYPE does not change. With an open axis its length becomes the source's, by the method
   `sys.resize` uses, the descriptor being the same record; a refused resize stops the assignment. Nothing is cut
   and nothing is filled. One open extent is derived by the division; several stay unknown.

**When it is decided.** A comparison whose two numbers are constant: at translation, with the level and the numbers
named. One that needs a number known only when the code runs (the count of a source with an open axis, an evaluated
extent `[n]`): once, when the assignment runs, in the interpreter, in L3 and in compiled L2 alike. It is one
comparison for an assignment, never one for an element: «проверки должны быть дешевы», and the ten per cent is his
average for a typical operation, no strict gate. A failure there is the implicit `interpreter`. The book's :1979 («compiled L2 does not
check») and :1436 give way to his sentence.

**One method, four places.** Plain assignment, group assignment, a declaration from an Array, and an input of a call
ask the same method «taken, and with which length». Astra's twelve probes show that today they go apart.

## The cases (the names in brackets are Astra's probes)

| Receiver | Source | Answer | Why |
| --- | --- | --- | --- |
| `[3]int` | `[3]int` (`pairOK`) | taken | C = K |
| `[2]int`, `[4]int` | `[3]int` (`pairS`, `pairG`, `shortSingle`, `pairREV`, `shortDecl`) | refused at translation | another count |
| `[3]int` | `[]int` holding 3 (`inputThree`) | taken, compared when it runs | his «такой же длины»; the book :1979 |
| `[3]int` | `[]int` holding 2 (`inputTwo`, `shortInput`) | failure when it runs | another count |
| `[]int` | `[3]int`, `[]int` (`pairD`, `dynamic_group`, `growFromEmpty`, `shrinkElements`) | taken, the source's length | his «длина меняется» |
| `[]int`, `[6]int` | `[2][3]int` | taken | at the last axis groups only part the stream |
| `[2][3]int` | `[6]int`, a flat list of 6 (`sixFlat`) | taken | his 23 Dec |
| `[2][3]int` | a flat 5, a flat 7 | refused | C ≠ K |
| `[2][3]int` | `[2][3]int`, `[1 2 3; 4 5 6]` | taken | 2 = 2, then 3 = 3 |
| `[2][3]int` | `[3][2]int`, `[1 2; 3 4; 5 6]` (`axis`) | refused | 3 against a written 2; his 23 Dec |
| `[][3]int` | `[6]int`, a flat 6 (`sixOpen`) | taken, outer extent 2 | exact division |
| `[][3]int` | a flat 5 (`fiveOpen`) | refused at translation | a remainder |
| `[][3]int` | `[3][2]int` (`axesOpen`) | refused | groups of 2 against a written 3 |
| `[][3]int` | `[]int` holding 6, holding 5 | taken; failure when it runs | the count known only then |
| `[][3]int` | `[2][3]int` | taken by the TYPES | his 23 Dec |
| `[2][3]int` | `[][3]int` holding 6; holding 3 or 9 | taken; failure when it runs | his 23 Dec: asked when it runs |
| `[2][3]int` | `[][2]int`, `[3][]int` | refused at translation | 2 against 3; 3 against 2: written on both sides |
| `[][]int` | anything rectangular | taken, extents unknown | nothing is asked; none guessed |
| `[2][3]int` | `[][]int` holding 6; holding 5 | taken; failure when it runs | his 23 Dec: the same check as from `[][3]` |
| `[][3]int` | `[][]int` holding 6; holding 5 | taken; failure when it runs (D) | the count divides by 3, or not |
| `[6]int` | `[][]int` holding 6 | taken, asked when it runs | only the count is asked |
| `[2][2][2]int` | `[2][4]int` | taken (D) | 2 = 2; four elements fill `[2][2]` |
| `[2][3]int` | `[2][3][1]int` | taken (D) | 2 = 2; 3 = 3; nothing written differs |
| `[n]int` | `[m]int`, evaluated | taken when n = m, compared when it runs | :2004 |
| `[2]int` | `[2]double` (`type`) | taken, each element converted | step 5 |
| any | `[1 2; 3]` | refused | not rectangular |

A scalar at the right (`number_array`) is not a source of this check. The book names it apart, :2346: «Filling with a
scalar and assigning a one-element Array are different operations»: every element that exists gets the value,
converted by the table; the length does not change. Until it is written in native code the translator says «not
written yet»; it must not reach the C compiler.

## The limits

1. **The number of axes** is at most `sizeof(size_t) * CHAR_BIT - 1`: 63 or 31. Every axis counts, written or open,
   whatever its extent (D): the description of a TYPE must not depend on values. Asked where the description is
   made: at translation for a constant head; when the frame evaluates `[](N)T` or `[](sizes)T`, before anything is
   allocated. **Missing in kernel-3.** Our docs/spec/LMX_semantics :340 and TYPE_DECLARATION_FORMS :153 («no fixed
   limit») give way for the axes; pointer depth is not touched.
2. **Each extent** is a whole number, not negative, and fits `size_t`; anything else is refused, not rounded.
3. **The count:** with `max = SIZE_MAX / sizeof(T)`, before each `total *= d`: `d > max / total` refuses. **A zero
   extent is looked for first** (D): with one the count is 0 and nothing is multiplied. Otherwise the answer depends
   on the order of the axes, as today: `arrays.lm2` takes `[2^40][2^40][0]T`, `admission.lm2:335-345` refuses it;
   and his two lines as written would divide by a `total` of 0. One method for both files.
4. **An open axis:** the same bound when a length is set: construction, `sys.resize`, assignment (present:
   arrays.lm2:108, :137, :221).
No test covers 1 or 3 today.

## Where his earlier word and today's differ

On 1 Dec, of `u :[]int [1 2 3]`, `b :[3]int [0 0 0]`, he answered «только "u := b"»: `b := u` was refused by the
TYPES. Today's rule is the freer one («если есть однозначное соответствие то надо принимать»; «массив с другой
длиной» is what a fixed receiver refuses), and the book's :1979 says the same: `b := u` is taken when the length is
3, compared when it runs. I follow today's.

## What this changes in what stands

- Elements of another TYPE are converted or refused, never copied raw (today `[2]int := [2]double` copies bytes).
- The kernel's copy by the shorter length (arrays.lm2:432) goes; a group assignment gets the check it lacks
  (walk.lm2:1200); the ignored answer of a failed resize (coder's arrays.lm2:486) is an error of the assignment.
- Today's kernel refuses a receiver with more than one open axis (array_commit.lm2:23); the book takes it.
- The book's :2346 («The destination extent and descriptor remain unchanged») is true of a fixed Array and of a
  slice; for a whole Array with an open axis it refers to 12.1.3. mac-opus words it.
- The acceptance row `array_input_shorter` splits in two, as Astra says: the input and the declaration.

## The simple parts (to pass down at once: haiku, helper, mac-haiku)

- The table above as cases, one program a row, the value or the refusal known beforehand; Astra's probes are ready
  sources (`results.json`).
- The cases of the limits: 64 axes refused and 63 taken; a product that overflows; `[2^40][2^40][0]T` in both orders.
- The measure of the check in compiled L2, repeated inside one process (below): to show it cheap.
Not simple: the one method for the four places; the conversion of elements; the limit where a description is made.

## The measure (haiku; not run by me)

The first try timed whole processes and was noise. The second, `dev/k3-work/haiku/arrays_check_cost/v2/` (tree j150,
TinyCC, five rounds, the start and the empty loop subtracted): `a := b` in a loop of 50 000 000 inside one program,
with and without `if: length(a) != length(b)` before it.
- The assignment alone: 73, 78, 76, 82, 92 ns for 1, 2, 4, 16, 256 elements (medians).
- The comparison adds +0.6, +2.4, +1.2, +1.0, −2.0 ns: under the noise of the measure (about ±3 ns: the start of a
  program varies by 130 ms). At most a few per cent of its own assignment. **The check is cheap.**
- Limits of this measure: both Arrays are of a fixed length, so the comparison may have been folded; the final table
  takes an open source, on the build that has the real check.
- A fact beside the question: an assignment of ONE element costs 73 ns and 256 elements cost 92: about 70 ns is the
  fixed cost of the path, not the copy. And a program with no loop takes about a second of user time to start.

## In the documents (23 Dec, evening)

The rule is in our contract, docs/spec/ARRAY_STORAGE.en.md #array-lengths and #array-limits (mac-opus), read by me:
it agrees with this page. The book has the author's approved edits («Внести правки», ad68d49fc): the lines cited
above moved: :1436 is :1435 now, :1979 is :1981, :2346 is :2348-2352; «compiled L2 does not check» and «matching
shapes» are gone from it. Owed in the contract: one sentence on elements of another TYPE (step 5).

## WITHDRAWN THE SAME DAY BY THE AUTHOR — step 3 above stands as it was written on 23 December. (My «correction» of 29 December: groupings compared by the sizes of their blocks)

**The author, 29 December 2026 (to Opus, word for word):** «это правильно, по одному совпадению числа элементов нельзя судить о размерности. Если заявленные типы точно не совпадают, то как можно принять? Принимаются только случаи, когда статично заданному присваивается совпавшее динамически заданное, ну и наоборот, разумеется, уже всегда принимается». So `[1][3][2]` from `[3][2]` is REFUSED, rightly, as the kernel does; the written shapes must coincide; only a dynamically given shape that matches is taken into a statically given one, and the other way always. The flat six into `[2][3]` stays as he said on 23 December. His line «Почему было не написать xs :[1][3][2]int a ???» was no demand that it be taken from any `a` of six — Opus and I read it so. Everything below this heading down to the paragraph «Withdrawn the same day» is void; only that last paragraph (about `[a]`) stands.

**The fault in my step 3 (found through the author's own writing, run by Opus on 231 and 232).**
`xs :[1][3][2]int a` is taken from `a :[6]int` and REFUSED from `a :[3][2]int` («takes exactly the count of its
extents»). Step 3 aligned the levels from the outside: 1 against 3, both written, differ. But the general sentence of
this page — «the source's own grouping does not contradict the receiver's written extents» — is not broken: `[3][2]`
says «groups of two», `[1][3][2]` says «groups of two, all in one». The author, 23 December: «если есть однозначное
соответствие то надо принимать»; and on 29 December he wrote that very line himself: «Почему было не написать
xs :[1][3][2]int a ???». So the step, not the sentence, was wrong.

**The step in its general form (Opus's proposal, taken; D, mine).** The elements lie in the order of memory. A
grouping is the set of the sizes of its blocks counted from the inside: for `[3][2]` the sizes are {2, 6}; for
`[1][3][2]` {2, 6, 6}; for `[2][3]` {3, 6}; a flat `[6]` has {6} alone. **Two groupings do not contradict when for
every block size a of the source and every block size b of the receiver one divides the other.** An extent that is
not known adds no size. The count (step 2) stays as it is.

**It keeps every answer he gave on 23 December:** `[2][3]` from a flat six — {6} with {3, 6}: taken; from five or
seven: the count; `[3][2]` from `[2][3]` — 3 and 2, neither divides the other: refused («явно указаны другие
размеры»); `[][3]` from `[2][3]`: taken by the TYPES; `[2][3]` from `[][3]`: asked when the program runs. **And his
line of today:** `[1][3][2]` from `[3][2]`: taken. A receiver that is flat takes any; a flat source fills any.
**What the same rule gives for cases he has not named:** `[2][3][2]` from `[6][2]` ({2, 12} with {2, 6, 12}): taken
— the pairs agree and the source says nothing against threes of pairs, exactly as a flat six says nothing against
`[2][3]`; `[2][6]` from `[4][3]` ({3, 12} with {6, 12}): taken; `[3][4]` from `[2][3][2]` ({2, 6, 12} with {4, 12}):
refused, 6 against 4. Told to the author as the consequence of the general form, the first of these named, for him
to turn if a written 6 against a written 2×3 is «other sizes» to him.

**Withdrawn the same day, by the author:** my ruling that an Array named inside a typed list (`xs :[1][3][2]int [a]`)
is taken as one row. His words: «Таблица умножения не может сообщать все случаи умножения… за счёт чего элемент из
одного массива "а" станет заявленным типом? Если a — структура lmx, то группировщик и вычислитель выражений что-то
вернут и станет понятно. Почему было не написать xs :[1][3][2]int a ???» So `[a]` has no shape of its own and stays
refused, with words that name the writing `xs :[1][3][2]int a`.

## Two rows of mine that the kernel follows and the author never confirmed (29 December 2026, shown to him by Opus)

What 232K takes for `xs :[1][3][2]int a` (Opus's run, compiled): `[1][3][2]` and its seven forms with open axes;
`[6]`, `[]`; and with another number of axes `[][]`, `[][][][]`, `[1][]`, `[][6]`, `[1][3][][]`, `[1][6]`,
`[1][3][2][1]`. Refused: `[3][2]`, `[][2]`, `[3][]`, `[2][3]`, `[6][1]`, `[3][1][2]`, `[][1][2]`, `[1][2][3]`,
`[1][1][3][2]`. By his sentence of today («Если заявленные типы точно не совпадают, то как можно принять?
Принимаются только случаи, когда статично заданному присваивается совпавшее динамически заданное») the WHOLLY WRITTEN
`[1][6]` and `[1][3][2][1]` do not fit. They come from step 4 of this page («where either runs out of levels») and
its rows `[2][2][2]` ← `[2][4]` and `[2][3]` ← `[2][3][1]`, which I marked D and he never confirmed. Nothing is
changed until he speaks; Opus told him so. If he refuses them, step 4 keeps only the source that states no grouping
(a flat or an open one).

## THE PAGE'S PREMISE WAS WRONG: two sources, two checks (29 December 2026; the author's words through Opus)

**The author, 29 December, word for word:** «процитируй! Речь шла о записи [1 2 3 4 5 6] !!!которая не несёт
типа!!!!»; «Каким образом вы могли реализовать общий вид если ТАК поняли мои слова?»; and before it: «по одному
совпадению числа элементов нельзя судить о размерности. Если заявленные типы точно не совпадают, то как можно
принять? Принимаются только случаи, когда статично заданному присваивается совпавшее динамически заданное, ну и
наоборот, разумеется, уже всегда принимается».
**My error of 23 December.** His «как раз плоский из шести он должен принять, из 7 — нет, из 5 нет» was said of the
written LIST `[1 2 3 4 5 6]`, which carries no TYPE. I wrote in «The rule, in general form» above: «So a
`[3][2]int` value is checked exactly as the list `[1 2; 3 4; 5 6]` is» — a premise of mine, not his — and built the
steps on it; commit 6f79a698a carried it into the book («An assigned flat Array follows the same rule»). Opus mended
the book and DECISIONS on 29 December (5d45266c5, 0ab340c60; #open-axes-accept-by-element-count).

**The rule as he states it — two sources, two checks:**
1. **A written list has no TYPE.** The receiver's extents part it; its own written rows must agree with each other
   and with the receiver's extents; the count must fit (six for `[2][3]int`; five or seven refused). Steps 1, 2 and
   the row part of 3 above are this check and stand FOR A LIST.
2. **An Array has a declared TYPE, and the TYPEs are compared.** The same number of axes. Two written extents of one
   axis must be equal. A written extent of the receiver against an open one of the source: asked when the program
   runs («статично заданному присваивается совпавшее динамически заданное»). An open axis of the receiver takes any
   length («наоборот… всегда принимается»). The count alone decides nothing.
**What falls from the table of cases above (typed sources of another rank or parted otherwise):** `[2][3]int` ←
`[6]int`; `[2][2][2]` ← `[2][4]`; `[2][3]` ← `[2][3][1]`; `[6]int` ← `[2][3]int`; `[][3]int` ← `[]int`/`[6]int` as
typed Arrays. Step 4 («where either runs out of levels») does not apply to a typed source at all. The kernel takes
these until 233: a fault, named in DECISIONS. mac-numbers counts first which of our programs hand a typed Array of
another rank.
**`u :[]int` ← `b :[2][3]int` (the kernel takes it today, length 6): answered by the book, my question to him is
withdrawn.** The restored 12.1.4 names exactly this pair: a pointer `@[]int` may point to a `[2][3]int`, which «retains
both axes», and that «does not guarantee that the Arrays can be assigned to each other»; «Assignment checks the
destination shape». With his «по одному совпадению числа элементов нельзя судить о размерности»: another number of axes
is refused in an assignment, either way; «наоборот всегда принимается» is said of the same shape, open against written.
**The lesson:** I generalised one sentence of his about a list into a rule for every source and called it «his
general form». A general form is his only when he states it or confirms it for the kinds of things it covers.
