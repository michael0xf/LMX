# Перенос действующего ядра в новую семантику

База исходников — **`74a9cd6c880d872e2c3d12a605a213e89b4c9995`**. Донор — эффективное
дерево прежней линии, которое составляет
[`start_pf_s5.sh`](../../dev/leaf_writer/opus/l1/start_pf_s5.sh). Опись находится в
[module-ledger.json](module-ledger.json): для каждого модуля сохранены путь донора, Git blob,
SHA-256, цепочка наложений, прежняя запись описи и конкретные новые API.

Новый код находится в [kernel/](kernel/), его программы проверок — в [tests/](tests/).
`src/` предназначен для принятой сборки. Договор преобразования задают
[инструкция по L2/L3](../../docs/spec/L2_L3_CODING_INSTRUCTION.md#from-c-scheme),
[CORE](../../docs/spec/CORE.md#base-contracts) и
[физические записи](../../docs/spec/kernel-implementation.en.md#value-record).

## Как восстановить донора

Рецепт берёт только зафиксированные Git-объекты. `tree1c/` содержит базовое дерево и
`inputs.sha256`; отсутствующий в нём файл поступает из закреплённого base stage с проверкой
этого SHA. Затем [`overlay_tree.py`](../../dev/leaf_writer/opus/l1/overlay_tree.py) накладывает
следующие каталоги в указанном порядке:

1. `dev/leaf_writer/{sonnet,helper,haiku}/l1_3/`;
2. `dev/pointer_forms/{sonnet,helper,haiku}/` — их деревья `src/` и `tools/`;
3. `dev/pointer_forms/{sonnet,helper,haiku}/s5/`.

В каждой строке порядок исполнителей — `sonnet`, `helper`, `haiku`; более поздний файл
заменяет более ранний. `LW_EXTRA_OVERLAY` для этой описи пуст. Дополнительный путь принимается
рецептом через `NEW-FILES.txt` соответствующего слоя. При реконструкции следует повторить
эти правила, а не объединять произвольные рабочие каталоги `dev/`.

В области `src/l2src/*.lm2` получено **78 поддерживаемых модулей**: 76 общих с `selfbuild/`,
из них 32 имеют другой Git blob, и два дополнительных — `convert_impl.lm2` и
`l2_graph_emit.lm2`. Для 36 эффективных модулей путь описи остался в `selfbuild/`: их SHA-256
побайтно совпал с записью базового `tree1c/inputs.sha256`. В данном случае это проверенный
доступный экземпляр закреплённого содержимого base stage.

Число 98 в [разборе Fable](../../design/astra/from_fable_to_astra_about_kernel_redesign.md)
относится к сборке `win-s5-19`, включая 20 модулей проверок. Здесь измерена область
поддерживаемых runtime-исходников. Сам прежний build и его 20 порождённых модулей заново
не выполнялись; их исторический результат не считается проверкой нового ядра.

Доставка имеет отдельный донор прежнего L1: `dev/l2src_sandbox/lmx_deliver.lm1`;
его header печатает `tools/build.lm2:decl_deliver` действующего слоя s5. Он сохранён
в `routing_donors` ledger с отдельным blob/SHA и не потерян из-за границы списка LM2.

## Как читать состояния

| Состояние | Значение |
| --- | --- |
| `PARTIAL` | Названные механизмы имеют новую реализацию; остальные обязанности модуля остаются открытыми. |
| `OPEN` | Перенос целого модуля ещё не принят. |
| `COMPLETE` | Принята вся применимая функциональность модуля. Таких записей пока нет. |
| `MAPPED` | Указаны проверенные точки соответствия исходных механизмов. |
| `NEEDS_MAP` | Предложенное разделение требует чтения тела и его потребителей. |

Результат отдельной программы и завершение переноса старого модуля различаются. Нативные
прогоны и проверки MCP записываются в [VERIFICATION.md](VERIFICATION.md), дальнейшие ворота —
в [HANDOFF.md](HANDOFF.md). Наличие теста с похожим названием не закрывает старый модуль.

В отчёте `verification-20261206-184228-6313fbe88276` (база `74a9cd6c8`, исторический) принято замыкание из 53 LM2:
source-перевод, одна сборка GCC с AddressSanitizer/UndefinedBehaviorSanitizer и 14/14
нативных cases, `stale=false`. Состояния описи по `module-ledger.json` на текущем HEAD: у 78 рабочих модулей
**49 OPEN, 29 PARTIAL, 45 NEEDS_MAP, 33 MAPPED, 0 COMPLETE**; строка маршрутизации `lmx_deliver.lm1` учтена
отдельно (PARTIAL, MAPPED). Приёмка конечных случаев не доказывает всех
оставшихся consumers старого модуля; проверка утечек в этом запуске отключена.

## Что изменено по разбору Fable

| Замечание | Новое представление | Следующая проверяемая граница |
| --- | --- | --- |
| Донор выбран по старому `selfbuild/` | Эффективный donor с полной цепочкой слоёв и точными blob/SHA каждого модуля | Включать новые участки по этой описи, сверяя их потребителей. |
| Backing был отдельной записью `native-buffer` | Storage — сырые выровненные байты значения своей Structure/Array. TypeRef стоит перед основной записью. | `Collection` сохраняет storage вместе с основной записью; остальные виды dense elements требуют расширения walker. |
| Под именем Message стояла модель владения ареной | Message имеет ровно четыре поля; Thread сохраняет этот префикс и собственные механизмы. Надзор задают `parent` и единственный `children`. | Функциональные проверки всей матрицы Thread ниже. |
| Общий TYPE/name context не был защищён | Затвора нет: затравка создаёт все TYPE и строки замыкания при старте, после старта канонические таблицы только читаются; новое общее описание после старта — дело служебного L3 Thread переводчика или интерпретатора ([Б1](../../design/plan-first-item/CONTRACTS-B.md#b1-open)). | Служебный Thread; lifetime канонического владельца. |
| Семейство TYPE было строковым кодом | `family` хранит адрес первичного описания; сравнение выполняется по адресу. | Полные требования и модели пока расширяют этот договор. |
| Корень и таблицы выбирались числами | `KernelRootFields`, `KernelTypeFields` и записи таблиц имеют имена полей; native/comment — отдельные методы общего DATA. | Числа остаются индексами пользовательских последовательностей и размерами, а не кодами таблиц. |

Writer сверяет размер и alignment записи с её описанием, а создание Header — семейство и форму meta; проверки
самого описания на пути записи нет ([R1](../../design/plan-first-item/RECONCILIATION-RULINGS.md#r1)). Владелец записи
без payload проверяется по адресу её префикса. Пустой динамический Array сохраняет настоящий
дескриптор без запасного элемента и строки резерва. Неизменяемая запись отсутствия разделяется
по типу внутри арены. Служебные строки, снимки осей и канонические имена получают определённого
структурного родителя. Индекс интернирования остаётся отдельным расширением: сейчас поиск линейный.

## Физические механизмы и TYPE

В таблице указаны символы **эффективного** донора; его полный путь находится в JSON-описи.

| Донор и прочитанный механизм | Новый API | Сохранённый договор | Открытая обязанность |
| --- | --- | --- | --- |
| `lmx_arena_blocks_dispose_all`, `lmx_arena_release` | `Arena\arena\release` | Сначала отсоединение принадлежащих владельцу чанков, затем освобождение. | Все consumers освобождения, rollback и завершение внешних связей. |
| `lmx_pool_add_chunk`, `lmx_arena_take_n_profiled` | `Arena\arena_count_alignment\allocate` и вложенный `room\take` | Проверка размеров, выравнивание, подготовка до публикации, стабильность уже выданных адресов. | Индекс свободных интервалов и оставшиеся consumers выделения. |
| `lmx_arena_mark`, `lmx_arena_revert` | `Checkpoint\scratch_arena\mark`, `Checkpoint\arena_point\revert` | Откат выделенного хвоста и локальных голов публикации, без перемещения старых значений. | Подключение всех конструкторных отказов; локальные model rows ещё не поддерживаются. |
| `lmx_range_entry_at`, `lmx_range_home` | `Arena\arena_address\owns_address`, `Arena\arena_address\owns_value`; пользователь арены — `held_address`, `held_value` по страничному индексу | Различение физической принадлежности; для TypeRef-only проверяется префикс; чужой читатель идёт по цепочке. | Полный индекс владельцев внешних ссылок; диапазон не определяет TYPE. |
| `lmx_pool_record_payload`, `lmx_types_record_reference` | `Records\arena_description_bytes_alignment_source\write`, `Records\arena_description_source\write`, `Records\value\type_of` | Один TypeRef непосредственно перед value. Размер и alignment из описания. | Полный restorer и оставшиеся примитивы. |
| `lmx_graph_lmx`, `lmx_graph_get`, `lmx_graph_put`, `lmx_arena_refs_open_profiled` | `Records\arena_description_parent_count\create`, `Records\owner_index_to_ref_ref\address`, `Graph\arena_parent_count\create`, `Graph\arena_owner_index_value\put` | Плоский заголовок `parent/length/storage`; настоящий слот хранит адрес значения. | Единственный source builder, все written Frames/комментарии, codec. |
| `lmx_types_fixed_description`, `lmx_types_bootstrap_references` | `Types\arena_to_int\start`, `Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type\build` | Конечное связывание обычных описаний; публикация корня после подготовки. | Полный набор исходных C-дверей и примитивов. |
| `lmx_types_ref_intern`, `lmx_types_pointer_of`, `lmx_types_array_of` | `Types\arena_family_bytes_alignment_target_shape_requirements\intern`, `Types\arena_item`, `Types\arena_element_axes` | Канонический адрес полного поддерживаемого требования, сохранение написанных осей. | Модели, signatures, qualification, `satisfies`, conversion table. |
| `lmx_types_enter`, `lmx_types_leave` | нет: затвор снят | Прежняя сериализация общего TYPE/name context не переносится (никаких блокировок в аренах). | Индекс описаний TYPE; lifetime строк над локальными моделями. |
| `lmx_graph_intern_find`, `lmx_graph_intern_in`, `lmx_ids_code` | `Names\arena_bytes_count\intern` | Один адрес равного написания процесса; обычный Array<char>. Поиск идёт по индексу корзин байтов; бинарный поиск `lmx_ids` по отсортированному массиву заменён: разбор заносит написания по одному, и сдвиг при вставке делает работу квадратичной. | Полный словарь операторов. |
| `lmx_graph_name_address`, `lmx_graph_name_of`, `lmx_source_name_publish` | `Names\arena_slot_bytes_count\bind`, `Names\arena_slot\lookup` | Ключ — адрес слота; поиск по индексу корзин вместо просмотра строк; публикация после подготовки; collector удаляет ключи из освобождаемого чанка. | Полный input/output boundary и более точная граница живого ключа внутри чанка. |
| Норма Structure → declaration-slot | `Names\arena_structure_slot\register`, `Names\arena_structure\find` | Второй alias не заменяет собственное объявление структуры; collector сохраняет raw storage слота; тот же индекс корзин. | Подключение source builder. |
| `lmx_native_table_set`, `lmx_native_descriptor`, `lmx_native_bind` | `Tables\arena_key\native`, `Tables\arena_key_value\native`; пара `comment` | Отдельные обычные ассоциации, named API при общем DATA. | Native signatures, variants и полный `sys\native` consumer. |
| `lmx_array_new_physical_profiled`, `lmx_array_new_child_profiled`, `lmx_array_new_declared` | `Arrays\arena_description_parent_count_source\create`, `Arrays\arena_description_product_unknown`, `Arrays\arena_description_count`, `Arrays\arena_item_axis_result` | Экземпляр Array с момента объявления, плотные элементы, ограничения по написанному TYPE. | Все виды элементов, admission/conversion и consumer объявления. |
| `lmx_list_grow` | `Arrays\arena_item_count\resize`, `Arrays\arena_item_result`, `Arrays\arena_item_capacity_count` | Новое storage подготавливается до публикации; резерв хранится отдельно. | Полный `sys\reserve`, операции последовательностей и element references после роста. |
| Договор Array assignment и адресов в слотах | `Arrays\arena_destination_source\assign`, `Graph\arena_source_source_index_destination_destination_index_count\copy_slots` | Identity назначения, имена слотов и parent целей сохраняются. | Used-field/selectors и семантические consumers merge поверх общего physical map. |

`lmx_types_composed_description` и `lmx_types_composed_row` отсутствуют в действующем donor.
Их прежние ссылки заменены на действительные `ref_intern`, `pointer_of`, `array_of` и их
потребителей. Механическое совпадение имени типа с моделью не становится полным `satisfies`.
Требования, которым черновик ещё не умеет дать корректный смысл, должны получать явный отказ.

### Служебные данные

`layout.lm2` задаёт именованные физические views обычных записей: `KernelRootFields`,
`KernelTypeFields`, строки имён/ассоциаций/резерва, Message и Thread. Значения этих записей
лежат в том же потоке арены. Native view не является отдельным C-владельцем семантики.

Три таблицы имён (написания канонического context, имена слотов, объявления) — обычные строки графа,
новые впереди, как их берут checkpoint, сборщик и слияние арен. Каждая строка стоит ещё в корзине: по
адресу своего ключа, а строка написания, ключа не имеющая, — по байтам. Индекс — Structure голов корзин,
вдвое больше прежней, когда корзина вырастает длиннее восьми строк; без памяти для него строки
просматриваются подряд. Checkpoint и сборщик перестраивают корзины по оставшимся строкам, слияние
добавляет пришедшие. Заносит написания один писатель — так задумано: арена принадлежит одному Thread,
и другой Thread спрашивает владельца имён и типов сообщением
([CONTRACTS-B](../../design/plan-first-item/CONTRACTS-B.md#b3-message), без блокировок в аренах); поэтому при росте
индекса цепочки корзин переписываются на месте.

`KernelArena` управляет обычной и вечной цепочками чанков и хранит страничный индекс (`KernelPages`), контекст
активаций своего Thread (`KernelContext`), рабочую арену сборщика, адрес корня и факт завершённого начального
связывания. Родственные отношения Thread в него не записываются. Корень различает канонические описания,
головы таблиц, канонический context и текущего владельца именами полей. Полный список полей
снят из `layout.lm2` в `draft_root` машинной описи; его нельзя подменять ручной таблицей номеров.

TYPE имеет обычный структурный parent. Storage TYPE и Array не получает своего семейства или
размера в ключе канонизации. Для локальных моделей ещё требуется перенос адресного допуска,
retire/rollback/attach строк модели; вечное сохранение модельного описания не объявляется решением
этой обязанности.

## Message, Thread и их механизмы

Message содержит только `running`, `success`, `handoff_ready`, `graph`. Первые три поля —
**независимые атомики**: наблюдение одного флага не публикует другой флаг или граф и не задаёт
порядок их чтения. Для них используется relaxed-доступ. Время жизни передаваемого графа,
передача владения и handshake с ответом родителя в `Thread.alive` ребёнка имеют собственные договоры.

Thread начинается ровно с этого Message-префикса. После него идут почта, расписание, ход,
состояние, подготовленные дети, `parent`, service, единственный Array `children`, `alive`,
остановка и deadline, orphan-поля, result, manager и две отдельные API-таблицы. Арена — контекст
действия; собственного поля арены в Thread нет. `alive` относится к существующему handshake,
а количество детей читается из Array.

Ниже — матрица обязанностей переноса. Столбец назначения фиксирует новые компоненты; завершение
конкретных проверок отмечается в VERIFICATION, а принятие целого старого модуля — в ledger.

| Действующий донор / механизм | Назначение в новом ядре | Сохраняемый договор |
| --- | --- | --- |
| `tools/build.lm2: decl_message`, `decl_thread`; `lmx_thread_init` | `layout.lm2`, `message.lm2`, `thread.lm2` | Четыре поля Message, точный префикс Thread, общий путь построения. |
| `lmx_thread_current`, `lmx_thread_enter/leave`, `lmx_thread_dispatch_native` | `thread.lm2`, `thread_tls.lm2`, `calls.lm2`, `platform.lm2` | Текущий Thread на поток ОС; последовательные входы и восстановление контекста; контекст активаций на Thread, тело хода находится один раз. |
| `lmx_thread_children_*`, `lmx_thread_child_add/remove` | `thread.lm2`, `child.lm2` | Единственный Array членов; `parent` согласован с ним; подготовка до публикации. |
| `lmx_schedule_init/wait/tick/state` | `schedule.lm2` | Собственный slot каждого Thread, часы, лимит и состояние планирования. |
| `lmx_turn_end_status`, `lmx_thread_turn`, `lmx_msg_poll_escape/abort` | `turn.lm2`, `thread.lm2` | Граница хода, итог тела, polling и завершение текущего исполнения. |
| `lmx_child_create/reserve`, `publish_prepared`, `drop_prepared`, `handoff` | `child.lm2`, `ownership.lm2` | Подготовленные дети публикуются при успешном ходе; передача готового Message имеет отдельную границу владения. |
| `lmx_post_accept_transfer`, `take_owned`, `publish/discard`, cursor | `post.lm2` | Inbox/outbox/staged, монитор inbox, сохранение source arena и курсор. |
| `lmx_service_register/find/post/unregister` | `service.lm2` | Адресная доставка, регистрация до доступа, отдельное освобождение service. |
| `lmx_deliver_child_on_path/step/hop` и `decl_deliver` | `deliver.lm2` | Любой Thread может быть почтовым сервисом: HERE себе, DOWN опубликованному прямому ребёнку по parent-цепочке назначения, иначе UP родителю. Hop использует арену принимающего mailbox. |
| `lmx_manager_add/remove/take/step/round` | `manager.lm2` | Планировщик владельца, справедливый обход его children, без второго списка членства. |
| `lmx_manager_running.lm2`, `lmx_manager_running_lane.lm2` | `manager_running.lm2`, `running_lane.lm2`, `running_work.lm2` | Настоящий поток ОС для running lane, отдельное завершение и join. |
| `lmx_root_open_graph/turn/cycle/close`, `lmx_root_keepalive` | `executor.lm2` | R0 — обычный Thread под структурной заглушкой; OPEN публикуется последним. Ход R0 и его дела родителя — общий шаг Thread; цикл хоста `item_entry\run` ждёт миллисекундный слот между шагами, `item_now\renew` начинает срок R0 заново. |
| `lmx_root_host_take`, `exit_model/admit/write`, `settings`, mainArgs из `launch_result` | `executor_mail.lm2` | Входы через обычное письмо, typed sender, три используемых поля exit, вывод точного числа байтов; graph письма не исполняется. |
| `lmx_stop_request`, `close_deadline_publish`, `lmx_settle_*` | `settle.lm2`, `thread.lm2` | Первая отметка остановки сохраняется; унаследованный deadline не запускается заново; одностороннее завершение детей. |
| `lmx_orphan_adopt/reclaim/maintain/release` | `orphan.lm2` | Учёт завершения после выхода надзирателя, retention и безопасное освобождение. |
| `lmx_reparent_preflight/prepare`, `lmx_thread_adopt` | `reparent.lm2`, `retention.lm2`, `graph_transfer.lm2`, `thread.lm2` | Preflight внешних ссылок до изменения supervision; отдельная подготовка independent. |
| `lmx_gc.lm2`, `lmx_gc_graph.lm2` | `collection.lm2`, `execution_roots.lm2` | Стабильные адреса; общий marker, явные корни исполнения, mailbox snapshot, слабые таблицы до sweep. |
| `lmx_graph_copy_owned.lm2`, `lmx_merge_owned.lm2` | `graph_transfer.lm2`, `retention.lm2`, `ownership.lm2` | Единый map поддержанного физического переноса, циклы/sharing и retention; семантический merge ещё требует своего consumer. |
| `lmx_value_owned.lm2` | `kernel/message.lm2` (provisional, этап 5) | «provisional»: значения ячеек живут в арене Message; порт подтверждает при переносе Message. Физическая запись опирается на них (`design/physical-write/DESIGN-PHYSICAL-WRITE.md`, строки 98 и 179). |
| `lmx_array_owned.lm2`, `lmx_array_ref_owned.lm2`, `lmx_chars_owned.lm2` | `kernel/arrays.lm2` (provisional; части копирования и слияния — этап 5) | «provisional»: по правилу плотного хранения примитивный массив держит свои значения, а не ссылки на записи примитивов (`docs/spec/kernel-implementation.en.md`, Array of T). Порт подтверждает при переносе. |
| `lmx_list_owned.lm2` | отбросить (provisional) | «provisional»: отдельный растущий контейнер (VoidDynamicArray, «не Array», S8.2) — тип вне замкнутого набора типов; структуры остаются lmx. Перед отбрасыванием порт проверяет вид LIST в копировании (Q11, `PORTING-RECONCILIATION.md`, строка 219). |
| `lmx_merge_owned.lm2` | этап 5, слияние (provisional; модуль назначит порт) | «provisional»: построчная сверка слияния — при его переносе, не сейчас. |
| `p0_own.lm2` | отбросить (provisional) | «provisional»: владение деревом P0 (M2); дерева P0 в новом ядре нет. |
| `lmx_platform.lm2`, `lmx_clock.lm2` | `platform.lm2`, `clock.lm2` | Нативные потоки, TLS, атомики, монотонное время; policy остаётся в LMX. |
| `lmx_process_deadline.lm2` | `process_deadline.lm2` | Процессный deadline, насыщение времени и повторные запросы без нового отсчёта. |

`Thread.service` — реестр прямых детей этого Thread: заводится при первом из них в его арене и меняется только
им ([README](README.md#thread-step)). Это не поле «мой почтовый сервис». Роль почтового сервиса доступна обычному
Thread; R0 не является обязательным центральным маршрутизатором.

У `Deliver\arena_limit\create(arena limit)` собственный пустой graph с `parent=0`.
Зарегистрированный body берёт `Thread\ref_lmx\current()` и вызывает
`Deliver\postman\turn(postman)`. Шаг маршрутизации зависит от физического пути
Thread, а registry/API не захватываются в graph ребёнка. Отдельная связка
`Deliver\arena_postman_registry\create(caller_arena postman registry)` принадлежит вызывающему,
как и её registry; `service_call\turn(binding)` лишь передаёт выбранного postman
общему шагу. Проверка переноса чужих изменяемых DATA остаётся строгой.

После неуспешного завершения ребёнка его почта закрывается, lane присоединяется, membership
удаляется и арена передаётся родителю. Бывший Thread остаётся снимком завершившегося Message:
TYPE, graph, три флага и физические адреса сохраняются; `slot.arena` становится нулём,
состояние — `done`. Это не оставляет ссылку на освобождённый KernelArena после нескольких
уровней join и не требует второго реестра Thread. `ThreadCheck` содержит самостоятельную
остановку ребёнка, каскад его собственного внука и присоединение обеих неуспешных арен;
результат исполнения этих случаев берётся только из итоговой native-матрицы.

Нативные callback/TLS/atomic двери Python-затравки служат переводу написанных LMX-методов.
Наличие такой двери само по себе не переносит алгоритм Thread в C и не доказывает работу его
планировщика. Нужны проверки поведения всей цепочки: подготовка, ход, почта, остановка,
завершение, orphan и освобождение.

### Checkpoint, collector и корни исполнения

`Checkpoint\scratch_arena\mark(scratch arena)` записывает обычную Structure в другой арене:
последний чанк, использованный хвост, корень и локальные головы таблиц, owner/thread и
execution roots. `Checkpoint\arena_point\revert` сначала проверяет принадлежность
снимка и цепочку. Изменённая голова execution roots вызывает отказ до освобождения памяти:
активный token нельзя отменить откатом. При успешной проверке освобождаются новые чанки
обычной цепочки, страничный индекс перестраивается и восстанавливаются остальные локальные
места; execution head не перезаписывается, а вечная цепочка остаётся. Снимок относится
к подготовке выделений и публикаций. Между mark/revert не выполняются collection, attach
и необратимое изменение уже опубликованного старого графа. Каноническая арена не откатывается;
имя, интернированное после mark, остаётся каноническим именем процесса.

`Collection\arena_thread\collect(arena thread)` сохраняет адреса живых записей и освобождает
только целые недостижимые чанки. Его рабочая арена у арены одна на всю её жизнь и перематывается
каждым сбором; очередь, посещённые значения, сохраняемые чанки и типы — множества с открытой
адресацией по адресу (`KernelSet`), реестр типов обходится один раз за сбор, а чанк по адресу находит
страничный индекс. Когда данные Thread перерастают рабочую арену, из кучи берётся только этот
рост. Сканируются parent, слоты Structure, поддержанные плотные Arrays и их raw storage. Корни
включают владельца, Thread, Message.graph, подготовленных детей, outbox/staged, snapshot inbox под
монитором и явные native continuation roots. Судит сборщик только значения своей обходимой
цепочки: `independent: immutable` ветвь лежит в вечной цепочке, он в неё не входит, и она живёт до
смерти арены владельца. Канонический context и чужие арены остаются под управлением их владельцев.

Post текущего Thread обрабатывается как отдельный конечный root contract: header, backing
и все ячейки полей сохраняются без чтения изменяемого содержимого inbox. Обычный обход
этой Structure и её ячеек исключён. Outbox/staged/free nodes обходятся как данные владельца,
а входящие targets получаются только снимком под монитором Post. Это устраняет гонку
обычного чтения inbox-указателя с заменой кольца другим потоком.

Слабые native/comment/name/declaration/reserve таблицы рассматриваются после сильных
рёбер до неподвижной точки: значение записи становится сильным при живом ключе. Для адреса
внутри storage пока применяется консервативный критерий живого чанка. Удаляются только
строки с ключом в недостижимом чанке; отдельный мёртвый ключ в живом чанке может сохраниться.
Ошибка маркировки, неподдержанный dense composite или неизвестный interior pointer дают
`partial` до pruning и sweep. Рабочая арена и на этой ветви отказа остаётся за ареной: следующий сбор её
перематывает, освобождает её арена.

`ExecutionRoots\arena_value\retain` и `ExecutionRoots\arena_token\release` регистрируют обычный
linked token в `KernelRootFields.execution_roots`. Так RootHandle, native locals и
continuations остаются живыми между ходами, хотя они не являются пользовательским
Message.graph. Активный token запрещает attach и release его арены. Это явное удержание
runtime state; оно не добавляет полей в Message/Thread и не дублирует их надзор.

`tests/memory.lm2` проверяет откат хвоста, сохранение канонического имени, слабые metadata,
raw storage, вечную ветвь, освобождение continuation после release token, отказ без sweep на
неизвестном interior pointer и страничный индекс после отката, сбора и присоединения. Отдельно
проверяются отказ rollback после удержания execution token, откат после построения ветви в прогоне
(вечная цепочка остаётся) и вечная ветвь с внутренним указателем, которую сбор не читает. `tests/mail.lm2` проверяет donor/target pair,
rollback отказа, staged publication, stable service row, selective receive и доставку
обычным промежуточным Thread. Обе программы прошли в текущем полном нативном прогоне;
его снимок, sanitizer coverage и границы приведены в VERIFICATION.

### Входы процесса и ответ R0

`ExecutorMail\item_argc_argv\post` получает argc/argv от host и передаёт R0 обычный Message.
Его envelope содержит типизированную ячейку указателя на отправителя и payload с mainArgs
и рабочим каталогом. Каждый аргумент — Array<char> точной длины без завершающего NUL;
все входные байты принадлежат арене письма. Пользовательский граф R0 и его аргументы этим
не заполняются. Поля нативного `ExecutorSettingsFields` именуют только этот интерфейс данных.

`ExecutorMail\item_out_err_code\arena_graph_sender\exit` проверяет три используемых поля `{code, stdout, stderr}`:
int и два Array<char>, а также typed sender и ожидаемый адрес R0. Это проверки письма, которое пишет R0; своей
модели ядро не строит и не проверяет ([R1](../../design/plan-first-item/RECONCILIATION-RULINGS.md#r1)), общий
`implements` с моделью выхода — этап 4. Прямой Message в sender
slot, другой отправитель и другой тип code не принимаются. Host читает inbox по порядку,
передаёт принятые байты в FILE handles и снимает временный execution token после записи.
При отсутствии подходящего письма действует ответ по независимому success R0.
Это конечный потребитель конкретной модели первой сборки; общий `implements` остаётся
отдельной обязанностью нового ядра.

## `independent: immutable` и время жизни

Общий договор задан [семантикой](../../docs/spec/LMX_semantics.en.md#qualification),
[CORE §7](../../docs/spec/CORE.md) и [владением арены](../../docs/spec/kernel-implementation.en.md#arena).
Такая ветвь при merge сохраняет исходный адрес и остаётся в исходной арене. Получатель не
становится её владельцем и не освобождает её при закрытии своего Message. R0 подчиняется тому
же правилу. Достаточное время жизни внешних ссылок проверяется до публикации переноса.

`independent` — Structure чистого графа с `parent = 0`, `immutable` — второе написанное слово; вечная ветвь — только оба слова
в любом порядке ([Б4](../../design/plan-first-item/CONTRACTS-B.md#b4-eternal)). Слова читает `Retention\arena_record_passed\words(arena
record passed)`: подъём по `parent` до `independent`, имена через `Names\arena_structure\find`, слова вне `independent` несёт
аргумент `passed`. Таблицы модификаторов, описи интервалов и поля «вечности» в дескрипторе типа в ядре нет.

Вечная цепочка. Арена держит вторую цепочку чанков (`eternal_first`, `eternal_last`); пока открыт прогон
(`Retention\arena_to_int\open/close`, счётчик `arena\run`), память берётся из неё. Сборщик обходит только свою цепочку:
`Collection\state_chunk\find` и `Collection\state_address\swept` решают, что значение судится, остальное не судится и не читается.
`Arena\arena_address_count\owns` покрывает обе цепочки (`Arena\head_address_count_to_ref_KernelChunk\find`), страничный индекс
(`Arena\arena_address_count\held`) — тоже; присоединение арены переносит обе. Изменяющие методы
ядра не проверяют неизменяемость ([9.3.2](../../html/LMX_semantics.en.md#qualification)); `Retention\arena_branch\check(arena
branch)` — обход замыкания ветви, который доказывает, что ни одна достижимая запись не лежит в сметаемой цепочке (отсутствующие
записи освобождены), и нужен тестам, а не защите.

Перенос графа. `GraphTransfer\source_destination_graph_eternal_roots\copy` и `Child\source_arena_child_arena_graph_eternal_roots_limit\create` получают временный список `eternal_roots` — корни
вечных ветвей, пройденных обходчиком. Сессия разворачивает его один раз (`GraphTransfer\scratch_source_destination_eternal_roots\scratch_view_eternal_roots\expand`) и решает по нему
одно: значение такой ветви разделяется по ссылке (`GraphTransfer\sets_value\eternal`), а не копируется; значение другой арены цепочки
разделяется по ссылке и без списка. Смена родителя и приём письма списка не берут. Копии для merge строятся внутри прогона арены
назначения. Это внутренний механизм переноса; его имя не переопределяет языковой `copy`.

Смена родителя. `Reparent\child_proposed\preflight/prepare` проверяет перенос Thread с потомками и готовит копии до изменения
parent/membership: ядро находит достигнутое значение, владелец которого выпадает из предложенной цепочки предков (единица —
достигнутое значение; в правильной программе это ровно используемые вечные ветви). Копии ложатся в прогон промежуточной арены,
которую `Ownership\destination_source_to_int\attach` присоединяет к арене назначения целиком. `Reparent\child\...` и
`Reparent\arena_item_view\...` (с явным view текущего Thread) — те же `operation\run` для внешней границы и для plain Message;
это не глобальная таблица владельцев и не wire encoding.

## Группы DATA и границы языка

Группируется весь совпадающий DATA: типы, порядок, имена входов, return и начальные данные.
Вложенный метод получает дополнительный срез и читает общий внешний кадр лексически.
`Arena\arena_count_alignment\chunk`, `Names\arena_bytes_count\arena_to_ref_lmx` и `Types\arena_family_bytes_alignment_target_shape_requirements\canonical\intern` показывают это
на сохранённых алгоритмах. Семейство адресуется каноническим описанием, выбор native/comment —
именем метода при одинаковых `arena/key`.

**Целевая семантика от 13 декабря 2026 года.** У каждого вызова собственные формальные параметры.
При пропуске текущий источник из активного лексического кадра заполняет место вызываемого.
Свободное имя помощника, у которого нет собственного объявления, обращается к внешнему месту напрямую.
Для рекурсии не требуется защитная копия входа. Вызов той же группы внутри аргумента разрешён.
Ограничения конкретной затравки остаются локальными для неё.

При переносе [проверок мест](tests/places.lm2) ожидаются следующие результаты.

| Выражение | Ожидание после переноса |
|---|---|
| `a\fill()` | 11. Запись во вход соседа оставляет прежнее значение вызывающего. |
| `x\check()` | 333. У `ref_int\get` нет своего `x`, поэтому `original` и `nested` равны. После `write(9)` по `original` остаётся 3. Проверка досрочного выхода должна сравнивать с 3, а чтение графа идти по `PlacesCheck\x\int\x`. |
| `n\shared(5)` | 120. Умножение после возврата читает собственный `n`. |
| `n\check(7)` | 1207. У вызывающего явно задано `n`. При `n\check()` у этого чтения нет источника. |

Здесь приведены требования к следующей версии. [Пробы затравки](../redesign/fable/bootstrap-probe/REPORT.md) отдельно фиксируют исторические наблюдения.

Двери `c.*` и `py.*` сохраняются единым атомом. После места LMX поле нативной записи записывается
`p\field`. Блоки образуются по отступам; `return` остаётся на написанном уровне, `end` получает
смысл у семантического consumer, `---` сохраняет структурную роль. Непотребляемые данные
разбираются как граф и не требуют имитации исполняемого тела.

## Платформа: ветви `os`

Прежнее ядро записывало платформу получателем `os` с ветвями `win:` и `default:` в четырёх модулях. Черновик держит
различия в одном модуле `platform.lm2`: файл целиком записан получателем `os`, а `running_work`, `process_deadline`
и `executor_mail` обращаются только к `Platform\...`. Ветвь выбирает затравка по явной цели перевода (`targetOs` в
`bootstrap-check.json` или `--target-os`); невыбранная ветвь не связывается, не проверяется и не выдаётся в C. Ветвь
`default` — POSIX, `win` — Win32 из тех же модулей прежнего ядра.

| Прежний модуль и функция | Win32 | POSIX | Метод черновика |
| --- | --- | --- | --- |
| `lmx_platform.lm2`: `lmx_platform_clock_read` | `GetTickCount64` | `clock_gettime(CLOCK_MONOTONIC)`, миллисекунды | `Platform\uint64_t\read` |
| `lmx_platform.lm2`: `lmx_platform_deadline_arm/disarm/body` | `CreateEventW`, `CreateThread`, `WaitForSingleObject(event, wait_ms)` | mutex, condition, `pthread_cond_timedwait` | `ProcessDeadline\arena_deadline\arm/disarm`, `execution\watch`: поток через `Platform\ref/launch/joining`, атомарный флаг `signaled`, цикл `Platform\ms\milliseconds` не длиннее 10 мс. Mutex, condition, событие и абсолютное время не переносятся: замок есть только у почты (OPUS-PLAN-FIRST-B4-20261206-S15) |
| `lmx_manager_running_lane.lm2`: `thread_start`, `thread_join`, `thread_id` | `CreateThread`, `WaitForSingleObject` + `CloseHandle`, `GetCurrentThreadId` | `pthread_create`, `pthread_join`, `pthread_self` | `Platform\carrier_callback\start`, `Platform\carrier\join`, `Platform\size_t\id`; хранилище дескриптора даёт `Platform\ref\create` |
| `lmx_manager_running_lane.lm2`: `thread_running` | `WaitForSingleObject(handle, 0) = WAIT_TIMEOUT` | флаг завершения под mutex | `RunningWork\item\running`: атомарный `finished` с acquire, запись `status`, затем `finished` с release |
| `lmx_manager_running_lane.lm2`: `pause_ms`; `lmx_manager_running.lm2`: `lane_pause` | `Sleep` | `nanosleep` | `Platform\ms\milliseconds` (win: `Sleep(ms)`, нуль уступает процессор сам; default: ноль идёт через `Platform\ms\int\yield`, повтор после `EINTR`) |
| `lmx_manager_running.lm2`: `lane_start/reap/join` | `CreateThread` на запись расписания, `WaitForSingleObject(lane, 0)` | `pthread_*` | расписание и справедливый обход остались в `manager_running.lm2` и `running_lane.lm2`, поток исполнения — `RunningWork` |
| `lmx_root.lm2`: `lmx_root_os_cwd` | `_getcwd` (`<direct.h>`) | `getcwd` (`<unistd.h>`) | `Platform\buffer_size\current` |
| `lmx_root.lm2`: `lmx_root_os_mkdir` | `_mkdir` | `mkdir` | в черновике не используется; прежний механизм не потерян, он ждёт потребителя (каталог журнала хоста) |

Имена полей нативной записи `ExecutorExitFields` — `standard_output` и `standard_error`: на Windows `stdout` и `stderr`
являются макросами C, и поля с такими именами не компилируются. Поля графа называются по-прежнему `code`, `stdout`,
`stderr` (три используемых поля exit); имена членов C — только запись нативного вида.

<a id="reconciliation-gamma"></a>
## Сверка Г: расположение каждого пункта 25 модулей

Часть Г первого пункта плана ([work_plan.md](../../work_plan.md#first-item-draft-final), шаг 4): «расхождения записать в опись и
исправить либо поставить в очередь с причиной». Обзор Haiku
([draft-25-modules-review-20261206.md](../redesign/haiku/draft-25-modules-review-20261206.md), раздел 5.2, A1–A11) сверял черновик
**до правок части Б**; каждая его строка `changed` и `not carried` перепроверена по текущим файлам. Расположение каждой из
**353** строк записано в приложении [PORTING-RECONCILIATION.md](PORTING-RECONCILIATION.md) (по модулям, одна таблица на прежний
файл): `carried` 29, `changed` 170, `dropped` 112, `queued` 42, `needed-now` 0.

**Нужного сейчас, но отсутствующего механизма нет.** Каждый `Модуль\группа\метод`, названный в приложении, существовал
в черновике на базе сверки `03cf33f2e` (проверено по разбору всего замыкания: 143 из 145 путей; остальные два — шаблон в тексте и устаревшее имя
`Retention\qualified\keep`, названное как устаревшее). Отсутствующие места обзора записаны так: активационная цепочка, места
вызова, кадры графа и семейство отчётов `executor` — `queued` на этап 4 или 5 (черновику они не нужны: ни код, ни проверка их
не вызывают); ветвь Windows есть в `platform.lm2` (часть Б2); `Deliver\` проверяется в `tests/mail.lm2`, а не «не проверяется»,
как сказано в обзоре, нет только вызывающего `Deliver\arena_postman_letter_destination_donor\send` (очередь, этап 5).

**Исправлено в этом проходе.** Раздел «`independent: immutable` и время жизни» описывал опись интервалов и
`Retention\qualified\keep`, которых после Б4 нет: переписан по вечной цепочке, `Retention\arena_branch\check` и списку `eternal_roots`.
Строка о паузе в таблице платформы называла `Platform\int\yield` для обеих ветвей: у ветви `win` нуль-пауза — сам `Sleep(0)`.
Опись `module-ledger.json`: компоненты часов и платформы (`clock`, `platform`), полные `old_symbols` пяти прежних файлов, строка
донора `lmx_deliver.lm1`. `ExecutorMail\arena_sender_payload\create` проверяет принадлежность `payload` арене так же, как
`arguments\create` проверяет `environment`: сообщение публикуется и освобождается вместе с ареной, это предусловие механизма.

**Решения по классам.** Для 74 строк в черновике не было нормы из списка причин: поведение изменил сам черновик. Opus
ответил один раз на класс ([RECONCILIATION-RULINGS.md](../../design/plan-first-item/RECONCILIATION-RULINGS.md): R1, R2, R3,
R5, R6; затем R7 «проверка, затем изменение», R8 «проход по детям» и решения по местам), исполнитель применил ответ к каждому
месту с тестом. Строки решены; решения по каждому месту — [PORTING-RECONCILIATION-SITES.md](PORTING-RECONCILIATION-SITES.md).

| Класс | Решение | Строк |
| --- | --- | ---: |
| R1 | ядро не добавляет защитных проверок; остаётся проверка, нужная механизму, исходу протокола или записанному договору | 15 |
| R2 | 0 — сделано, не 0 — отказ; имя вида отказа — только там, где вызывающий различает виды | 13 |
| R3 | прежнее поведение возвращено; `changed` остаётся только с нормой или решённым правилом | 26 |
| R5 | строки сняты: у них нет вызывающих в черновике | 5 |
| R6 | отказ ничего не меняет и возвращает не 0; проверка, затем изменение (R7); проход по детям возобновляется (R8) | 15 |

Остальные `queued` — очередь по этапам плана с причиной в самой строке. Отказ из-за исчерпания памяти внутри шага изменения не
проверяется заранее и откатом не закрывается (R7); такие места названы в решениях по местам.

## Полная опись

JSON содержит все **78 runtime-модулей**, включая пока не описанные части parser, binding,
interpreter, translator и conversion, и строку донора маршрутизации `lmx_deliver.lm1` (79 строк; `counts.runtime_modules` = 78,
`counts.routing_donor_rows` = 1). Поле `counts` пересчитывается из строк описи. Компоненты `lmx_clock.lm2` и `lmx_platform.lm2`
записаны как `clock` и `platform`, а не `thread`; `old_symbols` прежних файлов часов, платформы, запуска, очереди хода и
создания ребёнка перечисляют все их вызываемые функции.
`PARTIAL` у новых механизмов фиксирует написанные алгоритмы и точные API; завершение старого
модуля требует сопоставления поведения и результата принимающей проверки. Записи parser,
binding, interpreter и translator сохраняют отдельные открытые обязанности.

Для продолжения сначала читается эффективный donor из `source` и `source_blob`, затем его
consumer и нормативный договор. Переносятся алгоритм и требуемое поведение, а старые type codes,
pools, рабочие графы, side tables привязки и процедурные `fn/sub` заменяются сразу. Расширение
черновика не должно заново менять основу хранения или смысл кадра DATA.
