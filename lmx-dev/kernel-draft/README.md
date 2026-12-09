# Черновик нового ядра LMX

Ядро и его проверочные программы написаны заново на LMX в `lmx-dev/kernel-draft/`.
`src/` предназначен для принятого замыкания самосборки. Черновик переносит алгоритмы
действующего прежнего ядра в единую модель типизированных значений, чистого графа,
общего DATA и обычных Message/Thread.

Основание текущей переработки — [разбор Fable](../../design/astra/from_fable_to_astra_about_kernel_redesign.md)
и [ответ Astra](../../design/astra/to_fable_from_astra_about_kernel_revision.md).
Донор восстановлен по рецепту s5 на базе `74a9cd6c880d872e2c3d12a605a213e89b4c9995`:
**78 поддерживаемых runtime-модулей**, их точные blob/SHA и цепочки наложений записаны в
[module-ledger.json](module-ledger.json). Прежний build и его исторические проверки
не служат приёмкой нового кода.

Замыкание — **70 LM2-файлов**: 48 модулей ядра и 22 файла проверок (по `closure.json` полного прогона 20 случаев на Windows, 8 декабря 2026). Полные прогоны на WSL (перевод, сборка GCC
с AddressSanitizer/UndefinedBehaviorSanitizer и **15 изолированных нативных случаев**) записаны по коммитам в
[таблице VERIFICATION](VERIFICATION.md#part-b-native-runs); исторический отчёт
`verification-20261206-184228-6313fbe88276` (база `74a9cd6c8`) разобран там же.
Случай `lexer` добавлен шагом 1, его прогон на WSL ещё не записан. Это приёмка перечисленных механизмов черновика; собственный compiler и B1/B2/B3 ещё не получены.

- [PORTING.md](PORTING.md) — восстановление донора, старые символы, новые группы и границы переноса.
- [VERIFICATION.md](VERIFICATION.md) — фактические source/native проверки и их расписки.
- [HANDOFF.md](HANDOFF.md) — порядок продолжения и открытые обязанности.
- [bootstrap-check.json](bootstrap-check.json) — все LM2 из `kernel/` и `tests/`.
- [Python-затравка](../bootstrap/README.md) и [служба разработки](../../tools/lmx_dev/README.md) — временные внешние инструменты проверки.

## Устройство

| Компоненты | Написанный механизм |
| --- | --- |
| `layout`, `arena`, `records` | Именованные физические views из LMX-фактов, стабильные чанки, один writer/restorer, TypeRef перед value, Header и настоящие slots; страничный индекс чанков, по которому пользователь арены спрашивает принадлежность. Хранилище каждого Array записано в конце своего блока (начало, байты, заголовок), так что адрес внутри него находит массив (`Arena\arena_address_to_ref_KernelOwned\held`/`read`); записи переезжают вместе с блоками и откатываются вместе с их заполнением. Запись графа в скаляр или указатель — `Records\arena_value_source\assign`. |
| `types` | Конечное начальное связывание 13 первичных описаний; family как адрес первичного описания; pointer/Array/uninit interning общего canonical context без блокировок: затвора в ядре нет. Тип — адрес общего описания; его создаёт только транслятор/интерпретатор (в черновике это `Types\arena_family_bytes_alignment_target_shape_requirements\intern` и тесты, которые играют транслятор). Четыре типа, известные ядру заранее, создаёт начальное связывание вместе с первичными: `@Thread`, `@Message`, `uninit:@` и Array указателей с одной неуказанной осью (`Types\arena_to_ref_lmx\thread_pointer`, `message_pointer`, `absent_pointer`, `pointer_array`). Пространство системных TYPE — одна namespace-Structure (блок `system`): каждое описание названо строкой своего слота; имена и семейства литералов (`name`, `decimal`, `hex`, `octal`, `quoted`) — первичные описания; запись без полезной нагрузки (отсутствие, атом имени) одна на описание в арене и интернируется. Числовые классы: корни `roots\signed_class`, `roots\unsigned_class`, `roots\logical_class`, `roots\floating_class` (`kernel/types.lm2`) и поле `KernelTypeFields.numeric` (`kernel/layout.lm2`). |
| `names`, `graph`, `tables`, `arrays` | Канонические имена: строка слота хранит каноническую строку либо Structure частей составного имени; slot → name и Structure → declaration-slot, native associations, плотные scalar/pointer Arrays, оси, reserve/resize и assignment. |
| `message`, `thread`, `child`, `schedule`, `turn` | Четыре поля Message, полный префикс Thread, единственный children Array, prepared publication, ход, расписание, stop/deadline и общий parent handshake. |
| `post`, `thread_mail`, `service`, `deliver` | Inbox/outbox/staged, target/donor pair, monitor/snapshot/cursor, selective receive, стабильный реестр и доставка через произвольный Thread. |
| `manager`, `manager_running`, `running_lane`, `running_work`, `settle`, `orphan` | Stepped и настоящие OS lanes, завершение прямых детей, orphan retention и освобождение. |
| `ownership`, `retention`, `graph_transfer`, `reparent` | Attach обеих цепочек арены, вечная цепочка для `independent: immutable`, общий relocation map, циклы/sharing, preflight и подготовка внешних ссылок до изменения надзора. Указатель внутрь хранилища массива держит массив: копия берёт всё его хранилище (с NUL строки), и указатель сохраняет своё место; `retention` держит массив с ветвью. |
| `checkpoint`, `collection`, `execution_roots` | Откат конструирования, стабильные адреса при GC, weak metadata fixed point, явные native continuation roots; рабочая арена сборщика одна на арену. Указатель внутрь хранилища массива держит массив с его длиной и parent. |
| `memory`, `platform`, `clock`, `thread_tls`, `calls`, `process_deadline` | Двери C только в телах переиспользуемых методов: `Memory` — память, строки, атомарный доступ и счётчики выделений и поисков, `Platform` — процесс, вывод, файлы и ветви `os` (`win:` — Win32, `default:` — POSIX); TLS/callback двери, прямой вызов тела хода, монотонное время и ограничение общего закрытия; политика остаётся в LMX. |
| `executor`, `executor_mail` | R0 под обычной структурной заглушкой, стандартное создание ребёнка, [цикл хоста](#host-loop), host settings через письмо и конечный typed exit consumer. |
| `text`, `scan` | Лексер шага 1 порта P0 (`kernel/text.lm2`, `kernel/scan.lm2`): знаки и разделители строки, числа, кавычки, C-префиксы и компактные атомы; не читает байта за концом среза и отвечает, где кончается токен. Единственное отличие от прежнего P0 — `==` не лексема. Два вспомогательных метода (`signs_sign`, `mark`) не имеют прямого имени в прежнем P0. Шаг 3 добавляет в `Scan` срезы физических строк, уровни точек, отступы-колонки, строчную разметку (`layout`) и заборы (`fence_scan_*`). |
| `admission` | Правило записи транслятора (`kernel/admission.lm2`, корень `Admission`): что принимается записью, а что остаётся деревом. Литерал записью становится, когда TYPE его принимает: целый — только точно, вещественный — округлением C; строка для указателя и литерал массива — записи. Методы `uninitialized`, `address`, `number_literal` и `minus` переехали сюда из `kernel/parser.lm2`; метод `initialized` разделён: диспетчер `arena_type_literal_negate\record` и под ним `number`, `address`, `pointer_string`, `array_string`. Строки литерала массива (`[...]`, группы, части через `;`) согласуются с осями без рекурсии, как у переводчика (`arena_type_square_made\walked`, ARRAY_STORAGE 4.3), и запись держит элементы; символы — записи; тест квадратной формы (`arena_value_name\square`) переехал из `Parser`. |
| `builder` | Проход `sys\fromLmx` по графу разборщика (`kernel/builder.lm2`, корень `Builder`): литерал, оставленный разборщиком как написано, получает запись своего значения (`literal`; значение, которого не держит ни один TYPE, остаётся листом своего написания); Frame, голова которого пишет системный TYPE (в том числе `@`, `[n]`), а тело TYPE принимает (`admission`), становится записью значения под объявленным именем; остальные именованные Structures регистрируются со своим слотом. Обход без рекурсии, внутренние раньше внешних. |
| `literal`, `parser` | Выходной слой P0 шагов 2–3 (`kernel/literal.lm2`, `kernel/parser.lm2`): построение графа написанного при чтении; о TYPE разбор не знает: числа, символы и `L"…"` он оставляет как написано (запись TYPE написания с адресом символов), прочие строки — `[]char` сразу. Построитель по написанию делает записи (числа `{decimal T}`, `{hex T}`, `{octal T}`, символы, широкие строки) из дескрипторов, созданных при старте. Открытое тело ждёт поля в рабочей арене разбора, закрытое становится Structure графа. Записи `P0Document`, `P0Field`, `P0Body`, `P0Stream` — в `kernel/layout.lm2`. Шаг 3 (уровни, заборы, пустые строки, комментарии, чтение по частям) — в `kernel/parser.lm2`. |
| `fields` | Читатель полей P0 шага 4 (`kernel/fields.lm2`, корень `Fields`): поля элемента читаются на стеке контекстов, так что глубина исходника не тратит глубину стека C; правило запятой (в граф не попадает), `:=` — атом; приставка с основой — одно составное слово, квадрат, приклеенный после слова, — Structure `слово[`, путь — атомы со знаком `\`. |
| `sys`, `printer` | `sys\fromLmx(text)` (`kernel/sys.lm2`) читает текст-массив разборщиком в арене текущего Thread и проходит по графу `builder` («значение или дерево»); квадраты остаются Structures `[` (приклеенные — `слово[`), их смысл решает компиляция ([заметки этапа 3](../../design/stage-3-translator/SQUARES.md)). `sys\toLmx(S)` печатает поля Structure (`kernel/printer.lm2`, корень `Printer`): повторное чтение даёт равный граф; печать идёт очередью на стеке, без рекурсии. |
| `grammar` | Удаляется: отдельного подпарсера графа нет, автор, 9 декабря: «Убирайте полностью весь этот подпарсер G !!!!» ([ресиверы](../../design/stage-3-translator/DESIGN.md#receivers)). |
| `binding` | Третья стадия транслятора, связывание ([проект P3](../../design/stage-3-translator/P3-BINDING.md), `kernel/binding.lm2`, корень `Binding`): каждому слову разметки G — вид (`variable`, `structure`, `type`, `system`, `door`) и цель в ячейке результата узла; видимость — обход самого графа вверх от места слова, таблицы имён нет; отказы B1 (слово не видно), B4 (два объявления на одном уровне), B2 (у владельца шага нет такого члена), B3 (шаг через скаляр или указатель глубже одного уровня) и B5 (одноимённые Structures без номера вхождения), B6 (голова вызова не вызываема), B7 (правая часть `Name :: …` — не описание DATA), B8 (приёмник `os:` без цели, ветвь не Structure, повтор ветви) и B9 (слово вне первой сборки); запросы `formals`, `formal`, `result` дают формальные входы и результат вызываемого, в том числе через указатель на сигнатуру; слова описания `::` ищутся назад и вверх, шаблон ниже называется путём от предка; цель перевода — явный вход связывания, приёмник `os:` берёт ветвь цели или `default`; голова вызова связана как слово ссылки (Structure — вид `method`). Сделаны шаги P3a, P3b, P3c и P3d; слово, с которого начинается индекс, и голова Frame в квадрате связываются как слова, слово с шаблоном операции получает вид `operator`; случай `binding` (эталон `tests/binding-reference.txt`, порождён `lmx-dev/redesign/sonnet/binding/binding_samples.py`). Слово двери, чей хвост — запись `layout:`, есть TYPE ([P3, раздел 10](../../design/stage-3-translator/P3-BINDING.md#10-type-двери)). Случай `binding_draft`: ворота на дереве вызовов черновика — все модули одной ареной, методы читаются от входов (`run` корня модуля) по вызовам и взятым адресам, каждый как CODE со своим родителем как DATA, для обеих целей (`win`, `linux`); отказов нет. |
| `operand` | Аргументы операции ([EXPRESSION_ALGORITHM §1](../../docs/spec/EXPRESSION_ALGORITHM.md), правило автора от 9 декабря: неподходящий аргумент left или right при одном корректном — унарный оператор; `kernel/operand.lm2`, корень `Operand`): `Operand\arena_slot_to_int\argument` — класс узла в ячейке разметки (нет, операция, TYPE, значение; группа из одного вхождения — это вхождение), `Operand\left_right_declared_to_int\template` — шаблон, который операция берёт по классам аргументов и объявленным шаблонам. Одна функция для шага `\` пути в `Binding` и для каждого знака в выражениях (P4); отдельной ветви для TYPE или `cast` нет. |

Файлы находятся в [kernel/](kernel/). Таблица фиксирует наличие реализаций; результаты
исполняемых проверок и оставшиеся границы описаны отдельно в VERIFICATION и PORTING.

<a id="thread-step"></a>
`Thread\item_ticks_now\step` — один шаг Thread: ход (тело и граница хода), счёт своего срока, затем работа
родителя над своими `Thread.children`: раунд своего менеджера, сироты, которых он держит, и завершение готовых
детей. Шаг вызывают нить ОС самого Thread, менеджер его родителя и заглушка исполнителя; другой код ядра ход не
исполняет. Thread без родителя, вершина дерева надзора, не завершает детей в своём шаге: это делает выход.
Тело, которое задаёт хост, привязано к Thread в записи расписания (`Thread\item_entry\bind`); 0 — телом служит
граф. Менеджер есть у каждого Thread с его создания.

<a id="activation-context"></a>
Ход входит в контекст активаций своего Thread. Контекст хранит арена Thread (`KernelContext`): его создаёт первый
ход, а освобождает арена, при присоединении арены — `Ownership`. Тело хода ищется один раз; пока строки нет, поиск
повторяется только после изменения таблицы своей арены. Граф из другой арены получает тело при привязке — копией
из таблицы той арены.

<a id="host-loop"></a>
Хост открывает R0 (`Executor\chunk_size_turn_limit_close_limit\open`) и ведёт его `Executor\item_entry\run`: шаг R0
в каждом миллисекундном слоте, пока R0 не завершится или не остановится; отказ хода R0 — `invalid`. Свой цикл хост
строит из `Executor\item_entry_ticks_now\step`, а `Executor\item_now\renew` начинает срок R0 заново (прежний
`lmx_root_keepalive`). R0, чей срок вышел, `step` объявляет завершённым (`done`), и `run` возвращает `ok`. Выход —
`Executor\item_to_int\close`.

Реестр Thread (`ThreadFields\service`) перечисляет только его прямых детей: заводится при первом из них, в его
арене, и меняется только им; членство в `Thread.children` и строка реестра появляются и уходят вместе. R0
проходит обычную публикацию в реестр заглушки. Явно переданный справочник доставки (`Deliver`) — отдельный
реестр своего владельца.

Каждый метод — дочерняя Structure группы с общим DATA. Совпадает весь срез: типы, порядок,
имена, result и начальные данные. Вложенный helper добавляет свой DATA и получает внешний
кадр лексически. Значение, нужное после повторного входа, сохраняется в CODE local.

`Deliver\arena_limit\create(arena limit)` создаёт обычный Thread с собственным пустым графом
и `parent=0`. Его body получает текущий Thread и выполняет физический шаг доставки.
Клиентская связка `{postman, registry, API}` создаётся отдельно в арене вызывающего;
registry принадлежит той же арене. Эта связка служит отправке и поиску и не помещается
в пользовательский граф почтового Thread.

## Представление и время жизни

Непосредственный TypeRef стоит перед выровненным value. Выравнивание обеспечивается перед
префиксом. Отсутствующий скаляр или указатель имеет отдельный uninit TYPE и только префикс.
Array с момента объявления имеет настоящий дескриптор, включая нулевую длину.

Базовая запись `lmx` (описана в `layout.lm2`, пишется `@lmx`) содержит ровно `parent`, `length`,
`storage`. Storage — сырые выровненные байты
своего значения; отдельного вида записи или TYPE для backing нет. TYPE, имена, ассоциации,
reserve, continuation tokens и состояния механизмов представлены обычными типизированными
данными. Семейство TYPE определяется адресом первичного описания. Для полей служебных
записей используются имена из `layout.lm2`; native view не становится владельцем семантики.

Заголовок читают `length(S)` и `parent(S)` — для любой ссылки на Structure, — а `sys\changeParent(S P)` пишет только
родителя. Объявление с именем `parent` или `length` перекрывает запрос, и тогда читается поле.

<a id="bootstrap-output"></a>
Затравка переводит замыкание в один файл C без замков: единственная синхронизация ядра — почта. Все описания типов
и канонические строки замыкания она создаёт при старте в статических переменных C, адреса владельцев DATA — тоже
статики. После старта канонические таблицы только читаются; форма, которой во время исполнения нужен новый тип,
отвергается. У каждого владельца DATA есть номер, и контекст активаций держит по ячейке на номер: тело берёт на
входе указатели своих лексических владельцев и читает поля без поиска. Вызов по типизированной ссылке находит вход
по адресу Structure за одно обращение к хеш-таблице.

Проверка семейства — сравнение с одним первичным описанием: `fields\family = Types\arena_to_ref_lmx\characters(arena)`
читается «это Array». Второго имени для того же данного нет; отдельная группа `family` имела бы те же DATA,
что `Types\arena_to_ref_lmx` ([группы единых аргументов](../../docs/spec/L2_L3_CODING_INSTRUCTION.md#uniform-argument-groups)),
и повторяла бы его методы.

| TYPE | Семейство — первичное описание | Метод |
| --- | --- | --- |
| Array | `characters` | `Types\arena_to_ref_lmx\characters` |
| uninit | `absent_size` | `Types\arena_to_ref_lmx\absent_size` |
| указатель | `pointer` | `Types\arena_to_ref_lmx\pointer` |
| Structure, `message`, `thread` | `structure` | `Types\arena_to_ref_lmx\structure` |
| описание TYPE | `meta` | `Types\arena_to_ref_lmx\meta` |
| `size`, `character`, `integer`, `unsigned_integer`, `long_integer`, `real` | само это первичное описание | `Types\arena_to_ref_lmx\size`, `character`, `integer`, `unsigned_integer`, `long_integer`, `real` |

Message имеет `running`, `success`, `handoff_ready`, `graph`. Первые три — независимые
атомики с relaxed-доступом. Thread сохраняет Message-префикс; надзор образуют `parent`
и единственный Array `children`. Heartbeat одинаков для всякой пары родитель/ребёнок,
включая R0 и структурную заглушку. Арена управляет памятью и не дублирует дерево Thread.

Общий договор [independent: immutable](../../html/LMX_semantics.en.md#eternal) сохраняет
исходный адрес и арену допущенной ветви при merge. Каждый созданный экземпляр остаётся
до уничтожения его арены: ветвь лежит в вечной цепочке арены ([часть Б](#part-b-contracts)),
описи вечных записей нет. `Reparent` выполняет preflight и подготовку ссылок перед сменой
надзора. Явная внешняя подготовка материализует зависимости от исходной арены; wire encoding и
восстановление чужих canonical types ещё открыты.

Collector освобождает целые недостижимые чанки, сохраняя адреса оставшихся значений.
Он видит typed values и raw storage своей обходимой цепочки, снимок inbox и execution roots. Рабочая арена сбора
у арены одна на всю её жизнь и перематывается каждым сбором; чанк по адресу находит страничный индекс. После первого
хода ход со сбором ничего не ищет и берёт память из кучи, только когда растут данные Thread (счётчики
`Memory\statistics` над `c.lmx_allocations()` и `c.lmx_searches()`); обход цепочки чужим читателем считается поиском.
Значение вне этой цепочки — чужое, каноническое или вечное — он не судит: не читает, не
помечает и не освобождает. Поэтому ветвь `independent: immutable` из вечной цепочки он обходит
стороной; она живёт до смерти арены владельца. Безтиповой `@` — ссылочная ячейка: сборщик следует за ней по типу записи цели. Любой указатель внутрь хранилища массива (`@int: p @a[1]`, `@char: s "abc"`, элементы `[]@char`) держит сам массив, найденный по записи в его блоке; типизированный указатель на скаляр в хранении без массива-владельца удерживает чанк без чтения типа записи, а безтиповой `@` с таким адресом вне контракта сборщика и остаётся в отказе.
Слабые таблицы обрабатываются до неподвижной точки по живым чанкам. Неподдержанный interior
pointer или dense composite возвращает partial до pruning/sweep. Checkpoint относится
к незавершённому выделению и публикации локальных голов; прежние программные эффекты
и canonical interning он не отменяет.
Execution token, удержанный после mark, запрещает revert, и успешный откат не перезаписывает эту голову; вечную
цепочку откат не освобождает.

## Message канонической арены

Message, который создаёт `Message\chunk_size\open`, — владелец контекста типов и имён, а не Message программы. Его граф —
отдельная пустая Structure `lmx` длины 0 в той же арене с обычным заголовком (`parent` 0, `length` 0, `storage`),
созданная `Graph\arena_parent_count\create(arena 0 0U)`. Служебный корень арены (`arena\root`: таблицы, первичные описания)
остаётся полем арены и не служит графом ни одного Message: граф Message — корень языка
([CORE §7](../../docs/spec/CORE.md)). `MemoryCheck\run` (случай `memory`) утверждает, что граф такого Message — Structure
длины 0, а не `arena\root`.

<a id="part-b-contracts"></a>
## Договоры части Б первого пункта плана

Решения записаны в [дизайне части Б](../../design/plan-first-item/CONTRACTS-B.md). Для черновика они значат следующее.

- **Блокировки только у почты** ([Б1](../../design/plan-first-item/CONTRACTS-B.md#b1-gate)). В аренах блокировок нет: между
  аренами читаются только неизменяемые данные — общие описания типов и ветви `independent: immutable`.
  Единственная синхронизация — монитор почтового ящика при доставке письма.
- **Платформа — ветви `os`, как в прежнем ядре** ([Б2](../../design/plan-first-item/CONTRACTS-B.md#b2-platform)). `platform.lm2`
  держит переносимые группы пакета `Platform` один раз (процесс, вывод, файлы) и внутренний `os:` с группами ветвей
  `win:` (Win32) и `default:` (POSIX); корневой `os:` выбирает только заголовки ОС. `running_work`, `process_deadline` и
  `executor_mail` идут через неё. Остальное ядро не пишет `c.*`: память, строки и атомарный доступ — методы `Memory`
  (`memory.lm2`), тела которых — единственное место двери; те же методы нужны L3, где двери нет. Типы раскладки пишутся
  по имени (`@lmx`, `@KernelArena`), операторы — `sizeof(T)`, `sys\alignof(T)`, `sys\offsetof(T member)`, `length(S)`,
  `parent(S)` и `sys\changeParent(S P)`. Вне тел обёрток `c.` называет только имена среды выполнения затравки:
  `LmxCallback`, `lmx_callback_*` и `lmx_thread_current`, который читают и пишут только `Thread\ref_lmx\current` и
  `Thread\item\make_current`.
  Цель перевода — явный вход: `targetOs` и `data_model` в
  [bootstrap-check.json](bootstrap-check.json). Проверено на обеих целях
  ([VERIFICATION](VERIFICATION.md#part-b-native-runs)).
- **Message канонической арены** ([Б3](../../design/plan-first-item/CONTRACTS-B.md#b3-message)) — раздел выше.
- **Ветви `independent: immutable`** ([Б4](../../design/plan-first-item/CONTRACTS-B.md#b4-eternal)). Объявление с обоими словами
  строится в прогоне арены: пока прогон открыт, память берётся из вечной цепочки. Сборщик судит
  только значения своей обходимой цепочки. Присоединение арены переносит обе цепочки. Корни
  пройденных вечных объявлений обходчик передаёт временным списком `eternal_roots` в
  `GraphTransfer\source_destination_graph_eternal_roots\copy` и `Child\source_arena_child_arena_graph_eternal_roots_limit\create`: значение исходной арены из такой ветви
  разделяется по ссылке, а не копируется. При смене родителя ядро само копирует достигнутые
  значения, чей владелец выпадает из новой цепочки предков, в прогон промежуточной арены. Запись в
  `immutable` отвергают интерпретатор и L3; защитных проверок ядро не делает.

## Как проверить

Сначала создайте [отдельную конфигурацию приёмки](VERIFICATION.md#reproduce)
`build2/lmx_dev/acceptance-source-config.json` по приведённому там рецепту: source-фазе
`DraftAcceptance\run` он задаёт бюджет 1800 секунд вместо обычных 300 и сохраняет существующие lock,
busy markers и ограничения памяти.
Команды отдельных source-фаз и общего приёмочного драйвера из корня репозитория:

```sh
python -B tools/lmx_dev/entry.py --config build2/lmx_dev/acceptance-source-config.json check lmx-dev/kernel-draft/tests/acceptance.lm2 --phase syntax --entry 'DraftAcceptance\run'
python -B tools/lmx_dev/entry.py --config build2/lmx_dev/acceptance-source-config.json check lmx-dev/kernel-draft/tests/acceptance.lm2 --phase static --entry 'DraftAcceptance\run'
python -B tools/lmx_dev/entry.py --config build2/lmx_dev/acceptance-source-config.json check lmx-dev/kernel-draft/tests/acceptance.lm2 --phase translate --entry '<entry случая из CASES, например MemoryCheck\run>'  # по одному случаю, см. ниже
python -B lmx-dev/bootstrap/check_kernel_draft.py --config build2/lmx_dev/acceptance-source-config.json --timeout 900
```

Служба проверяет всё замыкание manifest. Syntax строит граф; static проверяет поддержанный
семантический lowering; translate выдаёт C и closure manifest. Эти фазы не запускают
LMX-программы или C-компилятор. Общий catalogue использует результат того же прохода.

Приёмка переводит каждый случай отдельно (автор, 8 декабря): entry перевода — программа этого случая
(`CASES[name]` в драйвере, например `MemoryCheck\run`), через тот же `check:translate` и тот же draft
closure. Переводы идут один за другим, никогда параллельно. Сразу после перевода случай компилируется
теми же флагами и исполняется с прежними ожиданиями кодов выхода и настройками ASan; LeakSanitizer
только у `thread`. `tests/acceptance.lm2` остаётся источником, но не переводимым entry. Инвентаризация
исходников проверяется до и после каждого случая и на весь прогон. `--case` выбирает случаи.

[Нативный драйвер](../bootstrap/check_kernel_draft.py) для каждого случая записывает в отчёт результат
службы, артефакты (путь, sha256, размер), компиляцию (лог, число предупреждений), исполняемый файл,
результат запуска и секунды перевода с пиковой памятью (на Windows — системная память во время перевода).
Выходы находятся в уникальном каталоге `build2/kernel-draft/`, по каталогу на случай.
По умолчанию включены AddressSanitizer и UndefinedBehaviorSanitizer; LeakSanitizer — только у случая `thread`.
Служба, компиляция и исполнение соблюдают общий machine lock; legacy permit не требуется.

| Case / исходный entry | Различающее наблюдение |
| --- | --- |
| `base` / `DraftChecks\run` | Writer, прямой TypeRef и каноническое имя. |
| `physical` / `PhysicalCheck\run` | Смешанный поток, alignment, uninit, стабильные адреса и raw backing. |
| `names` / `NamesCheck\run` | Канонизация, slot names, declaration-slot и parent. Большой источник читается не квадратично: строки таблиц имён, просмотренные на строку источника, считает `Memory\statistics\name_rows`; при 4000 новых именах и ещё 16000 в той же арене их не больше 200. |
| `conversions` / `ConversionCheck\run` | Таблица преобразований по адресам дескрипторов: identity, пара без строки с приёмником даёт отказ, неимпортированный конец не сохраняется, void без числового класса (0), класс opaque. |
| `graph_tables` / `GraphTablesCheck\run` | Перекрывающиеся slots и внешние native associations. |
| `arrays` / `ArrayCheck\run` | Оси TYPE, fixed/dynamic, zero extent, reserve/resize и assignment. |
| `places` / `PlacesCheck\run` | Общий DATA, lexical uninit, повторный вход и CODE locals; все фактические вычисляются до связывания. |
| `mail` / `MailCheck\run` | Сохранение donor/target при отказе, cursor, staged publication, stable service и промежуточный почтовый Thread. |
| `memory` / `MemoryCheck\run` | Checkpoint, weak metadata, raw storage, retention, execution token и partial без sweep; страничный индекс арены; указатели на строку и на элемент держат массив через копию и сборку. |
| `ownership` / `OwnershipCheck\run` | Общий map, immutable sharing, reparent и явная внешняя подготовка. |
| `thread` / `ThreadCheck\run` | Независимые флаги, parent handshake, ход, stop и deadline. |
| `running` / `RunningCheck\run` | Настоящие OS lanes, TLS, shared canonical context, join и deadline disarm; один контекст активаций на Thread и тело хода, найденное один раз; ход со сбором после первого не берёт память и не ищет. |
| `executor` / `ExecutorCheck\R0` | R0, ordinary child publication, settle, failed-child ownership и close; дерево без своих нитей, сирота у ребёнка R0, самоостановка R0 без ответа; цикл хоста: пауза между шагами, отказ тела, `renew`. |
| `executor_mail` / `ExecutorMailCheck\run` | Settings в inbox R0, typed exit, отказы неверного sender/type, точные байты stdout/stderr и receipt. |
| `deadline_expiry` / `RunningCheck\expired` | Отдельный процесс завершается ожидаемым SIGABRT с диагностикой watchdog. |
| `lexer` / `LexerCheck\run` | Имена, числа, знаки и кавычки; каждое положение файлов автора сравнивается с ответами прежнего P0 (`tests/lexer-reference.txt`). Единственное отличие — `==` не лексема. |
| `parser_output` / `ParserOutputCheck\run` | Образцы выходного слоя P0 печатаются прежним форматом дампа и сравниваются с `tests/parser-output-reference.txt`; записи, имена и отказы проверяются на самом графе; вложенные `[...]` и символы — записи (`328372503`). |
| `parser_stream` / `ParserStreamCheck\run` | Образцы потокового разбора шага 3 (уровни, заборы, пустые строки, комментарии, чтение по частям) сравниваются с `tests/parser-stream-reference.txt`; образцы пишет `lmx-dev/redesign/sonnet/parser-port/parser_stream_samples.py`. Длинный вход — `tests/parser-stream-long.txt`. |
| `parser_set` / `ParserSetCheck\run` | Набор разбора автора (образцы — `redesign/sonnet/parser-port/parser_set_samples.py`, эталон `tests/parser-set-reference.txt`, пропуски с причинами `tests/parser-set-skips.tsv`): каждый случай читается целиком, в каждом разбиении частей и с ожиданием на своём месте; отказ печатается как `REFUSED code line:column`; затем весь набор проходит через службу разбора. |
| `parser_service` / `ParserServiceCheck\run` | R0 запускает разборщик своим ребёнком на отдельной дорожке; один ход R0 читает через него источники: граф равен графу прямого разбора с `Builder`, имена канонические, отказ даёт 0 и место в ответе, много запросов подряд; закрытие забирает службу вместе с деревом. |
| `printer` / `PrinterCheck\run` | Круг `fromLmx(toLmx(G))` = G по структуре на всех читаемых источниках наборов разбора и `tests/printer-sources.txt` (квадратные формы); литералы с суффиксами и записи объявлений; `sys\fromLmx` без Thread, с Thread и на отказе; имён построитель не разрешает: необъявленные головы и слова строятся как написаны, и так же после объявлений тех же слов. |
| `parser_random` / `ParserRandomCheck\run` | Генератор источников (автор, 8 декабря): слова вне байтов грамматики, строки, числа, фреймы, вызовы, группы, квадраты, вертикальные тела, пробелы; ожидаемый дамп пишется вместе с источником; круг `sys\toLmx` и повторный разбор. Семена 88172645463325252 + 7919·k, по 64 источника на семя. |

Для одной области используется `--case`, например `--case memory`; параметр повторяемый.
Полное замыкание переводится и при адресном выборе. В полном прогоне до добавления `parser_output` 14 случаев завершаются exit 0, а
`deadline_expiry` — ожидаемым SIGABRT (на Windows — exit 3) с проверенной диагностикой.
Точные verdict, hashes и ограничения sanitizers находятся в VERIFICATION.

## Разбор и семантика

Парсер строит вложенность по отступам, оставляя `return` и `end` обычными узлами. Одноуровневый
`return:` после `if:`/`else:` остаётся следующим элементом окружающего блока. DATA и CODE
допускают многоуровневый dedent без обязательного closing marker. `---` из 3–80 дефисов
сохраняет структурную роль; `end` обрабатывает semantic consumer.

В CODE обычная форма Structure выполняет вызов; в DATA объявляет данные. Return действует
на написанном месте: возврат в CODE и описание результата в DATA. Непотреблённые данные
разбираются без имитации исполнения. Двери `c.*`/`py.*` являются атомами, native field после
места LMX записывается `p\field`.

Выходной слой P0 шагов 2–3 строит граф при чтении (`kernel/parser.lm2`); печать `tests/graph_dump.lm2` выдаёт прежний дамп для сравнения. Шаги 3–5 перенесли уровни, заборы, пустые строки, комментарии, чтение по частям, блочные строки и сырые комментарии, ограниченные группы, запятую, `#`, Mix и метки строк; шаг 5 принят (VERIFICATION). Соответствия прежнему коду — в [module-ledger.json](module-ledger.json).

## Граница результата

Полные модели TYPE, directed satisfies/implements и conversions, построитель квадратных групп и codec,
общий binding, интерпретатор, собственный translator и build consumer остаются открытыми.
Физический GraphTransfer не подменяет языковой copy или полный semantic merge. Внутренние
операции исходят из своего явного допуска; поддержанная physical форма не доказывает
квалификацию произвольного source graph.

Новый самособирающийся compiler ещё не получен. B1/B2/B3, новый seed и перенос в `src/`
имеют отдельные условия в [плане](../../work_plan.md#stages). Успех внешнего переводчика
и нативных component cases не заменяет эти ворота.
