# An Array takes an Array: what native L2 does with the lengths (fable_pc, 23 December 2026; for coder and sonnet)

> **WITHDRAWN IN PART, 23 December, evening: the author took back his answer of today, on which this page stood, and
> asks for a deeper study.** His words, through mac-opus: «присваивание это не какой-то merge. В данном случае длина
> меняется. И я дал ошибочный ответ про "такой же или больше" для массивов с фиксированной длиной. В книге написано
> должно быть что фиксированный тип не принимает другие фиксированные типы с другой длиной, отсюда вывод что
> невозможно присвоить массиву с фиксированной длиной массив с другой длиной (любой другой). Но там все еще
> сложней: надо повотрить поведение при инициализации массивов так как это фактически присваивание, это поведение
> расписано там где присваивают массивы разделенные ";" и тп. Скажи opus и fable что я дал неверный ответ сегодня и
> вопрос надо изучить глубже». («В данном случае» is `u :[]int [1 2 3]` taking an Array of two: its length becomes 2.)
>
> **What falls:** «a receiver of a fixed length takes a source of its length or shorter»; my D «into a longer fixed
> receiver the source's elements are copied and the rest stay» (that would be a merge); and «native L2 copies by the
> source's length», with the consequence I drew from it of a write past the receiver.
> **What stands:** a fixed receiver takes ONLY its own length (the book :2004: `[5]int` admits n = 5 and rejects
> n = 6), neither shorter nor longer; a receiver without a fixed length gets the source's length (section 2 and my D
> on a shorter source); native L2 checks nothing by itself (14 Dec), the check is the interpreter's and L3's.
> **Not decided, waits for the books:** what an assignment does with several axes and with rows written by «;»: it
> repeats what initialization does, which is to be read in html/LMX_semantics 12.1, the grammar and the guide and
> not guessed. mac-opus is listing those places. Nothing below is to be coded for a fixed receiver until the page
> is rewritten from them.

Asked by Opus after the author's rule of today. Read by me: LMX_blog/2026-12-23-array-lengths-of-receiver-and-source.md,
LMX_blog/2026-12-14-native-l2-checks-nothing.md, html/LMX_semantics.en.md :1429, :1443-1445, :1526, :1690, :1710,
:1841-1842, :2004-2013. finder is collecting the rest (`dev/k3-work/finder/ARRAY-LENGTH-AT-ASSIGNMENT.md`); this page
is corrected if that says otherwise. **Nothing run.** What is mine is marked D.

**A mechanism the author did not name:** none.

## His words

- 23 Dec: «Если принимающий тип с фиксированной длиной то OK если он равен либо больше, если не фиксированной то
  capacity позволяет любую принять».
- 14 Dec: «нативный L2 пишет что хочет, это язык низкого уровня. Проверки по максимум в L3 и в интерпертаторе
  L2-L3»; and, asked whether it holds for every protection: «да, ничего не проверяет, это язык низкого уровня».
- 2 Dec: «присваивание массивов это именно копирование в storage, без изменения дескриптора того кому присваивают
  (иначе мы получим плохую ситуацию с length)».
- The book: :1429 «Compiled L2 | No subsequent automatic `satisfies` call. User code invokes it explicitly»; :2004
  «An input `[5]int` admits an evaluated `[n]int` when `n = 5` and rejects it when `n = 6`»; :1710 the implicit
  failure name `interpreter` «includes a type incompatibility found by automatic `satisfies` at a reached call»;
  :1445 «an invalid write is found in the `test` phase, before compilation. L2 needs this first of all: its native
  code does not check writes».

## 1. A receiver of a fixed length and a source that turns out longer

**Where the translator knows both lengths, the longer source is refused at translation**: that is his rule of today,
the admission of the place.
**Where the source's length is known only when the program runs, native L2 checks nothing and tells nothing.** It
does the operation as it is defined for a source that fits: the source's elements are copied, by the source's
length. No comparison, no failure of its own, no silent cut to the shorter (a cut is a hidden check that loses
elements, the very thing his rule of today was said against). «Checked there and told» is one check too many.
The check is where he put it: the interpreter and L3 make the admission when the operation is reached and answer the
failure `interpreter` (:1710); for an L2 program that is the build-test phase before compilation (:1445). A program
that wants the check in native code writes `satisfies` itself (:1429).

## 2. A receiver without a fixed length and a longer source

**Yes: the assignment makes the receiver's length the source's and copies; the change of length and backing is the
one `sys.resize` makes, by the same method.** The descriptor stays the same one (:1526 «`sys.resize` preserves the
descriptor address and moves storage when necessary», and his «без изменения дескриптора»); the reserve grows by the
dynamic policy (:2011); where the growth cannot be had, the failure is `sys.resize`'s own declared one (:1690), not
a new name. This is no check: it is the operation.
D, mine, to be said in the cases: a SHORTER source into a dynamic receiver also makes its length the source's
(after `a := b` the two hold the same elements); into a longer FIXED receiver the source's elements are copied and
the rest stay as they were, since a fixed length does not change (:2010).
**The book's :2013 «Array assignment changes only elements» is true of a fixed receiver only**; for a dynamic one
today's word adds the length. A light correction of that sentence is owed, by the helpers, in both editions.

## One rule for three places

Assignment, an input of a method and a result, as his entry says: the receiver is the place, the input, or the place
that takes the result; the code is one.

## The simple parts (to pass down at once: haiku, helper)

- Cases with values known beforehand: fixed 5 from fixed 5, from fixed 3 (first three change, two stay), from
  fixed 6 (refused at translation); dynamic from longer (length grows, elements equal), from shorter (length
  shrinks), from empty; the same three ways for an input and for a result.
- The interpreter's side: a run-time-long source into a fixed receiver gives the failure `interpreter`.
- The correction of :2013 in html and its Russian twin, one sentence each.
Not simple: the shared method of `sys.resize` and the assignment, and the native code that copies by the source's
length.

## Checked against finder's page (`dev/k3-work/finder/ARRAY-LENGTH-AT-ASSIGNMENT.md`, 112116184)

- No sentence of the author or the book says what native L2 does with a longer source of a run-time length; the book
  says only that native L2 checks nothing automatically and that L3 and the interpreter check an index. So (1) is a
  consequence of his 14 Dec words and is mine to draw: I tell him the one thing it means, **a longer source writes
  past a fixed receiver in native L2**.
- The code today (arrays.lm2:438-439) copies the SHORTER of the two lengths and refuses nothing: the silent cut his
  rule of today was said against. It goes: by the source's length in native code, a refusal at translation where
  both lengths are known.
- `sys.resize` and `sys.reserve` (arrays.lm2:197-255) answer a failure by the return code 1, with no failure name,
  and the book names none for them. So «`sys.resize`'s own declared failure» in (2) reads: **the assignment answers
  a growth that cannot be had exactly as `sys.resize` does, being the same method**; whether that becomes a named
  failure (the book :1690 speaks of `sys.resize\throws`) is decided for both at once, not here.
