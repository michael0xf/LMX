# Таблица «старый путь → новый путь» для групп черновика ядра (OPUS-PLAN-FIRST-G-20261206-H7)

- Request ID: OPUS-PLAN-FIRST-G-20261206-H7, шаг 1 порядка из [GROUP-NAMES.md](../../../design/plan-first-item/GROUP-NAMES.md) (0bc3728e7).
- Только чтение. Ядро и тесты не менялись. Таблица строится по тексту HEAD (`git show HEAD:<путь>`), не по рабочей копии.
- Построчная таблица: [group-names-table-20261206.tsv](group-names-table-20261206.tsv) (477 строк, по одной на группу, 25 колонок).
- Разбор: модель транслятора `lmx-dev/bootstrap/model.py` (`analyze`) на тексте HEAD, без запуска LMX. Каталог `query_catalogue` в этом проходе не использован: публикация не получена (см. «Пределы»).

## Что покрыто

- Файлы HEAD: 38 в `kernel/` и 14 в `tests/`. В ветке `kernel/` на HEAD 38 файлов `.lm2`, а не 39: файл `gate.lm2` в HEAD отсутствует, он есть только в рабочей копии Соннета (незакоммичен). Таблица его не содержит; добавить после коммита.
- Группы: 477 = 52 корня пакетов + 425 вложенных групп (методы в счёт не входят).
- Строки помечены `recheck_after_b2 = yes`, если модуль из списка Б2 (`platform`, `process_deadline`, `running_work`, `running_lane`, `layout`, `executor_mail`) или файл `tests/executor_mail.lm2`: 83 строк. Для них нужен пересчёт на дереве после Б2.

## Как применены правила «Имя группы» 1–8

