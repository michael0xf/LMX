# Нить программы: что программа пишет, чтобы иметь второй Thread, и что с этим делают переводчик и интерпретатор

Запрос fable_pc (страница для Opus). Только чтение; ничего не менял и не запускал. Дословные строки с `файл:строка`; «наше» — не слова автора (книга — тоже наша, но ссылка на неё дана как на текст книги). Номера строк — по текущему `main`. Где номер взят прямо из поиска, он проверен тем же скриптом, который печатает строку.

Три ответа — в конце, в разделе «Три строки».

## A. Письменные формы книги

Книга (`html/LMX_semantics.en.md`, `html/LMX_semantics_guide.en.md`, `html/LMX_grammar.en.md`) **не содержит** ни одной формы `lmx_message`, `lmx_thread`, `receive:`, `send:` как записи программы с пояснением, кроме перечисленных ниже. В `LMX_grammar.en.md` (1738 строк) формы `post`, `send`, `receive`, `Thread`, `Message` не записаны: единственное вхождение `receive` — в значении «can receive a nonempty vertical body» (строка 371). Блоков кода в `LMX_semantics.en.md:2860–3057` (разделы 15.4–15.11) нет: 0 из 0.

### A1. Сообщение и Thread (15.4–15.5)

```text
 2862  A Message owns an isolated graph. A **Thread** is a Message that executes; an **L3Thread** is that executing object under the checked L3 model. The runtime schedules turns for it. This language object is distinct from the operating-system worker that happens to run it.
 2864  An ordinary method call runs inside the current Message; it does not create a separate Thread.
```

```text
 2869  A plain letter or template may be a minimal, nonexecuting `LmxMsg`. Receiving it does not start execution: a separate operation creates a new Thread. A Thread is admitted wherever a Message is required; accessing its additional execution fields requires the Thread type.
```

Что это значит: «обычный вызов» не создаёт Thread; письмо, которое не выполняется, не запускает его; «отдельная операция создаёт новый Thread» — в тексте книги она **не названа** (нет имени, которое её пишет).

### A2. Тело, ход, мешок писем, конец (15.5.1, 15.9)

```text
 2876  An executing Message has FIFO mail and at most one active turn. A turn consumes at most one admitted input. Different Messages may run concurrently. An empty mailbox alone does not complete a background algorithm; its execution mechanism keeps checking mail until a stopping condition.
```

```text
 2886  A parent manages its immediate children, listed in the reference Array `Thread.children`. Its scheduling policy determines their service order. Each child manages its own children in the same way.
```

```text
 2974  For an executing Message, only user code sets `success`. The system neither sets it to 1 nor resets it to 0, including on failure. `success = 1` is sufficient to stop the Thread at the end of the turn, and the main algorithm receives no further turn. Local child maintenance may finish according to the implementation. A plain letter is the separate case: delivery sets its `success = 1`.
 2976  An empty inbox is not success. During execution, `running = 0` may be a stop request; one flag does not prove that storage is safe to hand off.
```

### A3. `post` и его части (15.11, 15.11.1–15.11.2)

```text
 3003  `post` describes an exchange over the Message transport. An addressed call follows the common LMX rules: select a target, map arguments and results, check admission and handle declared failures.
```
```text
 3005  | Part | Purpose |
 3006  | --- | --- |
 3007  | `ask` | Explicitly addressed ordinary calls. |
 3008  | `answer` | Prepared destinations for the calls' results. |
 3009  | `timeout` | A separate setting for how long to wait. |
 3010  | `undelivered` | Handle refusal to deliver an original request before execution. |
 3011  | `unanswered` | Handle expiry of a reply wait. |
 3012  | `catch` | Handle a declared failure from the addressed call. |
```

```text
 3018  Each ask executes its selected callable once. Its one source result is sent to every explicitly prepared answer destination; each recipient then performs its own ordinary call. Ask and answer rows are not paired by position. Several asks remain independent executions and replies even when their result routes overlap.
 3020  A no-result callable produces no synthetic reply or application ACK. Grouping calls adds no join barrier, transaction, or retry. It requires no bulk optimization to preserve ordinary calls and their associations.
```

