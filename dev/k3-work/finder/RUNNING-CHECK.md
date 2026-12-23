# Где скомпилированный код проверяет `running` своего Thread

Запрос fable_pc. Только факты, дословно, с файлом и строкой. Оценок нет.

**Ответ одной строкой:** нет: ни одно предложение автора или книги не говорит, что делает скомпилированный код в точке, где находит `running = 0` (возврат, исключение или конец хода).

## A. Слова автора

Индексы: `dev/k3-work/finder/AUTHOR-WORDS.md:16`, `:77`, `:102`, `:103`, `:210`.

- **07.12, `LMX_blog/2026-12-07-review-principles.md`** (строки 15–30, полностью для этой части):
  - Строка 21 (заметка агентов, не слова автора): «Проверку `running` транслятор ставит прямо в код с некоторой частотой, но не в каждый вызов. Место выбирается так, чтобы оно мало сказывалось на производительности.»
  - Строка 25 (слова автора, дословно): «распределяйте равномерно, не каждого вызова чтобы не просела производительность»
  - Строка 29–30 (агенты): «Место проверки по этому правилу выбирает дизайн; вопроса к автору здесь нет.»
- **23.12, `LMX_blog/2026-12-23-native-check-within-ten-percent.md`** (весь текст, строки 5–25):
  - Строка 8 (дословно): «Я ругался что ничего не проверяет потому что у вас проседала производительность когда вы проверяли всё вообще. В данном случае надо просто оенить стоимость проверки -- она должна быть в пределах 10% от средней операции»
  - Строка 16 (дословно): «так как ядро было в состоянии "все тормозит сто раз и занимает сто гигабайт" то я не мог говорить иначе, но есть простые инженерные правила, тот же running вы же всавляете (надесь)с огладкой именно на то куда его надо вставить чтобы не просела производительность»
  - Строка 24 (дословно): «проверку running -- ее надо вставлять оптимально, однозначно не на каждый чих»
- **17.12, `LMX_blog/2026-12-17-waiting-endturn-short-sleep-no-wake.md`** (строки 6–14): «а какой смысл кого-то будить если все равно все выствляют родителям свои (обнуляют им кажется свой атом)?» (строка 6); «все равно ребенок должен дергать свой атом у родителя периодически -- он не может долго спать» (строка 10); «на endturn он засыпает но не на долго» (строка 14). Про `running` прямо не говорит.
- **07.12, `LMX_blog/2026-12-07-executor-watches-only-r0.md`** (строки 9–15, дословно): «executor-а по правилам языка следит только за своим ребенком (R0) по общим правилам, дети выставляют родителям свой тайм и таким образом родитель понимает что дети живы, а не наоборот … Executor отличается тем что он не выставляет тайм своему родителю (которого нет), закрытие R0 по таймауту это тоже задача "выхода" поэтому такой регулярный контроль у нас был и он возможен, но более ничего executor не делает»
- **23.11, `LMX_blog/2026-11-23.md`** (строки 187–203, взаимный опрос): «взаимный опрос с родительским потоком позволяет убрать зависший поток и его арену.» (строка 195); «В нативной реализации тоже механизм взаимного опроса с родителем рано или поздно уберет эту завсишую или что там с ней арену и ее поток» (строка 191); «ну если сломается то опять делать, только стараться восстановитьв точности что было с тремя кажжется атомарными полями, а не придумывать Message с win32 UI внутри» (строка 199).
- **01.12, `LMX_blog/q/pointer-to-primitive-outside-slots-answered-20261201.md:16`** (ответ автора в q/): «Для автозакрытия зависших L3 Thread мы делали механизм взаимного опроса с родителем, у нас изолированная арена на поток» (подтверждено по индексу `AUTHOR-WORDS.md:103`).
- **Журнал до 2 декабря** (`git show 3324c44b8^`): слов автора о `running` и о зависших потоках не найдено отдельно; `git grep "running"` дал только текст агентов.
- **Слов автора о том, что делает код при `running = 0` (возврат, исключение, конец хода), в блоге не найдено.**

## B. Книга