- **Группа и метод.** Метод — блок без вложенных блоков с исполняемым оператором (`if`, присваивание, вызов, `return` с выражением). Группа — остальное. Транслятор помечает методы по вызову, поэтому его флаг не годится; использован синтаксический признак. Сверка с ролями каталога 17:08 для 25 модулей: 433 совпадения из 462 сравнённых; 29 расхождений — блоки с `return <выражение>`, которые ни разу не вызываются (каталог назвал их группами). Это вопрос к Опусу: относить ли их к методам (в таблице — метод). 43 имени из снимка 17:08 в HEAD не найдены (переименованы или удалены Б1/Б4).
- **Правило 1.** Корень пакета (52) имя сохраняет.
- **Правило 6 раньше правила 2.** Набор констант — группа без методов и подгрупп, все DATA с начальными значениями: сохраняет имя (61). Это ограничивает правило 2 для групп, где все входы имеют значения по умолчанию.
- **Правило 2.** Имя = имена DATA группы в написанном порядке через `_` (354). Вход — это DATA группы (не локаль метода).
- **Правило 5.** Группа без DATA с результатом: имя = тип результата (10). Пример: `Clock\wide` → `Clock\uint64_t`.
- **Правило 3.** Слияние: одинаковые срезы DATA, результат и начальные данные у сестёр одного родителя. Цель слияния — первая по написанию. Слияний 9. Блокировка, если совпадает имя метода (спорные C1, C5, C7, C9, C11).
- **Правило 4.** Суффикс `_to_<результат>` добавляется, если сестры с одинаковым именем различаются типами и у всех есть объявленный результат (71 строк). Иначе случай в спорные: результата нет (C3, C4, C6, C8) или типы совпадают (C2, C10).
- **Правило 8.** Имя, совпадающее с методом группы или с `node`/`length`, в таблице не найдено; спорные строки в C1–C11 — только по правилам 3 и 4.
- **Вложенные помощники (0.3).** Группа, на которую все ссылки идут из одной соседней группы, предлагается вложить туда. Ссылки ищутся текстом HEAD: в своём файле — голое имя перед `\` или `(`, в других — `родитель\имя`. Результат: 72 кандидатов. Из них 32 совпали с кандидатами снимка 17:08 (X2 «вложить» на семантических ссылках); 40 только по тексту — голые имена вроде `round`, `pair`, `control` дают ложные совпадения; 5 кандидатов 17:08 текст не подтвердил. Решить вложения можно только после пересчёта каталога на устоявшемся дереве.

## Счёт ссылок

- Колонки `refs_total_text_head` и `refs_bare_total` в TSV: число строк HEAD (во всех файлах `kernel/` и `tests/`), где встречается путь «родитель\имя» (`refs_total_*`) или голое имя перед `\` или `(` (`refs_bare_*`), без строки заголовка самой группы. Имена, которые есть у нескольких групп, отмечены `refs_bare_ambiguous`: 200 строк.
- Это текстовый счёт, а не семантический; он завышает для коротких имён и занижает для относительных ссылок. Точный счёт — через каталог на устоявшемся дереве (при фиксе).

## 2. Спорные строки (решает Опус)

| № | Группы (файл:строка) | Правило | Причина и что нужно решить |
| --- | --- | --- | --- |
| C1 | Arena\address (arena.lm2:147) и Arena\value (arena.lm2:153) | Rule 3 | Срез DATA совпадает (`arena: @c.KernelArena`, `address`), метод `owns` в обеих. Слияние блокирует совпадение имени метода. Оставить обе группы: им нужно одно имя `arena_address` (правило 4 не различает, см. C2). Решение: какое имя дать второй. |
| C2 | те же две группы | Rule 4 | Типы и результат совпадают, поэтому `_to_<тип результата>` не применяется: правило не различает. Итог — одинаковое имя у двух групп одного родителя. Решение автора. |
| C3 | Collection\weak (collection.lm2:374) и Collection\pruning (collection.lm2:438) | Rule 4 | Имя `state_head` у обеих, типы различаются, а результат не объявлен у них обеих. `_to_<результат>` не определён, суффикс не добавлен. Решение: результат или иное правило. |
| C4 | семь групп layout.lm2:195, 198, 201, 204, 207, 210, 213 (`lmx_alignment`, `KernelPointerAlignment`, `KernelSizeAlignment`, `KernelDoubleAlignment`, `KernelIntAlignment`, `KernelUnsignedAlignment`, `KernelLongAlignment`) | Rule 4 | Одинаковые входы `prefix`, `value`, без результата; типы различаются. Правило 4 требует `_to_<результат>`, его нет. Правило 6 тоже не применяется: у них не все DATA с начальными значениями (проверить в тексте). Решение: имя по входам (`prefix_value`) с суффиксом или по владельцу (выравнивание). |
| C5 | Ownership\chains (ownership.lm2:85), Ownership\reserves (ownership.lm2:99), Ownership\absents (ownership.lm2:113) | Rule 3 | Срез `destination`, `source` совпадает, метод `append` в каждой. Слияние блокирует имя метода. Решение: объединить с переименованием метода или оставить три группы. |
| C6 | Ownership\pair (ownership.lm2:6) с тремя группами C5 | Rule 4 | Имя `destination_source` у всех четырёх. У `pair` результат `int`, у трёх других результата нет: `_to_<результат>` определён только для `pair`. Решение: суффикс для всех или имя без суффикса. |
| C7 | Post\nodes (post.lm2:267), Post\receive (post.lm2:318), Post\cursor (post.lm2:469) | Rule 3 | Срез `arena`, `box` совпадает. Метод `take` у `nodes` и `receive` — блокирует их слияние. `cursor` (метод `open`) по имени метода не блокирован, но набор общий. Решение: слить `cursor` отдельно или не сливать всё. |
| C8 | Post\admission (post.lm2:217) и Post\completion (post.lm2:348) | Rule 4 | Имя `arena_target` у обеих, типы различаются, результат объявлен не у обеих. `_to_<результат>` не определён. Решение автора. |
| C9 | RuntimeRecords\shape (runtime_records.lm2:4) и RuntimeRecords\array (runtime_records.lm2:16) | Rule 3 | Срез `arena`, `parent`, `count` совпадает, метод `create` в обеих. Слияние блокирует имя метода. |
| C10 | те же две группы | Rule 4 | Типы одинаковы, суффикс не различает. Имя `arena_parent_count` у обеих. Решение автора (как C1, C2). |
| C11 | восемь групп OwnershipCheck (ownership.lm2:83, 150, 194, 258, 297, 333, 382, 442): merge, retained, transition, outside, plain_external, shared_root, orphan, cascade | Rule 3 | Срез `canonical` совпадает, метод `run` во всех. Слияние блокирует имя метода. Имя `canonical_to_int` (правило 4 добавило суффикс из-за другой группы того же родителя с иным типом). Решение: объединить с переименованием `run` или оставить восемь групп. |

Правило 8 спорных строк не дало. Правило не решает: C2, C10 (одинаковые срезы без различимого суффикса), C1 (вторая группа без имени), C4 (набор без результата при разных типах).

## 3. Типы сигнатур и поля `API`, которые меняются с переименованием

Найдено 37 упоминаний `@Группа\имя` в типах сигнатур и 25 форм `Имя :: @группа` в своём файле для переименованных групп. Ещё 55 совпадений по имени в других файлах; они не отнесены к группе и в счёт не входят.

| файл:строка | старый путь | новый путь | форма | текст строки |
| --- | --- | --- | --- | --- |
| calls.lm2:60 | `Calls\bridge` | `Calls\payload` | signature/type @Calls\bridge | `@Bridge: bridge @Calls\bridge\body` |
| calls.lm2:75 | `Calls\bridge` | `Calls\payload` | signature/type @Calls\bridge | `@Bridge: bridge @Calls\bridge\host` |
| deliver.lm2:18 | `Deliver\service_query` | `Deliver\service_address` | signature/type @Deliver\service_query | `@Find: find @Deliver\service_query\find` |
| deliver.lm2:17 | `Deliver\transport` | `Deliver\service_letter_donor` | signature/type @Deliver\transport | `@Send: send @Deliver\transport\post` |
| deliver.lm2:19 | `Deliver\service_call` | `Deliver\service_to_int` | signature/type @Deliver\service_call | `@Turn: turn @Deliver\service_call\turn` |
| manager.lm2:9 | `Manager\control` | `Manager\item_to_int` | signature/type @Manager\control | `@Init: init @Manager\control\init` |
| manager.lm2:10 | `Manager\pair` | `Manager\item_schedule` | signature/type @Manager\pair | `@Pair: add @Manager\pair\add` |
| manager.lm2:11 | `Manager\pair` | `Manager\item_schedule` | signature/type @Manager\pair | `@Pair: remove @Manager\pair\remove` |
| manager.lm2:12 | `Manager\reference` | `Manager\item_to_lmx` | signature/type @Manager\reference | `@Take: take @Manager\reference\take` |
| manager.lm2:13 | `Manager\members` | `Manager\item_to_size_t` | signature/type @Manager\members | `@Count: count @Manager\members\count` |
| manager.lm2:14 | `Manager\cycle` | `Manager\item_now` | signature/type @Manager\cycle | `@Step: step @Manager\cycle\step` |
| manager.lm2:15 | `Manager\round` | `Manager\API\item_ticks_now` | signature/type @Manager\round | `@Round: round @Manager\round\run` |
| manager_running.lm2:3 | `RunningManager\control` | `RunningManager\API\item_to_int` | signature/type @RunningManager\control | `@Manager\Init: init @RunningManager\control\init` |
| manager_running.lm2:4 | `RunningManager\pair` | `RunningManager\API\item_schedule` | signature/type @RunningManager\pair | `@Manager\Pair: add @RunningManager\pair\add` |
| manager_running.lm2:5 | `RunningManager\pair` | `RunningManager\API\item_schedule` | signature/type @RunningManager\pair | `@Manager\Pair: remove @RunningManager\pair\remove` |
| manager_running.lm2:6 | `RunningManager\reference` | `RunningManager\API\item_to_lmx` | signature/type @RunningManager\reference | `@Manager\Take: take @RunningManager\reference\take` |
| manager_running.lm2:7 | `RunningManager\members` | `RunningManager\API\item_to_size_t` | signature/type @RunningManager\members | `@Manager\Count: count @RunningManager\members\count` |
| manager_running.lm2:8 | `RunningManager\cycle` | `RunningManager\item_now` | signature/type @RunningManager\cycle | `@Manager\Step: step @RunningManager\cycle\step` |
| manager_running.lm2:9 | `RunningManager\round` | `RunningManager\API\item_ticks_now` | signature/type @RunningManager\round | `@Manager\Round: round @RunningManager\round\run` |
| post.lm2:22 | `Post\owned` | `Post\arena_box_to_int` | signature/type @Post\owned | `@Close: close @Post\owned\close` |
| post.lm2:19 | `Post\interface_accept` | `Post\API\arena_box_target_queue` | signature/type @Post\interface_accept | `@Accept: accept @Post\interface_accept\call` |
| post.lm2:20 | `Post\interface_take` | `Post\API\box_queue_to_lmx` | signature/type @Post\interface_take | `@Take: take @Post\interface_take\call` |
| post.lm2:21 | `Post\interface_count` | `Post\box_queue_to_size_t` | signature/type @Post\interface_count | `@Count: count @Post\interface_count\call` |
| thread.lm2:8 | `Thread\context` | `Thread\lmx` | signature/type @Thread\context | `@Current: current @Thread\context\current` |
| thread.lm2:5 | `Thread\control` | `Thread\item_to_int` | signature/type @Thread\control | `@Call: enter @Thread\control\enter` |
| thread.lm2:6 | `Thread\control` | `Thread\item_to_int` | signature/type @Thread\control | `@Call: leave @Thread\control\leave` |
| thread.lm2:7 | `Thread\control` | `Thread\item_to_int` | signature/type @Thread\control | `@Call: running @Thread\control\running` |
| thread_mail.lm2:8 | `ThreadMail\incoming` | `ThreadMail\arena_item_target_donor_queue` | signature/type @ThreadMail\incoming | `@Accept: accept @ThreadMail\incoming\accept` |
| thread_mail.lm2:9 | `ThreadMail\outgoing` | `ThreadMail\item_queue_to_lmx` | signature/type @ThreadMail\outgoing | `@Take: take @ThreadMail\outgoing\take` |
| thread_mail.lm2:10 | `ThreadMail\population` | `ThreadMail\item_queue_to_size_t` | signature/type @ThreadMail\population | `@Count: count @ThreadMail\population\count` |
| thread_mail.lm2:11 | `ThreadMail\owned` | `ThreadMail\arena_item` | signature/type @ThreadMail\owned | `@Close: close @ThreadMail\owned\close` |
| mail.lm2:209 | `MailCheck\matching` | `MailCheck\owned\arena_payload_model_answer` | signature/type @MailCheck\matching | `if: ThreadMail\receiving\select(arena; thread; wanted; @MailCheck\matching\accep` |
| places.lm2:26 | `PlacesCheck\shared` | `PlacesCheck\x` | signature/type @PlacesCheck\shared | `if: original != nested || original = @PlacesCheck\shared\x` |
| running.lm2:116 | `RunningCheck\work` | `RunningCheck\argument` | signature/type @RunningCheck\work | `@c.lmx: work RunningWork\work\start(arena, @RunningCheck\work\run)` |
| thread.lm2:7 | `ThreadCheck\host` | `ThreadCheck\bindings\lexical` | signature/type @ThreadCheck\host | `@Host: answer @ThreadCheck\host\answer` |
| thread.lm2:8 | `ThreadCheck\host` | `ThreadCheck\bindings\lexical` | signature/type @ThreadCheck\host | `@Host: success @ThreadCheck\host\success` |
| thread.lm2:9 | `ThreadCheck\body` | `ThreadCheck\bindings\arena_lexical_result` | signature/type @ThreadCheck\body | `@Body: fail @ThreadCheck\body\fail` |
| calls.lm2:4 | `Calls\bridge` | `Calls\payload` | API form :: bridge | `Bridge :: @bridge` |
| deliver.lm2:14 | `Deliver\service_query` | `Deliver\service_address` | API form :: service_query | `Find :: @service_query` |
| deliver.lm2:13 | `Deliver\transport` | `Deliver\service_letter_donor` | API form :: transport | `Send :: @transport` |
| deliver.lm2:15 | `Deliver\service_call` | `Deliver\service_to_int` | API form :: service_call | `Turn :: @service_call` |
| manager.lm2:2 | `Manager\control` | `Manager\item_to_int` | API form :: control | `Init :: @control` |
| manager.lm2:3 | `Manager\pair` | `Manager\item_schedule` | API form :: pair | `Pair :: @pair` |
| manager.lm2:4 | `Manager\reference` | `Manager\item_to_lmx` | API form :: reference | `Take :: @reference` |
| manager.lm2:5 | `Manager\members` | `Manager\item_to_size_t` | API form :: members | `Count :: @members` |
| manager.lm2:6 | `Manager\cycle` | `Manager\item_now` | API form :: cycle | `Step :: @cycle` |
| manager.lm2:7 | `Manager\round` | `Manager\API\item_ticks_now` | API form :: round | `Round :: @round` |
| post.lm2:17 | `Post\owned` | `Post\arena_box_to_int` | API form :: owned | `Close :: @owned` |
| post.lm2:14 | `Post\interface_accept` | `Post\API\arena_box_target_queue` | API form :: interface_accept | `Accept :: @interface_accept` |
| post.lm2:15 | `Post\interface_take` | `Post\API\box_queue_to_lmx` | API form :: interface_take | `Take :: @interface_take` |
| post.lm2:16 | `Post\interface_count` | `Post\box_queue_to_size_t` | API form :: interface_count | `Count :: @interface_count` |
| process_deadline.lm2:5 | `ProcessDeadline\execution` | `ProcessDeadline\bound\payload` | API form :: execution | `Entry :: @execution` |
| running_work.lm2:4 | `RunningWork\arguments` | `RunningWork\argument` | API form :: arguments | `Call :: @arguments` |
| running_work.lm2:5 | `RunningWork\execution` | `RunningWork\creation\payload` | API form :: execution | `Bridge :: @execution` |
| thread.lm2:3 | `Thread\context` | `Thread\lmx` | API form :: context | `Current :: @context` |
| thread.lm2:2 | `Thread\control` | `Thread\item_to_int` | API form :: control | `Call :: @control` |
| thread_mail.lm2:2 | `ThreadMail\incoming` | `ThreadMail\arena_item_target_donor_queue` | API form :: incoming | `Accept :: @incoming` |
| thread_mail.lm2:3 | `ThreadMail\outgoing` | `ThreadMail\item_queue_to_lmx` | API form :: outgoing | `Take :: @outgoing` |
| thread_mail.lm2:4 | `ThreadMail\population` | `ThreadMail\item_queue_to_size_t` | API form :: population | `Count :: @population` |
| thread_mail.lm2:5 | `ThreadMail\owned` | `ThreadMail\arena_item` | API form :: owned | `Close :: @owned` |
| thread.lm2:4 | `ThreadCheck\host` | `ThreadCheck\bindings\lexical` | API form :: host | `Host :: @host` |
| thread.lm2:5 | `ThreadCheck\body` | `ThreadCheck\bindings\arena_lexical_result` | API form :: body | `Body :: @body` |

## 4. Итоги

| Показатель | Число |
| --- | --- |
| Групп до (477 = 52 корня + 425 вложенных) | 477 |
| Правило 1: корни пакетов, имя сохраняется | 52 |
| Правило 6: наборы констант, имя сохраняется | 61 |
| Переименований (правило 2) | 338 |
| Переименований (правило 5, по типу результата) | 10 |
| Из переименований — с суффиксом `_to_` (правило 4) | 71 |
| Слияний (правило 3) | 9 |
| Групп после слияний | 468 |
| Вложений (0.3), текстовые кандидаты | 72 (из них 32 подтверждены снимком 17:08) |
| Спорных строк | 11 (на 37 группах) |

Переименования, слияния и вложения считаются отдельно. Вложение не меняет число групп, только путь.

## Пределы

- Каталог не опубликован (два запуска `catalogue_build` в `20261206-174626-40d95d9a8cc5` и `20261206-180155-10897671d9f2` закончились `indeterminate`: входы менялись). Счёт ссылок — текстовый, по HEAD. Вложения — текстовые, требуют пересчёта каталога.
- Разбор HEAD — моделью транслятора; она принимает все 52 файла без ошибок. Если на дереве после Б2 появятся конструкции, которые модель не принимает, таблицу нужно будет пересобрать.
- Строки файлов из Б2 помечены `recheck_after_b2`; их данные взяты с HEAD и могут измениться.
- Спорные строки не решены: по ним таблица не может быть применена до решения.