```text
 3028  | Event | Observation |
 3029  | --- | --- |
 3030  | Original request cannot be delivered | `undelivered` gets its original recipient and already formed arguments. |
 3031  | Successful source result | Its original request determines the prepared answer routes. |
 3032  | Declared throw | The associated ordinary catch receives its name and payload. |
 3033  | Wait expires | `unanswered` receives the original request's data, timing, and state. |
 3034  | An already computed answer cannot reach one destination | That answer delivery's rules apply; the source call does not become an undelivered request. |
```

```text
 3036  The timeout starts when the original letter is sent. Expiry alone neither cancels work, deletes routes, suppresses a late answer, nor releases a live arena. Subsequent action is user policy. A deliberate no-result call is not unanswered merely because no reply exists. Delivery-state inspection uses the mail API, and diagnostics do not reevaluate original argument expressions.
 3038  In DATA, `timeout: ms: time :int 500` gives the path `timeout\ms\time`. In CODE the same headed form calls `timeout`. Nested descriptions follow ordinary admission and binding rules. A handler’s input `time` and the setting `timeout\ms\time` remain distinct sources.
```

### A4. `send`, `receive`, `0` (15.11.3)

```text
 3042  `post`, `send`, and `receive` share one inbox and one publication/ownership mechanism. Direct receive supports address filtering, obtaining all available mail, and its `0` end marker. Manual and protocol processing cannot consume one letter independently twice. Receiving a letter as data does not execute its contents.
```

### A5. Пример с тремя запросами, ошибкой и таймаутом (15.11.4)

```text
 3049  One getPixel request with three answer destinations means one source execution, one original reply, and three result deliveries. Three such requests mean three executions, three original replies, and nine deliveries. Out-of-order replies still reach their own waits without user reply ordinals or totals.
 3051  If request Q2 is undelivered after its sender changes x and y, Q2's handler sees the original formed x/y. If the source throws `axisOutOfBound`, catch receives that declared payload; no color result or delivery failure is invented. If Q2 times out, the handler logs, and a result arrives later, logging alone does not suppress that result.
```

### A6. Конец хода: `sys.endturn()` (17.7)

```text
 3833  `sys.endturn()` exits to the current turn's ordinary boundary. It propagates through nested calls and runs their registered cleanups. An ordinary `catch` does not intercept this system exit. The call does not return to its site and stores no continuation to resume there.
 3835  After cleanup, normal end-of-turn processing runs. This method does not itself change `running` or `success` or declare the Message completed. If another turn is scheduled, it begins at the ordinary entry. After successful explicit compilation, that next entry uses the prepared machine update; `endturn` by itself neither detects edits nor starts checks or compilation.
```

### A7. Таблица «Thread.children» и маршрут (15.5.2, 15.17)

`Thread.children` — только название ссылочного массива: строка 2886 (выше). Маршрут `route: … send:` — данные профиля, которые «сами не выполняют вложенный send»:

```text
 3232              route: "/reports/process"
 3233          end: to
 3234          expression:
 3235              process:
 3236                  body:
 3237                      cursor: reportStore\flightLog\segment42
 3238                      range: current
 3239                      mode: readStream
 3240                  end: body
 3241              end: process
 3242          end: expression
 3259  This routing rule is profile data. A receiving expression interprets its condition and constructs the delivered Message. Merely storing the rule does not execute its nested send.
```

### A8. Строки про `send` в таблицах и руководстве

html/LMX_semantics.en.md:187 — | `send(2 + 2)` | A call with one finished argument `4` | Pass the argument and call `send` |  ← таблица записи; `send(2 + 2)` — вызов с готовым аргументом, не письмо.

`html/LMX_semantics_guide.en.md`, раздел 8.1 (строки 1455–1467), единственный код с `send:` в книге и руководстве:

