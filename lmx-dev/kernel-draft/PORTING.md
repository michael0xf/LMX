# Перенос механизмов старого ядра в черновик

База описи: **`ec8cd47d66f29ec427b6e62feaceaff95922f0eb`**.
Этот документ связывает прочитанные участки прежней реализации с новым кодом.
Он не объявляет перенесённым весь старый модуль по наличию похожего нового имени.
Полная машинная опись приведена в [module-ledger.json](module-ledger.json):
путь каждого старого файла, его Git blob на указанной базе, предполагаемый компонент,
состояние переноса и конкретные основания для `PARTIAL`.

Исходники черновика находятся в [kernel/](kernel/). `src/` этим переносом не пополняется.
Правила преобразования задают [инструкция по L2/L3](../../docs/spec/L2_L3_CODING_INSTRUCTION.md#from-c-scheme)
и [договоры ядра](../../docs/spec/CORE.md#base-contracts).

## Как читать состояние

| Состояние | Значение |
| --- | --- |
| `PARTIAL` | Указанные ниже механизмы имеют новую реализацию. Остальные обязанности старого модуля остаются открытыми. |
| `OPEN` | Перенос модуля не принят. Наличие вспомогательного нового компонента не закрывает его обязанности. |
| `COMPLETE` | Вся применимая функциональность модуля перенесена, запрещённые носители заменены, проверки выполнены. Таких модулей в этой описи нет. |
| `MAPPED` | Прочитан участок, достаточный для указанного соответствия компонентов. Это не статус завершения кода. |
| `NEEDS_MAP` | Компонент в описи — предложение для следующего разбора, обычно по названию файла. Тела модуля и его потребители требуют предметной описи. |

Состояние исходного модуля и результат конкретного прогона различаются. Результаты запусков
публикуются в отчёте проверки; эта опись не заменяет их словом «перенесено».

## Что именно перенесено и преобразовано

Старые имена в таблице — адреса для поиска исходных алгоритмов, а не формы, допустимые в новом коде.
Все перечисленные старые файлы относятся к `selfbuild/src/l2src/` на закреплённой базе.

| Участок прежнего кода | Новый путь | Сохранённый механизм и изменение носителя | Осталось открытым |
| --- | --- | --- | --- |
| `lmx_arena_blocks.lm2`: `lmx_arena_blocks_dispose_all`; `lmx_arena.lm2`: `lmx_arena_release` | `Arena\owner\release` | Владелец сначала отсоединяет список, затем освобождает его элементы. Чанки больше не принадлежат пулам отдельных типов. | Общий disposer, передача блоков, sweep, откат и удаление связанных строк таблиц. |
| `lmx_pool.lm2`: `lmx_pool_add_chunk`; `lmx_arena.lm2`: `lmx_arena_take_n_profiled` | `Arena\configuration\create`, `Arena\request\allocate`, вложенный `room\take` | Проверка размера, подготовка нового блока до его публикации, сохранение уже выданных адресов. Выдаётся общий байтовый поток с выравниванием, без поиска пула по `kind/type`. | Изъятие свободных участков, mark/revert, attachment и общий индекс владельцев. |
| `lmx_range.lm2`: `lmx_range_entry_at`, `lmx_range_home` | `Arena\address\owns` | Сохраняется только вопрос принадлежности физического интервала владельцу. Черновик проходит список чанков; старый индекс и его сложность поиска не перенесены. | Поиск истинного владельца внешней ссылки, импорт/отзыв диапазонов, ancestry preflight. Определение TYPE по диапазону исключено. |
| `lmx_pool.lm2`: `lmx_pool_record_payload`; `lmx_types.lm2`: `lmx_types_record_reference` | `Records\request\write`, `Records\typed\write`, `Records\address\type_of` | Один непосредственный TypeRef перед payload. Размер и alignment берутся из описания TYPE. Проверка/восстановление типа через pool удалены. | Полный restorer сериализованных записей и все старые семейства примитивов. |
| `lmx_graph.lm2`: `lmx_graph_lmx`, `lmx_graph_get`, `lmx_graph_put`; `lmx_arena_refs.lm2`: `lmx_arena_refs_open_profiled`, `lmx_arena_ref_cell`, `lmx_arena_ref_store` | `Records\header\create`, `Records\slot\address`, `Records\value\read`, `Graph\shape\create`, `Graph\slot\put` | Заголовок и storage разделены. Индекс выбирает настоящий slot; запись адреса не меняет parent его цели. Новый заголовок плоский: parent, length, storage. Новые незаполненные slots получают TypeRef-only `uninit:pointer`, а не фиктивную ячейку T. | P0 → чистый граф, все written Frames/комментарии, общий codec, контракты языковых присваиваний и admission. |
| `lmx_types.lm2`: `lmx_types_fixed_description`, `lmx_types_bootstrap_references`, `lmx_types_composed_description`, `lmx_types_composed_row` | `Types\initialization\start`, `Types\seed\build`, `Types\composition\intern`, группы `target`, `array`, `buffer` | Конечное замыкание первичных описаний; TYPE — обычная Structure. Составной TYPE сохраняет target и написанные оси. Канонический адрес заменяет числовой код. Исходная identity модели не используется как эквивалентность полного требования. | Полные модели и сигнатуры, рекурсивные требования, квалифицированные TYPE, `satisfies`, таблица преобразований. Неподдержанное полное требование не объявляется проверенным. |
| `lmx_graph.lm2`: `lmx_graph_intern_find`, `lmx_graph_intern_in` | `Names\text\intern` | Сравнение длины и всех байтов; равное написание получает одну каноническую строку процесса. Новый результат — обычный Array<char> без завершающего NUL. Индекс и строки находятся в графе канонического владельца. | Словарь всех операторов/ресиверов и его подключение к парсеру; масштабируемый индекс. |
| `lmx_graph.lm2`: `lmx_graph_name_address`, `lmx_graph_name_of`; `lmx_source_names.lm2`: `lmx_source_name_prepare_at`, `lmx_source_name_publish` | `Names\binding\bind`, `Names\slot\lookup` | Новая строка публикуется после подготовки. Ключ — адрес slot, а не referent, имя либо occurrence/port code. Уже занятое имя не перезаписывается молча. | GC слабых ключей, names при arena attachment, полный input/output boundary. Старые static place tables не переносятся. |
| Норма второй таблицы имени, [§5.1](../../docs/spec/kernel-implementation.en.md#names-not-at-execution) | `Names\structure_slot\register`, `Names\structure\find` | Явная связь Structure → её именованный declaration-slot. Второй alias не объявляется новым собственным slot автоматически. | Вызовы из будущего source builder, удаление умерших записей. В старой таблице referent-name готового правильного аналога нет. |
| `lmx_call.lm2`: `lmx_native_table_set`, `lmx_native_descriptor`, `lmx_native_bind` | `Tables\association\lookup`, `Tables\installation\install` | Поиск ассоциации не выделяет память. Явная установка меняет отдельную строку, а не заголовок CODE. Строки — обычные записи той же арены. | Старый hash index, native variants/signatures, публикация после приёмки, lookup настоящего `sys\native`, вызов C-entry, удаление и GC ключей. Таблица комментариев здесь имеет только такую же ассоциативную основу. |
| `lmx_array_owned.lm2`: `lmx_array_new_physical_profiled`, `lmx_array_new_child_profiled`; `lmx_types.lm2`: составные описания и оси | `Arrays\creation\create`, `Arrays\facts\read`, `Arrays\constraint\admits`, `Arrays\extent\read` | Дескриптор существует и для пустого Array; плотное backing и parent сохраняют свои роли; размер проверяется на переполнение. Ограничения текущего TYPE читаются из его записанных осей. Неизвестная ось не уточняется по строкам инициализатора. | Структурные элементы, полный набор примитивов, conversion/admission, все операции последовательностей. |
| `lmx_list_owned.lm2`: `lmx_list_grow` | `Arrays\size_change\resize`, `Arrays\capacity\read`, `Arrays\reserve\put` | Сохранена последовательность подготовить storage → скопировать старые элементы → опубликовать новый storage. Вместо отдельного List kind и capacity в заголовке используется единый Array и обычная таблица резерва. Рост черновика — до удвоенной ёмкости с округлением к известному произведению осей; старый коэффициент 1,5 не переносится. | Полный `sys\reserve`, element references после роста, GC прежнего backing, полный набор операций динамических Array. |
| Текущие нормы [Array assignment](../../docs/spec/ARRAY_STORAGE.en.md) и [хранимых адресов, CORE §2](../../docs/spec/CORE.md) | `Arrays\pair\assign`, `Graph\span\copy_slots` | `assign` копирует плотные элементы, сохраняя дескриптор назначения. `copy_slots` копирует только адреса в уже существующие slots, включая перекрытие; не меняет их имена и parent целей. Это адаптация по действующему договору, а не перенос полного graph-copy walker. | Общий receiver `copy`, `merge`, единая source-to-copy map и qualified-branch preflight. `lmx_graph_copy_owned.lm2` остаётся OPEN. |
| Договоры владельца и supervision из [CORE §7](../../docs/spec/CORE.md) и [Message/Thread](../../docs/spec/LMX_semantics.en.md#messages) | `Message\process\open`, `Message\parent\open`, `Message\owner\close`, группы `context` и `count` | Минимальная граница владения ареной: родитель живёт до закрытия детей; canonical context, supervisor и счётчик детей представлены обычными типизированными записями служебного корня. TYPE/name context выбран явно для первой арены и доступен последующим аренам этого процесса. Это не полная реализация старого `lmx_thread_init`. | Настоящие Message/Thread записи, обычный Array `Thread.children`, mail, serial turns, scheduler, stop/adopt, сохранение и восстановление Thread. `lmx_thread.lm2` остаётся OPEN. |

### Границы соответствия

`lmx_arena_refs_open_profiled` создавал storage фиксированного числа полей; алгоритма роста в этом
участке нет. Для роста прочитан именно `lmx_list_grow`. Старое различение List/Array, старые typed pools
и capacity в `VoidDynamicArray` противоречат текущему договору и не сохраняются.

Копирование массива байтов в `Arrays\pair\assign` не доказывает перенос
`lmx_copy_struct_storage` или `lmx_copy_value`. Эти большие операции прежней линии обходили граф,
использовали общий map, учитывали sharing, циклы и qualified profiles. В черновике их нет.

`Graph\shape\create` — общий конструктор будущего единственного builder. Парсер и транслятор нового
ядра ещё не используют его как завершённый source pipeline. Python-затравка проверяет и переводит
сам черновик; наличие её собственного разбора не закрывает компонент `parser` нового ядра.

## Замена запрещённых носителей

| Старый носитель | Что используется в черновике |
| --- | --- |
| `fn`/`sub` и отдельный список процедурных параметров | Родительская группа DATA и дочерние CODE; методы с одинаковым полным DATA разделяют одну группу. |
| Типизированные pools и диапазоны как TYPE | Общий поток выровненных записей; прямой TypeRef перед значением. Интервал отвечает только за владение. |
| Числовые `tcode`, identifier/port codes | Канонические описания TYPE и строки; физические адреса слотов и записей. |
| `Lmx.array`, capacity/native внутри compiled Structure | Единственный плоский заголовок; отдельные обычные таблицы по адресу. |
| Uninit с отдельно зарезервированным T-cell | Запись отсутствия без payload. Array сохраняет свой настоящий дескриптор. |
| Внешние C-массивы метаданных TYPE/name/native | Обычные Structures, строки, scalar/pointer records и backing той же арены. Native layouts описывают только физический Header и границу управления памятью. |
| Семантическое owner-state в native `KernelArena` | `canonical` и `supervisor` — обычные pointer records, число открытых детей — обычная запись `size_t`. C carrier хранит только chunks, размер выделения, адрес root и флаг готовности. |
| Сохранённая карта lexical resolution и второй исполняемый граф | Не создаются. Перенос `binding`/`interpreter` остаётся отдельной открытой работой. |

Числа 12–22 в корне служебных данных — позиции полей конкретной внутренней записи.
Они не кодируют пользовательские имена или операции. Каждый такой slot содержит адрес настоящей записи;
он не добавляет скрытых полей к пользовательскому Lmx.

### Служебный корень и конечное начальное связывание

Служебный корень — обычная Structure с **23 slots**. Её backing имеет отдельный канонический TYPE
`native-buffer` размером `23 * sizeof(pointer)`. Фиксированный состав этой внутренней записи не задаёт
предел числа полей пользовательских Structures или числа строк служебных таблиц.

| Slot | Содержимое | Представление |
| --- | --- | --- |
| 0–11 | Первичные TYPE: meta, size, pointer, structure, char, int, double, dynamic char Array, backing описания TYPE, backing корня, initial text backing, uninit:size | Адреса обычных описаний TYPE с шестью полями |
| 12 | Голова канонических составных TYPE | Pointer record; строки списка — обычные Structures |
| 13 | Голова канонических строк | Pointer record; строки и список находятся в канонической арене |
| 14 | Имена по адресу slot | Pointer record головы локальной таблицы |
| 15 | Structure → именованный declaration-slot | Pointer record головы локальной таблицы |
| 16 | Native associations | Pointer record головы локальной таблицы |
| 17 | Резерв dynamic Array | Pointer record головы локальной таблицы |
| 18 | Comment associations | Pointer record головы локальной таблицы |
| 19 | Место будущих graph roots | Pointer record; пока содержит нулевой адрес |
| 20 | Владелец канонического TYPE/name context | Pointer record с адресом native arena handle |
| 21 | Непосредственный supervisor минимальной owner boundary | Pointer record с адресом arena handle либо нулём |
| 22 | Число незакрытых непосредственных детей этой boundary | Запись `size_t` |

Все эти записи, включая поля 20–22, выдаёт тот же writer с TypeRef непосредственно перед payload.
`Message\context\canonical`, `Message\context\supervisor` и `Message\count\children` читают их через
обычный root storage и проверяют TYPE записи. В `KernelArena` нет параллельной копии этих полей.
Их адреса стабильны при расширении chunks.

`Types\initialization\start` сначала резервирует 12 ещё не опубликованных Header первичных описаний.
`Types\seed\build` связывает их TypeRef и шесть обычных полей каждого описания, создаёт root и его
23 slots, первичные списки и три записи owner-state. Для начальной арены context указывает на неё саму,
supervisor равен нулю и число детей равно нулю. Только после завершения этого конечного цикла
`start` публикует `arena.root` и `arena.ready`. Неполные ссылки разрешены writer только до этой
публикации; отдельной служебной C-таблицы для начальных TYPE нет.

Дочерняя арена разделяет с каноническим владельцем адреса первичных описаний и **сами head records 12/13**.
Для полей 14–22 создаются собственные записи. Поэтому имена слотов, native/reserve/comments и
состояние её детей локальны, а равные TYPE и написания получают общий адрес. Child root и все его
записи подготавливаются до публикации и увеличения счётчика supervisor. `close` отказывает владельцу
с открытыми детьми; при успешном закрытии уменьшает счётчик непосредственного родителя и освобождает
только собственную арену. Это обычное отношение времени жизни, без особого освобождения canonical
storage по числу заимствований.

Этот счётчик ограничивает минимальную внутреннюю owner boundary. Он не является полной реализацией
`Thread.children`, mailbox или supervision API; перенос `Thread` остаётся OPEN. Проверки root-state,
общих TYPE/name адресов и цепочки parent → child → grandchild не закрывают qualification/merge/adopt.

## Группы и вложенные помощники

Полный общий DATA учитывает типы, порядок и имена входов, результат и значения объявления.
Совпадение одного имени аргумента недостаточно для объединения.

- `Arena\request` содержит arena/count/alignment; `room` добавляет только chunk и читает внешние
  count/alignment лексически.
- `Names\text` содержит arena/bytes/count; его `links` добавляет spelling/next. Аналогичный помощник
  регистрации имени читает свой slot из активной группы `binding`.
- `Tables\association\lookup` вызывает `find()` без повторной передачи того же DATA.
- Группы Array разделены по полному договору: создание, пара источника/назначения, запрос оси,
  изменение длины. Физическое чтение общего TYPE вынесено в `facts`.

Старые имена процедур не сохранены в виде сотен однооперационных обёрток. При повторном входе в ту же
DATA-группу explicit actual изменяет её места; возврат их не восстанавливает. Поэтому необходимые
локальные снимки входов в `Types\composition` остаются CODE-локалями. Это соблюдение общего договора,
а не дополнительная копия программы.

## `independent: immutable`: общий договор владельца

Действующая норма — [семантика §23](../../docs/spec/LMX_semantics.en.md#eternal),
[квалификация](../../docs/spec/LMX_semantics.en.md#qualification),
[collection](../../docs/spec/kernel-implementation.en.md#arena) и [CORE §7](../../docs/spec/CORE.md).

Комбинация `independent: immutable`, с `const` или без него, сохраняет каждое созданное вхождение
ветви у его владельца до уничтожения всей этой арены. Это верно и для ветви, объявленной внутри
обычного тела. Потеря ссылки из окружающего графа не отменяет удержание. `independent` задаёт нулевой
структурный parent корня; достаточное время жизни внешних сохранённых ссылок и immutable preflight
остаются обязательными. Одна из двух квалификаций по отдельности не даёт всего этого договора.

R0 не получает отдельный класс хранения или исключительный механизм. Время жизни начального модуля
следует из обычного владения его ареной. Ветвь другого владельца остаётся у него; получатель хранит
физическую ссылку. При `adopt` владельцы используемых ветвей должны оставаться в допустимой новой
цепочке Message-предков. Отказ предшествует изменению supervision. Явная подготовка `independent`
копирует только мешающие такому переносу ветви и не выполняет `adopt` сама.

Прочитанные старые точки для дальнейшего переноса:

| Старый участок | Что требуется сохранить при замене носителя |
| --- | --- |
| `lmx_gc_graph.lm2`: `lmx_gc_mark_value`, `lmx_gc_mark_pool`, `lmx_gc_block_live` | Владелец удерживает квалифицированные ветви; чужое заимствование не делает получателя владельцем. Старый sealed pool не может остаться способом определения TYPE. |
| `lmx_range.lm2`: `lmx_range_sealed_profile`, `lmx_range_import_selected`, `lmx_range_home` | Различение владельца и заимствованного диапазона, достаточное время жизни. Membership квалифицированного типа читается из TypeRef, а не выводится из `pool.profile/sealed`. |
| `lmx_graph_copy_owned.lm2`: `lmx_copy_profiles_valid`, `lmx_copy_retained_profiles`, `lmx_copy_is_terminal_profiles`, `lmx_qualify_tree_preflight_full` | Полный preflight перед публикацией; удержание разрешённых внешних целей как terminals; единый map для остальных копий и сохранение циклов/sharing. |
| `lmx_thread.lm2`: `lmx_thread_adopt`; `lmx_reparent.lm2` | Предметный перенос ancestry preflight и изменения supervision ещё OPEN; `lmx_reparent` требует дополнительной описи потребителей. |

**Черновик пока не исполняет квалификаторы, `merge`, `adopt` или GC.** Его простой режим сохраняет все
выданные записи до уничтожения владельца. Проверка родитель → ребёнок → внук проверяет обычную
границу жизни владельца и общий доступ к каноническим описаниям; она не является проверкой
`independent: immutable`. Поля canonical context не объявляются наследованием пользовательских
значений при создании Message. Полная конструкция L3 Thread, передача разрешённых ссылок и правила
retention должны быть перенесены до заявления о поддержке этих операций.

## Полная опись выбранной базы

Область описи — **все 76 файлов `.lm2` непосредственно под деревом `selfbuild/src/l2src/`**
на закреплённой базе. Она не включает `selfbuild/tools/`, прежние L1-входы, overlay-кандидаты под
`dev/` и тестовые деревья. Их нельзя считать удалёнными или перенесёнными на основании этой таблицы.

Для `NEEDS_MAP` колонка компонента является предложением. Следующий исполнитель сначала читает
тела и реальные вызовы, затем уточняет разделение. Нельзя считать компонент выбранным только по префиксу файла.

**Итого: 76 модулей; 11 PARTIAL, 65 OPEN, 0 COMPLETE. Для 60 модулей предметная опись распределения ещё NEEDS_MAP.**

| Старый модуль | Компонент / предложение | Перенос | Опись |
| --- | --- | --- | --- |
| `convert.lm2` | types, expression | `OPEN` | `NEEDS_MAP` |
| `l1_backend_emit.lm2` | l1, cdoor | `OPEN` | `NEEDS_MAP` |
| `l1_backend_platform_posix.lm2` | l1, cdoor | `OPEN` | `NEEDS_MAP` |
| `l1_backend_platform_win.lm2` | l1, cdoor | `OPEN` | `NEEDS_MAP` |
| `l1_backend_state_helpers.lm2` | l1, cdoor | `OPEN` | `NEEDS_MAP` |
| `l1_backend_text.lm2` | l1, cdoor | `OPEN` | `NEEDS_MAP` |
| `l2_consumer_uses.lm2` | binding, types | `OPEN` | `NEEDS_MAP` |
| `l2_copy_uses.lm2` | binding, translator | `OPEN` | `NEEDS_MAP` |
| `l2_driver.lm2` | tool, translator | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_alloc.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_context.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_coords.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_core.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_emit.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_graph.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_helpers.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_intern.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_lower.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_resolve.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_types.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_useplan.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_values.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_frontend_views.lm2` | translator, binding, expression | `OPEN` | `NEEDS_MAP` |
| `l2_graph_build.lm2` | graph | `OPEN` | `NEEDS_MAP` |
| `l2_graph_retype.lm2` | types, graph | `OPEN` | `NEEDS_MAP` |
| `l2_graph_tool.lm2` | tool, graph | `OPEN` | `NEEDS_MAP` |
| `l2_libc.lm2` | cdoor | `OPEN` | `NEEDS_MAP` |
| `l2_machine_types.lm2` | types, cdoor | `OPEN` | `NEEDS_MAP` |
| `l2_receiving_source.lm2` | binding | `OPEN` | `NEEDS_MAP` |
| `lmx_arena.lm2` | arena | `PARTIAL` | `MAPPED` |
| `lmx_arena_blocks.lm2` | arena | `PARTIAL` | `MAPPED` |
| `lmx_arena_refs.lm2` | records, graph | `PARTIAL` | `MAPPED` |
| `lmx_array_owned.lm2` | records/arrays | `PARTIAL` | `MAPPED` |
| `lmx_array_ref_owned.lm2` | records/arrays | `OPEN` | `MAPPED` |
| `lmx_call.lm2` | translator/native, binding | `PARTIAL` | `MAPPED` |
| `lmx_chars.lm2` | names, records | `OPEN` | `NEEDS_MAP` |
| `lmx_chars_owned.lm2` | records | `OPEN` | `NEEDS_MAP` |
| `lmx_checks.lm2` | types, binding | `OPEN` | `NEEDS_MAP` |
| `lmx_child.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_clock.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_gc.lm2` | arena, thread | `OPEN` | `NEEDS_MAP` |
| `lmx_gc_graph.lm2` | arena, thread | `OPEN` | `MAPPED` |
| `lmx_graph.lm2` | graph, names, binding | `PARTIAL` | `MAPPED` |
| `lmx_graph_copy_owned.lm2` | interpreter/composition, arena | `OPEN` | `MAPPED` |
| `lmx_graph_run.lm2` | interpreter | `OPEN` | `NEEDS_MAP` |
| `lmx_ids.lm2` | names | `OPEN` | `MAPPED` |
| `lmx_implements.lm2` | types, binding | `OPEN` | `NEEDS_MAP` |
| `lmx_language_words.lm2` | parser, names | `OPEN` | `NEEDS_MAP` |
| `lmx_list_owned.lm2` | records/arrays | `PARTIAL` | `MAPPED` |
| `lmx_manager.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_manager_running.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_manager_running_lane.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_merge_owned.lm2` | interpreter/composition | `OPEN` | `NEEDS_MAP` |
| `lmx_orphan.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_platform.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_pool.lm2` | arena, records | `PARTIAL` | `MAPPED` |
| `lmx_post.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_process_deadline.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_range.lm2` | arena | `PARTIAL` | `MAPPED` |
| `lmx_reparent.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_root.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_schedule.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_scratch.lm2` | arena | `OPEN` | `NEEDS_MAP` |
| `lmx_service.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_settle.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_source_names.lm2` | names, binding | `PARTIAL` | `MAPPED` |
| `lmx_thread.lm2` | thread | `OPEN` | `MAPPED` |
| `lmx_turn.lm2` | thread | `OPEN` | `NEEDS_MAP` |
| `lmx_types.lm2` | types | `PARTIAL` | `MAPPED` |
| `lmx_value_owned.lm2` | records, binding | `OPEN` | `NEEDS_MAP` |
| `lmx_walk_values.lm2` | binding, interpreter | `OPEN` | `NEEDS_MAP` |
| `p0_own.lm2` | parser | `OPEN` | `NEEDS_MAP` |
| `p0_parser.lm2` | parser | `OPEN` | `NEEDS_MAP` |
| `p0_scan.lm2` | parser | `OPEN` | `NEEDS_MAP` |
| `p0_text.lm2` | parser | `OPEN` | `NEEDS_MAP` |
| `primitive.lm2` | types, interpreter | `OPEN` | `NEEDS_MAP` |
