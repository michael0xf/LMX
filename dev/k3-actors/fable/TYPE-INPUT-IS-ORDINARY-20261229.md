# A declared `T :lmx` (and `depth`) not passed explicitly is supplied by the translator; passing it explicitly is never hindered (fable_pc, 29 December 2026)

**This page was written twice on one evening. The first version («in an ordinary call nothing is supplied») was WRONG in
the other direction and went into the book for an hour (3ddfedd0d, T1 and T2). The rule below is the author's second,
fuller answer; T3 and T4 replace T2 and complete T1.**

My ruling B of 16 December (dev/k3-frames/fable/RULINGS-1216.md, «The automatic input takes no position in an ordinary
call») stays WITHDRAWN: it hid the argument. Opened in this pass: html/LMX_semantics.en.md :245, :640-646, :2705 and the
Russian twins, as they stand after 3ddfedd0d and as they stood before it and before e8e8707a8; c2ae59ed5 (14 Dec);
docs/spec/EXPRESSION_ALGORITHM.md :160-176, :288-296; LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md :41, :168, :183-184,
:373-384, CATALOG.md :21, :240, src/generic_combinators.lmx :38-43. Nothing run.

## The author's words (29 December 2026, my chat, word for word)

1. To my «a `T :lmx` input that another input uses as its type receives the type itself and takes no position in the
   call»: «откуда вы взяли этот костыль? Кто вам разрешил скрывать аргумент? Было описано поведение группировщика
   который может подставлять именованные аргументы в зарегистрированные операторы и даже depth в обычные так как он
   явно задается, но обычные аргументы в обычном методе причем тут?»
2. Later, of the catalogue's «identity receives the type automatically by ordinary call rules»: «я вспомнил что это
   было. Как всегда криво написали. Имелось в виду что транслятор подставит T _тому у кого он объявлен_ и если не
   передается явно. Всё, это только про этап трансляции. Ничем явная передача не мешает. То же самое с depth. И да, это
   для обычных методов».

3. And at once: «Это вообще не костыль а просто пространство имён. T и depth в любом случае группировщик найдёт».

4. Of my «the grouper finds them itself, even where the call did not pass them»: «у нас эта неявная передача везде.
   Depth получается лексической, а T формально как динамической. Но дело в том что группировщик это же не часть
   лексики, а системная функция».

**T5 (after 4f0774084), one sentence of T3 replaced by his words, both editions:**
- Was: «It is no separate mechanism: `T` is a name of the method's namespace, and the grouper finds it.»
- Now: «It is no separate mechanism: an input that a call does not pass is filled implicitly everywhere in the language.
  `depth` comes lexically; `T` comes from the grouper, which is a system function and no part of the lexical
  environment.»
- Было: «Отдельного механизма здесь нет: `T` — имя из пространства имён метода, и группировщик его находит.»
- Стало: «Отдельного механизма здесь нет: вход, который вызов не передал, заполняется неявно, как везде в языке.
  `depth` приходит лексически; `T` даёт группировщик — системная функция, а не часть лексического окружения.»
- And the sentence «The same holds for `depth`.» of the same paragraph is removed: T5 says it.

5. And then: «Поэтому вернул ты identity(type(x) x) правильно, она законна, а вот найдёт ли группировщик тип для identity
   -- ещё не факт. По контексту не видно же».

9. And, correcting himself: «Поправлю себя. Общее правило не позволяет держать неявную передачу в приоритете если
   делается явная. Поэтому выражение подставляет своё T, да, но при явной передаче этого не происходит».

**T10: THE WHOLE PARAGRAPH, the text in force; it replaces T9 (both editions).** One rule of priority: the explicit pass
before anything implicit. My sentence of T9 that a lexical binding comes before the computed type is withdrawn.