```text
 1457  
 1458  Running root code or a handler can call `Example\run()`; that method's DATA remains its actual parent, Example. Accessing the root graph itself requires a reference. If child already holds a reference to an immediate child of the root, `parent(child)` returns a reference to the root. The designation R0 does not introduce a universal source name for the root; lexical paths and no-argument DATA queries do not provide that reference.
 1459  
 1460  The successful version of the Inner example in [§6.7](#data-name-and-explicit-path) can report its result from root code with:
 1461  
 1462  ```lmx
 1463  send: exit(exit_code: a; stdout: ""; stderr: "")
 1464  return
 1465  ```
 1466  
 1467  Here a is 7, so the message carries exit_code 7. In the version with Inner below const, the result-consuming call fails before reaching these lines. Sending a result does not alter the earlier call's DATA or result requirement. [Root entry](LMX_semantics.en.md#source-entry-profiles)
```

Здесь программа корня (R0) отправляет **родителю** результат; второго Thread, которому посылают вызов и который отвечает, в примере нет.

### A9. Руководство, раздел 8 (`#message-examples`, `#post-transport`)

```text
 1447  A Message with its own execution is an **actor** (Thread or L3Thread). An actor receives letters and handles them in sequence. Receiving a letter does not create another actor.
 1479  The `post` method connects a request to the recipients of its reply. `ask` specifies the request and `answer` specifies reply recipients; the originating Message retains the relationship between request and reply. Before publication, targets must be selected and arguments bound for the whole post under ordinary call rules. All answer recipients are prepared before ask is sent.
 1481  Suppose three getPixel requests are sent and each result has three answer destinations. The target executes three requests, produces three original replies and delivers those replies nine times. A failed delivery of one request does not stop the others.
 1483  On delivery failure, **undelivered** receives the original request's already prepared arguments. A declared failure is sent to the applicable catch. Timeout is measured from the original send: with a threshold of 500 ms, a reply may be observed at 512 ms, but the threshold remains 500. Such a late reply is not automatically discarded. [Post contract](LMX_semantics.en.md#thread-message-api)
```

## B. Слова автора

Порядок: сначала `dev/k3-work/finder/AUTHOR-WORDS.md`, затем записи блога (16 и 18 декабря среди них), затем удалённый журнал. Строки — дословно из файлов.

### B1. `AUTHOR-WORDS.md` (мой указатель)

- строка 151: «Никаких блокировок в аренах, в том числе «на всякий случай»; единственная синхронизация — message в ящик» (отметка «Вообще никаких локов кроме как при пер…» — в колонке цитаты).
- строка 68: «Блокировки связаны только с почтой; типы лежат в `{type value}`» — цитата в колонке «слова автора»: «Locks связаны только с почтой…».
- строка 103: «Зависший поток L3 закрывается взаимным опросом с родителем» — о зависших Thread, не о письмах.

### B2. Блог, 16 декабря (`LMX_blog/2026-12-16-mail-only-synchronization.md`)

- LMX_blog/2026-12-16-mail-only-synchronization.md:6 — продолжайте, сообщи когда найдёте причину замедления, и фиксите такое сразу. Запомни что никаких локов кроме как в почте нигде в ядре нет.
- LMX_blog/2026-12-16-mail-only-synchronization.md:10 — Не используйте Си-многопоточность, то есть сразу пишите в Message которая надстройка над выбранными Си реаизациями
- LMX_blog/2026-12-16-mail-only-synchronization.md:18 — то есть своместное чтение из массивов есть, а записи нет, больше никаких изъянов у Message нет
- LMX_blog/2026-12-16-mail-only-synchronization.md:22 — Все накладные расходы почты легко окупаются тем что вся уместная асинхронность касается довольно громоздких структур котороые сами по себе акторы

### B3. Блог, 18 декабря (`LMX_blog/2026-12-18-post-between-threads-two-kinds-of-system-operators.md`)

```text
    6  Смотри, ваша задача упроститься занчительно если интерпретатор не будет взаимодействовать с нативвнйо частью -- то есть
    7    если у одного L3 Thread будет только один режим turn и переключаться режимы будут только на endturn?
    8  ```
