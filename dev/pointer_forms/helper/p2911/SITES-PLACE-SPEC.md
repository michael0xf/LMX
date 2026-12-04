# SITES-PLACE-SPEC — опись мест для шага 404 (29.11.1): статический place_spec у выбранного машинного варианта

helper, 4 декабря 2026. Request CODER-HELPER-404-PLACE-SPEC-SITES-20261204-01. Только чтение.
Действующие исходники: наложение s5 побеждает; там, где файла в s5-наложении нет, назван файл ядра
(`selfbuild/src/...`) и это отмечено. Сокращения путей: run = `dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2`,
call = `dev/pointer_forms/sonnet/s5/src/l2src/lmx_call.lm2`, impl = `dev/pointer_forms/sonnet/s5/src/l2src/lmx_implements.lm2`,
graph = `dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2`, emit = `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2`,
fe = `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2`, walk = `dev/pointer_forms/haiku/s5/src/l2src/lmx_walk_values.lm2`,
build = `dev/pointer_forms/sonnet/s5/tools/build.lm2`, names = `selfbuild/src/l2src/lmx_source_names.lm2`.

## 1. Где удерживается выбранный машинный вариант при подготовке вызова

- Вариант — запись Lmx: дескриптор, его ребёнок 0 — список вариантов, вариант держит ребёнка 0 — сигнатуру, ребёнка 1 — лист LmxPrimitive (fn+signature), поля 2–5 — module, entry_name, lm1_path, c_path; строит её `lmx_graph_native_descriptor` (graph:740–757, поля 2–5 на graph:752).
- Один явный установщик — `lmx_native_install(arena, code, entry, signature, module, entry_name, lm1_path, c_path)` (graph:765–781); нулевой дескриптор снимает привязку (graph:769–770), таблица — `native_calls` арены-владельца (call:134–151, 193–215).
- Выбор варианта — `lmx_native_variant(arena, code)`: первый кандидат дескриптора, чей entry разрешается (call:180–186; «There is currently one candidate per descriptor» — call:168; линки variants→variant по call:169–177).
- Во время вызова вариант удерживается в записи активации: поле `native_variant` типа `@: Lmx` в `LmxActivation` (build:1171, fputs-определение struct LmxActivation); пишет его `lmx_call_prim_values_variant` сразу после `lmx_activation_push` — `active\native_variant := variant` (call:678).
- Вариант удерживается живым корнями исполнения, чтобы подмена строки таблицы не переключила entry: push `variant_roots` в call:668–670 (комментарий-договор на call:179) и на стороне Graph в run:10378–10380.
- Графовый исполнитель держит вариант локально в `lmx_graph_invoke_selected`: выбор на run:10333–10338 (через `lmx_native_variant` или явно переданный `chosen`), и протягивает его дальше через `lmx_graph_pair_written` (run:12495, параметр variant) к повторному чтению результата на run:12752–12755.
- Читают удержанный вариант: `lmx_graph_work_open_compiled` берёт args активации — `args := lmx_graph_variant_arguments(g, code, active\native_variant)` при `active\code = code` (run:3012–3015).

## 2. Где генератор Graph пишет физические заголовки args и returns и кто их читает

