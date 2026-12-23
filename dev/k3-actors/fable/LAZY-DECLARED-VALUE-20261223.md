# A computed declared value of a left-out input (fable_pc, 23 December 2026)

**WITHDRAWN: the first form of this page** (a guard at the first read, a bit «not made yet» cleared when made, definite
assignment to remove guards, a guard inside an expression). The author said how, and it is none of that.

## The author, 23 December, verbatim (LMX_blog/2026-12-23-unused-initial-value-is-not-called.md)

- «делайте правку только транслятора, он должен генерировать методы заранее так чтобы не вставлять туда неиспользуемые
  вызовы. Потому что если бы пользователь хотел всегда вызывать то он бы сделал по-другому (прямо в метод вставить или
  сделать инициализатор-метод отдельный)».
- 10:24: «Это важно поскольку автовызовом вообще всего вы ломаете базовую логику. Вы при трансляции просто вставляете
  необходимые вызовы в началае нативного метода, никаких спец инициализаторов нет как и нет теневых графов и тп».

## The rule

1. The method's own text says which inputs it reads.
2. For those of them the caller left out, their declared values are computed at the BEGINNING of the native method, in
   the order of declaration.
3. For an input the method does not read, nothing is written.
4. The mask `lm_absent` (sonnet, 2a9d16dc5) tells the method that the caller left an input out: one bit an input with
   a computed declared value. Nothing simpler is seen: each method of a group reads another set.
5. The interpreter follows the same rule by the same look at the method's text, at the entry of the method.

## What counts as «reads» (D, mine)

A bare name in any expression, an actual of a call included; `@x`; a compound assignment; a call of a nested method
of the group that reads it. Not a read: a plain `x := v` alone; `sizeof`, `type`, `sys.name`, `satisfies` over it
(html/LMX_semantics.en.md:2746). A declared value's expression that names another input reads that input; one that
names a computed input declared after it, or a ring, is refused at translation.

## Proofs

1. `F\f(1)` of the blog entry: the C of `f` holds no call of `mark`.
2. A method that reads `log`: `mark` is called at its beginning, once, before the method's first statement.
3. Two computed inputs both read: their calls in the order of declaration.
4. The same sources native and interpreted: the same effects in the same order.
5. The kernel's generations equal (it has no such declared value).

**Lesson.** My reading of «Да, вычисляется в кадре при вызове» in the morning (the frame's first statements, in the
order of declaration) was nearly this and had only the unread inputs too many; I then replaced it by a heavier
mechanism from the site's wording before asking what the smallest form was that his two sentences allow.