```

```text
   11  " Открытым остаётся один край: адрес метода, который приходит в ход извне во время работы, из данных или из письма
   12    другого Thread, а не из исходника этого хода. Я не знаю, допускает ли язык такое. Если допускает, такой метод тоже
   13    должен быть скомпилирован заранее." -- в документации все описано. Общение с другими L3Thread, их не-independent immutable частями, идет через post. Вот здесь нужно организовать чтобы используемая в L3Thread реализация почты корректно получала данные от других L3Thread -- но это тоже не интерпретатор, это просто отсутствие прямых вызовов (их очевидно делает другой поток L3Thread, результат отдает через почту). Все системные одераторы вы должны разделить на те которые зачем-то меняют какой-то свой граф (то есть не independent immutable) -- они могут наодиться только в арене самого L3Thread либо в другом L3Thread (и тогда прямо не вызываются) и те которые не могут менять свой граф так как они independent immutable -- к таким все потоки все L3Thread могут обращаться одновременно. Запишите это и задай вопросы если тебе что-то не понятно
   14  ```
   15  
```

Из того же файла, вторая цитата (строка ~13, целиком): «Общение с другими L3Thread, их не-independent immutable частями, идет через post.» — это слова автора; «Все системные одераторы вы должны разделить…» — тоже автор, строка обрывается в файле.

### B4. Блог, 18 декабря, «имена» (`LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md`)

- LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md:17 — заведите одну единственную таблицу address->name в своем Thread и ВСЕ! Можно independent immutable какие-то части -- делайте, нельзя --не делайте пока, отдавайте через message эти имена
- LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md:21 — Вы же тестировали почту и L3 Thread -- так делайте все по акторам. НЕ СУЙТЕ В КАЖДЫЙ АКТОР ВСЕ ЯДРО!!!!!! ЯДРО САМО ПОДЕЛЕНО НА АКТОРЫ!!!!
- LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md:45 — мы должны ядро написать в многопточной парадигме акторов чтобы потом никакие стандартные задачи не требовали ручной работы с потоками и чтоб каждый актор не превращался в независимое приложение в котором "все свое"

### B5. Удалённый журнал (`git show 3324c44b8^:…`, отдельно от блога)