- Генератор испускает конструктор `lm_graph_signature<N>(l2_g)`: `lmx_graph_compiled_signature(l2_g, "<результат>")` — заголовок returns, затем `lmx_graph_compiled_arguments(l2_g, l2_signature, <ширина>)` — запись args, затем по слотам входов, затем проекция (emit:2951–2963).
- Слоты args заполняет испущенный `lm_graph_signature_inputs<N>`: по слоту `lmx_graph_compiled_argument(l2_g, l2_arguments, slot, "имя", "слово")` для скаляра (emit:2900–2906) и `lmx_graph_compiled_typed_argument(l2_g, l2_arguments, slot, "имя", описание-запись)` для типизированного формала — kind 3, описание строит `lm_graph_emit_node` (emit:2908–2917); завершает `lmx_graph_project_compiled_arguments(l2_g, l2_arguments, count)` — проекция номеров (emit:2924).
- Установку подписи в вариант испускает `lm_graph_emit_native_install`: при contract ≠ 0 перед `lmx_native_install` испускается `l2_signature: lm_graph_signature<N>(l2_g)` и подпись передаётся установщику (emit:2856–2884, особенно emit:2863 и 2875–2878).
- Путь фронтенда передаёт подпись 0: `lm_compiler_emit_native_install` пишет `lmx_native_install(l2_program_arena, l2_entry_leaf, <символ>, 0, 0, "<символ>", 0, 0)` с комментарием «The prepared signature, the module and the C path are not known here» (fe:20382–20394).
- Сами конструкторы заголовков — функции run-файла: `lmx_graph_compiled_signature` (run:12904), `lmx_graph_compiled_arguments` (run:12921), `lmx_graph_compiled_argument` (run:12932), `lmx_graph_compiled_typed_argument` (run:12938), `lmx_graph_project_compiled_arguments` (run:12956).
- Читатели заголовков выбранного варианта: `lmx_graph_variant_result` читает returns-заголовок через `lmx_callable_headers_at(owner, signature, 0, 1, …)` и проверяет скалярный ABI (run:10253–10277); `lmx_graph_variant_arguments` читает args через `lmx_callable_headers_at(…, 0, SIZE_MAX, …)` и требует имя «graph-arguments» (run:2153–2169); слот и witness входа читает `lmx_graph_compiled_input` — `lmx_implements_exec_index(owner, args, ordinal)` → `lmx_callable_entry(owner, args, slot, …)` → имя через `lmx_source_name_get` (run:2182–2201).
- По этим заголовкам открываются строки машинного кадра: цикл по `lmx_graph_compiled_input` с `lmx_graph_work_open_row` в `lmx_graph_work_open_chosen` (run:2949–2960), а место результата диспетчер выбирает по returns-заголовку варианта — `destination := c.lmx_walk_result_storage(…)` по типу из `lmx_graph_variant_result` (run:10436–10441), затем кадр открывается вызовом `lmx_call_prim_values_variant` с выбранным вариантом (run:10447).

## 3. Что такое place_spec сегодня

- place_spec — поле `@: size_t place_spec` сервис-строки `LmxSourceName` (поля key, port, code, place_spec, model_layout, place_uses, place_callable, pending_next, binding_private; fputs-определение в build:1255; комментарий «A compiled place interface (port -1) is its spec: m, SIZE_MAX, then a (code, type) pair per name» — build:1255).
- Дом строки — файл ядра names (в s5-наложении его нет; наложение не трогает `lmx_source_names.lm2`): чтение строки по ключу — `lmx_source_places(arena, key)` на порту −1 (names:87–91, комментарий о порте names:85–86).
- Создают spec сгенерированным кодом программы: испущенный адаптер вызывает `lmx_source_places_set(l2_program_arena, (cast: (@: void) l2_rw<root>), l2_cpt<mi>)` для split-мет (fe:7919; ядро — selfbuild/src/l2src/l2_frontend_emit.lm2:7446); сам писатель `lmx_source_places_set` — names:124–137, первый писатель выигрывает и иной spec возвращяет отказ (names:129–131).
- Читатели: `lmx_implements_unary_admission` — `row\place_spec` по адресу code, нулевой spec отвечает YES (impl:4866–4875, особенно 4871–4874); `lmx_implements_call_places_open` — `scope\requirements := interface_row\place_spec` с отказом при 0 (impl:4897–4904); `lmx_implements_places` сверяет `slot_table` с `scope\requirements` и копирует `required_slots` (impl:5030–5043).
- Соседние поля той же строки сохраняют собственный смысл: model_layout (names:95–108, читатель impl:4962–4975), place_uses (names:110–120, читатель impl:5003–5030), place_callable (names:335–352, читатель impl:4993–4997).
- Чистка: prepare обнуляет place_spec новой строки (names:190), отмена/уборка мёртвых строк снимает строку целиком (names:207–214, 230–271).

## 4. LmxCallPlaces.requirements: входы, выходы, вызывающие, приём DATA

- Запись `LmxCallPlaces` — parent, code, data, root_slots, root_count, required_slots, requirements; комментарий «The physical data coordinates of one reached Structure call. Stack-owned by its dispatcher» (build:1171, fputs-определение).
- Открывает её только `lmx_implements_call_places_open(arena, code, data, scope, @answer)` (impl:4880–4950): requirements берётся из SourceName.place_spec по адресу code (impl:4897–4904), требуемые слоты ищет `lmx_implements_named_places` по data (impl:4922, тело 4838–4862), установка в стек — `arena\call_places := scope` после полного ответа YES (impl:4944–4948); стек арены — поле `call_places` LmxArena (build:1212), обнуляется при открытии арены (sonnet s5 lmx_arena.lm2:113, 1040).
- Единственный открывающий вызов в исполнителях — запуск обходчика `lmx_call_launch` (walk:11089, вызов open на walk:11133; ядро-близнец — selfbuild/src/l2src/lmx_walk_values.lm2:10584); на графовом пути `lmx_graph_invoke_selected` область вызова НЕ открывает — UNKNOWN шире: других вызовов `lmx_implements_call_places_open` grep по всем действующим src не нашёл.
- Приём DATA относительно него: у обходчика admission ответа открытой области происходит ДО формирования строк и записи запуска — open (walk:11133) → `lmx_call_launch_rows` (walk:11142) → `lmx_call_launch_record` (walk:11145) → dest (walk:11147) → диспетчер (walk:11148); точечный приём значения поля открытой области — `lmx_implements_receive_data_field` (impl:5020–5026), физическая запись — `lmx_implements_receive_cell` (impl:4984–5015).
- Закрывает область `lmx_implements_call_places_close` — возврат parent и free root_slots (impl:4952–4958); вызов у обходчика на walk:11158–11159.
- Прочие читатели открытой области: `lmx_implements_code_slot` (impl:7214–7218), `lmx_implements_places` (impl:5030–5043), цепочка выбранных в GC — lmx_gc_graph.lm2:551, 608 (sonnet s5).