`html/LMX_semantics.en.md`:
- `:1437` — «While running, an operation checks only its own operands, at its own place» (здесь «running» — глагол, не флаг).
- `:1707` — «An unhandled implicit failure reaches the executing Message's root and stops that object's execution (`running = 0`).»
- `:1770` — «In the actor profile, diagnostic termination first follows the activation's cleanup rules, then delivers the diagnostic to the executing Message's diagnostic root. That Message receives no further turns.»
- `:2972` — «An empty inbox is not success. During execution, `running = 0` may be a stop request; one flag does not prove that storage is safe to hand off.»
- `:2968–2970` (15.9) — «For an executing Message, only user code sets `success`. The system neither sets it to 1 nor resets it to 0, including on failure. `success = 1` is sufficient to stop the Thread at the end of the turn, and the main algorithm receives no further turn.»
- `:2974` — «The same liveness mechanism applies to native execution and eventually removes a stuck or nonworking Thread and arena. This is lifecycle management, not a check on every native L2 operation.»
- `:2976` — «A running child can survive closure of its parent only through explicit authorized handoff to another live parent.»
- Cleanup и выход: `:1660` (10.2) — «### 10.2. Leaving a scope and running cleanup»; `:1662` — «`finally` registers an action in the current scope and defers it until the scope exits.»; `:1666` — «An exit that ends an activation first evaluates and retains its result or payload once, then runs applicable cleanups, transfers the value or control, and finishes the activation.»
- `retryable`: `:1777` — «A `retryable` block encloses the part of a task that can be repeated.»; `:1785` — «Before a restart, the scopes being left run their [cleanup actions](#exits).»
- `endturn`: `:3829` (17.7) — «`sys.endturn()` exits to the current turn's ordinary boundary. It propagates through nested calls and runs their registered cleanups.»; `:3831` — «This method does not itself change `running` or `success` or declare the Message completed.»
- `:1694` — «In `throw: Name(arguments)`, arguments are the data accompanying the failure, or its **payload**. They are evaluated before the current activation is exited under the cleanup rules.»

## C. Код (`lmx-dev/kernel-3/kernel`)

**Где объявлен флаг.** `layout.lm2:259` (MessageFields) и `layout.lm2:262` (ThreadFields): `running :@int, success :@int, handoff_ready :@int`.

**Где читается** (строки):
- `thread.lm2:430` — метод `Thread\item\running`: `return: Memory\flag\load(fields\running)`.
- `thread.lm2:439`, `:458`, `:621`, `:711` — `Memory\flag\load(fields\running)` в `enter`, `finished`-подобных проверках и `item_to_int`.
- `turn.lm2:16` — `if: Memory\flag\load(fields\running) = 0 && Memory\flag\load(fields\success) = 0` (метод `item_to_int`, `turn.lm2:8–18`).
- `executor.lm2:155` — `return: Thread\item_to_int\running(thread)`; `executor.lm2:226` — `while: Executor\root_end\running(thread) != 0 && …`; `executor_mail.lm2:282` — `if: Memory\flag\load(r0\running) = 0`.
- `manager.lm2:156`, `parser_service.lm2:294`, `running_lane.lm2:39, 66, 71`, `process_deadline.lm2:75` (текст в строке ошибки).

**Где записывается:**
- `thread.lm2:459` — `Memory\flag_value\store(fields\running 0)` (в ветке `if: Memory\flag\load(fields\running) = 0 || …`);
- `thread.lm2:555`, `thread.lm2:836` — `Memory\flag_value\store(fields\running 0)`;
- `executor.lm2:318` — `Memory\flag_value\store(thread_fields\running 0)`;
- `message.lm2:104` — `message\running := RuntimeRecords\arena_value_to_ref_int\make(arena 1)` (создание).

**Знают ли `walk.lm2` и эмиттеры это слово.** `walk.lm2` — нет: упоминания только «the running method» (`walk.lm2:7072, 7073, 7639, 7648, 10851`), то есть не флаг. Эмиттеры `l1_emit_*.lm2` — нет, в них слова `running` нет. В `l1_receivers.lm2:229` и `unit.lm2:81` — только в комментариях («the running thread», «the running program»).

**Как печатается цикл `while`.** Метод `block_open` в `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2:849`; строки `:862–880` (дословно, сокращённо):
```
if: name_is\check(name "if") != 0
    word\add("if (")
else:
    word\add("while (")
condition_text ... L1EmitExpr\expr_text(...)
word\add(condition_text)
word\add(") {\n")
body_count ... L1Graph\slots\count(body)
```
Проверки `running` в печати цикла нет.

**Как скомпилированный метод получает свой Thread.** Скрытого формального параметра для Thread в проверенных местах не найдено. Код ядра берёт текущий Thread вызовом `Thread\ref_lmx\current()` (например, `arrays.lm2:311`, `:322`, `:337`; `array_snapshot.lm2:45`). Для блока потока — `l1_receivers.lm2:229`: «the block of the running thread, which the platform's method gives (kernel/platform.lm2, under `os:`)».

## Одна строка

Нет: ни одно предложение автора или книги не говорит, что скомпилированный код делает при `running = 0` (возврат, исключение или конец хода).