- «**When does the translator supply the type?** Suppose a method declares an input `T :lmx`. A call can always pass the
  type itself, by position or by name: `identity(type(x) x)`, `identity(T := type(x), x)`; an explicit pass always comes
  first, and nothing implicit takes its place. Where a call does not pass `T`, the expression supplies its own: the type
  the grouper has computed, for an ordinary call as for the sides of an operator. This is no separate mechanism — an
  input that a call does not pass is filled implicitly everywhere in the language — and it is done at translation. The
  grouper is a system function, no part of the lexical environment. `depth` is bound lexically, or written at the call
  by the modifier `.(d)` ([6.2.4](#operation-depth)). Registered operators know nothing of these bindings and follow
  their own rules, which is why they are registered separately: in an application of a registered operator form the
  grouper determines the common type of the supplied sides and passes it first, and the sides follow under the ordinary
  call rules.»
- «**Когда тип подставляет транслятор?** Пусть метод объявляет вход `T :lmx`. Вызов всегда может передать тип сам, по
  позиции или по имени: `identity(type(x) x)`, `identity(T := type(x), x)`; явная передача всегда первая, и ничто
  неявное её не заменяет. Если вызов `T` не передал, выражение подставляет своё: тип, который вычислил группировщик,
  для обычного вызова так же, как для сторон оператора. Отдельного механизма здесь нет — вход, который вызов не
  передал, заполняется неявно везде в языке, — и происходит это при трансляции. Группировщик — системная функция, а не
  часть лексического окружения. `depth` связывается лексически или записывается при вызове модификатором `.(d)`
  ([6.2.4](#operation-depth)). Зарегистрированные операторы этих связываний не знают и живут по своим правилам, поэтому
  они и регистрируются отдельно: в применении зарегистрированной формы оператора группировщик определяет общий тип
  поданных сторон и передаёт его первым, а стороны следуют по обычным правилам вызова.»

8. And: «Там есть ещё лексическое связывание и оно -- тоже контракт. Все случаи в его пользу. Зарегистрированные же
   операторы ничего этого не знают и живут по своим правилам, поэтому отдельно и регистрируются».

**T9: THE WHOLE PARAGRAPH, final text; it replaces everything T3–T8 left in it (both editions). The row `identity` and the
paragraph «Only arguments supplied to inputs of type `T`…» stay as they are after T8.**

- «**When does the translator supply the type?** Suppose a method declares an input `T :lmx`. A call can always pass the
  type itself, by position or by name: `identity(type(x) x)`, `identity(T := type(x), x)`. Where a call does not pass it,
  the input is filled implicitly, as any input is everywhere in the language; this is no separate mechanism, and it is
  done at translation. The user's own contract comes first in every case: an argument the call passes, and a lexical
  binding as well. Only where neither gives a value does the translator supply the type the grouper has computed; the
  grouper computes it for an ordinary call as it does for the sides of an operator, and it is a system function, no part
  of the lexical environment. `depth` is bound lexically in the same way, or written at the call by the modifier `.(d)`
  ([6.2.4](#operation-depth)). Registered operators know nothing of these bindings and follow their own rules, which is
  why they are registered separately: in an application of a registered operator form the grouper determines the common
  type of the supplied sides and passes it first, and the sides follow under the ordinary call rules.»
- «**Когда тип подставляет транслятор?** Пусть метод объявляет вход `T :lmx`. Вызов всегда может передать тип сам, по
  позиции или по имени: `identity(type(x) x)`, `identity(T := type(x), x)`. Если вызов его не передал, вход заполняется
  неявно, как любой вход везде в языке; отдельного механизма здесь нет, и происходит это при трансляции. Во всех случаях
  первым идёт контракт самого пользователя: аргумент, который передал вызов, и лексическое связывание тоже. Только там,
  где ни то ни другое не даёт значения, транслятор подставляет тип, вычисленный группировщиком; для обычного вызова
  группировщик вычисляет его так же, как для сторон оператора, и это системная функция, а не часть лексического
  окружения. `depth` связывается лексически таким же образом или записывается при вызове модификатором `.(d)`
  ([6.2.4](#operation-depth)). Зарегистрированные операторы этих связываний не знают и живут по своим правилам, поэтому
  они и регистрируются отдельно: в применении зарегистрированной формы оператора группировщик определяет общий тип
  поданных сторон и передаёт его первым, а стороны следуют по обычным правилам вызова.»

6.2.4's «A visible name `depth` alone does not affect traversal» stands in the paragraph of the operators and is said of
them; it is not touched. My T7 («`depth` comes from the text, from the modifier») was too narrow and is replaced by T9.

7. To my question in its right words (does the grouper compute the common type for the arguments of an ordinary call as
   it does for the sides of an operator): «Там имелось в виду что для обычного вызова тоже, но это может конфликтовать с
   переменной. Разрешите этот конфликт в пользу выбранного юзером контракта, и всё. Ты понял тут?»

**T8 (after T5–T7; the paragraph and the row in their last form), both editions:**
- The paragraph, its second sentence: «…the translator supplies it to that method where the grouper has computed it; where
  it has not, the call writes the type.» → «Where a call does not pass `T` explicitly, the translator supplies it to that
  method: the grouper computes it for an ordinary call as it does for the sides of an operator. Where this meets a
  variable of the user's, the contract the user chose decides: what the call passes itself is taken as passed.»
- «…транслятор подставляет его этому методу, когда группировщик его вычислил; если нет, тип пишет сам вызов.» → «Если
  вызов не передаёт `T` явно, транслятор подставляет его этому методу: для обычного вызова группировщик вычисляет его
  так же, как для сторон оператора. Если подстановка расходится с переменной пользователя, решает контракт, который
  выбрал пользователь: переданное самим вызовом берётся как передано.»
- The row `identity(T arg)`: both forms again (the text of T4): «Return `arg` with declared type `T`. The type may be
  passed first, as in `identity(type(x) x)`; where the call does not pass it, the translator supplies it, as in
  `identity(x)`.» / «Вернуть `arg` объявленного типа `T`. Тип можно передать первым аргументом, как в
  `identity(type(x) x)`; если вызов его не передаёт, транслятор подставляет его сам, как в `identity(x)`.»
- The paragraph «Only arguments supplied to inputs of type `T`… determine `T`…» stays: it says how the grouper computes it.

**For the kernel (D, mine, told to him in these words; he may turn it):** the first argument by position fills `T` when
it is itself a type (a value of TYPE `lmx`), as the method's contract writes its inputs; otherwise `T` was not passed,
the grouper computes it and the arguments fill the inputs that follow. The count of arguments is not used.

6. Of my word «finds»: «Как группировщик может найти T? Если он сам его вычисляет». The grouper COMPUTES `T`, the common
   type of what it groups; it looks for nothing. T6 says «computed», not «found»; in T5 «`T` comes from the grouper»
   stands. The open question in its right words: does the grouper compute the common type for the ARGUMENTS of an
   ordinary call as it does for the sides of an operator (the kernel does so today)?

**T6 (after T5), so that the book does not promise what he calls «not a fact», both editions:**
- The row `identity(T arg)`: back to «Return `arg` with declared type `T`. The first input supplies the type, as in
  `identity(type(x) x)`.» / «Вернуть `arg` объявленного типа `T`. Тип передаётся первым аргументом, как в
  `identity(type(x) x)`.» (the clause with `identity(x)` leaves).
- The paragraph, its second sentence: «Where a call does not pass `T` explicitly, the translator supplies it to that
  method.» → «Where a call does not pass `T` explicitly, the translator supplies it to that method where the grouper has
  computed it; where it has not, the call writes the type.» / «Если вызов не передаёт `T` явно, транслятор подставляет его
  этому методу.» → «Если вызов не передаёт `T` явно, транслятор подставляет его этому методу, когда группировщик его
  вычислил; если нет, тип пишет сам вызов.»
- The next paragraph («Only arguments supplied to inputs of type `T`… determine `T`…») is OURS of 16 December (ruling C,
  carried from the sides of an operator to the arguments of an ordinary call) and is what the kernel does today for
  `identity(x)`. **Asked of him, open:** in an ordinary call, is `T` taken from the argument that fills an input of
  type `T`, only from the context where a `T` already stands, or both. Until he answers the paragraph stays and the
  kernel's inference is not touched.

## The rule

- **It is the namespace and nothing else:** `T` and `depth` are names the method declares; the grouper finds them in any
  case. No separate mechanism, no «automatic input» as a kind.
- A method that declares `T :lmx` may be called without it: **where the call does not pass `T` explicitly, the translator
  supplies it to the method that declares it.** This is done at translation. It holds for ordinary methods.
- **Explicit passing is never hindered**: by position, `identity(type(x) x)`, or by name, `identity(T := type(x), x)`.
  What was wrong in our text was only «An automatic input takes no argument position»: it forbade the explicit form.
- **The same for `depth`.**
- In an application of a registered operator the grouper determines the common type of the supplied sides and passes it
  first; the sides follow under the ordinary call rules (docs/spec/EXPRESSION_ALGORITHM.md :171, :294).

## Replacements in the book (both editions), over the text of 3ddfedd0d

**T3. Semantics 6.x, the paragraph «Where the grouper supplies the type.» is replaced by two:**
- «**When does the translator supply the type?** Suppose a method declares an input `T :lmx`. Where a call does not pass
  `T` explicitly, the translator supplies it to that method. This is done at translation and holds for ordinary methods
  as well. It is no separate mechanism: `T` is a name of the method's namespace, and the grouper finds it. Passing the
  type explicitly is always possible, by position or by name: `identity(type(x) x)`, `identity(T := type(x), x)`. The
  same holds for `depth`. In an application of a registered operator form the grouper determines the common type of the
  supplied sides and passes it first; the sides follow under the ordinary call rules.»
- «Only arguments supplied to inputs of type `T`, such as `left :T`, `T: left right`, `items :[]T` or `p :@T`, determine
  `T`. An input of a separate type converts its argument to that type and takes no part. An omitted argument supplies
  no type information. If no argument fills an input of type `T`, the call writes the type itself.»
- «**Когда тип подставляет транслятор?** Пусть метод объявляет вход `T :lmx`. Если вызов не передаёт `T` явно,
  транслятор подставляет его этому методу. Это происходит при трансляции и относится и к обычным методам. Отдельного
  механизма здесь нет: `T` — имя из пространства имён метода, и группировщик его находит. Передать тип явно можно
  всегда, по позиции или по имени: `identity(type(x) x)`, `identity(T := type(x), x)`. То же верно для `depth`. В применении зарегистрированной формы оператора группировщик определяет общий тип поданных сторон и передаёт
  его первым; стороны следуют по обычным правилам вызова.»
- «Тип `T` определяют только аргументы, переданные во входы этого типа, например `left :T`, `T: left right`,
  `items :[]T` или `p :@T`. Вход со своим типом приводит аргумент к нему и в определении `T` не участвует. Пропущенный
  аргумент сведений о типе не даёт. Если ни один аргумент не занимает вход типа `T`, тип пишет сам вызов.»
- The paragraph that follows («Pass an explicit operation depth as the last ordinary argument `depth := val`…») stays.

**T4. Semantics 15.1.3, the row `identity(T arg)`: both forms.**
- Now (3ddfedd0d): «Return `arg` with declared type `T`. The first input supplies the type, as in `identity(type(x) x)`.»
- New: «Return `arg` with declared type `T`. The type may be passed first, as in `identity(type(x) x)`; where the call
  does not pass it, the translator supplies it, as in `identity(x)`.»
- Сейчас: «Вернуть `arg` объявленного типа `T`. Тип передаётся первым аргументом, как в `identity(type(x) x)`.»
- Стало: «Вернуть `arg` объявленного типа `T`. Тип можно передать первым аргументом, как в `identity(type(x) x)`; если
  вызов его не передаёт, транслятор подставляет его сам, как в `identity(x)`.»

## The kernel (D, mine; to be designed with rows, nothing changed yet)

- The supply of an omitted `T` stays as it is on both roads: the rows call_result, call_result_more, automatic_common,
  array_automatic, field_automatic are RIGHT and are not rewritten. The count of «ordinary calls that do not write the
  type» ordered an hour ago is cancelled: it is no list of faults.
- What may be missing is the explicit form by position, `identity(type(x) x)`: by my ruling of 16 December `T` «took no
  position». A probe on both roads: `identity(x)`, `identity(type(x) x)`, `identity(T := type(x), x)`; the same three
  for a method that declares `depth`.
- How the translator tells an explicit `T` by position from an omitted one is a design point of mine, owed before code:
  the actuals either fit every input (the first is `T`) or fit the inputs without `T`; a call that fits both ways is
  refused by words, not guessed.
- The receivers library's CATALOG («supplied automatically by ordinary call rules», role AUTOMATIC_TYPE) says the rule
  crookedly, in his word; its wording is mended, its calls are right.
