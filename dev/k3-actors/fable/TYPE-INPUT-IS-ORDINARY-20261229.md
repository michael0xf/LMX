# `T :lmx` is an ordinary input; the grouper supplies the type only in an operator application (fable_pc, 29 December 2026)

My ruling B of 16 December (dev/k3-frames/fable/RULINGS-1216.md, «The automatic input takes no position in an ordinary
call») is WITHDRAWN. Opened in this pass: html/LMX_semantics.en.md :245, :640-646, :2707 and their Russian twins; the
same places before e8e8707a8 (16 Dec) and in c2ae59ed5 (14 Dec, «redisign 4»); docs/spec/EXPRESSION_ALGORITHM.md
:160-176, :288-296; docs/spec/patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md :41, :168, :183-184, :373-384, CATALOG.md
:21, :240, src/generic_combinators.lmx :38-43. Nothing run.

## The author's words (29 December 2026, my chat, word for word)

To my «a `T :lmx` input that another input uses as its type (`arg :T`) receives the type itself and takes no position in
the call»: «откуда вы взяли этот костыль? Кто вам разрешил скрывать аргумент? Было описано поведение группировщика
который может подставлять именованные аргументы в зарегистрированные операторы и даже depth в обычные так как он явно
задается, но обычные аргументы в обычном методе причем тут?»

## Where it came from

- c2ae59ed5 (14 December, the redaction «redisign 4»), the paragraph of the grouper: «Its descriptor is automatically
  substituted into the corresponding generic-method input **for ordinary call notation as well**». The same redaction
  wrote into the library's catalogue: `identity(arg)`, «the descriptor input is supplied automatically by ordinary call
  rules», roles AUTOMATIC_TYPE, VALUE. Neither is a word of his.
- 16 December, mine: the row of the book said «The first input supplies the type, as in `identity(type(x) x)`»; I found
  the two in conflict and chose the redaction's sentence («it is not a question: the later rule decides»). The row
  became `identity(x)`; the kernel was built on it (rows call_result, call_result_more, automatic_common,
  array_automatic, field_automatic, refused_automatic_operation).
- 24 December, Astra's patch restated my ruling: «When does a method receive a type automatically?… This also works for
  an ordinary call. An automatic input takes no argument position.»

## The rule (his words above, and the description he points to)

docs/spec/EXPRESSION_ALGORITHM.md, the registered operator forms and «Подготовка и исполнение востребованной операции»:
«общий тип определяют по обычным правилам операции с учётом поданных сторон… Его дескриптор подставляют в этот первый
вход… Далее подставляют имеющиеся стороны с обычным приведением. Только явный модификатор добавляет последним
именованный `depth := val`… у обычного метода без автоматического входа типа регистрация не создаёт `T` и не сдвигает
операндные позиции»; «определить общий тип операции, подставить его первым и связать стороны по обычным правилам вызова».

- **An application of a registered operator:** the grouper determines the common type of the supplied sides and puts its
  descriptor into the method's first input `T :lmx`, then binds the sides by the ordinary rules of a call. What the
  grouper builds is an ordinary call with the type first.
- **`depth`:** written explicitly by name, `depth := val`, last; in an ordinary call too, because it is written.
- **An ordinary call of an ordinary method:** nothing is supplied for the program and nothing is hidden. `T :lmx` is an
  ordinary input in its position (the book :245: «`T :lmx` declares an ordinary call input… Each call supplies its own
  `T`»); the call writes the type: `identity(type(x) x)`.

## Replacements in the book (both editions)

**T1. Semantics 15.1.3, the row `identity(T arg)`: his book's text of before 16 December returns.**
- Now: «Return `arg` with declared type `T`. `T` is supplied automatically from `arg`, as in `identity(x)`; a call may name
  it: `identity(T := type(x), x)`.»
- Back: «Return `arg` with declared type `T`. The first input supplies the type, as in `identity(type(x) x)`.»
- Сейчас: «Вернуть `arg` объявленного типа `T`. `T` подаётся автоматически по `arg`, как в `identity(x)`; вызов может
  назвать его явно: `identity(T := type(x), x)`.»
- Вернуть: «Вернуть `arg` объявленного типа `T`. Тип передаётся первым аргументом, как в `identity(type(x) x)`.»

**T2. Semantics 6.x, the two paragraphs** that begin «**When does a method receive a type automatically?**» and «Only
arguments supplied to inputs of type `T` determine `T`…» (en :642, :644; ru :642 and the next) **are replaced by one:**
- «**Where the grouper supplies the type.** In an application of a registered operator form the grouper determines the
  common type of the supplied sides by the ordinary rules and puts its descriptor into the first input of a generic
  method, `T :lmx`; the sides then fill their inputs under the ordinary call rules. An omitted side supplies no type,
  and a method without such an input receives only its sides. In an ordinary call nothing is supplied for the program:
  `T :lmx` is an ordinary input in its position, and the call writes the type itself, as in `identity(type(x) x)`.»
- «**Где тип подставляет группировщик.** В применении зарегистрированной формы оператора группировщик определяет общий
  тип поданных сторон по обычным правилам и подставляет его дескриптор в первый вход обобщённого метода, `T :lmx`;
  затем стороны занимают свои входы по обычным правилам вызова. Пропущенная сторона типа не даёт, а метод без такого
  входа получает только свои стороны. В обычном вызове за программу ничего не подставляется: `T :lmx` — обычный вход на
  своём месте, и тип пишет сам вызов, как в `identity(type(x) x)`.»
- «registered operator form» links to the registration paragraph of 6.2. The paragraph that follows («Pass an explicit
  operation depth as the last ordinary argument `depth := val`…») stays as it is.

## Owed, in this order

1. **A search (finder, mac-finder), to me as a table:** every other sentence and example of html, docs/spec and the
   receivers library that says or shows a type supplied in an ordinary call without being written (`identity(x)`,
   «AUTOMATIC_TYPE», «supplied automatically», «takes no position», `T := type(x)` as the only way); and every ORDINARY
   call in the kernel's tests, the acceptance, the libraries, Astra's programs and the books' programs to a method whose
   first input is `T :lmx` used as a TYPE by another input, where the call does not write the type. The second count is
   the size of the change and goes to the author before the kernel moves.
2. **The kernel:** the automatic filling of `T` stays in the application of a registered operator and leaves the ordinary
   call; the rows named above are rewritten with the type written. Version and hands: Opus.
3. **The receivers library** (its CATALOG's role AUTOMATIC_TYPE for an ordinary call, its own calls): a task for Astra
   after the count.
