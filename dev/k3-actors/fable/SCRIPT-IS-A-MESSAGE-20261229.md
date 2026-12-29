# A launched text is a Message, not an actor; an actor repeats until `success := 1` (fable_pc, 29 December 2026)

The rule is the author's; the sentences below are mine and replace sentences of the book that he did not say. Opened in
this pass: html/LMX_semantics.en.md :3088-3092 (15.5.2), :3179 (15.9), :3637-3662 (17.1), :4063-4066 (17.7);
html/LMX_semantics_guide.en.md :1676-1697 (8, 8.1); the Russian twins of the same places; docs/DECISIONS.md
#launch-and-exit-are-messages; the kernel of main by reading (layout.lm2 :359, executor.lm2 :140-260, thread.lm2
:702-727, post.lm2 :458). Nothing run.

## The author's words (29 December 2026, my chat, word for word)

1. On my reading «an actor, the root too, is endless by itself; the end of the code ends the turn; the next turn starts
   the main algorithm again; only `success := 1` closes; `print("hi")` without it prints at every turn»: «Success
   делайте как ты описал, да, пускай бесконечно hi печатает».
2. «При запуске скрипт никто не предлагал считать актором. ЭТО MESSAGE интерпретатору !!! То же самое при трансляции --
   актор должен создаваться явно. Поэтому ничего бесконечного не будет».
3. «У вас же не любой message это актор? В чем проблема то?»
4. «Где сказано что R0 это актор? Хочет - запустит актор.»
5. When shown where the book says it: «Правь, я такого никогда не говорил. Но не могу же я все проговаривать до мелочей!
   Это физически невозможно!»
6. «Есть вещи подразумеваемые. Если у тебя запускается первый актор а message закрывается, то что такое R0?»

Earlier words that stand: 27 December «экзекутор-заглушка поднимает актор и бросает ему Message»; 28 December
«Заглушка-экзекутор это не актор»; the book, guide 8: «A Message with its own execution is an actor… A letter or a
template can simply be stored».

## The rule

- **A launched text is a Message to the interpreter.** The interpreter runs it once, from its beginning. The same holds
  when the text is translated. The text is no actor, and nothing of it repeats.