## 5. Как выбранный вариант получает place_spec сейчас

- Никак: цепочка «вариант → сигнатура → args/returns» (раздел 2) place_spec не переносит, и `lmx_native_install` не принимает spec — его параметры исчерпываются entry/signature/module/entry_name/lm1_path/c_path (graph:765).
- SourceName.place_spec держится по одному адресу вхождения (ключ строки — адрес `l2_rw<root>`, fe:7919), поэтому двух бинарных вариантов одного CODE он не представляет: первый писатель выигрывает, второй получает отказ 1 (names:129–131; сгенерированный строитель отвечает 1 на отказ — fe:7919–7920).
- Когда у выбранного native spec нулевой (строки нет или place_spec = 0): `lmx_implements_unary_admission` отвечает YES (impl:4872–4873), а `lmx_implements_call_places_open` идёт по обычному пути code_slot — имена и типы читаются из ЖИВОГО графа (impl:4923–4937), то есть сегодня нулевой spec означает live-fallback, что норме шага 404 противоречит («null spec выбранного native не означает live fallback» — next_core_tasks_v3.md:6894–6895).
- Требования выбранного варианта сегодня нигде не сверяются с DATA до диспетчеризации на графовом пути: проверка формы вызова идёт по method_data живого графа или compiled args (run:12500–12506), но admission требуемых мест перед `lmx_call_prim_values_variant` (run:10447) отсутствует.

## 6. Читатели code_slot и порядкового номера

- `lmx_implements_code_slot(arena, value, code, edge, …)`: value = code → координата самого вхождения `lmx_implements_exec_slot` (impl:7197–7198); иначе — слоты открытой области при requirements = 0 (impl:7214–7218); иначе слот по req_edge живого графа (impl:7219–7232); числовая обёртка — `lmx_implements_code_index` (impl:7235–7242).
- Внутренние скомпилированные связывания читают карту ВЫБРАННОГО варианта: `lmx_graph_compiled_input` проецирует номер через `lmx_implements_exec_index(owner, args, ordinal)` по args варианта (run:2186), а связывание формалов идёт по compiled args — `lmx_graph_bind_formals(…, compiled)` в `lmx_graph_pair_written` (run:12500–12515).
- Явные обращения data и code читают живой граф: OWN обходчика — `lmx_implements_code_slot(f\arena, f\node, f\source, index, …)` с комментарием «A distinct data occurrence cannot silently use a code ordinal» (walk:4355–4370, вызов на walk:4362); OF_EDGE пятипольной проекции — `lmx_implements_code_slot(…, root, view_model, index, …)` (walk:5855–5870, вызов на walk:5862); исполненный числовой доступ native — `lmx_call_index` через `lmx_implements_code_slot` (call:369–382, вызов на call:376).
- Проецирующую половину заголовка читает и `lmx_graph_call_formal_ordinal` — по compiled args через `lmx_callable_named_formal`, с откатом к живому графу при args = 0 (run:2212–2225).

## 7. Предложение минимальной правки (без кода)