- `LMX_blog/2026-11-10.md:169–181` (раздел «Переименования»): «Сделай переименования в дркументах и в коде: getType -> typeof; sendMessage -> send; receiveMessage -> receive» — слова автора; «Текущее имя вспомогательного ресивера — `sys\typeof`; почтовые ресиверы — `send` и `receive`» — наш текст журнала.
- `LMX_blog/2026-11-10.md:75–91` (текст автора): «Кажется я нашел еще баг а архитектуре … timeout: ms: int: time 500 … timeout: ms: int: time #объявляет что ли ms как int со значением равным какому-то time?» — пример формы `timeout` из слов автора.
- `LMX_blog/2026-11-18.md:224–230` (ответ автора): «Из этой группы убери все ресиверы который принимают только один аргумент» — группа ресиверов `parent`, `typeof`, `sys\`, `throw`, `send`.

## C. Что есть в коде и примерах

### C1. Программы в `lmx-dev/kernel-3/tests` (программный текст, не записи ядра)

Таблица «форма → файлы → ожидаемый исход (`tools/lmx_dev/acceptance_cases.tsv`)»:

| форма | где в тестах | исход в приёмке |
|---|---|---|
| `sys.endturn()` | `endturn_deep.lm2:7`, `endturn_not_reached.lm2:9`, `endturn_past_catch.lm2:11`, `mail_admit.lm2:71`, `turn_lent.lm2:153`, `turn_lent_root.lm2:70` | `endturn_deep` 0, `endturn_past_catch` 0, `endturn_not_reached` 9 (строки acceptance_cases.tsv:442–444); `turn_lent` 0 (:457), `turn_lent_root` 0 (:467) |
| `ask:` как имя метода (не форма `post`) | `running_continue.lm2:7`, `running_endless.lm2:7`, `running_nested.lm2:7`, `running_operation.lm2:7`, `omitted_under_shadow.lm2:6`, `translate_asked.lm2:12` | 0 у всех (:446–449, :458, :466) |
| `post:`, `send:`, `receive:`, `answer:` (блоки книги), `timeout:`, `undelivered:`, `unanswered:`, `lmx_thread`, `lmx_message` как форма программы | **нет** (в `lmx-dev/kernel-3/tests` — 0 таких строк; `unanswered:` в `executor.lm2:310` — имя метода внутри R0) | — |
| `post(…)`, `send(…)`, `post :size_t` как вызовы **ядра** (`Service\…\post`, `ExecutorMail\…\send`, `Deliver\…\post`) | `mail.lm2:310, 316, 418, 433, 450`; `executor_mail.lm2:83, 99, 103, 110, 118`; `parser_random.lm2:462` (переменная `post`) | не примеры: это функции ядра |

`lmx-dev/kernel-3/tests/turn_lent.lm2:1–12` (шапка): «R0 starts a runner B and a child A … A's first turn builds a letter for B, lends its turn to B … and ends with sys.endturn()» — программа с двумя Thread, которые шлют письма через ядро (`Schedule\item_runner_letter_donor\lend`, `Schedule\item_to_int_lent\returned`), а не через формы книги.

### C2. `dev/k3-work/examples/programs` (114 файлов)

Формы `post:`, `send:`, `receive:`, `ask:`, `answer:`, `endturn` — **0 файлов** (поиск по всему каталогу). `catch:` есть в `e089.lm2:9`, `e090.lm2:9`, `e096.lm2:22`, `e098.lm2:24,30,35` — это не письма.

### C3. Наше: `docs/runtime_server/examples/*.lmx` (формы, без выводов)

- `03_local_messages.lmx:10–16`: `post:` → `ask:` (`service\submitText(source := source)`), `answer:` (`sink\Receiver\accept`), `catch:`; `:24` то же с `submitGraph`.
- `06_hot_replace.lmx:32–37`: `post:` → `ask:`, `answer:`, `catch:`.
- `07_stop_and_late_receipt.lmx:10–11`: `post:` → `ask:`.
- `02_user_ask.lmx:11–12`: `ask:` — метод агента, внутри `LmxServerAgent\ask(…, timeoutMs …)`.
- `01`, `04`, `05`: форм нет.

### C4. Наше: `docs/spec/patterns` (LMX-примеры, `.lm2`/`.lm3`/`.lmx`; 32 файла)

- `06_async_and_messages/examples/lmx/061_active_object.lm3:4–7` — полностью: `ClientMessage:` с `post:` / `ask:` / `answer:` и `service\compute(value := 6)`; `ServiceMessage` с методом `compute:` (`return: value * 2`). Это единственный пример, где есть программа-клиент и отдельный адресат, отвечающий на вызов; он **наш**, в книге такого нет.
- `06_async_and_messages/examples/lmx/058_thread_pool.lm3`, `059_producer_consumer.lm3`: `post:`, `ask:`.
- `05_cloud_and_resilience/examples/lmx/054_competing_consumers.lm3`, `087_backpressure.lm3`, `044_sidecar.lm3`: `post:`, `ask:` (`answer:` в 054).
- `05_cloud_and_resilience/extended_comparisons/source/lmx/097_retry_library_implementation_generalized.lm3`: `post:`, `ask:`, `answer:`, `timeout:`, `unanswered:`, `undelivered:` — все формы книги в одном файле.
- `05_cloud_and_resilience/…/042_api_gateway.lm3`, `045_ambassador.lm3`, `…/045_ambassador_async.lm3`: `post(`.
- `04_events_and_consistency/examples/lmx/057_claim_check.lm3`: `send:`. `06_async_and_messages/examples/lmx/064_future_promise.lm3`: `send(`.

## D. Что говорят переводчик и интерпретатор (`lmx-dev/kernel-3/kernel`)

Слов `post`, `send`, `receive`, `ask`, `answer`, `timeout`, `undelivered`, `unanswered`, `lmx_thread`, `lmx_message` **как кавычечных имён форм** в `walk.lm2`, `unit.lm2`, `interpreter.lm2`, `operations.lm2`, `sys.lm2` и остальных нет: поиск `"post"`, `"send"`, `"receive"`, `"ask"`, `"answer"` пуст. Есть только имена методов ядра, которые называются так же:

### D1. Ядерные приёмники `send:` и `post:` (не формы программы)

```text
   52              @KernelLmx: postman letter destination
   53              donor :@KernelArena
   54              return: int
   55              send:
   56                  if: arena = 0 || letter = 0 || postman_destination_to_int\step(postman destination) = status\invalid
   57                      return: status\invalid
   58                  next :@KernelLmx postman_destination_to_ref_lmx\next(postman destination)
   59                  if: next = 0
   60                      return: status\refused
   61                  if: ThreadMail\arena_item_target_donor_queue\accept(arena next letter donor Post\lane\inbox) != Post\status\ok
```

```text
  158              @KernelLmx: service letter
  159              donor :@KernelArena
  160              return: int
  161              post:
  162                  fields :@DeliverServiceFields service_to_ref_DeliverServiceFields\fields(service)
  163                  if: fields = 0 || Deliver\letter\read(letter) = 0
  164                      return: status\invalid
  165                  postman :@KernelLmx
  166                  postman := (cast: (@KernelLmx) (fields\postman)@)
  167                  arena :@KernelArena Thread\item_to_ref_KernelArena\arena(postman)
```

```text
   96                      sys.changeParent(environment payload)
   97                      return: arena_sender_payload\create(arena sender payload)
   98                  ---
   99              post:
  100                  fields :@ExecutorFields Executor\item_to_ref_ExecutorFields\fields(item)
  101                  if: fields = 0 || (fields\state)@ != Executor\state\opened || argc < 1 || argv = 0
  102                      return: 1
  103                  @KernelArena:
  104                      parent_arena := (cast: (@KernelArena) (fields\parent_arena)@)
  105                      donor := Message\canonical_chunk_size\open((cast: (@KernelArena) (fields\canonical)@) parent_arena\chunk_size)
```

```text
  150              error :@char
  151              error_count :size_t
  152              return: @KernelLmx
  153              send:
  154                  fields :@ExecutorFields Executor\item_to_ref_ExecutorFields\fields(item)
  155                  if: fields = 0 || (fields\state)@ != Executor\state\opened
  156                      return: 0
  157                  @KernelArena:
  158                      parent_arena := (cast: (@KernelArena) (fields\parent_arena)@)
```

Эти методы принимают ядерные аргументы (`letter`, `destination`, `donor`) и вызываются ядром; программа LMX их не записывает по форме книги. Ответ по вопросу «берёт ли форму» — **нет**: это ядерные функции с такими именами, не разбор формы.

### D2. `sys.endturn` и `sys.translate`

```text
   27              return: Writer\arena_structure\text(arena operand)
   28          # The end of the current turn (html/LMX_semantics 17.7): exits to the ordinary boundary of the turn through every nested call; no `catch` meets it, and the call does not return to its site.
   29          endturn:
   30              Thread\turn_to_int\end()
   31              return: 0
   32          # `sys.translate(@S)` (LMX_semantics :3778): the diagnostics of the calls of the Structure S, an ordinary Structure with `l1` and `errors`; each row of `errors` holds rule, node and
   33          # its number (11 a refusal, 14 a fault of the translator, 15 not written yet). `l1` (only without errors) holds the methods of S and its own root, a prototype line for each method of the program
   34          # they call, and for now the declarations of the whole program. Written with S alone: the translator gives the arena of the current Thread
```

```text
 1468                      return: casted()
 1469                  if: Printer\arena_name_word\equals(arena word "sizeof") != 0
 1470                      return: sized()
 1471                  if: Printer\arena_name_word\equals(arena word "sys.endturn") != 0 && length(holder) = 0U
 1472                      return: Interpreter\flows\ended
 1473                  if: Printer\arena_name_word\equals(arena word "length") != 0 && length(holder) = 1U
 1474                      measured :@byte Interpreter\state_slot_to_ref_byte\arrayed(state (cast: (@@) holder\storage))
 1475                      if: measured != 0
 1476                          said :@StaticValue state\answer
 1477                          said\state := Static\states\known
 1478                          said\negative := 0
```

```text
  430              # name: a program that went on would answer as if it had ended
  431              end:
  432                  fields :@ThreadFields item_to_ref_ThreadFields\fields(Thread\ref_lmx\current())
  433                  if: fields = 0 || (fields\landing)@ = 0
  434                      Platform\text\abort("lmx: sys.endturn where no turn runs\n")
  435                      return: status\invalid
  436                  point :@c.jmp_buf (cast: (@c.jmp_buf) (fields\landing)@)
  437                  c.longjmp(point@, 1)
  438                  return: status\ok
  439          work_to_int:
  440              return: int
  441              # the budget of a method is spent: the flag of the current Thread is read once. While it runs, the budget is full again; a Thread asked to stop leaves its turn here, by the way of
  442              # sys.endturn. Between the operations of the program every record of the system is whole: so the check stands in the loops of the program and never in the system's own
  443              again:
  444                  fields :@ThreadFields item_to_ref_ThreadFields\fields(Thread\ref_lmx\current())
  445                  if: fields = 0 || (fields\landing)@ = 0 || Memory\flag\load(fields\running) != 0
```

`interpreter.lm2:1471` распознаёт слово `sys.endturn` без аргументов как конец хода (`Interpreter\flows\ended`); `thread.lm2:430–445` выполняет переход на точку возврата (`c.longjmp`), если ход открыт, иначе — `Platform\text\abort`.

### D3. `catch` (единственная форма из блока книги, которую разбор называет)

- `walk.lm2:2764` — `Walk\lmx_text_to_int\among(label "catch")` (метка в вызове);
- `walk.lm2:5678` — `among(name "catch")`; `walk.lm2:13445`, `13481` — `Names\arena_bytes_count\intern(arena "catch" 5U)`;
- `interpreter.lm2:2264` — `Printer\arena_name_word\equals(arena word "catch")`.

### D4. Что переводчик говорит «не написано» для форм нити

Для форм `post`, `send`, `receive`, `ask`, `answer`, `timeout`, `undelivered`, `unanswered`, `lmx_thread`, `lmx_message` в `walk.lm2` и `unit.lm2` **нет** сообщения «a form is not written yet» с этими именами: `Walk\state_form_to_int\note` и `state_rule_to_int\refuse` вызываются только с другими словами (`"sign"` в `walk.lm2:8708`, `"depth"`, `"array_element"` и др.). Поэтому по чтению переводчик **не называет эти формы как «не написанные»**; что он сделает с программой, где блок `post:` стоит в теле метода, по чтению не проследил — нужен прогон.

## Три строки

1. В книге полного примера «программа с вторым Thread, которому послан вызов, и который отвечает» **нет**. Ближайшее: `html/LMX_semantics_guide.en.md:1463` (корень R0 шлёт `send: exit(…)` родителю, без ответа второго Thread), и прозаические примеры в `LMX_semantics.en.md:3048–3055` и `LMX_semantics_guide.en.md:1479–1483`. Полный пример с ответом — только у нас: `docs/spec/patterns/06_async_and_messages/examples/lmx/061_active_object.lm3`.
2. Из форм раздела A тесты `lmx-dev/kernel-3/tests` используют **только `sys.endturn()`** (шесть программ: `endturn_deep`, `endturn_not_reached`, `endturn_past_catch`, `mail_admit`, `turn_lent`, `turn_lent_root`); `post`, `send`, `receive`, `ask` (как форма), `answer` (как блок), `timeout`, `undelivered`, `unanswered`, `lmx_thread`, `lmx_message` в тестах как формы программы не встречаются.
3. Переводчик и интерпретатор **не называют** формы `post`, `send`, `receive`, `ask`, `answer`, `timeout`, `undelivered`, `unanswered`, `lmx_thread`, `lmx_message` как «не написанные»: слова не встречаются в сообщениях об отказе. `sys.endturn` распознан (`interpreter.lm2:1471`), `catch` — тоже (`walk.lm2:2764`, `5678`).

Оговорки: раздел C1 взят из grep по `tests/*.lm2`, номера строк — проверены по файлам; «что делает переводчик с `post:`» по чтению не выяснено.