- **R0 is the root of the launched text**, that is, of that Message. It is no actor and no Thread. (The book already uses
  R0 for the root of a graph: 17.1 «It occurs at every Thread's R0».)
- **An actor is created explicitly** by the program. Its main algorithm is started again at every turn from its ordinary
  entry (17.7: «If another turn is scheduled, it begins at the ordinary entry»); the end of its code ends the turn, not
  the actor. Only its own code closes it: `success := 1` (15.9).

**Derived by me (D), not his words; each may be turned:**
- The actor that the stub starts and that runs the launched text is an ordinary actor (the interpreter). After the text
  has run, that actor is still the parent of the actors the text created; the program does not end while one of them
  lives. A text that created no actor ends when it has run, as it does today.
- The words «R0 ничем не должен отличаться от других акторов» (24 and 28 December) I now read of the actor the stub
  starts: it has no powers of its own. They do not make the root of a text an actor.

## What the book says today, and the replacements (both editions)

The four sentences below are of the redaction of 14 December (3ac52c293) and one of ours of 27 December (b037c465c).

**S1. Semantics 17.1 (#source-entry-profiles), the first sentence.**
- Was: «At startup, the root becomes an L3 Thread under the existing supervising object, the parent stub, and runs from
  its beginning as CODE.»
- Now: «A launched text is not an actor. It is a Message to the interpreter, which runs the text once, from its
  beginning, as CODE. The same holds when the text is translated. An actor appears only where the program creates one
  explicitly.»
- Было: «При запуске корень становится L3 Thread под существующим объектом надзора — родительской заглушкой, — и
  выполняется с начала как CODE.»
- Стало: «Запущенный текст — не актор. Это Message интерпретатору: тот исполняет текст один раз, с начала, как CODE. То
  же верно, когда текст транслируется. Актор появляется только там, где программа создаёт его явно.»

**S2. Semantics 17.1, the second paragraph.**
- Was: «The supervising stub starts the root as it would any other actor and sends it the first Message.»
- Now: «The supervising stub starts the actor that runs the text, as it would start any other actor, and sends it the
  first Message.»
- Было: «Заглушка запускает корень как любого другого актора и посылает ему первый Message.»
- Стало: «Заглушка запускает актор, который исполняет текст, как любой другой актор, и посылает ему первый Message.»

**S3. Guide 8.1 (#root-entry), both paragraphs.**
- Was: «The program root, denoted R0, starts as an ordinary L3Thread. Its entry is a procedure without DATA or user
  arguments. Local variables and calls inside root CODE follow the rules already described.»
- Now: «A launched program is not an actor: its text is a Message to the interpreter, which runs it once from the
  beginning. The root of the text, denoted R0, is a procedure without DATA or user arguments. Local variables and calls
  inside root CODE follow the rules already described. A program that needs an actor creates one.»
- Было: «Корень программы, обозначаемый R0, запускается как обычный L3Thread. Его вход — процедура без DATA и
  пользовательских аргументов. Внутри корневого CODE локальные переменные и вызовы работают по уже описанным правилам.»
- Стало: «Запущенная программа — не актор: её текст — это Message интерпретатору, и тот исполняет его один раз с начала.
  Корень текста, обозначаемый R0, — процедура без DATA и пользовательских аргументов. Внутри корневого CODE локальные
  переменные и вызовы работают по уже описанным правилам. Если программе нужен актор, она создаёт его сама.»
- Was: «To pass values to a running root, a supervising parent sends it an ordinary Message.»
- Now: «To pass values to a running program, a supervising parent sends an ordinary Message to the actor that runs it.»
- Было: «Чтобы передать значения работающему корню, управляющий родитель отправляет ему обычный Message.»
- Стало: «Чтобы передать значения работающей программе, управляющий родитель отправляет обычный Message актору, который
  её исполняет.»

**S4. Semantics 15.5.2, the last sentence.**
- Was: «R0 participates through the same Thread mechanism and has no extra built-in powers or special child Array.»
- Now: «The actor that runs a launched text participates through the same Thread mechanism and has no extra built-in
  powers or special child Array.»
- Было: «R0 использует тот же механизм Thread без дополнительных встроенных возможностей или особого Массива детей.»
- Стало: «Актор, который исполняет запущенный текст, использует тот же механизм Thread без дополнительных встроенных
  возможностей или особого Массива детей.»

**S5. Semantics 15.9 (#lifecycle), one sentence added** after «…and the main algorithm receives no further turn.»
- Add: «Until then the main algorithm of an actor is started again at every turn, from its ordinary entry: the end of
  its code ends the turn, not the actor.»
- Добавить после «…и основной алгоритм больше не получает ходов.»: «До этого основной алгоритм актора запускается
  заново на каждом ходу, с обычного входа: конец его кода завершает ход, а не актор.»

**S6. Guide 8, one sentence added** after «Its next turn begins when the previous one finishes.»
- Add: «An actor does not end when its code comes to its end: the next turn starts the code again. It ends when its own
  code sets `success := 1`.»
- Добавить после «Следующий ход того же актора начинается после завершения предыдущего.»: «Актор не заканчивается,
  когда его код дошёл до конца: следующий ход запускает код снова. Он заканчивается, когда его собственный код ставит
  `success := 1`.»

**Left as they are:** 17.1 «The root still has CODE locals…», «This does not create launch arguments for R0», the
paragraph of the exit value, «Neither step is an obligation…»; 17.1 «at every Thread's R0».

## What follows for the programs we have (read on 29 December, nothing run; D, mine)

**Made Threads.** finder's table (dev/k3-work/finder/MADE-THREADS-20261229.tsv, 86 places of `sys.thread(`): 81 have no
main algorithm; the five marked for me I read whole — programs/debug_finished.lm2 (`Plain`), debug_live.lm2 (`Busy`),
debug_slice.lm2 (`Worker`), thread_copied_throws_program.lm2 (`Worker`), review/astra/collection/pingpong.lm2
(`Worker`). **None of the five has a main algorithm either:** each Structure holds only methods that letters call
(`other\calc\sum()`, `other\work\state()`, `other\give\take(5)`, `to\echo\back(n)`); finder took the method's name for a
main algorithm. So no actor made in the repository today has code of its own that would repeat, and the kernel's change
(a returned main algorithm is due again) turns no existing program.

**The roots are what changes.** The programs that wait for answers do it in the ROOT text: `Client\go()` at the root,
inside it a counter of passes, the making of the Thread at the first pass, and `sys.endturn()` while the answers have
not come (debug_finished.lm2 :46-70, thread_copied_throws_program.lm2 :25-45, pingpong.lm2 :19-35; finder's
ROOT-ENDS-20261229.tsv counts 436 of 479 programs that name `endturn`, most of them one driver text). They rely on the
root being started again from its beginning at the next turn — the root as an actor, which the author never said. By
his rule the launched text is run once: `sys.endturn()` in it ends the turn of the actor that runs the text, and the
text is not started again.
- Their form by the rule: the waiting code is the main algorithm of an actor the text creates; it is started again at
  every turn with no `sys.endturn()` written (his «Явный опрос endturn?»), and ends itself by `success := 1`.
- The exit value of such a program comes from the actor, not from the text that has already run: the final Message to
  the stub (17.1 «A program that has something to report sends the stub a final Message»). The kernel has neither the
  repeating main algorithm nor that Message today; both come with Astra's mail.
- Order: the kernel first (repeat until `success`; the launched text once; the final Message), then the driver text by a
  script in one place, then the hand-written ones (a list by finder: root texts that call `sys.endturn()`).
Until that kernel is out, the acceptance stays as it is: these programs are right for the kernel they run on.

## Not in this page, owed

- **Examples for the book** (an actor that prints at every turn; an actor that sets `success := 1` and ends): only after
  the kernel that repeats the main algorithm has run them on both roads; they are rows of the acceptance first.
- **Every other place that calls the root of a program an actor or a Thread** (html pages beside the three books, the
  operators and reading pages, docs/spec, docs/short, the textbook): a search by finder and mac-finder, judged by me line
  by line; the contract's twins are mac-opus's.
- **The kernel** (with Astra's mail, after 233, as Opus plans): the main algorithm of a made Thread is due again after it
  returns, as it is today after `sys.endturn()`; `success` stops it at the boundary of the turn. Before it, finder's table
  of the texts actors are made from: ends (gets `success := 1`), lives and works once (comes to me), repeats harmlessly.
- **What the actor that runs a launched text does when the text has run and actors it created still live** — the
  derived point above — is to be said in the contract with the kernel that does it.