- Нести static place_spec вместе с выбранным вариантом: добавить варианту поле (по образцу полей 2–5 graph:752 — например поле 6 place_spec), писать его в `lmx_graph_native_descriptor`/`lmx_native_install` (graph:740–781) и читать новым читателем рядом с `lmx_graph_variant_arguments` (run:2153).
- Источник поля при установке: `lm_graph_emit_native_install` (emit:2856–2884) передаёт вместе с подписью скомпилированную таблицу spec (ту же, что сегодня испускается вызовом `lmx_source_places_set` на fe:7919 — l2_cpt<mi>); испущенный конструктор `lm_graph_signature<N>` (emit:2951) или установщик кладёт её на вариант.
- Передать spec явно в requirements до приёма DATA: на графовом пути `lmx_graph_invoke_selected` (run:10286) после выбора варианта (run:10333–10338) и до связывания actuals (run:10386–10432) и выделения dest (run:10436–10441) открыть область вызова с `scope\requirements` = spec варианта — тот же `lmx_implements_call_places_open` с расширением «spec передан явно», либо парный открытый вызов.
- На пути обходчика выбрать вариант ДО приёма DATA: `lmx_call_launch` (walk:11089) сегодня получает вариант внутри диспетчера (`lmx_call_prim_values_origins` → … → `lmx_native_variant(arena, code)` на call:636); вынести выбор в launch, открыть `lmx_implements_call_places_open` с spec выбранного варианта (walk:11133) и провести уже выбранный вариант в диспетчер параметром.
- Унарную admission `lmx_implements_unary_admission` (impl:4866) читать по spec выбранного варианта, а не строки SourceName; нулевой spec выбранного native — «требований нет», не откат к живому графу (impl:4923–4937 остаётся для кода без вариантов).
- Ничего не менять в смысле model_layout/place_uses/place_callable физического слота (names:95–120, 335–352) и не вводить обязательный снимок code/exec-карты: читатели раздела 6 сохраняют разделение «скомпилированные связывания — карта варианта, явные data/code — живой граф».
- Явно затрагиваемые файлы: graph (поле+установщик), emit (испускание), run (читатель spec + открытие области в invoke_selected), call (протяжка выбранного варианта), walk (выбор варианта до open), impl (явный-spec вариант open и unary admission); ядро names остаётся без изменений.

## 8. Предложение контроля по образцу стендов Codex

- Стенд: один CODE, два бинарных варианта на одном вхождении (два `lmx_native_install` на тот же code, подмена строки таблицы — call:193–215), вариант A со статическим spec «место X требует int», вариант B со spec «место X требует Structure» (две таблицы вида l2_cpt, испускаются как сегодня на fe:7919 либо кладутся на варианты по разделу 7).
- Наблюдаемое 1 — решает spec выбранного варианта: при выбранном A приём DATA отвечает по spec A, при выбранном B — по spec B, хотя строка SourceName по адресу code одна (ответы LMX_IMPLEMENTS_* через открытую область — impl:4922, walk:11133–11139).
- Наблюдаемое 2 — подмена регистрации не переключает entry внутри вызова: вариант удержан (call:179, 678), после подмены строки посреди подготовки вызов продолжает выбранным (по образцу стендов held-native-variant и native-variant-dispatch.lm2 в dev/pointer_forms/codex/p2911/).
- Наблюдаемое 3 — нулевой spec выбранного native не означает live fallback: третий вариант без spec на коде, живой граф которого требует место, — admission отвечает «требований нет» (YES), а не прочтением живого графа (impl:4923–4937 остаётся недостижимым для варианта).
- Наблюдаемое 4 — порядок «spec до приёма»: отказ требования оставляет refs и dest нетронутыми (открытие области до run:10386–10438 / walk:11142–11148; отказ на walk:11137–11139 уже останавливает до строк).
- Ожидания из нормы: next_core_tasks_v3.md:6893–6895 («У выбранного варианта удерживать также его существующий static place_spec и передавать его явно в LmxCallPlaces.requirements до DATA admission. SourceName.place_spec по одному адресу code не представляет несколько бинарных вариантов; null spec выбранного native не означает live fallback»).
- Форма прогона — как у стендов Codex: contract-файл .lm3 + harness check_compiled_return_contract.py (dev/pointer_forms/codex/p2911/), запуск собранным graph_trans-prod; сравнивать ответы admission и текст отказа, не внутренние поля.

## Не найденное и границы поиска

- Имени `LmxCallPlaces.requirements` соответствует поле `requirements` записи `LmxCallPlaces` — найдено (build:1171, impl:4901, 4922, 5043, 7215); одноимённого отдельного типа нет.
- `SourceName.place_spec` — найдено как `LmxSourceName.place_spec` (build:1255; names:124–137); отдельного типа `SourceName` нет — строка называется LmxSourceName.
- Поля «машинный вариант» как отдельной записи нет: вариант — ребёнок дескриптора native-таблицы (graph:740–757), держатель при подготовке — `LmxActivation.native_variant` (build:1171, call:678). Поиск: grep native_variant / variant по трём s5-src и ядру (разделы 1, 5).
- Граница: doc-only; код не писал, сборок не делал, файл не коммичен.
