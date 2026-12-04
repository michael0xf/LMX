# Инвентаризация конструкторов сигнатур `::` и `->` (разделы A-G; Request ID CODER-HELPER-S1-SIG-CONSTRUCTORS-20261204-S1; helper, 4 декабря 2026; только чтение и прогоны, кода нет)

helper, 4 декабря 2026. **Request ID: CODER-HELPER-S1-SIG-CONSTRUCTORS-20261204-S1.** Пробующий инструмент (прогоны, не сборки): `build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe` (coder-ptrfix01). Файл открывают разделы F и G; другие работники дописывают свои разделы в тот же файл.

Норма: `docs/spec/LMX_semantics.ru.md` — #fn-signature (:1313-1338), #signature-arrow (:3305-3323), #signature-grouping (:3325-3363). Случаи: `docs/spec/validation/signature_expression_cases_20261124.json` (G01-G08, B01-B05, N01-N02, C01-C08; все статусы исполнения там NOT_RUN — ожидаемых кодов прогона норма не задаёт).

Все пути ниже — от корня репозитория `C:/Nyasha_Planet/LMX`. Полное имя языка: Lingvamyxa (LMX).

---

## A.0. Вердикты действующих копий ключевых файлов

| файл (рабочее дерево) | tree-win | tree-linux | чем проверено |
|---|---|---|---|
| dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2 | SAME (активная) | SAME | shadow_check |
| dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2 | SAME (активная) | SAME | shadow_check |
| dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_graph.lm2 | SAME (активная) | SAME | shadow_check |
| dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2 | SAME (активная) | SAME | shadow_check |
| dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2 | SAME (активная) | SAME | shadow_check |
| dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_helpers.lm2 | файла в s5 НЕТ | — | holders-обход; действующая: dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2 — SAME / SAME |
| dev/pointer_forms/sonnet/s5/src/l2src/p0_parser.lm2 | файла в s5 НЕТ | — | holders-обход; действующая: dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2 — SAME / SAME |
| dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2 | SAME (активная) | SAME | shadow_check; перекрытые копии: tree1c :4527, sonnet/l1_3 :4630, sonnet/src, helper/s5 |
| dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2 | SAME (активная, единственный держатель в цепочке) | SAME | shadow_check + holders-обход |
| dev/leaf_writer/opus/l1/tree1c/src/l2src/p0_text.lm2 | SAME (активная; tree1c — единственный держатель) | SAME | shadow_check |
| dev/pointer_forms/sonnet/s5/src/l2src/lmx_language_words.lm2 | SAME (активная) | SAME | shadow_check |
| dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2 | SAME (активная) | SAME | shadow_check |

Папки dev/pointer_forms/helper/p2911/fix-* (в т.ч. их lmx_graph.lm2 :6443/:6484) в цепочке оверлеев НЕ состоят — не действующие (shadow_check.py OVERLAYS; grep).

## A.1. Построитель чистого графа

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| Модуль построителя: l2_graph_build.lm2 | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2 | sonnet/s5 (SAME) | shadow_check |
| Инфиксный цикл выражения: fn lm_graph_build_expression | l2_graph_build.lm2:468 (цикл 549–656) | sonnet/s5 | чтение |
| Запрос таблицы операторов: c.lmx_expr_row(word, @priority, @infix, @unary, @lazy, @argument) — первый атом | l2_graph_build.lm2:508 | sonnet/s5 | чтение |
| Запрос таблицы на инфиксном шаге (решение «оператор или break») | l2_graph_build.lm2:632, тест :634 «infix = 0 ‖ priority < least → break» | sonnet/s5 | чтение |
| Источник значения приоритета: ТОЛЬКО таблица lmx_expr_row («шкала PLAN R2, кратные 10») | lmx_graph.lm2:6533–6534, тело :6535–6609 | sonnet/s5 | чтение |
| Слова-константы w_plus/w_minus/w_star/w_slash/w_percent/w_at/w_deref/w_eq…w_not | lmx_graph.lm2:219–243 (w_at :225, w_deref :226, w_eq :235, w_not :243) | sonnet/s5 | grep |
| Спецслова вне таблицы: `\` (w_deref) инфикс приоритет 150 | l2_graph_build.lm2:628–630 | sonnet/s5 | чтение |
| Спецслова вне таблицы: `@` и `\` унарные, аргумент 130 | l2_graph_build.lm2:504–506 | sonnet/s5 | чтение |
| `++`/`--` (suffix/prefix) вне таблицы | l2_graph_build.lm2:502–518, :586–594 | sonnet/s5 | чтение |
| `?` читает приоритет `?:` из той же таблицы | l2_graph_build.lm2:597–605 | sonnet/s5 | чтение |
| `[]` индекс: уровень 150, узел [base, [], index] | l2_graph_build.lm2:559–584 | sonnet/s5 | чтение |
| Составные присваивания `+=` и т.п. через lmx_expr_compound_base (уровень 130) | l2_graph_build.lm2:622–626; lmx_graph.lm2:6478–6490 | sonnet/s5 | чтение |
| `::` — НЕ знает (таблица даёт 0; отдельных слов/веток нет) | lmx_graph.lm2:6535–6609 (нет `::`); grep '"::"' по активным l2src — 0 совпадений | sonnet/s5 | grep + чтение |
| `->` — НЕ знает (w_deref = «\», НЕ «->»; слова `->` нет ни в state, ни в таблице) | lmx_graph.lm2:226 (w_deref «\»); :6535–6609 | sonnet/s5 | grep + чтение |
| `and` — НЕ знает как оператор (таблица знает `&&` = w_and :241; слово `and` нигде не проверяется) | lmx_graph.lm2:241, :6558–6562 | sonnet/s5 | grep |

## A.2. Ядро при исполнении (lmx_graph_run.lm2)

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| Поиск оператора по слову: fn lmx_graph_priority_lookup | lmx_graph_run.lm2:13320 | helper/s5 (SAME) | shadow_check + чтение |
| Запасной источник приоритета — встроенная таблица c.lmx_expr_row (после провала поиска объявленного) | lmx_graph_run.lm2:13346–13348 | helper/s5 | чтение |
| Объявленный оператор: fn lmx_graph_operator_role_in — слот PRIORITY в DATA цели | lmx_graph_run.lm2:13376–13446 (чтение слота :13385) | helper/s5 | чтение |
| Значение приоритета объявленного: int-константа PRIORITY (lmx_graph_int_value) либо рекурсивно `priority("ключ")` → lmx_graph_priority_lookup | lmx_graph_run.lm2:13353–13372 (int :13364; рекурсия :13366–13371) | helper/s5 | чтение |
| Роль/приоритет у значения в потоке: fn lmx_graph_operator_role (вызов в lmx_graph_stream_segment :6339) | lmx_graph_run.lm2:13448–13450 | helper/s5 | чтение |
| Классификация записи как операции: c.lmx_expr_is_chain ([op x] унарная / [x op y] инфиксная) | lmx_graph.lm2:6632–6645; вызовы ядра: 663, 1859, 1889, 6308, 6501, 6524, 6672, 10848, 11628, 11832–11833, 12147, 18146 | sonnet/s5 (таблица) + helper/s5 (вызовы) | grep |
| Чтение [голова, аргументы…]: c.lmx_graph_application_parts | lmx_graph.lm2:5693 | sonnet/s5 | grep |
| `::`, `->` — НЕ знает (нет слов, нет строк, нет literal "->" во всём helper/s5 и sonnet/s5) | grep '"->"' — 0 в l2src ядра/фронта (только l1_backend_emit.lm2:110 и l1_backend_text.lm2:434,890 базы — C-эмиссия) | helper/s5 | grep |
| `and` — НЕ знает как оператор; `&&` — знает через таблицу и w_and | lmx_graph.lm2:241 | sonnet/s5 | grep |

## A.3. Группировщик Expression (общий для интерпретатора и транслятора; живёт в lmx_graph.lm2, не в run)

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| Документация общего анализа: «ОДНА таблица; пользуется интерпретатор (lmx_graph_eval_chain) и транслятор (lm_graph_emit_chain)» | lmx_graph.lm2:6467–6474 | sonnet/s5 | чтение |
| Восхождение по приоритетам: fn lmx_expr_climb (тест инфикса :6802; правая граница priority+1 :6805; `**`/`?:` право-ассоц. :6806–6807) | lmx_graph.lm2:6776–6813 | sonnet/s5 | чтение |
| Операнд: fn lmx_expr_operand (тест таблицы :6757; объявленная роль :6749–6755) | lmx_graph.lm2:6739–6773 | sonnet/s5 | чтение |
| Готовое дерево: fn lmx_expr_tree_ready (остаток → 2) | lmx_graph.lm2:6845–6859 | sonnet/s5 | чтение |
| Дерево по цепочке: fn lmx_expr_tree (+ lmx_expr_gather :6816, lmx_expr_unit_ready :6837) | lmx_graph.lm2:6862–6873 | sonnet/s5 | чтение |
| Ядро кормит группировщик из потока: lmx_graph_stream_fields → lmx_graph_consume_stream → c.lmx_expr_tree_ready | lmx_graph_run.lm2:6369–6394, :6414–6423 | helper/s5 | чтение |
| Обход дерева при исполнении: lmx_graph_eval_tree (вход lmx_graph_eval_chain_value :12018, lmx_graph_eval_chain :12028) | lmx_graph_run.lm2:11870…, :12016–12030 | helper/s5 | grep |
| Приоритет объявленного оператора в дереве: role\priority против minp | lmx_graph.lm2:6791–6795 | sonnet/s5 | чтение |
| Комментарий обещает слой «операндов, зарегистрированных sys\operand» — В КОДЕ слоя нет (grep sys\operand по всем .lm2 — только этот комментарий) | lmx_graph.lm2:6470 | sonnet/s5 | grep; норма молчит |
| `::`, `->`, `and` — НЕ знает | lmx_graph.lm2:6535–6609 | sonnet/s5 | чтение |

## A.4. Транслятор графа (l2_frontend_graph.lm2)

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| Свой плоский тест оператора БЕЗ приоритетов: fn lm_compiler_graph_operator (= != < <= > >= + - * / % && ‖) | l2_frontend_graph.lm2:149–160 | sonnet/s5 (SAME) | shadow_check + чтение |
| Отказ на прочем операторе: «…translates = != < <= > >= + - * / % && ‖ and paths: no other operator yet» | l2_frontend_graph.lm2:1042–1043 | sonnet/s5 | чтение |
| lmx_expr_* транслятором графа НЕ вызываются | grep lmx_expr по core/emit/helpers/graph — 0 | sonnet/s5 | grep |
| `::`, `->`, `and` — НЕ знает | l2_frontend_graph.lm2:149–160 | sonnet/s5 | чтение |

## A.5. Старый фронтенд

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| l2_frontend_core.lm2: своей классификации операторов нет (w_* / lmx_expr — 0 совпадений) | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2 | sonnet/s5 (SAME) | grep |
| Оператор машинной функции записывается «как написан», без таблицы: lm_compiler_rw_machine_operator → LMX_WALK_OP_SOURCE_MACHINE | l2_frontend_core.lm2:15458–15464 | sonnet/s5 | чтение |
| l2_frontend_emit.lm2: таблицы нет; deref-пути `\` (LMX_WALK_OP_DEREF), не `->` | l2_frontend_emit.lm2:11355–11370 | sonnet/s5 (SAME) | чтение |
| l2_frontend_helpers.lm2 — СВОЯ таблица приоритетов, шкала 1..10: fn lm_compiler_type_level_of (‖1 &&2 |3 ^4 &5 =/!=6 </…/>7 <</>>8 +/-9 */…/%10) | dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2:905–940 | sonnet/src (SAME; в s5 файла НЕТ) | shadow_check + чтение |
| Семантика той же таблицы: lm_compiler_type_apply; унарные - + ! ~ | l2_frontend_helpers.lm2:943–1013 (унарные :1027) | sonnet/src | чтение |
| Потребитель таблицы — свёртка КОНСТАНТ (счётчики/размеры): lm_compiler_type_binary → lm_compiler_type_constant_body | l2_frontend_helpers.lm2:1065–1086, :1091–1099 | sonnet/src | чтение |
| `::`, `->`, `and` — НЕ знает | l2_frontend_helpers.lm2:905–940 | sonnet/src | чтение |

## A.6. Копии таблиц и расхождения

| копия lmx_expr_row | файл:строка | статус | расхождение с активной |
|---|---|---|---|
| 1. Активная (полный набор: ** 131, ?: 10, ‖ 20, && 30, =/!= 70, < ≤ > ≥ 80, << >> 90, & 60, ^ 50, | 40, ~ 120/арг130, +/- 100/арг130, * / % 110, ! 120/арг140) | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:6535–6609 | SAME tree-win и tree-linux | — |
| 2. База стадия (старое поколение: только ‖20 &&30 =/!=70 <…>80 +/-100 */…/%110 !120; НЕТ **, ?:, сдвигов, битовых, ~) | selfbuild/src/l2src/lmx_graph.lm2:3943–4001 | база (читается сборкой, если дерево не держит путь) | ДА — расхождение есть |
| 3. tree1c (то же старое поколение: тело начинается с w_or 20) | dev/leaf_writer/opus/l1/tree1c/src/l2src/lmx_graph.lm2:4527 | SHADOWED (перекрыта s5) | ДА |
| 4. sonnet/l1_3 :4630, sonnet/src, helper/s5 — держатели | см. holders-обход | SHADOWED | не сверял побайтово (не проверено) |
| 5. Копии в fix-папках helper p2911 (fix-gate-words :6443, fix-place-spec :6484) | dev/pointer_forms/helper/p2911/fix-*/… | вне цепочки, не действующие | — |

| копия сканера (список слияний двухбайтовых токенов) | файл:строка | статус | расхождение |
|---|---|---|---|
| Активная: lm_p0_scan_registry_compact_atom_piece — сливает `-`+`-` И `-`+`>` | dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2:26–27 | SAME | — |
| База: тот же список БЕЗ `-`+`>` (только 45+45) → `->` = два токена | selfbuild/src/l2src/p0_scan.lm2:27–28 | база | ДА — расхождение есть |
| Поколения несовместимы по ABI: база lm_p0_scan_compact_atom_piece 4 аргумента (:267), s5 — 3 (:267); пары согласованы (active p0_parser зовёт 3-арг :2832 и др.; base p0_parser — 4-арг :2764) | обе копии p0_scan/p0_parser | — | проверено grep |
| Плоский список транслятора lm_compiler_graph_operator | l2_frontend_graph.lm2:149 | один держатель в цепочке (sonnet/s5) | копий в активной цепочке нет |
| Шкала 1..10 lm_compiler_type_level_of | sonnet/src/l2src/l2_frontend_helpers.lm2:905 | один держатель (sonnet/src); база selfbuild/src/l2src/l2_frontend_helpers.lm2 — ДРУГОЕ поколение (level_of нет, grep — 0) | ДА (поколение) |

## A.7. Где `->` может расщепиться на `- >` и когда это срабатывает

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| Единственное место, решающее «один токен или `-` `>`»: список слияний lm_p0_scan_registry_compact_atom_piece (байты 45=«-», 62=«>») | активная p0_scan.lm2:26–27 (сливает); база selfbuild/src/l2src/p0_scan.lm2:27–28 (НЕ сливает) | sonnet/s5 / база | чтение обеих копий |
| Других байтовых проверок `-`/`>` в активном p0_parser.lm2, p0_scan.lm2, p0_text.lm2 нет | grep «= 45\|= 62» — только p0_scan.lm2:18,26,32 | sonnet/src + sonnet/s5 + tree1c | grep |
| Парсер тоже решает «двухбайтовость» через ту же функцию (эхо-тест «= index + 2U») | активный p0_parser.lm2:3718; база p0_parser.lm2:3514 | sonnet/src / база | grep |
| Когда срабатывает расщепление: если действующая копия p0_scan.lm2 — базовое поколение (дерево оверлеев не держит путь → сборка читает базу). В текущих деревьях tree-win/tree-linux действует s5-копия → расщепления НЕТ | shadow_check: SAME на обоих деревьях | — | shadow_check |
| C-сеяние (seed) поколения сканера — не проверено | seed/, lm1/build | — | норма молчит |
| Норма: «`->` — один токен, не последовательность `-` и `>`»; «Приоритет `->` равен `+`, а `::` — `:=`» (целевое состояние, в текущей таблице НЕ выполнено) | docs/spec/LMX_grammar.ru.md:854; `::` один токен и `Name::A` = `Name :: A` — :62 | — | чтение |

## B. Образование записей в построителе

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| Вход: lm_graph_build_root → lm_graph_build_fields: один узел P0 = один слот записи | l2_graph_build.lm2:2297, :2203–2231 (цикл :2219–2231) | sonnet/s5 | чтение |
| Классификация узла: ATOM :1944–1975, FRAME :1976–2130, STRUCTURE :2131–2133 | l2_graph_build.lm2:1926 (fn lm_graph_build_node) | sonnet/s5 | чтение |
| РЕЗКА плоской последовательности атомов в поля записи: fn lm_graph_build_sequence, цикл :793–821 — один вызов lm_graph_build_expression (least=1) на поле записи | l2_graph_build.lm2:742, :817 (least=1) | sonnet/s5 | чтение |
| Флаг разделителя поля: boundary 1 = P0-разделитель (идёт в separated), boundary 2 = закрытый короткий фрейм на новой строке; НЕ обрывает запись сама по себе | l2_graph_build.lm2:819 (separated := boundary = 1), комментарий :467 | sonnet/s5 | чтение |
| Имя записи: head (fn/sub/int/@/пользовательское) ставится lmx_graph_name_address; запись собирается как lmx_graph_lmx / lmx_graph_record и поля кладутся lm_graph_build_item | l2_graph_build.lm2:841–854 (:843–845, :849) | sonnet/s5 | чтение |
| Слова-операторы режущего цикла: ТОЧНО таблица lmx_expr_row (:632, тест :634) + спецслова: `[` индекс :559, `++`/`--` :586, `?`→`?:` :597, `\` вхождение :607, составные `+=`… :622, `\` инфикс 150 :628, `@`/`\` унарные :504 | l2_graph_build.lm2:549–656 | sonnet/s5 | чтение |
| НЕ-оператор (`::`, `->`, `and`, имя) → break :634–635 → слово становится СЛЕДУЮЩИМ ПОЛЕМ ТОЙ ЖЕ записи (новая итерация sequence); поле-слово строит lm_graph_build_node:1944–1975 → lmx_graph_word_of :1970 | l2_graph_build.lm2:634–635, :793–821 | sonnet/s5 | чтение |
| Почему `x + y * z` — ОДНА цепочка [x,+,[y,*,z]]: `+` (100) и `*` (110) в таблице; правая сторона рекурсивно с rhs_min = priority+1 (:636; `**` без +1 :637–638); узел собирается из 3 полей | l2_graph_build.lm2:636–655 (:646–653 сборка) | sonnet/s5 | чтение |
| Почему `x and y` / `x -> y` НЕ цепочка: слово вне таблицы → break; каждая итерация sequence даёт отдельное поле; по действующему коду итог — ОДНА запись с полями [x],[слово],[y] (как и `x :: y`) | l2_graph_build.lm2:632–635, :793–821 | sonnet/s5 | чтение |
| Действующий код НЕ различает `::`, `->`, `and`: все три — не слова state, не строки таблицы, `"::"` в активных l2src нет, имя слова интернирует любой текст (lm_graph_p0_name_word :1119–1123; lm_graph_name_bytes :1085–1116). Наблюдаемая на coder-ptrfix01 разница (`::` — одна запись, `->` и `and` — три) действующими исходниками НЕ объясняется | lmx_graph.lm2:219–243, :6535–6609; l2_graph_build.lm2:1119 | sonnet/s5 | grep + чтение; причина разницы — не проверено |
| Группа `(y * z)`: круглый узел P0 = LM_P0_NODE_STRUCTURE → build_node :2131–2133 → lm_graph_build_sequence (head 0, lead 0) → анонимная запись; внешняя цепочка кладёт её правым операндом :643–655 | l2_graph_build.lm2:2131–2133, :643–655 | sonnet/s5 | чтение |
| Схлопывание группы при ведущем `@` (`@( … )` из нескольких полей → одна анонимная группа вторым полем) | l2_graph_build.lm2:823–837 | sonnet/s5 | чтение |
| Печать записи (формат вывода, для сверки с наблюдениями): безымянная — «(поля через пробел)», именованная — голова перед полями; попытка lm_graph_dump_application :5443 | lmx_graph.lm2:5434–5474 | sonnet/s5 | чтение |
| Исполнительные групповые чтения (запись уже собрана): lmx_graph_ungroup / lmx_graph_written_group / lmx_graph_group_expression | lmx_graph_run.lm2:3868, :6573, :6515 | helper/s5 | grep |

## Не проверено / норма молчит

- Слой «sys\operand» (регистрация операндов поверх таблицы): упомянут только в комментарии lmx_graph.lm2:6470, кода нет ни в одной копии — норма молчит.
- Поколение сканера в C-сеянии (seed/, lm1/build): не проверено.
- Причина наблюдаемой на coder-ptrfix01 разницы между `::` (одна запись) и `->`/`and` (три записи): активные исходники дают для всех трёх один путь; не проверено.
- Побайтовая сверка перекрытых копий №4 (sonnet/l1_3, sonnet/src, helper/s5 lmx_graph.lm2) с активной: не проводилась, кроме факта SHADOWED.
- «Старый фронтенд» базы (selfbuild/src/l2src/l2_frontend_helpers.lm2) — другое поколение (lm_compiler_type_level_of отсутствует): сверка его собственной логики операторов не входила в объём.

---

## C. Классификация операторной записи ядром (раздел C)

Исполнитель: helper, 4 декабря 2026. Request ID: CODER-HELPER-S1-SIG-CONSTRUCTORS-20261204-S1.
Прогоны: инструмент build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe (далее T);
режимы run ФАЙЛ 1 Case\run (интерпретатор), check ФАЙЛ (постройка + preflight входного графа, БЕЗ исполнителя),
emit … native|forced 1 Case\run (прямой вызов T). Логи: dev/pointer_forms/helper/p2911/signature-cases/ (s1-*.log, c_*.log),
исходники проб: dev/pointer_forms/helper/p2911/probes/signature/cases/.

### C.1. Чем запись с оператором отличается от вызова

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| Читатель заявки: fn lmx_graph_application_parts. Ветка имени: имя головы != 0 → head_name = имя, фактические = САМА запись | lmx_graph.lm2:5693 (имя :5707–5713) | sonnet/s5 (SAME) | чтение |
| Ветка вычислимой головы: только count == 3 И поле 1 — слово apply; иначе 0 (не заявка) | lmx_graph.lm2:5714–5718 (guard :5704) | sonnet/s5 | чтение |
| Запись инфиксного оператора [x op y] — БЕЗЫМЯННАЯ, собирается построителем выражения | l2_graph_build.lm2:643–655 (док формы lmx_graph.lm2:6630–6631) | sonnet/s5 | чтение + прогон c_op_infix |
| Префиксная запись [op x] — ОПЕРАТОР В ПОЛЕ 0, строится унарной веткой | l2_graph_build.lm2:521–532 | sonnet/s5 | чтение |
| Прогон: x + 1 в run (x — объявленное место) → безымянная запись (x + 1), НЕ заявка (поле 1 = + ≠ apply) → гейт :7718 не зажигается; интерпретатор вычисляет цепочку и теряет значение: run 0, seen 42 | probe c_op_infix.lm3 → signature-cases/c_op_infix-run.log | — | прогон T run + check (ok) + emit (exit 0, L1) |
| Прогон: те же слова записью x: + 1 (P0: frame head="x", поля [+ 1]) → заявка с головой x; интерпретатор: вилка «объяви-или-вызови» на известном месте — ответ 8 | probe c_call_colon.lm3 → c_call_colon-run.log; печать графа (x (+ 1)) | — | прогон T run (run-8); check ok — гейт пропускает (x объявлено, preflight_name :7141–7147 отвечает 0) |
| Смысл кода 8: «a structural form whose head is a known place that is no Structure (the book, forms-declare-or-call)»; коды 0–8 перечислены | lmx_graph_run.lm2:5478–5483 | helper/s5 (SAME) | чтение |
| Заявку с головой-именем исполняет statement-обход: head != w_int → eval_application | lmx_graph_run.lm2:10091–10094 (безымянная ветка :9890–9911) | helper/s5 | чтение |
| Голова заявки: operand_read → 3 «неизвестное имя» :12336; цель не Structure → 8 :12337–12338 | lmx_graph_run.lm2:12318–12345 | helper/s5 | чтение |
| Слово x из записи x: + 1 — НЕ слово языка (список :14439–14452) и не ресивер (:6098–6116) → named_call = 1 в гейте | lmx_graph_run.lm2:7719 | helper/s5 | чтение |

Итог C.1: различение живёт в ГОЛОВЕ записи. Безымянная операторная запись [x op y] / [op x] — не заявка
(application_parts :5714), гейт её не проверяет, интерпретатор вычисляет как выражение. Запись с головой-именем —
заявка (ветка имени :5707–5713): гейт ищет имя (preflight_name), интерпретатор — «объяви-или-вызови»; известное место,
не Structure → 8.

### C.2. Какое имя ищет preflight-гейт для «f :: …»

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| Гейт: applied → named_call → target → УСЛОВИЕ :7729 → missing := lmx_graph_preflight_name (:7733) → issue := 3 :7743 → status := issue :7753 | lmx_graph_run.lm2:7717–7756 | helper/s5 | чтение |
| Гейт ищет имя ГОЛОВЫ записи: head := lmx_graph_name_of(current) | lmx_graph_run.lm2:7663 (statements), :7709 (expressions) | helper/s5 | чтение |
| Гейт ставит в очередь ТОЛЬКО kind-4 записи: preflight_add отвечает 0 для слова | lmx_graph_run.lm2:7100–7106 (тест kind :7101) | helper/s5 | чтение |
| «f :: int -> (int int)» в чистом графе — НЕ запись: плоские поля [f][::][int][->][(int int)] (слова вне таблицы lmx_expr_row → break :634–635; печать run: f :: int -> (int int) без скобок-записи) | l2_graph_build.lm2:634–635; лог c_sig_bare-run.log (GRAPH-BEFORE) | sonnet/s5 | прогон T run + p0-дерево sig_tree.lm3 |
| СЛЕДОВАНИЕ: ни f, ни :: гейт НЕ ищет — в очереди гейта нет ни одной записи этой строки (слова отсеяны :7101; группа (int int) count=2 и :-запись с полем 1-путём не заявки :5714) | lmx_graph_run.lm2:7717–7718 | helper/s5 | чтение + check ok |
| ПРОВЕРКА ПРОГОНОМ: check (постройка + preflight входного графа, без исполнителя) — ok на c_sig_bare И c_sig_fn; run — 3. Значит ответ 3 — ОТ ИНТЕРПРЕТАТОРА (код 3 «an unknown name», :5478–5483), а не issue 3 гейта (:7743) | signature-cases/c_sig_bare-check.log, c_sig_fn-check.log, c_sig_bare-run.log | — | прогон T check + run |
| Текст отказа: только «graph: run answered 3» — текста нет; то же в логах кодера build2/coder-probes/sig-a1/*.log, sig-b1/sig_tree_b-run.log | те логи | — | чтение логов |
| Какое имя читается ПЕРВЫМ: f. Прогон: слово f без объявления → 3; f с объявленным fn → ok, seen 42 | probes c_bisect_f0.lm3 (run-3), c_bisect_fdecl.lm3 (ok) — прямые прогоны T | — | прогон T run |
| С объявленным f запись f :: int -> (int int) отвечает ТО ЖЕ 3 → отказ смещается на следующее слово; порознь :: → 3, «x :: y» (x,y объявлены) → 3, int → 3 | probes c_sig_fn.lm3 (run-3), c_bisect_colon.lm3 (3), c_bisect_xcolon.lm3 (3), c_bisect_int.lm3 (3) | — | прогоны T run |
| Значит: ядро в этой записи читает как имена СЛОВА ПО ПОРЯДКУ ПОЛЕЙ: f (первое), затем :: / int / ->; «вызов неизвестного ::» происходит в обходе statement'ов (10091–10094 → 3 :12336), НЕ в гейте | lmx_graph_run.lm2:10091–10094, :12336 | helper/s5 | чтение + бисекция |
| Гипотеза C.3 из probes/signature/README.md (гейт ловит голову :: как отсутствующее имя, :7738–7740) — ОПРОВЕРГНУТА прогоном: гейт не доходит до имени (нет записи-заявки; check ok). Точка исправления — statement-обход/слова полей, не preflight | README.md:3–6 против c_sig_bare-check.log | — | прогон T check |
| Норма: :: — системный ресивер объявления сигнатуры (Н:1315, :632; grammar :853, :62) — норма МОЛЧИТ о коде отказа; действующее ядро не знает слова :: ни в одной таблице (разделы A.1/A.2) и отвечает 3 по общему правилу неизвестного имени | docs/spec/LMX_semantics.ru.md:1313–1338; LMX_grammar.ru.md:853, :62 | — | чтение нормы |

## D. Записи объявлений (раздел D)

### D.1. Классификация «int: x 0»

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| Класс записи: fn lmx_graph_record_class — конструктор TypeRef записи; для int: x 0 → LMX_TYPE_CTOR_DECLARATION | lmx_graph.lm2:619–629; описание DECLARATION-описания lmx_types.lm2:1885 | sonnet/s5 (SAME) | чтение |
| Форма типа: fn lmx_graph_type_form — для int: x 0 значение **0** (не 1 описание, не 2 COMPUTED, не 3 носитель, не 4 typeof: поля != 3, поле 1 не «()», не typeof, запись места — не описание типа) | lmx_graph.lm2:4089–4111 | sonnet/s5 | чтение |
| Семейство ресивера: fn lmx_graph_declaration_receiver — модификаторы 3 (const/dynamic/immutable/independent/private/required), @-указатель 2, [] Array 4, дверь c. 1, иначе примитив через lmx_graph_primitive_receiver (int → 1, клетка профиля) | lmx_graph.lm2:3977–3996; :1178–1204 | sonnet/s5 | чтение |
| Statement route: block_body :9847 (record_class DECLARATION → block_declaration ДО всякой заявки); гейт пропускает по :7729 (declaration_receiver != 0) | lmx_graph_run.lm2:9842–9850, :7729 | helper/s5 | чтение |
| Строитель места: fn lm_graph_build_place | l2_graph_build.lm2:1059 | sonnet/s5 | чтение |

### D.2. Где preflight регистрирует объявленное имя; где исполнение разрешает

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| МЕСТА: отдельного реестра НЕТ — preflight каждый раз читает имена написанных объявлений из полей тела: lmx_graph_preflight_places → c.lmx_graph_declaration_name (:7032) | lmx_graph_run.lm2:7018–7039; lmx_graph.lm2:4260–4263 | helper/s5 + sonnet/s5 | чтение |
| FN/SUB: имена ставятся в namespace при входе в тело — lmx_graph_space_declarations из preflight_body (:7196) → space_declare :17690 → lmx_graph_space_put :17716 | lmx_graph_run.lm2:17733–17756, :7196, :17690–17719 | helper/s5 | чтение |
| Исполнение, место: lmx_graph_data_find по цепочке кадра данных (:5185; обход уровней :5059; договор реестра — комментарий :4962–4972) | lmx_graph_run.lm2:5185, :5059, :4962–4972 | helper/s5 | чтение |
| Исполнение, голова вызова: lmx_graph_application_head (:12318) — operand_read :12328, отказы 3 :12336 / 8 :12337–12338 | lmx_graph_run.lm2:12318–12345 | helper/s5 | чтение |
| Исполнение, общее имя: lmx_graph_select_binding | lmx_graph_run.lm2:5579 | helper/s5 | чтение |

### D.3. Повторное объявление одной переменной на одном уровне — НАБЛЮДЕННЫЕ коды

Проба s1_redecl.lm3 (int: x 0 + int: x 5 на уровне Case, присваивания в run).

| операция | ответ | текст | L1 |
|---|---|---|---|
| run (Case\run) | **2** | «graph: a second declaration of the variable 'x' on one level» + «graph: run answered 2» | нет |
| check | ok | отказов нет — постройка ДВЕ записи держит (GRAPH-BEFORE: int: x 0 и int: x 5) | — |
| emit native (прямой T) | 2 | тот же текст; «graph: emit answered 2» | нет |
| emit forced (прямой T) | 2 | тот же текст | нет |

Ответ на вопрос автору (3 или 2): НАБЛЮДЕННЫЙ код — **2** (и в run, и в emit). Норма: «два разных объявления
переменной с одним именем на одном лексическом уровне запрещены» (Н:344). По таблице кодов :5478 2 = «a malformed
expression»; отказ дубля едет этим кодом при открытии данных. Логи: s1_redecl-run.log, s1_redecl-check.log,
emit-direct/s1_redecl-*.stderr. Проверено прогоном T (run/check) и run_programs.py (run/check), emit — прямой T.

### D.4. «int: 3 0» (не имя в слоте имени) и «int: data 0» (слово языка как имя) — НАБЛЮДЕННЫЕ коды

| проба | run (Case\run) | check | emit native | emit forced | печать графа |
|---|---|---|---|---|---|
| s1_nonname.lm3 (int: 3 0) | **ok** (seen 42) | ok | exit 0, L1 есть | exit 0, L1 есть | запись держится как int: 3 0 |
| s1_wordname.lm3 (int: data 0) | **4** | ok | exit 0, L1 есть | exit 0, L1 есть | запись держится как int: data 0; seen 0 |

- s1_nonname: ядро ПРИНИМАЕТ литерал в слоте имени — build, run и оба emit проходят; наблюдение против ожидания
  «отказ по норме» — норма про слот имени МОЛЧИТ (раздела о форме слота нет; запись держится и печатается).
- s1_wordname: run 4 = «a write refused (a slot that holds no int place)» (:5479–5480): пользовательское место data
  затеняет зарезервированное слово кадра — путь data\seen шагает ВНУТРЬ int-места data, запись отказывает. Норма:
  «data … не зарезервировано с 2026-11-19: название роли и обычное пользовательское имя» (Н:358) — затенение роли
  пользовательским именем нормой не оговорено («норма молчит», как читается data\… при месте data); договор
  зарезервированных слов, отвечающих Structure: :12349–12350 («the words node and data …»).
- Все коды D.3–D.4 — коды-ответы; единственный ТЕКСТ отказа во всей серии — текст дубля D.3.

## E. Системные ресиверы: отказы по числу фактических (раздел E)

Все пробы: минимальный вызов в run + data\seen := 42 для наблюдения. Записи в графе (печать GRAPH-BEFORE):
ресивер-первая БЕЗЫМЯННАЯ запись — (cast int x y), (copy), (adopt int 5), (send int 5); носитель объявления — (int v (cast 5)).

| проба | запись | run (Case\run) | check | emit native (прямой T) | emit forced (прямой T) | смысл кода |
|---|---|---|---|---|---|---|
| s1_cast1.lm3 | int: v cast(5) — cast с ОДНИМ фактическим | **3** | ok | exit 0, L1 есть | exit 0, L1 есть | 3 = «an unknown name» (:5479) |
| s1_cast3.lm3 | cast: int x y — cast с ТРЕМЯ | **3** | ok | exit 0, L1 есть | exit 0, L1 есть | 3 |
| s1_copy0.lm3 | copy: — НОЛЬ фактических | **3** | ok | exit 0, L1 есть | exit 0, L1 есть | 3 |
| s1_adopt.lm3 | adopt: int 5 | **3** | ok | exit 0, L1 есть | exit 0, L1 есть | 3 |
| s1_send.lm3 | send: int 5 | **5** | ok | exit 0, L1 есть | exit 0, L1 есть | 5 = «a statement this slice does not execute» (:5480) |

| факт | файл:строка | действующая копия | чем проверено |
|---|---|---|---|
| Ресивер-первая запись исполняется как ЗАЯВКА с головой-словом: безымянная ветка берет head := слово поля 0 → eval_application | lmx_graph_run.lm2:9890–9894, :10091–10094 | helper/s5 | чтение |
| cast / copy / adopt не имена в обзорности → operand_read отказывает → 3 | lmx_graph_run.lm2:12328–12336 | helper/s5 | чтение + коды |
| send — СВОЯ ветка statement-обхода (→ lmx_graph_send) → 5 на этом срезе | lmx_graph_run.lm2:10087–10090 | helper/s5 | чтение + код |
| Гейт preflight НЕ отказывает НИ ОДНУ пробу E (check ok всюду; copy — слово языка :14439–14452 → named_call 0 :7719; остальное — гейт не видит отказа) | lmx_graph_run.lm2:7719, :14439–14452 | helper/s5 | прогон T check |
| Норма: контракт ресивера cast — норма МОЛЧИТ (в Н и grammar слово cast только мимоходом, раздела нет); adopt — форма adopt: msg newParent (Н:2709); send — публичные формы (Н:2812) | docs/spec/LMX_semantics.ru.md:2709, :2812 | — | grep нормы |
| ВЕСЬ E — коды-ответы; текстов отказов нет | логи s1_*.log | — | прогоны |

Примечание к маршруту emit: прогон emit через run_programs.py (lmx-dev sandbox-build) в последнем батче отвечал
emit-5 на всё, кроме s1_redecl (emit-2) — логи *-native-sandbox.log; прямой вызов T с теми же аргументами отвечает
0 и пишет L1. Окно компилятора закрылось сразу после (w-native-noentry: «execution unavailable»), поэтому сандбокс-маршрут
emit считать недоступным для перепроверки (окно закрыто); записаны результаты прямого маршрута. Проверка базы: зелёный
контроль T01_assign.lm3 прямым T emit native — exit 0 (signature-cases/emit-direct/).

## Пробы разделов C/D/E (сводка)

Исходники: dev/pointer_forms/helper/p2911/probes/signature/cases/ — s1_redecl, s1_nonname, s1_wordname, s1_cast1,
s1_cast3, s1_copy0, s1_adopt, s1_send (заданные) + c_sig_bare, c_sig_fn, c_op_infix, c_call_colon, c_bisect_f0,
c_bisect_fdecl, c_bisect_colon, c_bisect_xcolon, c_bisect_int (бисекция C). Логи: dev/pointer_forms/helper/p2911/signature-cases/
(s1-*.log, c_*.log, emit-direct/; черновые папки w-run, w-run-entry, w-check, w-native, w-native-noentry сохранены).
Действующие копии всех процитированных файлов — SAME на tree-win И tree-linux (shadow_check, см. A.0).

Не проверено: внутренняя ветка отказа внутри block_declaration для (int v (cast 5)) (какой именно тест отвечает 3 —
код наблюдён, ветка не трассирована); поколение сканера в C-сеянии (см. A.7); причина emit-5 сандбокс-маршрута
(окно закрыто до расследования).
---

## F. Инвентаризация употреблений `::` и `->` как атомов по действительным источникам

### Метод

| факт | чем проверено |
| --- | --- |
| Детекция только на уровне атомов P0: каждый исходник прогнан через `T 0 entry 0 -- p0 FILE`; файл считается содержащим токен, только если в дереве есть точная строка атома `atom "::"` / `atom "->"` | `dev/pointer_forms/helper/p2911/signature-cases/scan_sig_atoms.py`, результат `scan_sig_atoms.tsv` (4166 файлов), сырой вывод `scan_sig_atoms.stdout.txt` |
| Текстовый grep по источникам детекцией НЕ служит (он ловит `->` внутри C-строк и `::=` в EBNF); для файлов, уже помеченных на уровне атомов, исходник дочитан только чтобы аннотировать номера строк | колонки `text_lines_*` и `first_text_context` в `scan_sig_atoms.tsv` |
| Отказ (refused) = отличный от нуля код выхода p0 либо таймаут 120 с; частичный вывод отказавшего файла тоже обыскан на атомы | `scan_refusals.tsv` (191 отказ с причинами) |
| Деревья P0 помеченных файлов сохранены как свидетельства | `dev/pointer_forms/helper/p2911/signature-cases/f-p0/` (113 файлов) |

### Подтверждение защиты C-строк (примечание кодера)

| факт | файл | чем проверено |
| --- | --- | --- |
| 26 из 76 файлов `selfbuild/src` несут `->` в тексте (строки C-вызовов, например `if: c.l1_write_cstr(out, "->") != 0`), и ни один не дал ни одного атома `->` | `selfbuild/src/l2src/l1_backend_text.lm2:110` и ещё 25 | текстовый grep (аннотация) против счётчика атомов скана: `selfbuild-src` = 0 файлов с атомами |
| 12 файлов `s5`/`astra_port` несут `->` в тексте — тоже ноль атомов | `dev/pointer_forms/sonnet/s5/src`, `dev/linux_bootstrap/sonnet/astra_port/{src,tools}` | тот же контраст текст/атомы |
| Вывод: p0-режим разбирает тело программы; C-строки в include/predef-строках не атомизируются — текстовый grep по источникам для раздела F действительно запрещён | — | скан |

### Счётчики по каталогам

Строки с пометкой «(extra)» — сверх прямо заданной области, отсканированы для полноты и посчитаны отдельными строками.

| каталог | scanned | files `::` | files `->` | either | refused | refused+atoms | atoms `::` | atoms `->` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dev/pointer_forms/sonnet/s5/src | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/pointer_forms/sonnet/s5/tests (extra) | 63 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/pointer_forms/helper/s5/src | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/pointer_forms/haiku/s5/src | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/linux_bootstrap/sonnet/astra_port/src+tools | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src | 76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn | 205 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph | 820 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| selfbuild/tests прочие (bits, cdoor, lib, os, os_twins, rr2, sha, suite, корень) | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/**/*.lmx | 916 | 23 | 0 | 23 | 160 | 0 | 42 | 0 |
| tests/**/*.lm3 (extra) | 1187 | 49 | 19 | 49 | 15 | 0 | 98 | 73 |
| tests/**/*.lm2 (extra) | 86 | 17 | 0 | 17 | 0 | 0 | 37 | 0 |
| dev/leaf_writer/{sonnet,helper,haiku}/l1_3/tests + dev/leaf_writer/opus/l1/tree1c/tests | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/pointer_forms/{coder,helper}/p2911/probes/** | 43 | 7 | 5 | 7 | 5 | 0 | 15 | 11 |
| docs/spec/examples/** (.lm3+.lmx) | 184 | 2 | 0 | 2 | 4 | 0 | 2 | 0 |
| docs/spec/patterns/**/*.lmx | 134 | 12 | 0 | 12 | 0 | 0 | 78 | 0 |
| docs/spec/patterns/**/*.lm3 (extra) | 337 | 3 | 1 | 3 | 4 | 0 | 30 | 32 |
| **итого** | **4166** | **113** | **25** | **113** | **191** | **0** | **302** | **116** |

Файлов хотя бы с одним из токенов: **113** (25 из них несут `->`; суммы по столбцам `::`+`->` не складываются в `either` без двойного счёта). Отказавших файлов 191, и **ни один** не показывает атомы в частичном выводе.

### Отказы (191) — состав

| группа | сколько | пример причины |
| --- | --- | --- |
| именованные негативные фикстуры `tests/parser/current/*_refused.lmx` | 54 | `P0 parse error 6 at 1:9: unexpected character in field list` |
| прочие негативные фикстуры `tests/parser/current` (lost_*, disabled_*, foreign_*, conditional_missing_*, slice_*, parts_*, quotes_*, t233_*, t236_*, value_return_two_level_*, depth_*_kept) | ~52 | `unmatched closing bracket`, `conditional colon without an else arm`, `surface head without a name after its prefix` |
| устаревший импортированный корпус `tests/parser/imported/01-old-worked`, `02-lingvamyxa`, `03-l1` | 36 | `fence length exceeds 80 characters`, `source level decrease must be one step…` |
| старый стиль примеров `tests/doc_examples` (15 .lm3 + 10 retired) и `docs/spec/patterns/06_async…` (4) | 29 | `source level decrease must be one step…`, `unexpected dot before a designator` |
| негативные фикстуры `docs/spec/examples/assignment_forms/negative` | 4 | отказ ожидателен по имени каталога |
| два сломанных негативных теста `selfbuild/tests/graph` | 2 | `missing separator after quoted token` (`selector_glued.lm3`), `unterminated quoted token` (`selector_unclosed.lm3`) |
| мои устаревшие пробы `dev/pointer_forms/helper/p2911/probes/wide7` (стиль `fn:`) | 5 | `unindent does not match any outer indentation level` |
| Полные причины по каждому файлу — в `dev/pointer_forms/helper/p2911/signature-cases/scan_refusals.tsv`. | | |

### Контраст «текст против атомов» (почему детекция только атомная)

| факт | файл | чем проверено |
| --- | --- | --- |
| 5 текстовых строк с `::` (написания среза `values[::2]`) дают лишь **один** атом `::` — срез не рождает токен `::`; атом даёт строка 7 `signature: a ? b::T : c` | `tests/parser/current/slice_fields.lmx:1` | p0-дерево в `f-p0/`, счётчики TSV |
| `->` только внутри C-строк — ноль атомов | 26 файлов `selfbuild/src`, 12 файлов s5/astra | скан |
| 42 текстовые строки с написаниями дают 35 атомов `::` (остальное в комментариях) | `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx` | скан |
| написания в комментарии шапки (строка 1) не атомизируются; атомы дают только строки кода | `dev/pointer_forms/coder/p2911/probes/sig_tree_b.lm3:1` | p0-дерево |

### Все файлы с атомами (113)

Контекст — первая текстовая строка файла с написанием (для файла, уже помеченного атомным уровнем; «номер строки: текст»). Полные счётчики и до трёх контекстных строк на файл — в `scan_sig_atoms.tsv`.

| каталог | файл | атомы | контекст |
| --- | --- | --- | --- |
| tests-lmx | `tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v07.lmx` | :: x3 | 335: Captured :: ( \| 346: FxRecordConstructor :: (@: value; return: @) \| 523: Built :: data |
| tests-lmx | `tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v08.lmx` | :: x3 | 338: Captured :: ( \| 345: FxRecordConstructor :: (@: value; return: @) \| 522: Built :: data |
| tests-lmx | `tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v09.lmx` | :: x3 | 343: Captured :: ( \| 350: FxRecordConstructor :: (@: value; return: @) \| 527: Built :: data |
| tests-lmx | `tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v07.lmx` | :: x3 | 399: Captured :: ( \| 410: FxRecordConstructor :: (@: value; return: @) \| 727: Built :: data |
| tests-lmx | `tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v08.lmx` | :: x3 | 398: Captured :: ( \| 405: FxRecordConstructor :: (@: value; return: @) \| 720: Built :: data |
| tests-lmx | `tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v09.lmx` | :: x3 | 403: Captured :: ( \| 410: FxRecordConstructor :: (@: value; return: @) \| 725: Built :: data |
| tests-lmx | `tests/doc_examples/retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v06.lmx` | :: x2 | 339: Captured :: ( \| 580: Built :: data |
| tests-lmx | `tests/doc_examples/retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v07.lmx` | :: x2 | 338: Captured :: ( \| 579: Built :: data |
| tests-lmx | `tests/doc_examples/src/examples__julia_comparison__library_comparisons__shared_dependencies.v10.lmx` | :: x3 | 344: Captured :: ( \| 351: FxRecordConstructor :: (@: value; return: @) \| 528: Built :: data |
| tests-lmx | `tests/doc_examples/src/examples__perl_comparison__library_comparisons__shared_dependencies.v10.lmx` | :: x3 | 404: Captured :: ( \| 411: FxRecordConstructor :: (@: value; return: @) \| 726: Built :: data |
| tests-lmx | `tests/doc_examples/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v08.lmx` | :: x2 | 326: Captured :: ( \| 563: Built :: data |
| tests-lmx | `tests/parser/current/assign_kept_double_colon_call.lmx` | :: x1 | 1: (a b c) :: f() |
| tests-lmx | `tests/parser/current/assign_kept_head_double_colon.lmx` | :: x1 | 1: (Model):: p |
| tests-lmx | `tests/parser/current/conditional_fields.lmx` | :: x1 | 7: signature: a ? b::T : c |
| tests-lmx | `tests/parser/current/double_colon_assign_kept.lmx` | :: x1 | 1: Name :: A |
| tests-lmx | `tests/parser/current/double_colon_compact.lmx` | :: x1 | 1: Name::A |
| tests-lmx | `tests/parser/current/double_colon_data.lmx` | :: x1 | 1: Name :: (int: a; int: b; return: int) |
| tests-lmx | `tests/parser/current/double_colon_one_group.lmx` | :: x1 | 1: Name :: (A B) |
| tests-lmx | `tests/parser/current/double_colon_reference.lmx` | :: x1 | 1: Name :: DataTemplate |
| tests-lmx | `tests/parser/current/double_colon_two_right.lmx` | :: x1 | 1: Name :: A B |
| tests-lmx | `tests/parser/current/dynamic_binding/010_matrix_bridge_models.lmx` | :: x1 | 10: MatrixReverseAxisAccessAPI :: (@: array; size_t: axis; return: @; throws: BridgeLowerError) |
| tests-lmx | `tests/parser/current/prefix_revision_2026-12-01/named_signature_reference.lmx` | :: x1 | 1: PairSignature :: (int: left; int: right; return: int) |
| tests-lmx | `tests/parser/current/slice_fields.lmx` | :: x1 | 1: omitted: values[::2] \| 7: nested: values[a[::2]:6] \| 8: signature: values[(a :: T):] |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b02.lm3` | :: x1, -> x2 | 1: makeAdder :: int -> (int -> int) \| 1: makeAdder :: int -> (int -> int) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b03.lm3` | :: x1, -> x2 | 1: invoke :: (int -> int) -> int int \| 1: invoke :: (int -> int) -> int int |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b04.lm3` | :: x1, -> x4 | 1: compose :: (int -> int) -> (int -> int) (int -> int) \| 1: compose :: (int -> int) -> (int -> int) (int -> int) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b06.lm3` | :: x1, -> x1 | 1: thunkFactory :: int -> (`->`(int)) \| 1: thunkFactory :: int -> (`->`(int)) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b07.lm3` | :: x1, -> x1 | 1: acceptThunk :: (`->`(int)) -> int \| 1: acceptThunk :: (`->`(int)) -> int |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b08.lm3` | :: x1, -> x3 | 1: curried3 :: int -> (int -> (int -> int)) \| 1: curried3 :: int -> (int -> (int -> int)) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b09.lm3` | :: x1, -> x1 | 1: f :: int -> int int \| 1: f :: int -> int int |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b10.lm3` | :: x1, -> x1 | 1: f :: (int -> int int) \| 1: f :: (int -> int int) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b12.lm3` | :: x2, -> x1 | 1: Binary :: int -> int int \| 2: AnotherBinary :: Binary \| 1: Binary :: int -> int int |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b14.lm3` | :: x1 | 1: NamedBinary :: (int: first; int: second; return: int) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b15.lm3` | :: x1, -> x2 | 1: transform :: (int -> int) -> []int []int \| 1: transform :: (int -> int) -> []int []int |
| tests-lm3(extra) | `tests/doc_examples/retired/src/ARROW_EXAMPLES.b16.lm3` | :: x1, -> x1 | 1: Binary :: int -> int int \| 1: Binary :: int -> int int |
| tests-lm3(extra) | `tests/doc_examples/retired/src/LMX_examples_and_analogies.ru.b11.lm3` | :: x1 | 1: PairOperation :: (int: a; int: b; return: int) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/LMX_examples_and_analogies.ru.b13.lm3` | :: x1 | 1: PairOperation :: (int: a; int: b; return: int) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b41.lm3` | :: x1 | 1: OperandPair :: (@: first; @[]: rest; return: int) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b44.lm3` | :: x1 | 1: PairSignature :: (int: left; int: right; return: int) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b71.lm3` | :: x1 | 1: ValueSignature :: (int: publicValue 1; return: int) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b79.lm3` | :: x1 | 7: TransformSignature :: Inputs |
| tests-lm3(extra) | `tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b81.lm3` | :: x1 | 1: UnaryNumber :: (int: input; return: int) |
| tests-lm3(extra) | `tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b88.lm3` | :: x1 | 1: OperandPair :: (@: first; []@: rest; return: int) |
| tests-lm3(extra) | `tests/doc_examples/src/ARROW_EXAMPLES.b11.lm3` | :: x1 | 1: f :: `->`(int; int; int) \| 1: f :: `->`(int; int; int) |
| tests-lm3(extra) | `tests/doc_examples/src/ARROW_EXAMPLES.b17.lm3` | :: x7, -> x15 | 1: makeAdder :: int -> (int -> int) \| 2: invoke :: (int -> int) -> (int int) \| 3: compose :: (int -> int) -> ((int -> int) (int -> int)) \| 1: makeA... |
| tests-lm3(extra) | `tests/doc_examples/src/ARROW_EXAMPLES.b18.lm3` | :: x1, -> x1 | 1: f :: int -> (int int) \| 1: f :: int -> (int int) |
| tests-lm3(extra) | `tests/doc_examples/src/ARROW_EXAMPLES.b19.lm3` | :: x1, -> x1 | 1: f :: (int -> (int int)) \| 1: f :: (int -> (int int)) |
| tests-lm3(extra) | `tests/doc_examples/src/ARROW_EXAMPLES.b20.lm3` | :: x3 | 1: Binary :: (int: a; int: b; return: int) \| 2: AlsoBinary :: (int: first 7; int: second makeDefault(); return: int) \| 3: WithHelper :: (int: item ... |
| tests-lm3(extra) | `tests/doc_examples/src/ARROW_EXAMPLES.b21.lm3` | :: x1, -> x1 | 1: Binary :: int -> (int int) \| 1: Binary :: int -> (int int) |
| tests-lm3(extra) | `tests/doc_examples/src/examples__signatures__arrow_signatures.v02.lm3` | :: x28, -> x32 | 5: readValue :: `->`(int) \| 6: readValues :: `->`([]int) \| 7: reset :: `->`(void) \| 5: readValue :: `->`(int) \| 6: readValues :: `->`([]int) \| 7: r... |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_examples_and_analogies.ru.b50.lm3` | :: x1 | 1: PairOperation :: (int: a; int: b; return: int) |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_examples_and_analogies.ru.b51.lm3` | :: x1 | 1: PairOperation :: (int: a; int: b; return: int) |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_Fn_Receivers__API.b03.lm3` | :: x1 | 1: Name :: (int: x; double: y; return: double) |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_Fn_Receivers__API.b04.lm3` | :: x1, -> x2 | 4: f :: int -> int int \| 1: @: unary `->`(int; int) \| 2: @: binary (int -> int int) \| 3: @: procedure `->`(int; void) |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_Fn_Receivers__API.b05.lm3` | :: x2 | 1: Name :: A B       # right.length = 2: A, B \| 2: Name :: (A B)     # right.length = 1: одна Structure с A и B |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_Fn_Receivers__API.b08.lm3` | :: x1, -> x1 | 2: f :: description \| 1: @: description (int -> int int) |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_Fn_Receivers__SEQUENCES_IMPLEMENTATION.b01.lm3` | :: x4 | 1: FxKernelArrayInfoAPI :: (@: source; return: @) \| 3: FxKernelArrayReadAPI :: (@: source; int: index; return: @) \| 5: FxKernelArrayAdmitAPI :: (@:... |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_regression_examples.to_fable.en.b129.lm3` | :: x1 | 1: PairSignature :: (int: left; int: right; return: int) |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_regression_examples.to_fable.en.b130.lm3` | :: x1 | 1: ValueSignature :: (int: publicValue 1; return: int) |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_regression_examples.to_fable.en.b133.lm3` | :: x1 | 1: UnaryNumber :: (int: input; return: int) |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_regression_examples.to_fable.en.b142.lm3` | :: x4 | 1: OperandPair :: (@: first; @: second; return: int) \| 2: SamePair :: (@: a; @: b; return: int) \| 3: WithInitializer :: (int: x source\next(); retu... |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_regression_examples.to_fable.en.b163.lm3` | :: x1 | 7: TransformSignature :: @Inputs |
| tests-lm3(extra) | `tests/doc_examples/src/LMX_regression_examples.to_fable.en.b78.lm3` | :: x1 | 1: SelectionSignature :: (int: count; []char: text; return: int) |
| tests-lm3(extra) | `tests/lmx_link_revision/src/008_signature_variables.lm3` | :: x2 | 8: WithInitializer :: (int: x Source\next(); Extra: 1 2; return: int) \| 9: Plain :: (int: y; return: int) |
| tests-lm3(extra) | `tests/spec_revision_examples/retired/src/GENERIC_OPERATIONS.b07.lm3` | :: x1 | 10: Pattern :: (@RxPreparedSource: source; int: position; @: captures; return: @) |
| tests-lm3(extra) | `tests/spec_revision_examples/retired/src/MONADIC_OPERATIONS.b02.lm3` | :: x2 | 1: FxRecordConstructor :: (@: value; return: @) \| 35: Captured :: ( |
| tests-lm3(extra) | `tests/spec_revision_examples/retired/src/MONADIC_OPERATIONS.s0a94c799c70d7933.lm3` | :: x2 | 1: FxRecordConstructor :: (@: value; return: @) \| 35: Captured :: ( |
| tests-lm3(extra) | `tests/spec_revision_examples/src/CORE.b01.lm3` | :: x1 | 1: SumSignature :: (int: first; int: second; return: int) |
| tests-lm3(extra) | `tests/spec_revision_examples/src/GENERIC_OPERATIONS.s1c7ec56d8c277f23.lm3` | :: x1 | 12: Pattern :: (@RxPreparedSource: source; int: position; @: captures; return: @) |
| tests-lm3(extra) | `tests/spec_revision_examples/src/GENERIC_OPERATIONS.se449381700094266.lm3` | :: x3, -> x1 | 1: f :: (int -> (int int)) \| 2: g :: (int: first; int: second; return: int) \| 3: h :: (int: x makeInitial(); return: int) \| 1: f :: (int -> (int int)) |
| tests-lm3(extra) | `tests/spec_revision_examples/src/L2_L3_CODING_INSTRUCTION.b01.lm3` | :: x1 | 1: SumSignature :: (int: left; int: right; return: int) |
| tests-lm3(extra) | `tests/spec_revision_examples/src/MONADIC_OPERATIONS.s804a54eabdf6d26c.lm3` | :: x2 | 1: FxRecordConstructor :: (@: value; return: @) \| 35: Captured :: ( |
| tests-lm2(extra) | `tests/l2/current/native_pending/lib/lib_m.lm2` | :: x1 | 16: unary :: (int: a; return: int) |
| tests-lm2(extra) | `tests/l2/current/native_pending/lib/lib_owner.lm2` | :: x10 | 26: lib_a_next :: (return: int) \| 30: lib_b_next :: (return: int) \| 34: lib_c_next :: (return: int) |
| tests-lm2(extra) | `tests/l2/current/native_pending/lib/qualified_pointer_owner.lm2` | :: x2 | 15: qualified_pointer_bump :: (Model: m; return: int) \| 17: qualified_pointer_new :: (return: LibPointer) |
| tests-lm2(extra) | `tests/l2/current/os/os_callable_result.lm2` | :: x1 | 8: UnaryInt :: (int: x; return: int) |
| tests-lm2(extra) | `tests/l2/current/os/os_requirements.lm2` | :: x1 | 10: UnaryInt :: (int: x; return: int) |
| tests-lm2(extra) | `tests/l2/current/os_twins/callable_value_os.lm2` | :: x1 | 9: UnaryInt :: (int: a; return: int) |
| tests-lm2(extra) | `tests/l2/current/os_twins/callable_value_unit.lm2` | :: x1 | 9: UnaryInt :: (int: a; return: int) |
| tests-lm2(extra) | `tests/l2/current/os_twins/forward_header_os.lm2` | :: x1 | 7: TwiceSignature :: (int: x; return: int) |
| tests-lm2(extra) | `tests/l2/current/os_twins/forward_header_unit.lm2` | :: x1 | 7: TwiceSignature :: (int: x; return: int) |
| tests-lm2(extra) | `tests/l2/history/array_link_revision_2026-12-02/src/native_pending/lib/lib_owner.lm2` | :: x10 | 26: lib_a_next :: (return: int) \| 30: lib_b_next :: (return: int) \| 34: lib_c_next :: (return: int) |
| tests-lm2(extra) | `tests/l2/history/array_link_revision_2026-12-02/src/native_pending/lib/qualified_pointer_owner.lm2` | :: x2 | 15: qualified_pointer_bump :: (Model: m; return: int) \| 17: qualified_pointer_new :: (return: LibPointer) |
| tests-lm2(extra) | `tests/l2/history/array_link_revision_2026-12-02/src/os/os_callable_result.lm2` | :: x1 | 8: UnaryInt :: (int: x; return: int) |
| tests-lm2(extra) | `tests/l2/history/array_link_revision_2026-12-02/src/os/os_requirements.lm2` | :: x1 | 10: UnaryInt :: (int: x; return: int) |
| tests-lm2(extra) | `tests/l2/history/array_link_revision_2026-12-02/src/os_twins/callable_value_os.lm2` | :: x1 | 9: UnaryInt :: (int: a; return: int) |
| tests-lm2(extra) | `tests/l2/history/array_link_revision_2026-12-02/src/os_twins/callable_value_unit.lm2` | :: x1 | 9: UnaryInt :: (int: a; return: int) |
| tests-lm2(extra) | `tests/l2/history/array_link_revision_2026-12-02/src/os_twins/forward_header_os.lm2` | :: x1 | 7: TwiceSignature :: (int: x; return: int) |
| tests-lm2(extra) | `tests/l2/history/array_link_revision_2026-12-02/src/os_twins/forward_header_unit.lm2` | :: x1 | 7: TwiceSignature :: (int: x; return: int) |
| probes-p2911 | `dev/pointer_forms/coder/p2911/probes/sig_tree.lm3` | :: x5, -> x5 | 5: SumSignature :: (int: a; int: b; return: int) \| 6: f :: int -> (int int) \| 7: g :: (int -> (int int)) \| 6: f :: int -> (int int) \| 7: g :: (int ... |
| probes-p2911 | `dev/pointer_forms/coder/p2911/probes/sig_tree_b.lm3` | :: x1, -> x1 | 1: # sig_tree_b, 4 Dec 2026 (coder): how P0 holds an operator statement with a known operator next to `::` and `- \| 11: x :: y \| 1: # sig_tree_b, 4... |
| probes-p2911 | `dev/pointer_forms/coder/p2911/probes/sig_tree_c.lm3` | :: x5, -> x3 | 1: # sig_tree_c, 4 Dec 2026 (coder): P0 boundaries of the compact spellings the grammar names for `::` and `->`. \| 2: # LMX_grammar.ru.md :62: `Nam... |
| probes-p2911 | `dev/pointer_forms/helper/p2911/probes/gate-words/gw_sig_decl.lm3` | :: x1 | 1: # sig_decl: a `::` signature requirement declared in CODE, the book's own table shape \| 2: # Form: SelectSignature :: (int: count; []char: text;... |
| probes-p2911 | `dev/pointer_forms/helper/p2911/probes/signature/sig_arrow.lm3` | :: x1, -> x1 | 1: # sig_arrow: the arrow signature through `::`, the grammar priority pair \| 2: # Form: f :: int -> (int int) \| 3: # Norm: LMX_grammar.ru.md:853 (... |
| probes-p2911 | `dev/pointer_forms/helper/p2911/probes/signature/sig_arrow_struct.lm3` | :: x1, -> x1 | 1: # sig_arrow_struct: the pointer signature through `::`, the book wording \| 2: # Form: g :: @Struct -> @Struct \| 3: # Norm: LMX_semantics.ru.md:7... |
| probes-p2911 | `dev/pointer_forms/helper/p2911/probes/signature/sig_decl.lm3` | :: x1 | 1: # sig_decl: a `::` signature requirement declared in CODE, the book's own table shape \| 2: # Form: SelectSignature :: (int: count; []char: text;... |
| docs-examples | `docs/spec/examples/array_expressions/doc_examples/src/array_expressions__008_matrix_bridge_models.lm3` | :: x1 | 10: MatrixReverseAxisAccessAPI :: (@: array; size_t: axis; return: @; throws: BridgeLowerError) |
| docs-examples | `docs/spec/examples/array_expressions/matrix_bridge_models.lm3` | :: x1 | 10: MatrixReverseAxisAccessAPI :: (@: array; size_t: axis; return: @; throws: BridgeLowerError) |
| patterns-lmx | `docs/spec/patterns/examples/julia_comparison/library_comparisons/shared_dependencies.lmx` | :: x3 | 344: Captured :: ( \| 351: FxRecordConstructor :: (@: value; return: @) \| 528: Built :: data |
| patterns-lmx | `docs/spec/patterns/examples/perl_comparison/library_comparisons/shared_dependencies.lmx` | :: x3 | 404: Captured :: ( \| 411: FxRecordConstructor :: (@: value; return: @) \| 726: Built :: data |
| patterns-lmx | `docs/spec/patterns/examples/SBCL_comparison/source/implementations/lmx/shared_dependencies.lmx` | :: x2 | 326: Captured :: ( \| 563: Built :: data |
| patterns-lmx | `docs/spec/patterns/LMX_Fn_Receivers/examples/fn_and_assignment.lmx` | :: x1 | 5: # Именованное объявление полностью перенесено в Name :: Signature. \| 39: FxFnExpectedMixed :: (int: p0; double: p1; @: p2; return: int) \| 176: #... |
| patterns-lmx | `docs/spec/patterns/LMX_Fn_Receivers/examples/fn_equivalence.lmx` | :: x3 | 3: # Существующее отношение Name :: DATA с receiver call остаётся неизменным. \| 7: FxLegacyMixedContract :: (int: amount; double: factor; []char: s... |
| patterns-lmx | `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx` | :: x35 | 7: # Name :: DATA и -> строят одинаковый позиционный тип, кроме сохранённого отношения именованной сигнатуры с ca \| 17: FxKernelSignatureAPI :: (@:... |
| patterns-lmx | `docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx` | :: x1 | 19: FxKernelAttemptAcceptedAPI :: (@: form; return: @) |
| patterns-lmx | `docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx` | :: x1 | 362: Operand :: data |
| patterns-lmx | `docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx` | :: x3 | 21: # throws. subject — callable либо описание Name :: DATA. resultType всегда имеет описание, \| 161: # Name :: DATA создаёт описание сигнатуры, не... |
| patterns-lmx | `docs/spec/patterns/LMX_Fn_Receivers/src/kernel_contracts.lmx` | :: x19 | 6: FxKernelSignatureAPI :: (@: subject; return: @) \| 8: FxKernelNormalizeTypeAPI :: (@: token; return: @) \| 10: FxKernelSignatureDataAPI :: (@: inp... |
| patterns-lmx | `docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx` | :: x3 | 33: Pattern :: (@RxPreparedSource: source; int: position; @: captures; return: @) \| 35: RxPredicate :: (int: unit; return: int) \| 37: RxReplacement... |
| patterns-lmx | `docs/spec/patterns/LMX_Fn_Receivers/tests/adapter_semantics.lmx` | :: x4 | 105: FxAdapterNextSignature :: ([]char: text; return: double) \| 130: FxAdapterFlatSignature :: (int: select; []char: text; return: double) \| 132: F... |
| patterns-lm3(extra) | `docs/spec/patterns/examples/haskell_comparision/source/lmx/H02.lm3` | :: x1 | 1: PairOperation :: (int: a; int: b; return: int) |
| patterns-lm3(extra) | `docs/spec/patterns/examples/haskell_comparision/source/lmx/procedural/H02.lm3` | :: x1 | 1: PairOperation :: (int: a; int: b; return: int) |
| patterns-lm3(extra) | `docs/spec/patterns/examples/signatures/arrow_signatures.lm3` | :: x28, -> x32 | 5: readValue :: `->`(int) \| 6: readValues :: `->`([]int) \| 7: reset :: `->`(void) \| 5: readValue :: `->`(int) \| 6: readValues :: `->`([]int) \| 7: r... |

### Отдельно: действующие списки (текстовый уровень, для списков разрешён)

| список | строк всего | строк с `::`/`->` | чем проверено |
| --- | --- | --- | --- |
| `tests/full-suite.tsv` | — | — | файла нет |
| `selfbuild/tests/full-suite.tsv` | 361 | **0** | grep по списку |
| `dev/pointer_forms/sonnet/s5/tests/full-suite.tsv` | 364 | **0** | grep по списку |
| `dev/leaf_writer/opus/l1/tree1c/tests/full-suite.tsv` | 362 | **0** | grep по списку |
| `dev/acceptance/a4-wide/graph-full-1..4.tsv` | 669 | **0** | grep по спискам |
| `tests/l2/suite/` | — | — | каталог пуст |
| `tests/parser/current/expectations.json` | 556 записей | **60 записей** | разбор JSON; таблица ниже; полная выгрузка `expectations_sig_entries.tsv` |

60 записей expectations.json (path; exit; первая строка stdout_exact):

| path | exit | stdout_exact (первая строка) |
| --- | --- | --- |
| `tests/parser/current/double_colon_two_right.lmx` | 0 | `structure fields=4` |
| `tests/parser/current/double_colon_one_group.lmx` | 0 | `structure fields=3` |
| `tests/parser/current/double_colon_data.lmx` | 0 | `structure fields=3` |
| `tests/parser/current/double_colon_reference.lmx` | 0 | `structure fields=3` |
| `tests/parser/current/double_colon_compact.lmx` | 0 | `structure fields=3` |
| `tests/parser/current/double_colon_three_refused.lmx` | 1 | `` |
| `tests/parser/current/double_colon_assign_kept.lmx` | 0 | `structure fields=4` |
| `tests/parser/current/t233_b15_group_no_suffix.lmx` | 0 | `structure fields=1` |
| `tests/parser/current/t233_b16_group_two_atoms_plain.lmx` | 0 | `structure fields=1` |
| `tests/parser/current/t233_b18_empty_group_head.lmx` | 0 | `structure fields=1` |
| `tests/parser/current/t236_q07_c_arrow.lmx` | 0 | `structure fields=1` |
| `tests/parser/current/conditional_fields.lmx` | 0 | `structure fields=8` |
| `tests/parser/current/slice_fields.lmx` | 0 | `structure fields=13 ##` |
| `tests/parser/current/depth_short_plus_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_short_power_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_short_power_assign_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_short_double_colon_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_short_path_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_short_path_exact_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_short_equal_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_short_equal_glued_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_short_square_group_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_name_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_path_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_operator_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_double_colon_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_group_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_call_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_index_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_call_head_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_number_tail_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_hex_tail_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_left_space_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_joined_lib_path_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_short_field_start_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_short_after_indent_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_dotted_head_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_root_joined_refused.lmx` | 1 | `` |
| `tests/parser/current/depth_mix_mark_dotted_refused.lmx` | 1 | `` |
| `tests/parser/current/assign_group_call_spaced.lmx` | 0 | `structure fields=3 ##` |
| `tests/parser/current/assign_group_call_glued.lmx` | 0 | `structure fields=3 ##` |
| `tests/parser/current/assign_group_two_groups.lmx` | 0 | `structure fields=3 ##` |
| `tests/parser/current/assign_group_call_semicolon.lmx` | 0 | `structure fields=2 ##` |
| `tests/parser/current/assign_token_first_in_group.lmx` | 0 | `structure fields=1 ##` |
| `tests/parser/current/assign_token_bare.lmx` | 0 | `structure fields=2 ##` |
| `tests/parser/current/assign_group_in_field.lmx` | 0 | `structure fields=1 ##` |
| `tests/parser/current/assign_group_after_indent.lmx` | 0 | `structure fields=1 ##` |
| `tests/parser/current/assign_group_token_end.lmx` | 0 | `structure fields=2 ##` |
| `tests/parser/current/assign_kept_frame_spaced.lmx` | 0 | `structure fields=1 ##` |
| `tests/parser/current/assign_kept_frame_glued.lmx` | 0 | `structure fields=1 ##` |
| `tests/parser/current/assign_kept_in_call.lmx` | 0 | `structure fields=1 ##` |
| `tests/parser/current/assign_kept_in_group.lmx` | 0 | `structure fields=1 ##` |
| `tests/parser/current/assign_kept_in_index.lmx` | 0 | `structure fields=4 ##` |
| `tests/parser/current/assign_kept_two_names.lmx` | 0 | `structure fields=2 ##` |
| `tests/parser/current/assign_kept_no_value.lmx` | 0 | `structure fields=1 ##` |
| `tests/parser/current/assign_kept_head_group_colon.lmx` | 0 | `structure fields=1 ##` |
| `tests/parser/current/assign_kept_double_colon_call.lmx` | 0 | `structure fields=3 ##` |
| `tests/parser/current/assign_kept_head_double_colon.lmx` | 0 | `structure fields=3 ##` |
| `tests/parser/current/assign_kept_slice.lmx` | 0 | `structure fields=4 ##` |
| `tests/parser/current/assign_kept_index_group_assign.lmx` | 0 | `structure fields=4 ##` |

Семейства: `double_colon_*` (7 записей, exit 0, форма атомов с `atom "::"`; `double_colon_three_refused` — exit 1), `depth_*_refused` (24, exit 1), `assign_*` (18; совпадение по слову `::`/`->` в поле authority), `t233_*`/`t236_*` (кавыченный `->` в authority), `conditional_fields`/`slice_fields` (`b::T`, `[::2]`), `assign_kept_double_colon_*` (совпадение по пути).

---

## G. Текущие ответы прогона по случаям сигнатур

### Метод

| факт | чем проверено |
| --- | --- |
| 23 случая развёрнуты в отдельные программы в стиле проб кодера: маркер наблюдения `int: seen 0` в корне Case, фрагмент дословно — первый оператор `run:`, `data\seen := 42` — последний (маркер доказывает, что прогон дошёл до конца) | `dev/pointer_forms/helper/p2911/probes/signature/cases/s1_g01.lm3` … `s1_c08.lm3` |
| P0-дерево каждого случая | `dev/pointer_forms/helper/p2911/signature-cases/p0-s1_<case>.txt` |
| Прогон на coder-ptrfix01 через `run_programs.py`; логи: `run-s1_<case>.log` (маршрут из задания `--entry none`) и `run-s1_<case>_entry.log` (вход `Case\run`); полные журналы песочницы в `signature-cases/out/` | `dev/pointer_forms/coder/p2911/run_programs.py` |

**Примечание о маршруте.** На заданном маршруте корня (`--entry none`, `run FILE 1`) **все** программы отвечают 3 — включая чистую контрольную без единого `::` (`scratch/ctrl_a.lm3`: только маркер), поэтому этот маршрут на coder-ptrfix01 информации о случае не несёт. Ответы по случаям ниже сняты на входе `Case\run` (форма декларационных контролей sonnet), где та же контрольная отвечает `ok` с `int: seen 42`.

### Контрольные (signature-cases/scratch/, журналы out/ctrl_ladder_entry/, out/ctrl_gh/)

| контроль | тело | ответ | наблюдение |
| --- | --- | --- | --- |
| ctrl_a | только маркер `data\seen := 42` | `ok` | `int: seen 42` |
| ctrl_b | `f :: (int -> int int)`, без маркера | `run-3` | `seen 0` — одного оператора `::` достаточно для отказа |
| ctrl_g | простой оператор `x + 1` + маркер | `ok` | `seen 42` — обычный оператор исполняется |
| ctrl_h | голое неизвестное имя `zzz` + маркер | `run-3` | тот же код 3, что у всех операторов-конструкторов |
| ctrl_e | вызов-оператор `tick()` (метод объявлен) + маркер | `run-5` | `seen 0` |
| ctrl_d | группа `(tick())` (= s1_c08) + маркер | `ok` | `seen 42` |

### Адаптации (где фрагмент не самостоятельная программа)

| случай | адаптация |
| --- | --- |
| G06 | предусловие «Model — доступное полное структурное требование» — структура `Model:` объявлена в Case до `run:` |
| G08 | «Existing\run — обычный вызываемый с двумя int-входами и результатом int» — метод `Existing:` (DATA a,b; `return: int`; тело `a + b` со счётчиком `body_runs`) |
| B04 | места a, b и значения x, y — четыре int-поля Case |
| C01 | «touch — доступное эффектовое выражение по умолчанию» — метод `touch:` со счётчиком `touched` |
| C02 | «candidate — сохранённая ссылка на вызываемый» — метод `candidate:`; написание фрагмента оставлено голым именем (норма рядом пишет и адресную форму `@SumData`) |
| C04 | предусловие «обычное разрешение имён выбирает ДРУГОЙ ресивер `->`» в стенде не выполнимо (нужна пользовательская декларация оператора); прогон показывает поведение голого написания без него — помечено в шапке файла |
| C05 | `makeSignature` — обычный метод, строящий описание через `signature(Existing\run)`; объявленный результат `@` — выбор стенда |
| C06 | написание `@: description (int -> int int)` — запись случая от 2026-11-24; ревизия форм указателей 1 декабря 2026 заменила его на `@Type: имя значение`; фрагмент оставлен дословно, чтобы наблюдать именно записанное написание |
| C08 | «tick — доступный обычный вызываемый» — метод `tick:` со счётчиком `ticks` |

### Таблица случаев

P0-представления записаны как в дереве (`structure fields=N` — группа, `frame head=…` — форма). Вердикт: согласие/расхождение с нормой из цитированных разделов; «норма молчит» — где норма не описывает аспект.

| случай | ожидание из нормы | наблюдённое P0 | наблюдённый прогон (Case\run) | вердикт |
| --- | --- | --- | --- | --- |
| G01 `f :: (int -> int int)` | одна полная группа-конструктор даёт одно описание; записанная группа сохраняется в P0 (инвариант JSON); сигнатура (int,int)→int — NORMATIVE_TARGET | `f :: structure fields=4` — внешняя группа сохранена; внутри атомы `int -> int int` плоско (P0 не группирует по приоритетам) | `run-3`, `seen 0`; оператор не исполнен | P0 — согласие; прогон — расхождение (норма ждёт приём описания, сборка отвечает отказом) |
| G02 `fFlat :: int -> int int` | таблица #signature-grouping: `->` берёт только первое правое TYPE, следующий int вне применения оператора; JSON ждёт сигнатуру как в G01 — два источника описывают случай с разных сторон | плоская запись сохранена: run = `fFlat :: int -> int int` атомами, группы нет | `run-3`, `seen 0` | P0 — согласие (сохранено как написано); прогон — расхождение; выбора между двумя чтениями нормы проба не делает |
| G03 `f3 :: (int -> int int int)` | одна правая группа из трёх TYPE; входы int,int,int, результат int | `f3 :: structure fields=5` — группа из трёх сохранена | `run-3`, `seen 0` | P0 — согласие; прогон — расхождение |
| G04 `fNested :: int -> (int -> int)` | внутреннее выражение целиком — ОДИН TYPE; дескриптор не раскрывается в дополнительные входы | `int -> structure fields=3(int -> int)` — вложенная группа одним правым аргументом | `run-3`, `seen 0` | P0 — согласие; прогон — расхождение |
| G05 `` f0 :: `->`(int) `` | кавыченный ресивер `->` с одним полным TYPE — документированная нульарная форма; сигнатура ()→int | `f0 :: frame head="`->`" fields=1(int)` — кавыченная форма стала головой вызова-ресивера, а НЕ атомом `->` | `run-3`, `seen 0`; в графе оператор нормализован к `f0 :: (-> int)` | P0-представление кавыченной формы — «норма молчит» (норма говорит о форме вызова, не о дереве); прогон — расхождение |
| G06 `fModel :: int -> Model` | именованная модель целиком — один TYPE; поля не перечисляются токенами TYPE | атомы `fModel :: int -> Model`; `Model` — атом, модель не развёрнута по полям; фрейм `Model` объявлен | `run-3`, `seen 0` | P0 — согласие; прогон — расхождение |
| G07 `S :: (int: a; int: b; return: int)` + `F :: S` | список объявлений задаёт DATA непосредственно; F читает то же описание через ссылку; тело не создаётся | `S :: structure(int:a; int:b; return:int)` тремя фреймами; затем `F :: S` атомами | `run-3`, `seen 0` | P0 — согласие; прогон — расхождение (не принято ни S, ни F) |
| G08 `fFromCallable :: signature(Existing\run)` | `signature` отражает вызываемый; выражение-производитель вычисляется 1 раз, тело кандидата 0 раз; сигнатура (int,int)→int | `fFromCallable :: frame head="signature"(Existing \ run)`; метод Existing сохранён | `run-3`, `seen 0`, `body_runs 0` | прогон — расхождение (приёма нет); половина «тело не исполняется» совпала тривиально |
| B01 `int -> (int int)` | одно левое вхождение, ОДНО правое — вся группа; не эквивалентно `int -> int int`; без рекурсивного расплющивания | `int -> structure fields=2(int int)` — ровно одна правая группа | `run-3`, `seen 0` (норма код прогона не задаёт — исполнение NOT_RUN) | P0 — согласие; потребление конструктором по прогону не наблюдаемо |
| B02 `int -> ()` | одно правое вхождение — ПРИСУТСТВУЮЩАЯ пустая группа; это не нульарная форма и не отсутствие вектора | `int -> structure fields=0` — пустая группа присутствует в дереве | `run-3`, `seen 0` | P0 — согласие; прогон — потребление не наблюдаемо |
| B03 `int -> ((int int))` | вся внешняя группа остаётся токеном; дочерняя группа не расплющивается | `int -> structure fields=1(structure fields=2(int int))` — внешняя группа с дочерней | `run-3`, `seen 0` | P0 — согласие; прогон — потребление не наблюдаемо |
| B04 `(a b) .: (((x y)))` | одиночные обёртки нормализуются к одному подгруппу (x y) потребителем; левые места упакованы в один фактический; x, y читаются последовательностью | группа `(a b)`, атом `.:`, `structure(structure(structure(x y)))` — тройная обёртка сохранена как написано | `run-3`, `seen 0`; a=0, b=0, x=1, y=2 — присваивание не исполнилось | P0 — согласие (сохранение записанного — работа P0, нормализация — работа потребителя); прогон — расхождение с ожиданием потребителя |
| B05 `int -> (int int) int` | ДВА правых вхождения; группа остаётся одним вхождением среди обычных правых аргументов | `int -> structure(int int)` + отдельный атом `int` — два вхождения | `run-3`, `seen 0` | P0 — согласие; прогон — потребление не наблюдаемо |
| N01 `bad :: int int int` | отказ на named_signature_admission; голое трёхвхождение не есть одно описание; нового синтаксиса TYPE-вектора нет | плоские атомы `bad :: int int int` сохранены | `run-3` — отказ | отказ — согласие по роду; стадия named_signature_admission из кода не видна (код 3 тот же, что у голого имени — ctrl_h) |
| N02 `` `->`() `` | отказ FxArity на signature_constructor — ни одного полного TYPE | `frame head="`->`" fields=0` — вызов-ресивер с нулём полей; представление P0 — «норма молчит» | `run-3` — отказ; в графе `(->)` | отказ — согласие по роду; имя отказа FxArity из кода не видно |
| C01 `S :: (int: x touch(); return: int)` | DATA-only контракт читает формалы через механизм немедленных полей; touch и тело НЕ исполняются (инициализаторы 0 раз) | группа с `int: x` + `frame head="touch" fields=0` + `return: int` — написание сохранено | `run-3`, `seen 0`, `touched 0` | половина «не исполняется» — согласие (тривиально: не исполнилось ничего); половина «читается» — расхождение |
| C02 `S :: candidate` | ссылка читается без вызова; статус вызываемого сам по себе не доказывает сигнатуру | `S ::` атом `candidate`; метод candidate сохранён | `run-3`, `seen 0`, `body_runs 0` | половина «не вызван» — согласие (тривиально); приёма нет — расхождение |
| C03 `S :: (A B) (C D)` | ДВА раздельно поданных правых вхождения; форма одного описания их не соединяет и не исполняет | две отдельные группы `(A B)` и `(C D)` | `run-3`, `seen 0` | P0 — согласие; прогон — расхождение |
| C04 `S :: int -> int int` | обычное разрешение выбирает ДЕЙСТВУЮЩИЙ ресивер `->`; его результат должен быть допущен как DATA-описание; никакого встроенного принуждения по написанию | плоские атомы как в G02 | `run-3`, `seen 0` (предусловие с пользовательским ресивером `->` в стенде не выполнимо — см. адаптации) | ожидание нормы в этой сборке непроверяемо; наблюдено только поведение голого написания |
| C05 `S :: (makeSignature())` | вызов производителя идёт по семантике CODE и общей подготовке приоритетов; `::` потребляет готовое DATA-описание; пере-толкования вызова как пустой декларации структуры нет | `S :: structure(fields=1: frame head="makeSignature" fields=0)` — вызов стал группой с формой ресивера; тело makeSignature сохранило `return: (signature (Existing \ run))` | `run-3`, `seen 0` | P0 — сохранение написанного; прогон — расхождение |
| C06 `@: description (int -> int int)` + `f :: description` | обычная декларация значения готовит описание; `::` потребляет готовое DATA-описание без вызова и пере-вычисления (производитель 1 раз) | три оператора run сохранены раздельно; вторая строка — атомы `f :: description` | `run-3`, `seen 0` | расхождение; написание `@:` — запись случая от 2026-11-24, ревизия 1 декабря ввела `@Type: имя значение` (см. адаптации) |
| C07 `S :: (int: a; int: b; return: int)` | ОДИН внешний DATA-аргумент читается как немедленный список объявлений; вложенные модели и return не расплющиваются; внешняя арность не меняется | то же, что первая строка G07: структура из трёх фреймов | `run-3`, `seen 0` | P0 — согласие; прогон — расхождение |
| C08 `(tick())` | группа исполняется на месте; явный вызов tick ОСТАЁТСЯ вызовом; сама группа не вызывается и новой активации не создаёт | `structure fields=1(frame head="tick" fields=0)` — группа с формой вызова без полей | `ok`, `seen 42`, **`ticks 0`** — тело tick не исполнилось; группа без новой активации | расщеплённый: «без новой активации» — согласие; «вызов остаётся вызовом» — расхождение (написание `()` не сохранилось как вызов: в графе `((tick))`, а явный путь ничего не исполняет) |

### Итог по вердиктам

| уровень | итог |
| --- | --- |
| P0, все 23 случая | деревья согласуются с инвариантом «P0 сохраняет записанные группы и весь материал как написано»: группы остаются группами, плоская запись — плоской, пустая группа присутствует (`structure fields=0`), `.:` и тройные обёртки сохранены |
| P0, кавыченный ресивер `` `->`(…) `` (G05, N02) | «норма молчит»: форма становится головой вызова-ресивера, а не атомом; норма описывает вызов, а не дерево |
| Прогон, G01-G08 (8 случаев NORMATIVE_TARGET) | 8 расхождений: норма ждёт приём описания, сборка отвечает `run-3`, маркер после оператора не исполняется |
| Прогон, B01-B05 | форма по P0 согласована 5/5; потребление конструктором по прогону не наблюдаемо (`run-3`; кодов прогона норма не задаёт — исполнение NOT_RUN) |
| Прогон, N01-N02 | отказ согласован по роду 2/2; ожидаемые стадия (`named_signature_admission`) и имя отказа (`FxArity`) из наблюдаемого кода не доказываются — код 3 общий с любым оператором-«голым именем» (ctrl_h) |
| Прогон, C01-C07 | 7 отказов `run-3`: половина «не исполняется» совпадает тривиально, половина «читается/допускается» — расхождение |
| Прогон, C08 | единственный `ok` (случай без `::`): `seen 42`, но `ticks 0` — «без новой активации» согласовано, «вызов остаётся вызовом» — расхождение |
| Общее | код 3 у всех операторов-конструкторов совпадает с кодом голого неизвестного имени (ctrl_h) и с отказом контрольной на корневом маршруте — пер-случайной семантики в ответах нет |

### Файлы написаны/созданы

- программы случаев: `dev/pointer_forms/helper/p2911/probes/signature/cases/s1_{g01..g08,b01..b05,n01,n02,c01..c08}.lm3` (23 файла; рядом лежат s1_* других работников — не тронуты)
- P0-деревья: `dev/pointer_forms/helper/p2911/signature-cases/p0-s1_<case>.txt`
- журналы прогонов: `dev/pointer_forms/helper/p2911/signature-cases/run-s1_<case>.log` (маршрут `--entry none` из задания), `run-s1_<case>_entry.log` (вход `Case\run`); журналы песочницы `signature-cases/out/{s1_<case>,s1c_<case>}/`
- контроли: `dev/pointer_forms/helper/p2911/signature-cases/scratch/ctrl_{a,b,c,d,e,g,h}.lm3`, журналы `out/ctrl_ladder/`, `out/ctrl_ladder_entry/`, `out/ctrl_entry/`, `out/ctrl_gh/`
- данные скана F: `dev/pointer_forms/helper/p2911/signature-cases/scan_sig_atoms.py`, `scan_sig_atoms.tsv`, `scan_sig_atoms.stdout.txt`, `scan_refusals.tsv`, `expectations_sig_entries.tsv`, `f-p0/`
