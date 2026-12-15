# CAST-FORM-INVENTORY — места слова cast, писатели форм, счёт, деревья P0 (CODER-HELPER-CAST-FORM-INVENTORY-20261204-14)

helper, 4 декабря 2026. Собрано тремя рабочими агентами (workflow wf_c8a375a9-92b); только чтение; кода нет; сборок нет. Активные пути — по sha256 против build2/opus-lw/head-coder-ptrfix01/tree/inputs.sha256; файлы деревьев — dev/pointer_forms/helper/p2911/cast-form/p0-*.txt.

## A5 — деревья P0 восьми записей и диагностика (cast: int x)

A5 деревья

Условия. Граф кандидата: C:/Nyasha_Planet/LMX/build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe. Команда: `graph_trans-prod.exe 0 entry 0 -- p0 ФАЙЛ` и `-- p0 ФАЙЛ lower-types`; usage строка «… | p0 FILE [lower-types] [flags|nodes|boundaries|bounds] | …» — dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2:2239. Обёртка записи скопирована с образца dev/pointer_forms/helper/p2911/probes/gate-words/gw_node.lm3:2–7 (`Case:` → `int: seen 0` → `run:` → запись → `data\seen := 42`); Model-обёртка записи 4 — блок `Model:` как в dev/pointer_forms/helper/p2911/probes/wide7/dm_min.lm3:3–7.

Созданы: каталог C:/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/cast-form/ с p0-01.lm3 … p0-08.lm3, выводами p0-01.txt … p0-08.txt, p0-01-lowered.txt … p0-08-lowered.txt, check-02.txt, run-02.txt и тремя контрольными файлами (см. диагностику). Все 16 прогонов p0 (8 plain + 8 lower-types) дают exit 0.

Таблица: файл | запись | дерево кратко (тело `run`) | check | run (entry `Case\run`)

| p0-01.lm3 | `cast: (int) (x)` | frame head="cast" body=2 structure: [atom "int"], [atom "x"] | ок (exit 0) | `graph: run answered 3` |
| p0-02.lm3 | `cast: int x` | frame head="cast" body=2 atom: "int", "x" | ок (exit 0) | `graph: run answered 3` |
| p0-03.lm3 | `cast: (@) x` | frame head="cast": structure fields=1 [atom "@"], atom "x" | `graph: build answered 2` | `graph: build answered 2` |
| p0-04.lm3 | `cast: @T x` | frame head="cast" body=3 atom: "@", "T", "x" | ок (exit 0) | `graph: run answered 3` |
| p0-05.lm3 | `cast: c.Lmx p` | frame head="cast" body=2 atom: "c.Lmx", "p" | ок (exit 0) | `graph: run answered 3` |
| p0-06.lm3 | `cast: (c.Lmx@) (p)` | frame head="cast": structure fields=2 [atom "c.Lmx", Postfix atom "@"], structure fields=1 [atom "p"]; lower-types меняет первую на structure fields=1 [frame head="@" body=structure fields=1 [atom "c.Lmx"]] | `graph: build answered 2` | `graph: build answered 2` |
| p0-07.lm3 | `sizeof(int)` | frame head="sizeof" body=1 structure: [atom "int"] | ок (exit 0) | `graph: run answered 3` |
| p0-08.lm3 | `const: int: c 5` | frame head="const" body=1 structure: [frame head="int" (atom "c", atom "5")] | ок (exit 0) | успех: `l2_eternal_driver: 42 checks, 0 roots` |

Наблюдения по деревьям (только из сохранённых выводов):
- Скобки вокруг аргумента cast дают вложенный structure; без скобок аргумент ложится атомом (01 против 02).
- `@T` без скобок разбирается на ДВА атома "@", "T" (04); `(c.Lmx@)` в скобках — structure с Postfix atom "@" (06), и только у 06 lower-types меняет дерево (единственное отличие среди восьми: `diff p0-06.txt p0-06-lowered.txt`, строки 8–10).
- `c.Lmx` держится одним атомом (05).
- `sizeof` и `const` держат по одному аргументу-structure (07, 08); у 08 аргумент — объявление целиком (frame head="int").

Первые 20 строк каждого вывода (полные файлы лежат в cast-form/p0-NN.txt; у всех файлов дерево короче 20 строк, далее строка драйвера):

p0-01.txt:
```
structure fields=1
  frame head="Case" body=structure fields=2
    frame head="int" body=structure fields=2
      atom "seen"
      atom "0"
    frame head="run" body=structure fields=3
      frame head="int" body=structure fields=2
        atom "x"
        atom "7"
      frame head="cast" body=structure fields=2
        structure fields=1
          atom "int"
        structure fields=1
          atom "x"
      frame head="data\seen" body=structure fields=1
        atom "42"
l2_eternal_driver: 42 checks, 0 roots
```

p0-02.txt:
```
structure fields=1
  frame head="Case" body=structure fields=2
    frame head="int" body=structure fields=2
      atom "seen"
      atom "0"
    frame head="run" body=structure fields=2
      frame head="cast" body=structure fields=2
        atom "int"
        atom "x"
      frame head="data\seen" body=structure fields=1
        atom "42"
l2_eternal_driver: 42 checks, 0 roots
```

p0-03.txt:
```
structure fields=1
  frame head="Case" body=structure fields=2
    frame head="int" body=structure fields=2
      atom "seen"
      atom "0"
    frame head="run" body=structure fields=3
      frame head="int" body=structure fields=2
        atom "x"
        atom "7"
      frame head="cast" body=structure fields=2
        structure fields=1
          atom "@"
        atom "x"
      frame head="data\seen" body=structure fields=1
        atom "42"
l2_eternal_driver: 42 checks, 0 roots
```

p0-04.txt:
```
structure fields=2
  frame head="Model" body=structure fields=1
    frame head="int" body=structure fields=2
      atom "held"
      atom "0"
  frame head="Case" body=structure fields=2
    frame head="int" body=structure fields=2
      atom "seen"
      atom "0"
    frame head="run" body=structure fields=2
      frame head="cast" body=structure fields=3
        atom "@"
        atom "T"
        atom "x"
      frame head="data\seen" body=structure fields=1
        atom "42"
l2_eternal_driver: 42 checks, 0 roots
```

p0-05.txt:
```
structure fields=1
  frame head="Case" body=structure fields=2
    frame head="int" body=structure fields=2
      atom "seen"
      atom "0"
    frame head="run" body=structure fields=2
      frame head="cast" body=structure fields=2
        atom "c.Lmx"
        atom "p"
      frame head="data\seen" body=structure fields=1
        atom "42"
l2_eternal_driver: 42 checks, 0 roots
```

p0-06.txt:
```
structure fields=1
  frame head="Case" body=structure fields=2
    frame head="int" body=structure fields=2
      atom "seen"
      atom "0"
    frame head="run" body=structure fields=2
      frame head="cast" body=structure fields=2
        structure fields=2
          atom "c.Lmx"
          Postfix atom "@"
        structure fields=1
          atom "p"
      frame head="data\seen" body=structure fields=1
        atom "42"
l2_eternal_driver: 42 checks, 0 roots
```

p0-07.txt:
```
structure fields=1
  frame head="Case" body=structure fields=2
    frame head="int" body=structure fields=2
      atom "seen"
      atom "0"
    frame head="run" body=structure fields=2
      frame head="sizeof" body=structure fields=1
        atom "int"
      frame head="data\seen" body=structure fields=1
        atom "42"
l2_eternal_driver: 42 checks, 0 roots
```

p0-08.txt:
```
structure fields=1
  frame head="Case" body=structure fields=2
    frame head="int" body=structure fields=2
      atom "seen"
      atom "0"
    frame head="run" body=structure fields=2
      frame head="const" body=structure fields=1
        frame head="int" body=structure fields=2
          atom "c"
          atom "5"
      frame head="data\seen" body=structure fields=1
        atom "42"
l2_eternal_driver: 42 checks, 0 roots
```

диагностика (cast: int x)

Прогоны на p0-02.lm3, вывод сохранён:
- `check` (`graph_trans-prod.exe 0 entry 0 -- check p0-02.lm3`): диагностикой НЕ отвечает — exit 0, `l2_eternal_driver: 42 checks, 0 roots`; граф печатается дважды (GRAPH-BEFORE/GRAPH-AFTER) и запись остаётся вызовом без изменений, дословно строка графа: `run: (cast int x) (:= (data \ seen) 42)` (файл check-02.txt). Печать графа — c.lmx_graph_dump_marked, dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2:235 и :248.
- `run` с входом (`graph_trans-prod.exe 0 entry 0 -- run p0-02.lm3 1 'Case\run'`; форма `run SOURCES [COUNT] [ENTRY]` из usage, l2_graph_tool.lm2:2239; вход `Case\run` — как в загрузчике dev/pointer_forms/codex/p2911/check_scope.py:45,65–68): дословно
```
FAIL [exit] the launch's exit code is the expected one: R0's exit letter, or its success
l2_eternal_driver: exit 3, expected 0
l2_eternal_driver: 1 failed of 42
graph: run answered 3
```
(файл run-02.txt; процесс даёт exit 1). Текстового диагностического сообщения нет — только код: `graph: run answered 3` печатается в dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2:247, где `r` — ответ `c.lmx_graph_call` со строки :240.

Атрибуция кода 3 записи (контрольные файлы в том же каталоге):
- ctrl-no-cast.lm3 (обёртка без cast) с тем же входом выполняется до конца: exit 0, в графе после запуска `int: seen 42`. Значит код 3 в p0-02 даёт сама запись, не обёртка.
- cast-only.lm3 (только `cast: int x`, без хвостовой записи) тоже отвечает `graph: run answered 3`.
- Тот же код 3 дают записи 01, 04, 05, 07; записи 03 и 06 отказывают раньше — сборкой: `graph: build answered 2` (и на check, и на run), тоже без текстового сообщения. Путь сборки: lm_graph_build_file вызывает lm_graph_build_root и возвращает его ответ — dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2:2368; ветка печати диагностической строки разбора (:2358–2367) не срабатывала (разбор P0 у всех восьми проходит).
- Для сравнения, запись 08 (`const: int: c 5`) на run выполняется успешно (`l2_eternal_driver: 42 checks, 0 roots`).

Активные исходники этого графа (по правилу активного файла, сверка с build2/opus-lw/head-coder-ptrfix01/tree/inputs.sha256): p0_parser — dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2 (3fc8d12a…); l2_graph_tool и l2_graph_build — копии dev/pointer_forms/sonnet/s5/src/l2src/ (7de6fcbb…, 27b15113…); lmx_graph_run — dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2 (d1235413…).

Файлы: C:/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/cast-form/ — p0-01.lm3…p0-08.lm3, p0-01.txt…p0-08.txt, p0-01-lowered.txt…p0-08-lowered.txt, check-02.txt, run-02.txt, ctrl-no-cast.lm3, cast-only.lm3. Кода не писал, сборок не делал.

## A1 + A2 — проверки головы cast, lower_types_slot и потребители

Отчёт по задаче A1+A2. Все пути под C:/Nyasha_Planet/LMX/. Проверки и хэши — по состоянию HEAD (2d87cbde7) и рабочим копиям; сборок и правок кода не было.

## Активные пути (правило: sha256 selfbuild-файла на HEAD == строка build2/opus-lw/head-coder-ptrfix01/tree/inputs.sha256 для src/l2src/<имя> или tools/<имя> → selfbuild; иначе последняя по порядку папка наложения с копией того же хэша)

Активный путь определён для 31 файла области:
- p0_parser.lm2 → dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2 (хэш = база 3fc8d12a…; selfbuild-HEAD 584ffe12… базе не равен)
- p0_text.lm2 → selfbuild/src/l2src/p0_text.lm2 (равен базе)
- p0_scan.lm2 → dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2
- l2_graph_build.lm2, l2_graph_tool.lm2, l2_frontend_core.lm2, l2_frontend_emit.lm2, l2_frontend_graph.lm2, l2_frontend_lower.lm2, lmx_graph.lm2, lmx_language_words.lm2, tools/build.lm2 → dev/pointer_forms/sonnet/s5/src/l2src/… и dev/pointer_forms/sonnet/s5/tools/build.lm2
- l2_frontend_helpers.lm2, l2_frontend_resolve.lm2, l2_frontend_types.lm2, l2_frontend_values.lm2, l2_frontend_views.lm2 → dev/pointer_forms/sonnet/src/l2src/…
- lmx_graph_run.lm2, lmx_graph_copy_owned.lm2 → dev/pointer_forms/helper/s5/src/l2src/…
- l2_frontend_alloc.lm2, l2_frontend_context.lm2, l2_frontend_coords.lm2, l2_frontend_intern.lm2, l2_frontend_useplan.lm2, l1_backend_emit.lm2, l1_backend_platform_posix.lm2, l1_backend_platform_win.lm2, l1_backend_state_helpers.lm2, l1_backend_text.lm2, tools/lmxtool.lm2 → selfbuild/src/l2src/…, selfbuild/tools/lmxtool.lm2 (равны базе)
- tools/lmxtool_methods.lm2 — ПРАВИЛО НЕ РАЗРЕШИЛО путь: selfbuild-HEAD 344b7f93… ≠ базе 11721d04…; копий с базовым хэшем в папках наложения нет (они есть только в seed/base/tools/lmxtool_methods.lm2 и dev/structural_call/sonnet/s3/selfbuild/tools/lmxtool_methods.lm2, вне списка правила). В обеих копиях проверок головы по слову cast нет (все вхождения — `cast:`).

Хэш-основания (примеры): p0_parser база 3fc8d12a2a43e74b44730f6476ce2889a49fe2f298cdb2212e703cebeaa875c7 (inputs.sha256:64) лежит в dev/pointer_forms/sonnet/src; p0_scan база 839afdd8… лежит в dev/pointer_forms/sonnet/s5/src; lmx_graph_run база d1235413… — в dev/pointer_forms/helper/s5/src. Папки dev/leaf_writer/* и helper/haiku-папки dev/pointer_forms ни для одного файла области не дали совпадения хэша.

## A1 cast-проверки

Обозначения: [S5]=dev/pointer_forms/sonnet/s5/src/l2src/, [SRC]=dev/pointer_forms/sonnet/src/l2src/, [H5]=dev/pointer_forms/helper/s5/src/l2src/, [SB]=selfbuild/src/l2src/.

| файл:строка | что делает | зависимые |
|---|---|---|
| [S5]/lmx_language_words.lm2:16 | Слово-таблица языка: `lmx_language_receiver_words` возвращает одну строку зарезервированных слов, содержащую `cast` (fn на :15) | `lmx_language_call_word` (:22, memcmp байтов головы по списку) |
| [S5]/lmx_language_words.lm2:22 | `lmx_language_call_word`: голова, совпавшая со словом списка (в т.ч. `cast`) — CALL | P0: lm_p0_head_is_call |
| [SRC]/p0_parser.lm2:597-602 | `lm_p0_head_is_call`: простое слово-голова — CALL, если оно в списке получателей (cast входит); иначе Frame — объявление | форма P0-дерева каждого `cast:`-фрейма; ядро |
| [SRC]/p0_parser.lm2:404-410 | `lm_p0_node_head_is`: memcmp головы с именем — общий механизм проверки головы по слову; в активном parser применяется к sub/fm (:611, :633), к cast — только в selfbuild-копии (см. A2) | семейство проверок головы |
| [S5]/lmx_graph.lm2:149-170 | `lmx_graph_receivers_in`: интернирует declaring+receiver списки (включая `cast`) в intern-таблицу состояния через `lmx_graph_words_intern` (:131) | инициализация состояния :309; все сравнения `head = c.lmx_graph_intern("cast", 4U)` ниже |
| [S5]/l2_graph_build.lm2:797 | `lm_graph_build_sequence` (fn :742): `head = c.lmx_graph_intern("cast", 4U) && count = 0` → первое поле cast строится как описание ТИПА (here := 1), места не объявляет | построение графа: решение «тип/место» для первого поля cast |
| [S5]/l2_frontend_core.lm2:10186 | `lm_compiler_check_word_value` (fn :10180): cast/sizeof/length без операндов → отказ «unsupported cast» (:10189 для cast); с операндами → 2 (имеет значение) | допуск значений в операторных позициях |
| [S5]/l2_frontend_core.lm2:10307 | `lm_compiler_value_model` (fn :10231): голова cast → требует body_n = 2, тип через `lm_compiler_cast_resolve`, пишет exact_type и модель контракта | модель значения в точках применения |
| [S5]/l2_frontend_emit.lm2:6346 | `lm_compiler_check_word_stmt` (fn :6281): cast среди операторов-значений; с операндами — «expression is not lowered in this receiving context», без — «unsupported cast» (:6353) | проверка операторов |
| [S5]/l2_frontend_emit.lm2:11484 | `lm_compiler_rw_operand` (fn :11423): голова cast (или @/\-голова) → узел идёт как LMX_WALK_OP_SOURCE_MACHINE через `lm_compiler_rw_source_node` | lowering читаемого/пишемого операнда |
| [S5]/l2_frontend_emit.lm2:13046 | `lm_compiler_rw_source_node` (fn :13035): FRAME + роль SOURCE_MACHINE + голова cast → `lm_compiler_rw_machine_cast` | машинное приведение в графе исполнения |
| [S5]/l2_frontend_emit.lm2:13680 | `lm_compiler_rw_stmt_content` (fn :13311): головы sizeof/cast/@/\ → узел кладётся в слот как источник-машину | содержимое операторов при rw-проходе |
| [S5]/l2_frontend_graph.lm2:597 | `lm_compiler_graph_calls` (fn :589): head = intern("cast") → прозрачность: вызовы ищутся только в операнде 1 | анализ «выполняет ли выражение вызов» |
| [S5]/l2_frontend_graph.lm2:625 | `lm_compiler_graph_reads` (fn :616): то же для чтений поля по пути | анализ «читает ли выражение поле» |
| [S5]/l2_frontend_graph.lm2:704 | `lm_compiler_graph_own_type` (fn :670): голова cast → печатает собственный тип `T:` / `@: T` из операнда-типа, иначе отказ | печать типов в graph-дампе |
| [S5]/l2_frontend_graph.lm2:792 | `lm_compiler_graph_keep` (fn :771): голова cast и count = 2 → сохраняется только операнд 1 (тип не хранится) | какие значения живут до оператора |
| [S5]/l2_frontend_graph.lm2:984 | `lm_compiler_graph_expr` (fn :934): голова cast + 2 операнда + Structure-тип → текст `(cast: (T) …)`; иначе отказы «a cast of a machine function names one type» и пр. | перевод машинных функций в C |
| [SRC]/l2_frontend_helpers.lm2:708 | `lm_compiler_receiver_word` (fn :707): cast в списке слов-получателей (классификация слова) | [SRC]/l2_frontend_types.lm2:474 и классификации слов |
| [S5]/l2_frontend_lower.lm2:1763 | `lm_compiler_reference_value_core` (fn :1730): голова cast + body_n = 2 + указательный целевой тип → источник ссылки берётся от операнда (правило провенанса указательного cast) | ссылки/провенанс при присваивании |
| [S5]/l2_frontend_lower.lm2:2917 | `lm_compiler_scan_ident` (fn :2871): cast в списке языковых слов-голов — голова не лексическая ссылка | лексический свободный-имя анализ |
| [S5]/l2_frontend_lower.lm2:3139 | `lm_compiler_scan_node_value` (fn :3080): голова cast + ≥2 полей → в лексический анализ идёт только операнд, поле типа пропускается | свободные имена значения |
| [SRC]/l2_frontend_resolve.lm2:1289 | `lm_compiler_colon_simple_ty` (fn :1222): голова "cast" + ≥2 живых полей → out_ty из `lm_compiler_cast_resolve` по ПЕРВОМУ полю (поле типа cast) | простой тип `x: cast…` |
| [SRC]/l2_frontend_resolve.lm2:4548 | `lm_compiler_primary_prepare` (fn :4518): фрейм cast → тело primary начинается с поля 1 («The first item is the type») | все потребители primary-значений |
| [SRC]/l2_frontend_resolve.lm2:4621 | `lm_compiler_node_role` (fn :4610): голова cast → роль 1 (раньше length→2 :4624, sizeof→4 :4625, c.sizeof→5, external→3) | выбор роли узла |
| [SB]/l2_frontend_useplan.lm2:146 | `lm_compiler_reference_source_core` (fn :116): одно-полевой cast-фрейм → разрешает тип cast (`cast_resolve`, глубина указателя > 0) и берёт провенанс от операнда | план использования ссылок |
| [SB]/l1_backend_emit.lm2:313 | `l1_emit_expr` (fn :188): голова cast → `l1_emit_cast` (снижение до C-приведения) | L1-выражения |
| [SB]/l1_backend_emit.lm2:465 | `l1_emit_expr_range` (fn :344): то же | диапазон выражений |
| [SB]/l1_backend_emit.lm2:648 | `l1_emit_one_expr` (fn :561): cast проверяется раньше @ и вызовного фрейма | одиночное выражение |
| [SB]/l1_backend_emit.lm2:849 | `l1_emit_inits` (fn :810): cast как элемент инициализатора `(cast: (char) 255)` → `l1_emit_cast` | таблицы-инициализаторы |

Сравнивающие примитивы, через которые идут все проверки: `lm_compiler_text_eq` [SRC]/l2_frontend_helpers.lm2:7, `lm_compiler_frame_head` [SRC]/l2_frontend_helpers.lm2:524, `l1_text_eq` [SB]/l1_backend_text.lm2:8. Прочие cast-места в файлах [SRC]/l2_frontend_types.lm2:1547 (`lm_compiler_contract_cast`) и :1578 (`lm_compiler_cast_resolve`) — общее разрешение типа cast без проверки головы (потребители: value_model core:10307, colon_simple_ty resolve:1289, lower:1763, useplan:146, graph:984). Проверок головы по слову cast НЕТ в активных: p0_parser (все 327 вхождений — `cast:` его собственного кода), p0_text, p0_scan, l2_frontend_alloc/context/coords/intern/values/views, lmx_graph_run, lmx_graph_copy_owned, lmx_language_words (кроме таблицы :16), tools/build.lm2 (только текст генерируемых комментариев), lmxtool.lm2, lmxtool_methods.lm2.

## A2 lower_types_slot и соседи

1. В АКТИВНОМ p0_parser.lm2 (dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2, хэш = база сборки) функции `lm_p0_lower_types_slot` НЕТ (grep = 0). Секция снижения типовой записи: заголовок :7989-7995, live :8003, field_live :8009, first_live :8017, head :8025, part :8047, atom :8059, reference :8080, insert :8106, splice :8125, base :8147, frame :8176, structure :8248, node :8336, проход `lm_p0_lower_types` :8388.
2. `lm_p0_lower_types_slot` есть в selfbuild/src/l2src/p0_parser.lm2:7994 (fn) с одним потребителем — `lm_p0_lower_types_bare` (:8031, вызов :8039), который вызывается из `lm_p0_lower_types_node` (:8352); там же :8354 голова cast проверяется `lm_p0_node_head_is(p0_node, "cast")` и вызывается `lm_p0_lower_cast_pointer`. Документ-комментарий :7992-7993 перечисляет слоты поля типа: cast → единственное поле группы типа; sizeof и const: → единственное поле; fn → третье поле после имени и формалов. Те же 2 вхождения в срезах dev/pointer_forms/{haiku/pf04_1b,sonnet/pf04_s2,sonnet/pf04_s3}/src/l2src/p0_parser.lm2 (у pf04_s3 :8107/:8144). selfbuild-копия (584ffe12…, коммит b2da474f) — предок активной (3fc8d12a…, коммит bca13533e): slot и bare удалены по пути к активной копии.
3. Активный `lm_p0_lower_types_frame` (:8176) оставляет префиксный ТИП как написанный: ветка ~:8202 «A written prefix TYPE stays as written: the one consumer reads its head (pf04 stage 5)» (голова, начинающаяся с `@`, не переписывается).
4. Потребители прохода `lm_p0_lower_types` в активных файлах: [SRC]/l2_frontend_types.lm2:1803 (`lm_compiler_parse_text`, fn :1798); [S5]/l2_graph_tool.lm2:533 (`lm_graph_p0_file`, fn :506); [S5]/l2_graph_tool.lm2:1589 и :1628 (`lm_graph_p0_parts_file`, fn :1546).
5. Поля типа читаются теперь на стороне L2 (активные пути):
   - cast (первое поле — тип): resolve:1289 (через cast_resolve первого поля), resolve:4548 (тело с поля 1), core:10307 (body_n = 2), lower:1763, useplan:146, graph:984.
   - sizeof: lower:10860 (`lm_compiler_sizeof_is_type`, fn :10850 — голова sizeof, операнд через primary_use → `lm_compiler_primary_sizeof_type`); [S5]/l2_frontend_emit.lm2:2313 (одно-полевой sizeof в `lm_compiler_check_receiving_value_at` → `lm_compiler_check_sizeof`); [SRC]/l2_frontend_resolve.lm2:1283-1288 (результат sizeof/length = size_t :1287, без операндов отказ); сосед-классификация lower:14029 (`lm_compiler_node_unevaluated`, fn :14025).
   - const: [SRC]/l2_frontend_values.lm2:1346 и :1368 (`lm_compiler_contract_type`, fn :1324 — const → qualifier 3 / kind 3, тип читается из единственного поля через `lm_compiler_type_read`); lower:9478 (`lm_compiler_cproto_type_ft`, fn :9470 — const-фрейм, тип из следующего поля); [SRC]/l2_frontend_resolve.lm2:983 (`lm_compiler_declaration`, fn :809 — const → kind 3); [SRC]/l2_frontend_helpers.lm2:3908 (`lm_compiler_qual_word`, fn :3903 — const → 2); intern-соседи: [S5]/lmx_graph.lm2:3956 (`head = lmx_graph_intern("const", 5U) || immutable || independent || private || required` — слова-метки) и [H5]/lmx_graph_run.lm2:3253 (`mark := c.lmx_graph_intern("const", 5U)`).
   - fn (тип результата): [SRC]/l2_frontend_types.lm2:601 `lm_compiler_result_read` и :615 `lm_compiler_ret_type_field` — «The TYPE of a function result from its first field (pf04 stage 2)» (тип результата читается из поля через type_read/contract_type); потребители кода результата через `lm_compiler_ret_type_word` (определение кончается [SRC]/l2_frontend_types.lm2:596): [SRC]/l2_frontend_resolve.lm2:4631 (node_role, роль 6 для примитивного типа), [SRC]/l2_frontend_lower.lm2:15659 и :15673, [SRC]/l2_frontend_resolve.lm2:5079/:5133/:5605; текст слова типа декларации даёт `lm_compiler_decl_type_word` ([SRC]/l2_frontend_helpers.lm2:1404 — возвращает текст головы фрейма). Проверки головы fn-фреймов в активном emit: [S5]/l2_frontend_emit.lm2:5256, :5331, :14762, :14834; [S5]/l2_frontend_core.lm2:10196 (fn без операндов → «unsupported body»).
6. Для полноты: проверка головы по слову в selfbuild-слоте шла через `lm_p0_node_head_is` (memcmp, [SRC]/p0_parser.lm2:404-410 как определение) — в активной копии к cast это не применяется.

## A3 + A4 — писатели формы (cast: …) и счёт вхождений

A3 писатели

Критерий: литеральный текст "(cast: (" внутри строкового литерала, который печатает или собирает текст: формат c.fprintf/c.fputs/c.sprintf/c.snprintf (первый строковый аргумент после вызова) - класс «формат»; либо литерал-фрагмент строителей текста c.lm_compiler_tx_join/c.lm_compiler_tx_set, аргумент emit-помощников, именованная константа - класс «строители». Итого: 458 строк форматов в 9 файлах + 52 строителя в 5 файлах + 2 сайта в l1src/port_parser.py.

Сводка по файлам (форматные писатели):
- dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2 - 137 строк, 121 формат
- dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2 - 152 строки, 140 форматов (в т.ч. :13864)
- dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2 - 53 строки, 52 формата
- dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2 - 73 строки, 69 форматов
- selfbuild/src/l2src/l2_frontend_useplan.lm2 - 18 строк, 18 форматов
- dev/pointer_forms/sonnet/src/l2src/l2_frontend_values.lm2 - 19 строк, 19 форматов
- selfbuild/src/l2src/l2_consumer_uses.lm2 - 4 строки, 4 формата
- dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_graph.lm2 - 1 строка
- dev/pointer_forms/sonnet/src/l2src/l2_frontend_views.lm2 - 1 строка

Таблица форматных писателей (строки | формат дословно; форматы длиннее 160 символов обрезаны с пометкой [+N], полная строка в файле:строке):

## selfbuild/src/l2src/l2_consumer_uses.lm2
261 | "        if: lmx_arena_ref_store(l2_program_arena, %s, 3U, (cast: (@: void) %s)) != 0\n            return: 1\n"
318 | "        @: Lmx %s lmx_walk_plain_profiled(l2_program_arena, %s, %dU, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n        if: %s = 0 || lmx_arena... [+160 символов]"
327 | "        if: lmx_arena_ref_store(l2_program_arena, %s, %dU, (cast: (@: void) %s)) != 0\n            return: 1\n"
393 | "        if: lmx_arena_ref_store(l2_program_arena, %s, %dU, (cast: (@: void) %s)) != 0 || lmx_arena_ref_store(l2_program_arena, %s, %dU, (cast: (@: void) %s)) !=... [+27 символов]"

## dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2
280 | "        l2_entry_slot: lmx_arena_ref_cell(l2_nsp[%d], %uU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: %s(l2_program_arena,... [+129 символов]"
281 | "        l2_entry_slot: lmx_arena_ref_cell(l2_nsp[%d], %uU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: %s(l2_program_arena,... [+195 символов]"
2060 | " l2_b%d (cast: (@: "
4176 | "    %s: (cast: (%s) (@ (%s))\\ref)\n"
4230 | "(cast: (@: void) (@ %s))"
4235 | "%s@: LmxActivation l2_bind_act%d (cast: (@: LmxActivation) l2_call_arena\\activation)\n%sint: l2_bind_need%d 1\n%sif: l2_bind_act%d != 0 && %s_bound != 0U && %s... [+300 символов]"
4239 | ", %s, %s, %s, (cast: (@: void) %s_from)) != 0\n%s    lmx_call_note_walk_fail(c.LMX_WALK_NOMEM)\n%s    return: 0\n%s---\n"
6856 | "%sif: %s = c.LMX_IMPLEMENTS_YES\n%sl2_entry_slot: lmx_arena_ref_cell(%s, %uU)\n%sif: l2_entry_slot = 0 || l2_entry_slot[0] = 0 || lmx_pointer_store_in(l2_progra... [+66 символов]"
6967 | "        if: lmx_source_place_model_set(l2_program_arena, (cast: (@: void) %s), %s) != 0\n            return: 1\n"
7041 | "        if: lmx_ulong_store_known(l2_entry_slot[0], (cast: (ulong) %lluU)) != 0\n            return: 1\n"
7150 | "        if: %s = c.LMX_IMPLEMENTS_YES\n            l2_entry_slot: lmx_arena_ref_cell(l2_sc%zu, %uU)\n            if: l2_entry_slot = 0 || l2_entry_slot[0] = 0 |... [+138 символов]"
8429 | "%sif: lmx_arena_ref_store(l2_program_arena, %s, %uU, (cast: (@: void) l2_hres%d)) != 0\n"
8768 | "        l2_entry_leaf: %s\n        if: l2_entry_leaf = 0\n            return: 1\n        l2_fkid: lmx_struct_new_profiled(l2_entry_leaf, l2_program_arena, lmx_r... [+114 символов]"
8772 | "        if: lmx_arena_refs_open_profiled(l2_program_arena, l2_fkid, %dU, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_fkid))) != 0\n            retur... [+6 символов]"
8784 | "        if: lmx_arena_ref_store(l2_program_arena, l2_entry_leaf, %zuU, (cast: (@: void) l2_fkid)) != 0\n            return: 1\n"
10960 | "%s@: LmxArray %s (cast: (@: LmxArray) l2_pxp[0])\n"
11983 | "        l2_hpointer%d: l2_txp%d[0]\n        l2_href%d: (cast: (@: void) (@ l2_hpointer%d))\n"
11988 | "        l2_hpointer%d: lmx_pointer_value_promised(lmx_call_arena, l2_txp%d[0], %s)\n        l2_href%d: (cast: (@: void) (@ l2_hpointer%d))\n"
12102 | "%s@@: void l2_a%d_data\n%sl2_a%d_data: (cast: (@@: void) (@ (%s\\array))\\data)\n"
12114 | "%sl2_a%d_data: (cast: (@: %s) (@ (%s\\array))\\data)\n"
12117 | "%sl2_a%d_data: (cast: (@: "
12121 | "%sl2_a%d_data: (cast: ("
12832 | "    @: Lmx l2_self (cast: (@: Lmx) owner)\n"
12902 | "    l2_t%d\\held: (cast: (@: void) l2_tt)\n"
12907 | "    if: l2_ts != 0\n        \\out: (cast: (@: void) l2_tt)\n        return: l2_ts\n"
12915 | "        if: dest != 0\n            lmx_char_store_known(dest, (cast: (int) l2_tv))\n            \\out: dest\n"
12919 | "        \\out: (cast: (@: void) l2_tv)\n"
12929 | "        %s (cast: (@: "
12941 | "            lmx_walk_value_ref_context(@ l2_actual_result, %s, (cast: (@: void) l2_tv), @ l2_actual_result)\n"
12953 | "    if: lmx_result_context != 0\n        memcpy((cast: (@: void) lmx_result_context), (cast: (const: @: void) (@ l2_actual_result)), c.sizeof(c.LmxWalkValue))\n"
12994 | "        @: Lmx l2_rw%d lmx_walk_frame_profiled(l2_program_arena, %s, c.%s, %dU, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n        if: l2_rw%d ... [+28 символов]"
13010 | "        if: lmx_arena_ref_store(l2_program_arena, %s, %dU, (cast: (@: void) l2_rw%d)) != 0\n            return: 1\n"
13019 | "        l2_entry_slot: lmx_arena_ref_cell(l2_rw%d, %dU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: lmx_charptr_new_profile... [+148 символов]"
14398 | "        l2_mexec%d[%d]: (cast: (size_t) -1)\n        l2_mexec%d[%d]: (cast: (size_t) -1)\n"
14601 | "        %s%d[%d]: %dU\n        %s%d[%d]: (cast: (size_t) %d)\n"
14725 | "%sif: lmx_source_place_uses_set(l2_program_arena, (cast: (@: void) %s), %s%d) != 0\n"
14766 | "        l2_cpt%d[0]: %dU\n        l2_cpt%d[1]: (cast: (size_t) -1)\n"
15186 | "        @: Lmx l2_rw%d lmx_walk_plain_profiled(l2_program_arena, %s, %dU, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n        if: l2_rw%d = 0\n ... [+22 символов]"
15269,15281 | "%sif: lmx_source_place_model_set(l2_program_arena, (cast: (@: void) %s), (cast: (@: void) (l2_layout_tokens + %d))) != 0\n"
15384 | "%s%s: lmx_arena_take_profiled(l2_program_arena, c.sizeof(%s), c.LMX_KIND_PRIMITIVE, %s, %s)\n%sif: %s = 0 || %s((cast: (@: void) %s), "
15409 | "%smemcpy(((@ (l2_source_text%d\\array))\\data), (cast: (@: void) %s), ((@ (l2_source_text%d\\array))\\size))\n%s---\n%s%s: (cast: (@: void) l2_source_text%d)\n"
15417 | "%smemset((cast: (@: void) %s), 0, c.sizeof(c.char))\n"
15445 | "lmx_range_profile(l2_program_arena, (cast: (@: void) %s))"
15822 | "fn: l2_mad_call (@: void owner; @@: void refs; size_t: nargs; @: void dest; @@: void out; @: LmxArena lmx_call_arena; @: Lmx lmx_call_code; @: LmxWalkValue lmx_... [+572 символов]"
15831 | "fn: l2_mad_call_prim (@: void owner; @@: void refs; size_t: nargs; @: void dest; @@: void out; @: LmxArena lmx_call_arena; @: Lmx lmx_call_code; @: LmxWalkValue... [+532 символов]"
15899 | "    l2_mad_src: (cast: (@: Lmx) lmx_pointer_value_known(refs[0]))\n    l2_madc: lmx_struct_new_owned(l2_mad_src\\parent\\parent, (cast: (@: LmxArena) owner))\n ... [+205 символов]"
15922 | "    if: lmx_walk_value_materialize((cast: (@: LmxArena) owner), (lmx_input_values + %uU), @ l2_mad_cell) != c.LMX_WALK_OK || lmx_arena_ref_store((cast: (@: Lm... [+66 символов]"
15926 | "    l2_mad_cell: %s((cast: (@: LmxArena) owner))\n    if: l2_mad_cell = 0 || %s(l2_mad_cell, %s(refs[%uU])) != 0 || lmx_arena_ref_store((cast: (@: LmxArena) own... [+57 символов]"
15938 | "    \\out: (cast: (@: void) l2_mad)\n    return: c.LMX_PRIMITIVE_OK\nend: l2_mad_construct_%d\n\n"
16338 | "fn: l2_t7_construct_%d (@: void owner; @@: void refs; size_t: nargs; @: void dest; @@: void out; @: LmxArena lmx_call_arena; @: Lmx lmx_call_code; @: LmxWalkVal... [+213 символов]"
16346 | ", lmx_call_arena)\n    \\out: (cast: (@: void) l2_t7_made)\n    return: c.LMX_PRIMITIVE_OK\nend: l2_t7_construct_%d\n\n"
16454 | "%sl2_t7_keep[l2_t7_kn]: lmx_range_profile(l2_program_arena, (cast: (@: void) l2_program_qualified_at(%dU)))\n%sif: l2_t7_keep[l2_t7_kn] != 0\n%s    l2_t7_kn: l2... [+13 символов]"

## dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2
942 | "fn: lmx_scalar_receive%d (@: void cell; @: LmxScalarLiteral literal) int\n    @: LmxScalarType%d dst (cast: (@: LmxScalarType%d) cell)\n    LmxScalarType%d: val... [+863 символов]"
944 | "fn: lmx_scalar_text%d (@: void cell; @: char out; size_t: cap) int\n    @: LmxScalarType%d source (cast: (@: LmxScalarType%d) cell)\n    LmxScalarType%d: value ... [+690 символов]"
962 | "fn: lmx_scalar_receive%d (@: void cell; @: LmxScalarLiteral literal) int\n    @: LmxScalarType%d dst (cast: (@: LmxScalarType%d) cell)\n    LmxScalarType%d: val... [+693 символов]"
964 | "fn: lmx_scalar_text%d (@: void cell; @: char out; size_t: cap) int\n    @: LmxScalarType%d source (cast: (@: LmxScalarType%d) cell)\n    LmxScalarType%d: value ... [+847 символов]"
1055 | "    if: literal\\kind = 2\n        return: 0\n    end: if\n    if: literal\\negative != 0 && literal\\magnitude != (cast: (LmxScalarMagnitude) 0)\n        if: (... [+25 символов]"
1057 | ")) >= 0\n            return: 1\n        end: if\n        if: literal\\magnitude > (cast: (LmxScalarMagnitude) (0 - ((cast: (LmxScalarSigned) ("
1059 | ")) + 1))) + 1\n            return: 1\n        end: if\n        return: 0\n    end: if\n    if: literal\\magnitude > (cast: (LmxScalarMagnitude) ("
1087 | "fn: lmx_primitive_profile_rows () size_t\n    return: lmx_primitive_profile_count\nend: lmx_primitive_profile_rows\nfn: lmx_primitive_profile_name (size_t: row)... [+549 символов]"
1309 | "\nfn: lmx_primitive_convert_call%d (@: void source; @: void destination) int\n    if: source = 0 || destination = 0\n        return: 1\n    end: if\n    @: LmxS... [+132 символов]"
1347 | "    if: pair = %dU\n        return: (cast: (@: void) c.lmx_primitive_convert_call%d)\n    end: if\n"
1432 | "fn: lmx_scalar_init%d (@: void cell) int\n    if: cell = 0\n        return: 1\n    end: if\n    @: LmxScalarType%d dst (cast: (@: LmxScalarType%d) cell)\n    \\... [+73 символов]"
1434 | "fn: lmx_scalar_copy%d (@: void cell; @: void source) int\n    if: cell = 0 || source = 0\n        return: 1\n    end: if\n    @: LmxScalarType%d source (cast: (@: ... [+145 символов]"
1438 | "sub: lmx_scalar_integer_magnitude%d (@: void cell; @: LmxScalarMagnitude magnitude; @: int negative)\n    @: LmxScalarType%d source (cast: (@: LmxScalarType%d) ... [+456 символов]"
3094 | "        l2_entry_slot: lmx_arena_ref_cell(l2_nsp[%d], %uU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: lmx_char_new_profile... [+148 символов]"
3096 | "        l2_entry_slot: lmx_arena_ref_cell(l2_nsp[%d], %uU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: lmx_char_new_profile... [+199 символов]"
3115 | "        l2_entry_slot: lmx_arena_ref_cell(l2_nsp[%d], %uU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: lmx_pointer_new_prof... [+155 символов]"
3153 | "        l2_entry_slot: lmx_arena_ref_cell(l2_nsp[%d], %uU)\n        if: l2_entry_slot = 0 || lmx_pointer_store_in(l2_program_arena, l2_entry_slot[0], (cast: (@:... [+49 символов]"
3164 | "        l2_mstatus: lmx_merge_profiles_owned(l2_mops, 1U, l2_mbody, l2_program_arena, l2_program_arena, l2_mkeep, l2_mkn, 0, 0U, @ l2_mresult)\n        if: l2_m... [+434 символов]"
3167 | "        if: lmx_arena_ref_store(l2_program_arena, l2_nsp[%d], %uU, (cast: (@: void) l2_nsp[%d])) != 0\n            return: 1\n"
3179 | "        if: lmx_arena_ref_store(l2_program_arena, l2_nsp[%d], %uU, (cast: (@: void) l2_entry_leaf)) != 0\n            return: 1\n"
3182 | "        if: lmx_source_place_callable_set(l2_program_arena, (cast: (@: void) lmx_arena_ref_cell(l2_nsp[%d], %uU)), (cast: (@: void) l2_entry_leaf)) != 0\n      ... [+17 символов]"
3266 | "        @: Lmx l2_sc%zu lmx_struct_new_profiled(l2_sc%zu, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_sc%zu)))\n        if: l2_sc%... [+31 символов]"
3268,3368 | "        if: lmx_arena_refs_open_profiled(l2_program_arena, l2_sc%zu, %uU, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_sc%zu))) != 0\n            ret... [+8 символов]"
3287 | "lmx_range_profile(l2_program_arena, (cast: (@: void) l2_sc%zu))"
3301 | "        if: lmx_arena_ref_store(l2_program_arena, l2_sc%zu, %uU, (cast: (@: void) l2_sc%zu)) != 0\n            return: 1\n"
3313 | "        if: lmx_source_place_callable_set(l2_program_arena, (cast: (@: void) lmx_arena_ref_cell(l2_sc%zu, %uU)), (cast: (@: void) l2_sc%zu)) != 0\n            r... [+10 символов]"
3366 | "        @: Lmx l2_sc%zu lmx_struct_new_profiled(%s, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n        if: l2_sc%zu = 0\n    ... [+19 символов]"
3422 | "        @: Lmx l2_rw%d lmx_walk_plain_profiled(l2_program_arena, l2_sc%zu, 2U, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_sc%zu)))\n        if: l2_... [+143 символов]"
4641 | "%s@: Lmx %s lmx_struct_new_profiled(%s, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n%sif: %s = 0\n"
4651 | "%sif: lmx_arena_refs_open_profiled(l2_program_arena, %s, %dU, lmx_range_profile(l2_program_arena, (cast: (@: void) %s))) != 0\n"
4679 | "%s%s[0]: lmx_int_new_profiled(l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n%sif: %s[0] = 0\n"
4681 | "%s%s[0]: lmx_int_new_profiled(l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n%sif: %s[0] = 0 || lmx_int_store_known(%s[0], %d) !=... [+4 символов]"
4696 | "%s%s[0]: lmx_char_new_profiled(l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n%sif: %s[0] = 0\n"
4698 | "%s%s[0]: lmx_char_new_profiled(l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n%sif: %s[0] = 0 || lmx_char_store_known(%s[0], %d) ... [+6 символов]"
4718 | "%s%s[0]: lmx_pointer_new_profiled(%s, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n%sif: %s[0] = 0\n"
4731 | "%sif: lmx_arena_ref_store(l2_program_arena, %s, %uU, (cast: (@: void) %s)) != 0\n"
4788 | "        l2_entry_leaf: %s\n        if: l2_entry_leaf = 0\n            return: 1\n        l2_fkid: lmx_struct_new_profiled(l2_entry_leaf, l2_program_arena, lmx_r... [+114 символов]"
4792 | "        if: lmx_arena_refs_open_profiled(l2_program_arena, l2_fkid, %dU, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_fkid))) != 0\n            retur... [+6 символов]"
4800 | "        l2_entry_slot: lmx_arena_ref_cell(l2_fkid, %uU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: lmx_char_new_profiled(l... [+145 символов]"
4804 | "        l2_entry_slot: lmx_arena_ref_cell(l2_fkid, %uU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: lmx_char_new_profiled(l... [+196 символов]"
4834 | "        l2_entry_slot: lmx_arena_ref_cell(l2_fkid, %uU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: lmx_pointer_new_profile... [+152 символов]"
4851 | "        if: lmx_arena_ref_store(l2_program_arena, l2_fkid, %uU, (cast: (@: void) "
4854 | "        if: lmx_source_place_callable_set(l2_program_arena, (cast: (@: void) lmx_arena_ref_cell(l2_fkid, %uU)), (cast: (@: void) lmx_arena_ref_struct(l2_fkid, %... [+35 символов]"
4862 | "        l2_entry_slot: lmx_arena_ref_cell(l2_fkid, %uU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: %s(l2_program_arena, lm... [+126 символов]"
4866 | "        l2_entry_slot: lmx_arena_ref_cell(l2_fkid, %uU)\n        if: l2_entry_slot = 0\n            return: 1\n        l2_entry_slot[0]: %s(l2_program_arena, lm... [+192 символов]"
4874 | "        if: lmx_arena_ref_store(l2_program_arena, %s, %zuU, (cast: (@: void) l2_fkid)) != 0\n            return: 1\n"
5031 | "        @: LmxPrimitive l2_rwp%d (cast: (@: LmxPrimitive) lmx_arena_take_profiled(l2_program_arena, c.sizeof(c.LmxPrimitive), c.LMX_DOMAIN_KIND_PRIMITIVE, c.LMX... [+361 символов]"
7699 | "        @: void l2_rw_op%d lmx_walk_role_cell(l2_program_arena, c.%s, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_rw%d)))\n        if: l2_rw_op%d = ... [+97 символов]"
7713 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, %dU, (cast: (@: void) l2_rw%d)) != 0\n            return: 1\n"
7724 | "        if: lmx_pointer_store_known(l2_entry_slot[0], (cast: (@: void) l2_rw%d)) != 0\n            return: 1\n"
7833 | "        if: lmx_arena_ref_store(l2_program_arena, %s, %dU, (cast: (@: void) "
7919 | "        if: lmx_source_places_set(l2_program_arena, (cast: (@: void) l2_rw%d), l2_cpt%d) != 0\n            return: 1\n"
8235,8284 | "        if: lmx_walk_store_ulong(l2_program_arena, l2_rw%d, 1U, (cast: (ulong) %lluU)) != c.LMX_WALK_OK\n            return: 1\n"
8239,8280 | "        if: lmx_walk_store_size(l2_program_arena, l2_rw%d, 1U, (cast: (size_t) %lluU)) != c.LMX_WALK_OK\n            return: 1\n"
8282 | "        if: lmx_walk_store_unsigned(l2_program_arena, l2_rw%d, 1U, (cast: (unsigned) %lluU)) != c.LMX_WALK_OK\n            return: 1\n"
8547,9153,11689,13521 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, 1U, (cast: (@: void) l2_entry_unit)) != 0 || lmx_walk_store_size(l2_program_arena, l2_rw%d, 2U, %dU) ... [+41 символов]"
8861 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, 1U, (cast: (@: void) %s[%d])) != 0\n            return: 1\n"
9220 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, %dU, (cast: (@: void) %s[%d])) != 0\n            return: 1\n"
9265 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, 4U, (cast: (@: void) %s[%d])) != 0\n            return: 1\n"
9305,9803,14600,14713,14999 | "        @: LmxPrimitive l2_rwp%d (cast: (@: LmxPrimitive) lmx_arena_take_profiled(l2_program_arena, c.sizeof(c.LmxPrimitive), c.LMX_DOMAIN_KIND_PRIMITIVE, c.LMX... [+372 символов]"
9405 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, 1U, lmx_pointer_new_profiled(%s, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: voi... [+44 символов]"
9418 | "        if: lmx_walk_store_size(l2_program_arena, l2_rw%d, 3U, %dU) != c.LMX_WALK_OK || lmx_walk_store_size(l2_program_arena, l2_rw%d, 4U, (cast: (size_t) c.%s)... [+43 символов]"
9597 | "        @: LmxPrimitive l2_rwp%d (cast: (@: LmxPrimitive) lmx_arena_take_profiled(l2_program_arena, c.sizeof(c.LmxPrimitive), c.LMX_DOMAIN_KIND_PRIMITIVE, c.LMX... [+388 символов]"
9654 | "        @: LmxPrimitive l2_rwp%d (cast: (@: LmxPrimitive) lmx_arena_take_profiled(l2_program_arena, c.sizeof(c.LmxPrimitive), c.LMX_DOMAIN_KIND_PRIMITIVE, c.LMX... [+479 символов]"
9837 | "        if: lmx_walk_store_size(l2_program_arena, l2_rw%d, %dU, %dU) != c.LMX_WALK_OK || lmx_walk_store_charptr(l2_program_arena, l2_rw%d, %dU, (cast: (@: char)... [+124 символов]"
9882 | "        @: Lmx %s lmx_struct_new_profiled(l2_rw%d, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_rw%d)))\n        if: %s = 0\n      ... [+17 символов]"
9887 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, %dU, (cast: (@: void) %s)) != 0\n            return: 1\n"
9906 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, %dU, (cast: (@: void) l2_program_qualified_at(%dU))) != 0\n            return: 1\n"
9985 | "        @: LmxPrimitive l2_rwp%d (cast: (@: LmxPrimitive) lmx_arena_take_profiled(l2_program_arena, c.sizeof(c.LmxPrimitive), c.LMX_DOMAIN_KIND_PRIMITIVE, c.LMX... [+464 символов]"
10012 | "        @: LmxPrimitive l2_rwp%d (cast: (@: LmxPrimitive) lmx_arena_take_profiled(l2_program_arena, c.sizeof(c.LmxPrimitive), c.LMX_DOMAIN_KIND_PRIMITIVE, c.LMX... [+393 символов]"
10074 | "        if: lmx_walk_store_charptr(l2_program_arena, l2_rw%d, 1U, 0) != c.LMX_WALK_OK || lmx_walk_store_charptr(l2_program_arena, l2_rw%d, 2U, (cast: (@: char) ... [+128 символов]"
10091,10102,10119,11187,11191 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, 1U, (cast: (@: void) "
10112 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, 1U, (cast: (@: void) l2_nsp[%d])) != 0 || lmx_walk_store_size(l2_program_arena, l2_rw%d, 2U, %zuU) !=... [+39 символов]"
10114,10123 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, 1U, (cast: (@: void) l2_entry_unit)) != 0 || lmx_walk_store_size(l2_program_arena, l2_rw%d, 2U, %zuU)... [+42 символов]"
10174 | "        l2_rw%d\\parent: %s\n        @: void l2_rw_op%d lmx_walk_role_cell(l2_program_arena, c.%s, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_rw%d)... [+126 символов]"
10936 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, 1U, (cast: (@: void) l2_entry_unit)) != 0 || lmx_walk_store_size(l2_program_arena, l2_rw%d, 2U, %uU) ... [+41 символов]"
11782 | "        l2_sc%zu\\parent: l2_rw%d\n        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, 1U, (cast: (@: void) l2_sc%zu)) != 0\n            return: 1\n"
12298 | "        @: LmxPrimitive l2_rwp%d (cast: (@: LmxPrimitive) lmx_arena_take_profiled(l2_program_arena, c.sizeof(c.LmxPrimitive), c.LMX_DOMAIN_KIND_PRIMITIVE, c.LMX... [+380 символов]"
12528 | "        if: lmx_arena_ref_store(l2_program_arena, l2_rw%d, 0U, (cast: (@: void) l2_b%d)) != 0\n            return: 1\n"
13104 | "        if: lmx_arena_ref_store(l2_program_arena, %s, 0U, (cast: (@: void) l2_rw%d)) != 0\n            return: 1\n"
13171 | "        if: lmx_arena_ref_store(l2_program_arena, host, 0U, (cast: (@: void) l2_rw%d)) != 0\n            return: 1\n    ---\nreturn: 0\nend: l2_kx%d\n\n"
14155 | "        if: lmx_source_name_set_at(l2_program_arena, (cast: (@: void) lmx_arena_ref_cell(%s, %uU)), (cast: (size_t) -2), "
16244 | "        if: target = 0\n            return: 1\n        if: lmx_range_profile(l2_program_arena, (cast: (@: void) target)) = 0\n            if: lmx_arena_refs_ope... [+306 символов]"
16300 | "\n        if: l2_entry_leaf = 0\n            return: 1\n        l2_fkid: lmx_walk_frame_profiled(l2_program_arena, l2_entry_leaf, c.%s, %uU, lmx_range_profile(l... [+518 символов]"
16302,19023 | "        if: lmx_arena_ref_store(l2_program_arena, l2_entry_leaf, %uU, (cast: (@: void) l2_fkid)) != 0\n            return: 1\n"
16305 | "        @: Lmx l2_shell_else%d lmx_walk_frame_profiled(l2_program_arena, l2_entry_leaf, c.LMX_WALK_OP_ELSE, 2U, lmx_range_profile(l2_program_arena, (cast: (@: v... [+307 символов]"
16308 | "        l2_pst: lmx_walk_plain_profiled(l2_program_arena, l2_shell_else%d, 1U, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_shell_else%d)))\n        ... [+156 символов]"
16312 | "        l2_pst: lmx_walk_plain_profiled(l2_program_arena, l2_shell_else%d, 0U, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_shell_else%d)))\n        ... [+39 символов]"
16316 | "        if: lmx_arena_ref_store(l2_program_arena, l2_shell_else%d, 1U, (cast: (@: void) l2_pst)) != 0\n            return: 1\n"
17643 | "%s---\n%s%s[0]: lmx_arena_scalar_cells_profiled(l2_program_arena, c.LMX_TYPE_FOREIGN, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)), %s, 1U)\n%sif: ... [+134 символов]"
17661 | "%s%s[0]: lmx_char_new_profiled(l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17663 | "%s%s[0]: lmx_size_new_profiled(l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17665 | "%s%s[0]: lmx_int_new_profiled(l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17667 | "%s%s[0]: lmx_unsigned_new_profiled(l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17669 | "%s%s[0]: lmx_ulong_new_profiled(l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17671 | "%s%s[0]: lmx_pointer_new_profiled(%s, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17673 | "%s%s[0]: lmx_array_new_child_profiled(%s, c.LMX_TYPE_ARRAY_OF_INT, %zuU, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17675 | "%s%s[0]: lmx_array_new_child_profiled(%s, c.LMX_TYPE_ARRAY_OF_CHAR, %zuU, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17677 | "%s%s[0]: lmx_array_new_child_profiled(%s, c.LMX_TYPE_ARRAY_OF_SIZE_T, %zuU, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17679 | "%s%s[0]: lmx_array_new_child_profiled(%s, c.LMX_TYPE_ARRAY_OF_ULONG, %zuU, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17681 | "%s%s[0]: lmx_array_new_child_profiled(%s, c.LMX_TYPE_ARRAY_OF_UNSIGNED_CHAR, %zuU, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\... [+1 символов]"
17683 | "%s%s[0]: l2_u%08X%08X_pa%d_new(%s, %zuU, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17685 | "%s%s[0]: lmx_array_ref_new_child_profiled(%s, c.LMX_TYPE_ARRAY_OF_DESC, %zuU, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) %s)))\n"
17843 | "\nfn: %s (@: void cell; @: void value) int\n    %s typed (cast: (%s) cell)\n    \\typed: (cast: (%s) value)\nreturn: 0\n"
17888 | "\nfn: %s_read (@: void cell) @: void\n    %s typed (cast: (%s) cell)\nreturn: (cast: (@: void) \\typed)\n\nfn: %s_write (@: void cell; @: void value) int\n    %... [+71 символов]"
18587 | "    if: l2_cpl[%dU] = (cast: (size_t) -1)\n        l2_cph[%dU]: l2_call_code\n        l2_cpl[%dU]: lmx_call_index(l2_call_arena, l2_call_code, l2_call_code, %zu... [+13 символов]"
18818 | "        l2_eprofile%u: lmx_node_new_profiled(l2_program_arena, l2_entry_unit)\n        if: l2_eprofile%u = 0\n            return: 1\n        if: lmx_range_profi... [+95 символов]"
18852 | "        if: l2_entry_leaf = 0\n            return: 1\n        if: lmx_arena_refs_open_owned(l2_program_arena, l2_entry_leaf, %uU) != 0\n            return: 1\n ... [+131 символов]"
18861 | "        if: lmx_source_place_callable_set(l2_program_arena, (cast: (@: void) %s), (cast: (@: void) l2_entry_leaf)) != 0\n            return: 1\n"
18941 | "        l2_nsp[%d]: lmx_struct_new_owned(l2_entry_unit, l2_program_arena)\n        if: l2_nsp[%d] != 0 && lmx_range_profile(l2_program_arena, (cast: (@: void) l... [+41 символов]"
18947 | "        l2_nsp[%d]: lmx_node_new_profiled(l2_program_arena, l2_eprofile%u)\n        if: l2_nsp[%d] = 0\n            return: 1\n        if: l2_nsp[%d]\\parent !=... [+113 символов]"
18963 | "        if: lmx_arena_refs_open_profiled(l2_program_arena, l2_nsp[%d], %uU, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_nsp[%d]))) != 0\n           ... [+12 символов]"
18972 | "        if: lmx_arena_ref_store(l2_program_arena, l2_entry_unit, %uU, (cast: (@: void) l2_nsp[%d])) != 0\n            return: 1\n"
18977 | "        if: lmx_arena_ref_store(l2_program_arena, l2_entry_unit, %uU, (cast: (@: void) l2_nsp[%d])) != 0\n            return: 1\n        if: l2_nsp[%d]\\parent ... [+59 символов]"
18980 | "        if: lmx_arena_ref_store(l2_program_arena, l2_nsp[%d], %uU, (cast: (@: void) l2_nsp[%d])) != 0\n            return: 1\n        if: l2_nsp[%d]\\parent != ... [+35 символов]"
19017 | "        l2_fkid: lmx_struct_new_profiled(l2_entry_leaf, l2_program_arena, lmx_range_profile(l2_program_arena, (cast: (@: void) l2_entry_leaf)))\n        if: l2_... [+58 символов]"
19020 | "        if: lmx_arena_refs_open_profiled(l2_program_arena, l2_fkid, %uU, (cast: (@: void) l2_fkid)) != 0\n            retur... [+6 символов]"
19237 | "        l2_entry_unit\\parent: 0\n        l2_construct_status: lmx_call_prim(l2_program_arena, l2_entry_unit, l2_entry_unit, 0, 0U, 0, @ l2_construct_out)\n    ... [+361 символов]"
19262 | "external:\n    fn: main (int: argc; @@: char argv) int\n        LmxRoot: l2_program_root\n        return: lmx_root_launch(@ l2_program_root, argc, argv, l2_prog... [+129 символов]"
19775 | "(cast: (ulong) %lluU)"
20386 | "        if: lmx_native_install(l2_program_arena, l2_entry_leaf, (cast: (LmxPrimitiveEntry) "

## dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2
2183 | "%s%s\n%sl2_t%d: (cast: (%s) lmx_walk_graph_value_ref(l2_program_arena, l2_xp[0]))\n"
2335 | "%sint: l2_source_status%d lmx_walk_value_cell(l2_program_arena, (cast: (@: void) %s), @ l2_cv%d)\n%sif: l2_source_status%d != c.LMX_WALK_OK\n%s    lmx_call_note... [+95 символов]"
2339 | "%sc.memcpy((cast: (@: void) (@ l2_cv%d)), (cast: (@: void) (@ %s)), c.sizeof(c.LmxWalkValue))\n"
2423,2448 | "%s%s: (cast: (char) ((cast: (int) (%s)) & 255))\n"
2428 | "%s%s: (cast: (%s) (%s))\n"
2438 | "%sLmxWalkValue: l2_own_giving%d\n%slmx_walk_value_ref_context(@ l2_own_giving%d, %s, (cast: (@: void) (%s)), %s)\n%sc.memcpy((cast: (@: void) (@ %s)), (cast: (@... [+57 символов]"
2474 | "%sl2_t%d\\present: 1\n%sl2_t%d\\kind: c.LMX_WALK_VALUE_REFERENCE\n%sl2_t%d\\ref: (cast: (@: void) %s)\n"
2525 | "%sLmxWalkValue: l2_owv%d\n%sc.memcpy((cast: (@: void) (@ l2_owv%d)), (cast: (@: void) %s), c.sizeof(c.LmxWalkValue))\n"
2532 | "%sl2_t%d\\kind: c.LMX_WALK_VALUE_REFERENCE\n%sl2_t%d\\type: %s\n%sc.memcpy((cast: (@: void) (@ %s)), (cast: (@: void) (@ l2_owv%d)), c.sizeof(c.LmxWalkValue))\n"
2547 | "%sl2_t%d\\address: (cast: (@: void) (@ %s))\n%sl2_t%d\\storage: l2_t%d\\address\n"
2553 | "%sc.memcpy((cast: (@: void) (@ %s)), (cast: (@: void) (@ l2_owv%d)), c.sizeof(c.LmxWalkValue))\n"
2731 | "%sLmxWalkValue: l2_ocv%d\n%sc.memcpy((cast: (@: void) (@ l2_ocv%d)), (cast: (@: void) %s), c.sizeof(c.LmxWalkValue))\n"
2740 | "%sl2_t%d\\address: (cast: (@: void) %s)\n%sl2_t%d\\storage: l2_t%d\\address\n"
2835 | "%sif: lmx_range_write_overlaps_profile(l2_program_arena, (cast: (@: void) (%s)), c.sizeof(%s), 0, 0, 0U) != 0\n"
2839 | "%sif: lmx_range_write_overlaps_profile(l2_program_arena, (cast: (@: void) (%s)), c.sizeof(%s), 0, l2_program_qualified_roots, %dU) != 0\n"
4029 | "%sLmxWalkValue: l2_cv%d\n%slmx_walk_value_ref_context(@ l2_cv%d, c.LMX_TYPE_POINTER_BASE + %d, (cast: (@: void) %s), 0)\n"
4034 | "%sl2_t%d\\referent: lmx_value_address_context(l2_program_arena, (cast: (@: void) %s), %s)\n"
4240,4325,4519 | "%sLmxWalkValue: l2_idh%d\n%sc.memcpy((cast: (@: void) (@ l2_idh%d)), (cast: (@: void) %s), c.sizeof(c.LmxWalkValue))\n"
4434 | "%sLmxWalkValue: l2_cv%d\n%slmx_walk_value_ref_context(@ l2_cv%d, c.LMX_TYPE_POINTER_BASE + %d, (cast: (@: void) %s), %s)\n"
4456 | "%sLmxWalkValue: l2_cv%d\n%slmx_walk_value_clear(@ l2_cv%d)\n%s@: LmxWalkValue l2_ixc%d lmx_value_address_context(l2_program_arena, (cast: (@: void) %s), @ l2_cv... [+145 символов]"
4458 | "%slmx_walk_value_ref_context(@ l2_cv%d, c.LMX_TYPE_POINTER_BASE + %d, (cast: (@: void) %s), lmx_value_loaded_context(@ l2_cv%d, (cast: (@: void) %s)))\n"
4597 | "%s@: LmxWalkValue %s lmx_value_address_context(l2_program_arena, (cast: (@: void) %s), %s)\n"
5524 | "(cast: (@: Lmx) l2_pv%d)"
5806 | "%sif: l2_tp%d != 0 && lmx_arena_ref_store(l2_program_arena, l2_tp%d, %dU, (cast: (@: void) %s)) != 0\n"
5954 | "%sint: l2_admit_answer%d c.LMX_IMPLEMENTS_YES\n%sif: %s != 0\n%s    int: l2_admit_status%d lmx_implements_admit_receiving(l2_program_arena, (cast: (@: Lmx) %s),... [+33 символов]"
6606,11737,11744 | "%sl2_pst: (cast: (@: Lmx) %s)\n%sif: l2_pst = 0\n"
6616 | "%sl2_pst: (cast: (@: Lmx) (%s))\n%sif: l2_pst = 0\n"
6856 | "%sLmxWalkPlace: %s\n%sc.memset((cast: (@: void) (@ %s)), 0, c.sizeof(c.LmxWalkPlace))\n"
6861 | "%sl2_t%d\\address: (cast: (@: void) l2_pst)\n%sl2_t%d\\type: c.LMX_TYPE_LMX\n%sl2_t%d\\descriptor: 1\n"
6882 | "%sif: (@ (l2_cv%d))\\model != 0\n%s    l2_t%d\\model: lmx_walk_slot_model(l2_program_arena, (cast: (@: Lmx) (@ (l2_cv%d))\\model), %uU)\n%s---\n"
6892 | "%sl2_pst: (cast: (@: Lmx) (%s))\n"
6902 | "%sl2_pst: (cast: (@: Lmx) lmx_pointer_value_promised(l2_program_arena, l2_pxp[0], %s))\n%sif: l2_pst = 0\n"
7020 | "%s%s %s\n%sint: l2_index_neg%d (%s < (cast: (%s) 0))\n%sLmxScalarMagnitude: l2_index_mag%d (cast: (LmxScalarMagnitude) (%s | (cast: (%s) 0)))\n%sif: l2_index_ne... [+88 символов]"
7086 | "%s@: LmxArray l2_index%d_array (cast: (@: LmxArray) l2_pst)\n"
7106 | "%s---\n%sl2_pst: (cast: (@: Lmx) ((@ (l2_index%d_value))\\ref))\n"
7186 | "%sl2_t%d\\address: (cast: (@: void) (%s))\n%sl2_t%d\\storage: l2_t%d\\address\n"
7189 | "%sl2_t%d\\type: %s\n%sl2_t%d\\descriptor: 0\n%sl2_t%d\\context: lmx_pointer_cell_context(l2_program_arena, (cast: (@: void) (l2_t%d\\address)))\n"
7221 | "%sLmxWalkValue: l2_cv%d\n%sif: lmx_walk_value_load(l2_program_arena, (cast: (@: void) (%s)), %s, @ l2_cv%d) != c.LMX_WALK_OK\n%s    lmx_call_note_walk_fail(c.LM... [+64 символов]"
7283 | "%sLmxWalkValue: l2_hv%d\n%slmx_walk_value_ref_context(@ l2_hv%d, c.LMX_TYPE_POINTER_BASE + %d, (cast: (@: void) (%s)), %s)\n"
7461 | "%sLmxWalkValue: l2_aev%d\n%slmx_walk_value_ref(@ l2_aev%d, c.LMX_TYPE_LMX, (cast: (@: void) lmx_struct_new_owned(l2_aph%d, l2_program_arena)))\n"
7721 | "%s@: Lmx l2_t%d (cast: (@: Lmx) lmx_pointer_value_promised(l2_program_arena, l2_pxp[0], %s))\n"
7824 | "%sif: l2_result_context != 0\n%s    c.memcpy((cast: (@: void) l2_result_context), (cast: (@: void) %s), c.sizeof(c.LmxWalkValue))\n%s---\n"
7831 | "%sl2_out_result[0]: ((cast: (%s) lmx_walk_value_storage(%s))[0])\n"
7836 | "%sif: %s\\kind != c.LMX_WALK_VALUE_REFERENCE\n%s    lmx_call_note_walk_fail(c.LMX_WALK_INVALID)\n%s    return: 0\n%s---\n%sl2_out_result[0]: (cast: (%s) %s\\ref... [+3 символов]"
8111 | "%schar: l2_t%d\n%sl2_t%d: (cast: (char) lmx_char_value_known(lmx_call_cell(l2_program_arena, l2_xp[0])))\n"
8120 | " l2_t%d\n%sl2_t%d: (cast: ("
8141,16454 | "%sc.memcpy((cast: (@: void) %s), (cast: (@: void) %s), c.sizeof(c.LmxWalkValue))\n"
8456 | "%sif: (@ (l2_input_values[%d]))\\present <= 0\n%s    @: LmxWalkValue l2_dfi%d (cast: (@: LmxWalkValue) (l2_input_values + %d))\n%s    if: l2_dfi%d\\present < 0\... [+153 символов]"
8465 | "%sLmxWalkValue: l2_dfv%d\n%slmx_walk_value_clear(@ l2_dfv%d)\n%sint: l2_dft%d c.LMX_WALK_OK\n%s@: void l2_dfo%d (cast: (@: void) l2_dfs%d)\n%sint: l2_dfprivate%... [+123 символов]"
8472 | "%sl2_dfo%d: (cast: (@: void) l2_dfs%d)\n%s@: LmxSourceName l2_dfmeta%d lmx_source_places(l2_call_arena, l2_dfo%d)\n%sif: l2_dfmeta%d != 0\n%s    l2_dfprivate%d:... [+38 символов]"
8481 | "%sLmxWalkPlace: l2_dfp%d\n%sc.memset((cast: (@: void) (@ l2_dfp%d)), 0, c.sizeof(c.LmxWalkPlace))\n%s@: void l2_dfc%d l2_dfs%d[0]\n"
8493 | "%sl2_t%d\\storage: l2_t%d\\address\n%sl2_t%d\\descriptor: 0\n%sl2_t%d\\context: lmx_pointer_cell_context(l2_call_arena, (cast: (@: void) (l2_t%d\\address)))\n"
8620 | "%sif: (@ (l2_input_values[%d]))\\kind = c.LMX_WALK_VALUE_FOREIGN && (@ (l2_input_values[%d]))\\scalar_abi != 0\n%s    int: l2_ifs%d lmx_walk_values_arg_read_sca... [+318 символов]"
8660 | "%sc.memcpy((cast: (@: void) (@ l2_cv%d)), (cast: (@: void) (l2_input_values + %d)), c.sizeof(c.LmxWalkValue))\n"
8882 | "%sLmxWalkValue: l2_isv%d\n%sc.memcpy((cast: (@: void) (@ l2_isv%d)), (cast: (@: void) %s), c.sizeof(c.LmxWalkValue))\n"
8902 | "%sif: (@ (l2_input_values[%d]))\\present = 0 && (@ (l2_isv%d))\\kind = c.LMX_WALK_VALUE_FOREIGN\n%s    int: l2_idas%d lmx_walk_value_scalar_storage(l2_call_aren... [+255 символов]"
8906 | "%s    @: LmxWalkValue l2_idc%d (cast: (@: LmxWalkValue) (l2_input_values + %d))\n%s    l2_idc%d\\type: c.LMX_TYPE_FOREIGN\n%s    l2_idc%d\\scalar_abi: (@ (l2_is... [+84 символов]"
8908 | "(cast: (int) (@ (l2_isv%d))\\type)"
9053 | "%s%s (cast: (%s) (@ (l2_ip%d))\\storage)\n"
9055 | "%sLmxWalkValue: l2_cv%d\n%slmx_walk_value_ref(@ l2_cv%d, %s, (cast: (@: void) %s))\n"
9845 | "%sint: l2_dnb%d (cast: (int) ((@ (l2_dv%d))\\number = 0))\n%sLmxWalkValue: l2_dn%d\n%sif: lmx_walk_value_load(0, (cast: (@: void) (@ l2_dnb%d)), c.LMX_TYPE_INT,... [+105 символов]"
10286,11802 | "(cast: (@: void) (@ %s))"
10298,10710,14454 | "%sLmxWalkValue: l2_cv%d\n%sc.memcpy((cast: (@: void) (@ l2_cv%d)), (cast: (@: void) %s), c.sizeof(c.LmxWalkValue))\n"
10372 | "%sl2_t%d\\address: (cast: (@: void) (@ ((cast: (%s) (l2_array_fields%d\\data))[%s])))\n"
10376 | "%sif: %s != 0\n%s    l2_t%d\\address: (cast: (@: void) ((cast: (%s) (l2_array_fields%d\\data)) - %s))\n%selse:\n%s    l2_t%d\\address: (cast: (@: void) ((cast: ... [+47 символов]"
10388 | "%sl2_t%d\\context: lmx_pointer_cell_context(l2_program_arena, (cast: (@: void) (l2_t%d\\address)))\n"
10478 | "%s%s (cast: (%s) ((@ (l2_cv%d))\\ref))\n"
10496 | "%ssize_t: l2_array_number%d\n%sint: l2_array_type%d\n%sif: lmx_walk_value_number(@ l2_cv%d, @ l2_array_number%d, @ l2_array_type%d) != c.LMX_WALK_OK\n%s    lmx_... [+61 символов]"
10538 | "%s%s ((cast: (%s) ((@ (%s))\\address)))[0]\n"
10541 | "%sLmxWalkValue: l2_cv%d\n%slmx_walk_value_ref_context(@ l2_cv%d, %s, (cast: (@: void) %s), lmx_value_loaded_context((cast: (@: LmxWalkValue) ((@ (%s))\\context)... [+27 символов]"
10601 | "%s%s l2_index_target%d (cast: (%s) ((@ (%s))\\address))\n%s\\l2_index_target%d: %s\n"
10606 | "%s@: LmxWalkValue l2_index_context%d (cast: (@: LmxWalkValue) ((@ (%s))\\context))\n%sif: l2_index_context%d != 0\n%s    lmx_value_context_copy(l2_index_context... [+185 символов]"
10612 | "%s@: LmxWalkValue l2_index_context%d (cast: (@: LmxWalkValue) ((@ (%s))\\context))\n%sif: l2_index_context%d != 0\n%s    lmx_value_context_copy(l2_index_context... [+230 символов]"
10616 | "%slmx_value_context_copy((cast: (@: LmxWalkValue) ((@ (%s))\\context)), 0)\n"
10715 | "%sl2_t%d\\referent: lmx_value_address_context(l2_call_arena, (cast: (@: void) %s), "
10808,13864 | "%s%s (cast: (%s) (%s))\n"
11163 | "%sint: l2_occ_answer%d c.LMX_IMPLEMENTS_UNKNOWN\n%sint: l2_occ_status%d lmx_implements_register_map(l2_program_arena, (cast: (@: Lmx) %s), %s, %s, %uU, 0, @ l2_... [+15 символов]"
11764 | "%s@: void l2_arg_ref%d (cast: (@: void) %s)\n%s%s: (cast: (@: void) (@ l2_arg_ref%d))\n"
11769 | "%s%s %s\n%s%s: (cast: (@: void) (@ %s))\n"
11806 | "%s%s %s\n%slmx_walk_value_foreign(%s, (cast: (@: void) (@ %s)))\n"
11811 | "%slmx_walk_value_ref_context(%s, %s, (cast: (@: void) %s), @ l2_cv%d)\n"
11812 | "%slmx_walk_value_ref(%s, %s, (cast: (@: void) %s))\n"
11825 | "%s%s %s\n%sif: lmx_walk_value_load(0, (cast: (@: void) (@ %s)), %s, %s) != c.LMX_WALK_OK\n%s    lmx_call_note_walk_fail(c.LMX_WALK_INVALID)\n"
12016 | "%s[]: @(void) l2_cor%d %d\n%s[]: int l2_cpr%d %d\n%sc.memset((cast: (@: void) l2_cor%d), 0, c.sizeof(l2_cor%d))\n%sc.memset((cast: (@: void) l2_cpr%d), 0, c.siz... [+16 символов]"
12026 | "%smemcpy((cast: (@: void) (%s)), (cast: (@: void) (@ l2_av%d[%d])), c.sizeof(c.LmxWalkValue))\n"
12032 | "%sl2_cor%d[%d]: (cast: (@: void) lmx_graph_ref_cell_in(l2_call_arena, l2_cih%d, lmx_implements_exec_index(l2_call_arena, l2_cih%d, %dU)))\n%s@: LmxSourceName l2... [+139 символов]"
12039 | "%smemcpy((cast: (@: void) (%s)), (cast: (@: void) (@ l2_hv%d[%d])), c.sizeof(c.LmxWalkValue))\n"
12645,16172 | "%sc.memcpy((cast: (@: void) (%s)), (cast: (@: void) (%s)), c.sizeof(c.LmxWalkValue))\n"
12823 | "%sl2_a%d_desc: (cast: (@: LmxArray) l2_a%d_leaf[0])\n"
13055 | "lmx_char_value_known((cast: (@: void) (@ l2_castv%d\\byte)))"
13058 | "lmx_uchar_value_known((cast: (@: void) (@ l2_castv%d\\byte)))"
13063 | "%sif: lmx_type_base(l2_castv%d\\type) = %s\n%s    %s: (cast: (%s) %s)\n%s---\n"
13070 | "%sif: lmx_type_base(l2_castv%d\\type) = c.LMX_TYPE_NONE\n%s    %s (cast: (%s) 0)\n%s    int: l2_castg%d 0\n%s    if: lmx_walk_value_magnitude(l2_castv%d, @ l2_c... [+236 символов]"
13267 | "%sint: l2_nb%d 0\n%sint: l2_ns%d lmx_walk_native_int_bin_apply(l2_no%d, (cast: (int) (@ (l2_lv%d))\\number), l2_nb%d, @ l2_nb%d)\n%sif: l2_ns%d = c.LMX_WALK_THR... [+35 символов]"
13939 | "(cast: (@: void) (@ l2_t%d))"
13955 | "\n%sif: l2_ts%d != 0\n%s    l2_te%d: (cast: (@: Lmx) l2_o%d)\n"
13963 | "%sif: (@ (%s))\\present != 0\n%s    l2_t%d: (cast: (char) lmx_char_value_known(l2_o%d))\n%s---\n"
13965 | "%sif: l2_ts%d = 0 && (@ (%s))\\present != 0\n%s    l2_t%d: (cast: (char) lmx_char_value_known(l2_o%d))\n%s---\n"
15252 | "%s@: void l2_msref%d (cast: (@: void) (%s))\n%sl2_msr%d[%d]: (cast: (@: void) (@ l2_msref%d))\n"
15279 | "%sl2_mstext%d_%d: (cast: (@: LmxArray) l2_mspayload%d_%d)\n%sl2_msr%d[%d]: (cast: (@: void) (@ l2_mstext%d_%d))\n"
15885 | "%sl2_mad_keep[l2_mad_keep_n]: lmx_range_profile(%s, (cast: (@: void) l2_program_qualified_at(%dU)))\n%sif: l2_mad_keep[l2_mad_keep_n] != 0\n%s    l2_mad_keep_n:... [+21 символов]"
15911 | "%s[]: @(Lmx) l2_mad_roots 2\n%s[]: @(Lmx) l2_mad_copies 2\n%sl2_mad_roots[0U]: l2_mad_src\n%sl2_mad_roots[1U]: l2_madc\n%sLmxCopyMap: l2_mad_pending\n%smemset((... [+65 символов]"
16047 | "%sreturn: (cast: (@: void) l2_mad)\n"
16049 | "%sl2_out_result[0]: (cast: (@: void) l2_mad)\n%sreturn: 0\n"
16436 | "%s@: void l2_hcode%d (cast: (@: void) %s)\n%slmx_walk_value_ref(@ l2_hav%d[0], c.LMX_TYPE_LMX, l2_hcode%d)\n%sl2_hr%d[0]: lmx_walk_value_storage(@ l2_hav%d[0])\... [+22 символов]"
16475 | "%s%s: l2_hd%d 0\n%sint: l2_ts%d 0\n%s@: Lmx l2_te%d 0\n%sl2_ts%d: l2_mad_call(l2_program_unit, l2_hr%d, %dU, (cast: (@: void) (@ l2_hd%d)), @ l2_ho%d, l2_call_a... [+85 символов]"
16521 | "%sl2_mad_cell: (cast: (@: void) %s)\n%sif: lmx_arena_ref_store(l2_program_arena, %s, %uU, l2_mad_cell) != 0\n%s    c.abort()\n"
16598 | "%sc.memcpy((cast: (@: void) (@ l2_t7v%d[%d])), (cast: (@: void) %s), c.sizeof(c.LmxWalkValue))\n"
16632 | "%sreturn: (cast: (@: void) l2_t7n%d)\n"
16634 | "%sl2_out_result[0]: (cast: (@: void) l2_t7n%d)\n%sreturn: 0\n"
17507 | "%sc.memcpy((cast: (@: void) (@ l2_cv%d)), (cast: (@: void) %s), c.sizeof(c.LmxWalkValue))\n"
17519 | "%sif: lmx_domain_kind(l2_call_arena, (cast: (@: void) (@ (l2_cv%d))\\ref)) != c.LMX_KIND_STRUCT\n%s    lmx_call_note_walk_fail(c.LMX_WALK_INVALID)\n%s    return... [+12 символов]"
17521 | "%sif: l2_t%d\\ref = 0 || lmx_domain_kind(l2_call_arena, (cast: (@: void) l2_t%d\\ref)) != c.LMX_KIND_STRUCT\n"
17521 | "%sl2_t%d\\ref: lmx_graph_value_in(l2_call_arena, (cast: (@: Lmx) l2_t%d\\ref), 1U)\n"
17541 | "%sif: (@ (l2_cv%d))\\present != 0\n%s    %s: (cast: (%s) (@ (l2_cv%d))\\ref)\n%s---\n"
18150 | "%sl2_mqleaves[%d]: (cast: (@: Lmx) lmx_arena_ref_value(l2_mresult, %dU))\n"
18696 | "%s%s[%s]: lmx_range_profile(l2_program_arena, (cast: (@: void) l2_program_qualified_at(%dU)))\n%sif: %s[%s] != 0\n%s    %s: %s + 1U\n%s---\n"
18859 | "%s@: Lmx l2_nsn%d (cast: (@: Lmx) %s)\n"
18863 | "%s@: Lmx l2_nsd%d (cast: (@: Lmx) %s)\n"
18919 | "%sif: l2_ts%d != 0\n%s    l2_te%d: (cast: (@: Lmx) l2_nso%d)\n"
19001 | "%ssize_t: l2_skey%d (cast: (size_t) (l2_sstatus%d - c.LMX_WALK_THROWN))\n%s@: Lmx %s (cast: (@: Lmx) (@ (l2_svalue%d))\\ref)\n"
19003 | "%ssize_t: l2_so%d 0U\n%sif: lmx_walk_ordinal_from_key(l2_call_arena, l2_call_code, l2_skey%d, @ l2_so%d) != c.LMX_WALK_OK\n%s    lmx_call_note_walk_fail(c.LMX_W... [+211 символов]"
19016 | "%s@: Lmx l2_ens%d (cast: (@: Lmx) %s)\n"
19056 | "%s@: Lmx l2_end%d (cast: (@: Lmx) %s)\n"
19172 | "(cast: (@: void) l2_cp%d)"
19646 | "(cast: (@: void) (l2_layout_tokens + %d))"
19676 | "%sl2_margs: 0\n%sif: lmx_callable_args_value(l2_program_arena, (cast: (@: Lmx) %s), @ l2_margs) != c.LMX_WALK_OK\n"
19687 | "%sl2_mops[%dU]: (cast: (@: Lmx) %s)\n"
19750 | "%sint: l2_mlayout_answer%d c.LMX_IMPLEMENTS_UNKNOWN\n%sint: l2_mlayout_status%d lmx_merge_result_layout(l2_program_arena, l2_mresult, l2_mops, %dU, (cast: (@: v... [+59 символов]"
19934 | "%sif: lmx_char_store_known(l2_pxp[0], (cast: (int) %s)) != 0\n"
20340 | "%sl2_nmsg: (cast: (@: LmxMsg) lmx_thread_mail_take(lmx_thread_current(), c.LMX_POST_INBOX))\n%sl2_ngraph: 0\n%sif: l2_nmsg != 0\n%s    l2_ngraph: l2_nmsg\\graph... [+2 символов]"
20346 | "%sl2_ngraph: (cast: (@: Lmx) lmx_arena_ref_value(l2_ngraph, 1U))\n"
20760 | "%sLmxWalkValue: l2_pwv%d\n%sc.memcpy((cast: (@: void) (@ l2_pwv%d)), (cast: (@: void) %s), c.sizeof(c.LmxWalkValue))\n%sif: (@ (l2_pwv%d))\\present != 0\n"
20833 | "%sl2_t%d\\address: (cast: (@: void) (%s))\n%sl2_t%d\\storage: l2_t%d\\address\n%sl2_t%d\\type: %s\n%sl2_t%d\\descriptor: 0\n%sl2_t%d\\context: %s\n"
20853 | "%sif: lmx_value_cell_store(l2_program_arena, (cast: (@: void) (%s)), %s, (cast: (@: void) (%s)), %s, %s) != 0\n%s    lmx_call_note_walk_fail(c.LMX_WALK_INVALID)... [+9 символов]"
21281 | "(cast: (%s) 0)"
21477,21968 | "%sl2_brw%d[%d]: %dU\n%sl2_brt%d[%d]: %s\n%sl2_brc%d[%d]: (cast: (@: void) %s)\n"
22012 | "%sLmxWalkValue: l2_wv%d\n%slmx_walk_value_ref(@ l2_wv%d, c.LMX_TYPE_LMX, (cast: (@: void) (%s)))\n"
22198 | "%sl2_t%d\\address: (cast: (@: void) %s)\n%sl2_t%d\\storage: l2_t%d\\address\n%sl2_t%d\\type: %s\n%sl2_t%d\\descriptor: 0\n%sl2_t%d\\context: lmx_value_address_c... [+64 символов]"
22250 | "%sl2_t%d\\address: (cast: (@: void) (@ (@ (%s))\\ref))\n%sl2_t%d\\storage: l2_t%d\\address\n%sl2_t%d\\type: %s\n%sl2_t%d\\descriptor: 0\n%sl2_t%d\\context: @ %s... [+101 символов]"

## selfbuild/src/l2src/l2_frontend_useplan.lm2
544 | "%sint: l2_srb%d c.LMX_WALK_OK\n%sif: (%s) != 0 && lmx_domain_kind(l2_program_arena, (cast: (@: void) (%s))) = c.LMX_KIND_STRUCT\n%s    l2_srb%d: lmx_implements_... [+122 символов]"
574 | "%sint: l2_srb%d lmx_walk_slot_store_ref(l2_program_arena, %s, (cast: (@: void) (%s)), %s)\n"
584 | "%sif: lmx_pointer_store_context_in(l2_program_arena, %s_from[0], (cast: (@: void) (%s)), %s) != 0\n%s    c.fprintf(c.stderr, \"lmx: invariant: own field %d stor... [+40 символов]"
596 | "%sif: lmx_range_write_exact_blocked(l2_program_arena, (cast: (@: void) (%s)), 0, 0, 0U) != 0\n%s    lmx_call_note_walk_fail(c.LMX_WALK_INVALID)\n"
597 | "%sif: lmx_range_write_exact_blocked(l2_program_arena, (cast: (@: void) (%s)), 0, l2_program_qualified_roots, %dU) != 0\n%s    lmx_call_note_walk_fail(c.LMX_WALK... [+11 символов]"
608 | "%sif: lmx_range_write_exact_blocked(l2_program_arena, (cast: (@: void) (%s)), 0, 0, 0U) != 0\n"
612 | "%sif: lmx_range_write_exact_blocked(l2_program_arena, (cast: (@: void) (%s)), 0, l2_program_qualified_roots, %dU) != 0\n"
1399 | "%s@: void l2_model_value%d (cast: (@: void) (%s))\n%sLmxWalkValue: l2_cv%d\n%sint: l2_model_status%d lmx_walk_value_cell(l2_program_arena, l2_model_value%d, @ l... [+9 символов]"
1401 | "%sif: l2_model_status%d != c.LMX_WALK_OK\n%s    lmx_call_note_walk_fail(l2_model_status%d)\n%s    return: 0\n%s---\n%s@: Lmx %s (cast: (@: Lmx) (@ (l2_cv%d))\\r... [+5 символов]"
1454 | "%sl2_t%d\\held: (cast: (@: void) l2_pl%d)\n"
2383 | "%sif: lmx_walk_store_size(l2_program_arena, %s, %zuU, (cast: (size_t) %d)) != c.LMX_WALK_OK\n%s    %s\n"
2431 | "%sif: lmx_walk_store_charptr(l2_program_arena, %s, %zuU, l2_layout_tokens + %d) != c.LMX_WALK_OK || lmx_walk_store_size(l2_program_arena, %s, %zuU, %dU) != c.LM... [+103 символов]"
2462 | "%sif: lmx_walk_store_size(l2_program_arena, %s, %dU, (cast: (size_t) %d)) != c.LMX_WALK_OK\n%s    %s\n"
4704 | "%sint: l2_admission_status%d lmx_implements_admit_receiving_frame(l2_program_arena, (cast: (@: Lmx) %s), %s, %s, @ l2_admission%d)\n%sif: l2_admission_status%d ... [+86 символов]"
4711 | "%slmx_walk_value_ref_context(@ l2_received%d, c.LMX_TYPE_LMX, (cast: (@: void) %s), @ l2_cv%d)\n"
4713 | "%slmx_walk_value_ref(@ l2_received%d, c.LMX_TYPE_LMX, (cast: (@: void) %s))\n"
4771 | "%ssize_t: %s (cast: (size_t) -1)\n%sint: l2_dslot_answer%d c.LMX_IMPLEMENTS_UNKNOWN\n%sint: l2_dslot_status%d lmx_implements_reach(l2_program_arena, l2_pst, %s,... [+34 символов]"
4806 | "        l2_d105m%d[%d]: (cast: (size_t) -1)\n"

## dev/pointer_forms/sonnet/src/l2src/l2_frontend_values.lm2
673 | "%smemcpy((cast: (@: void) (@ l2_scontext%d)), (cast: (const: @: void) (%s)), c.sizeof(c.LmxWalkValue))\n"
1283 | "%sif: lmx_source_place_private_set(l2_program_arena, (cast: (@: void) %s), 1) != 0\n"
3104 | "%sif: lmx_arena_ref_store(l2_program_arena, %s, 0U, (cast: (@: void) %s)) != 0 || lmx_arena_ref_store(l2_program_arena, %s, 1U, (cast: (@: void) %s)) != 0 || lm... [+229 символов]"
3222 | "    @: LmxThread t lmx_thread_current()\n    @: LmxArena a (cast: (@: LmxArena) calloc(1U, c.sizeof(c.LmxArena)))\n    @: LmxMsg m 0\n    @: Lmx g 0\n    @: Lmx... [+155 символов]"
3224 | "    if: nargs != %dU || (nargs != 0U && refs = 0)\n        l2_send_fail()\n    m: (cast: (@: LmxMsg) lmx_arena_take(a, c.sizeof(c.LmxMsg), c.LMX_DOMAIN_KIND_MSG... [+242 символов]"
3230 | "    if: refs[%d] = 0\n        l2_send_fail()\n    source_text: (cast: (@: LmxArray) lmx_pointer_value_known(refs[%d]))\n    if: source_text = 0 || lmx_domain_ki... [+664 символов]"
3240 | "    cell: lmx_pointer_new_owned(c.LMX_TYPE_MSG_REF, a)\n    if: cell = 0 || lmx_pointer_store_known(cell, (cast: (@: void) lmx_thread_message(t))) != 0 || lmx_a... [+200 символов]"
3247 | "    if: lmx_service_post(lmx_child_service(t), (cast: (@: void) lmx_thread_parent(t)), m, a) != c.LMX_SERVICE_OK\n        l2_send_fail()\n    return: 0\n"
3259 | "%sif: lmx_source_name_set(l2_program_arena, (cast: (@: void) %s), "
3272 | "        if: lmx_source_name_set(l2_program_arena, (cast: (@: void) lmx_arena_ref_cell(l2_entry_leaf, %uU)), "
3396 | "    l2_mad_cell: lmx_pointer_value_known(refs[%uU])\n    if: lmx_arena_ref_store((cast: (@: LmxArena) owner), l2_madc, %uU, l2_mad_cell) != 0\n        c.abort()... [+2 символов]"
3985 | "\nfn: l2_ids_load () int\n    @: size_t l2_ids_table 0\n    if: lmx_ids_unit_loaded((@ l2_ids)) != 0\n        return: 0\n    l2_ids_table: (cast: (@: size_t) c.... [+79 символов]"
4046 | ", (cast: (size_t) -1), %d) != c.LMX_WALK_OK\n            return: 1\n"
4061 | ", (cast: (size_t) -1), %d"
4126 | "%sc.memset((cast: (@: void) %s), 0, %dU * c.sizeof(c.LmxWalkValue))\n"
4134 | "%sLmxExecutionRoots: l2_gr_%s\n%slmx_execution_roots_push(%s, @ l2_gr_%s, (cast: (@: void) "
4152 | "%sLmxExecutionRoots: l2_gh_%s\n%slmx_execution_roots_push(%s, @ l2_gh_%s, 0, 0U, 0, 0U, (cast: (@: void) %s), 0)\n"
4175 | "%s@: LmxActivation l2_binding_act%d (cast: (@: LmxActivation) l2_call_arena\\activation)\n%ssize_t: l2_binding_count%d 0U\n%sif: l2_binding_act%d != 0\n%s    l2... [+50 символов]"
4229 | "%sLmxExecutionRoots: l2_gp_%s\n%slmx_execution_roots_push(l2_call_arena, @ l2_gp_%s, 0, 0U, 0, 0U, 0, (cast: (@: void) (@ %s)))\n"

## dev/pointer_forms/sonnet/src/l2src/l2_frontend_views.lm2
672 | "(cast: (@: void) (l2_layout_tokens + %d))"

## dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_graph.lm2
989 | "(cast: ("

## dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2
65 | "        @: LmxArray l2_arr%zu 0\n        if: lmx_array_new_declared(arena, 0, (cast: (@: Lmx) l2_gv%zu), 0, @ l2_arr%zu) != 0\n            return: 1\n        --... [+50 символов]"
71 | "        if: lmx_graph_mark_separator(l2_g, (cast: (@: Lmx) %s), %zuU) != 0\n            return: 1\n"
93 | "        c.free((cast: (@: void) l2_elitp%zu\\text))\n"
144 | "        l2_gv%zu: lmx_types_uninit_composed(arena, (cast: (@: Lmx) l2_gv%zu))\n"
155 | "        @: LmxArray l2_arr%zu 0\n        if: lmx_array_new_typed(arena, 0, (cast: (@: Lmx) l2_gv%zu), %zuU, 0, @ l2_arr%zu) != 0\n            return: 1\n       ... [+53 символов]"
167,191 | "        l2_arr%zu\\parent: (cast: (@: Lmx) l2_gv%zu)\n"
177 | "        @: LmxArray l2_arr%zu lmx_array_new_int_with_reference(arena, 0, (cast: (@: Lmx) l2_gv%zu), %zuU)\n        if: l2_arr%zu = 0\n            return: 1\n   ... [+57 символов]"
180 | "        @: VoidArray l2_payload%zu @ l2_arr%zu\\array\n        @: int l2_data%zu (cast: (@: int) l2_payload%zu\\data)\n"
234 | "        @: LmxScalarLiteral l2_litp%zu @ l2_lit%zu\n        c.free((cast: (@: void) l2_litp%zu\\text))\n"
270 | "        l2_gv%zu: (cast: (@: void) lmx_node_new_role_profiled(arena, 0, LMX_POOL_ROLE_FN))\n        if: l2_gv%zu = 0 || lmx_arena_refs_open_owned(arena, (cast: ... [+55 символов]"
277 | "        l2_gv%zu: (cast: (@: void) lmx_graph_record(l2_g, (cast: (@: Lmx) l2_gv%zu), 0, %zuU))\n"
279 | "        l2_gv%zu: (cast: (@: void) lmx_graph_lmx(l2_g, 0, %zuU))\n"
297 | "        if: lmx_graph_put_in(l2_g, (cast: (@: Lmx) l2_gv%zu), %zuU, l2_gv%zu) != 0\n            return: 1\n"
326 | "        if: lmx_graph_leaf_write(l2_g, (cast: (@: Lmx) l2_gv%zu), 0, @ l2_gv%zu) != 0\n            return: 1\n"
330 | "        l2_gv%zu: lmx_arena_take_leaf(arena, (cast: (@: Lmx) l2_gv%zu))\n        if: l2_gv%zu = 0\n            return: 1\n"
332 | "        if: lmx_graph_pointer_new(l2_g, (cast: (@: Lmx) l2_gv%zu), 0, @ l2_gv%zu) != 0\n            return: 1\n"
383 | "        l2_gv%zu: (cast: (@: void) lmx_types_pointer_of(arena, 0, %zuU))\n"
385 | "        l2_gv%zu: (cast: (@: void) lmx_types_pointer_of(arena, (cast: (@: Lmx) l2_gv%zu), %zuU))\n"
395 | "        l2_axes%zu[%zu]: (cast: (size_t) -1)\n"
402 | "        l2_gv%zu: (cast: (@: void) lmx_types_array_of(arena, 0, l2_axes%zu, %zuU))\n"
404 | "        l2_gv%zu: (cast: (@: void) lmx_types_array_of(arena, (cast: (@: Lmx) l2_gv%zu), l2_axes%zu, %zuU))\n"
411 | "        l2_gv%zu: (cast: (@: void) lmx_types_model_description(arena, (cast: (@: Lmx) l2_gv%zu)))\n"
417,457 | "        l2_gv%zu: (cast: (@: void) lmx_types_uninit_description(arena, (cast: (@: Lmx) l2_gv%zu)))\n"
420 | "        l2_gv%zu: (cast: (@: void) lmx_types_link(arena))\n"
423 | "        l2_gv%zu: (cast: (@: void) lmx_types_computed_type(arena))\n"
426 | "        l2_gv%zu: (cast: (@: void) lmx_types_square(arena))\n"
432 | "        l2_gv%zu: (cast: (@: void) lmx_types_declaration(arena, (cast: (@: Lmx) l2_gv%zu)))\n"
445 | "        l2_gv%zu: (cast: (@: void) lmx_types_row_description(arena, %zuU))\n"
448 | "        l2_gv%zu: (cast: (@: void) lmx_types_c_description(arena, "
507 | "        l2_method: (cast: (@: Lmx) l2_gv%zu)\n"
511 | "        l2_method\\parent: (cast: (@: Lmx) l2_gv%zu)\n"
540 | "(cast: (@: Lmx) lmx_graph_get_in(l2_g, "
549 | "lmx_graph_name_of(l2_g, (cast: (@: void) "
595 | "        @: Lmx l2_call%d (cast: (@: Lmx) l2_v%d)\n"
599 | "        []: size_t l2_binding%d %zuU\n        if: lmx_graph_bind_call_variant(l2_g, lmx_call_code, l2_call%d, (cast: (@: Lmx) "
606 | "        []: LmxWalkValue l2_av%d %zuU\n        c.memset((cast: (@: void) l2_av%d), 0, sizeof(l2_av%d))\n        @: LmxExecutionRoots l2_arm%d lmx_execution_root... [+96 символов]"
607 | "        lmx_execution_roots_push(lmx_call_arena, @ l2_ar%d, (cast: (@: void) @ l2_cv%d), 1U, 0, 0U, (cast: (@: void) l2_call%d), 0)\n        lmx_execution_roots... [+80 символов]"
609 | "            l2_abi_owner%d: lmx_range_home(lmx_call_arena, (cast: (@: void) l2_call%d))\n"
610 | "            lmx_execution_roots_push(l2_abi_owner%d, @ l2_abi_roots%d, 0, 0U, 0, 0U, (cast: (@: void) l2_abi%d), 0)\n        ---\n"
634 | "        c.memcpy((cast: (@: void) (@ l2_av%d[%zuU])), (cast: (const: @: void) (@ l2_cv%d)), c.sizeof(LmxWalkValue))\n"
861 | "        if: lmx_graph_reference_index(l2_g, (cast: (@: Lmx) lmx_graph_target(l2_g, l2_v%d)), l2_index_mag%d, l2_index_neg%d, @ l2_v%d) != 0\n            %s\n"
1105 | "        int: l2_t%d (cast: (int) (l2_v%d = l2_v%d))\n"
1166 | "        @: void l2_v%d lmx_graph_get_in(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d)\n        if: l2_v%d = 0\n            %s\n"
1467 | "        if: lm_graph_literal%zu(lmx_call_arena, (cast: (@: Lmx) lmx_graph_get_in(l2_g, (cast: (@: Lmx) lmx_graph_get_in(l2_g, (cast: (@: Lmx) lmx_graph_get_in(l... [+62 символов]"
1470 | "        if: lmx_graph_eval_explicit_call(l2_g, lmx_call_code, (cast: (@: Lmx) "
1562,1567 | "(cast: (@: Lmx) l2_v%d), "
1576 | ", (cast: (@: Lmx) l2_v%d), @ l2_cv%d) != 0\n            %s\n"
2200 | "        if: lmx_graph_store_path_scalar(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d, l2_v%d) != 0\n            %s\n"
2218 | "        if: lmx_graph_path_reference_store(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d, %d, l2_v%d) != 0\n            %s\n"
2221 | "        if: lmx_graph_store_path_reference(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d, l2_v%d) != 0\n            %s\n"
2234 | "        if: lmx_graph_path_int_store(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d, l2_t%d) != 0\n            %s\n"
2237 | "        if: lmx_graph_store_path_int(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d, l2_t%d) != 0\n            %s\n"
2303 | "        if: lmx_graph_reference_index_store(l2_g, (cast: (@: Lmx) lmx_graph_target(l2_g, l2_v%d)), l2_index_mag%d, l2_index_neg%d, l2_v%d) != 0\n            %s\... [+1 символов]"
2340 | "        l2_k%d: lmx_graph_own_kind(l2_g, lmx_graph_get_in(l2_g, (cast: (@: Lmx) l2_v%d), l2_s%d))\n"
2864 | "        if: lmx_native_install(arena, %s, (cast: (LmxPrimitiveEntry) %s"
2916 | ", (cast: (@: Lmx) l2_gv%zu), l2_gv%zu) != 0\n            return: 1\n"
2990 | "        l2_status: lmx_graph_work_open_compiled(l2_g, lmx_call_code, (cast: (@: Lmx) owner), "
2994 | "        l2_status: lmx_graph_work_open_data(l2_g, lmx_call_code, (cast: (@: Lmx) owner), @ l2_frame)\n"
3083 | "        if: l2_st = 0\n            l2_st: lmx_graph_application_head(l2_g, l2_es, lmx_graph_intern(\"%.*s\", %zuU), 0, @ l2_ev, 0)\n            l2_ex: (cast: (@... [+15 символов]"
3100 | " is not found or is not a Structure body\\n\", c.stderr)\n        if: l2_st = 0\n            l2_st: lmx_graph_call_data(l2_g, (cast: (@: Lmx) l2_ep), (cast: (@:... [+127 символов]"
3273 | "external:\n    fn: lm_graph_check_parent (@: Lmx reserved_node) int\n        if: lmx_root_host_entry(reserved_node) != 0\n            return: 1\n        @: LmxT... [+1366 символов]"
3277 | "        @: void l2_gv1 (cast: (@: void) l2_program_unit)\n"
3301,3319 | "        lmx_call_code: (cast: (@: Lmx) l2_gv%zu)\n"
3336 | "external:\n    fn: main (int: argc; @@: char argv) int\n        LmxRoot: l2_program_root\n        return: lmx_root_launch_tapped(@ l2_program_root, argc, argv, ... [+160 символов]"
3338 | "external:\n    fn: main (int: argc; @@: char argv) int\n        LmxRoot: l2_program_root\n        return: lmx_root_launch(@ l2_program_root, argc, argv, l2_prog... [+130 символов]"
3456 | ", (cast: (@: Lmx) "
3503 | "        if: lmx_graph_eval_record(l2_g, lmx_call_code, (cast: (@: void) "
3578 | "        LmxWalkValue: l2_cv%d\n        lmx_walk_value_clear(@ l2_cv%d)\n        if: lmx_graph_eval_structural(l2_g, lmx_call_code, (cast: (@: Lmx) l2_v%d), 0, 0... [+43 символов]"
3582 | "        LmxWalkValue: l2_cv%d\n        lmx_walk_value_clear(@ l2_cv%d)\n        if: lmx_graph_eval_structural(l2_g, lmx_call_code, (cast: (@: Lmx) l2_v%d), (cas... [+12 символов]"

Строители (сборка текста формы в буфер; 52 сайта):

## dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2
8733 | "lmx_range_profile(l2_program_arena, (cast: (@: void) l2_entry_slot))"
8779 | "lmx_range_profile(l2_program_arena, (cast: (@: void) l2_fkid))"
12173 | ", (cast: (char) lmx_char_value_known(%s))"
12923 | "(cast: (@: void) (@ l2_tv))"
15938 | "(cast: (@: LmxArena) owner)"

## dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2
938 | "(cast: (double) value)"

## dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2
2225 | "(cast: (@: void) ((@ ("
2358 | "((cast: (@@: void) ("
2580 | "(cast: (char) lmx_char_value_known(lmx_call_cell(l2_program_arena, "
2590,2593,2636,2678,2688,4348,8644,9452,10462,10773,14440,17118,17180,17253,17348,22252 | "(cast: ("
2625 | "(cast: (@: int) "
2627 | "(cast: (@: char) "
2629 | "(cast: (@: size_t) "
2631 | "(cast: (@: unsigned) "
2633 | "(cast: (@: ulong) "
4353,8646,9456,10306,10468,17121 | "((cast: ("
5927,17626 | "(cast: (@: Lmx) lmx_arena_ref_value((cast: (@: Lmx) "
10180 | "(cast: (char) ((cast: (int) ("
14070 | "c.sizeof(\\ (cast: ("
17287,17359 | "(\\ (cast: ("
18735,18793,19073,22270 | "(cast: (@: Lmx) "
18739,18796,19077 | "(cast: (@: Lmx) lmx_walk_graph_value_ref(l2_program_arena, lmx_graph_value_in(l2_program_arena, "
20011 | "(cast: (char) lmx_char_value_known(lmx_call_cell(l2_program_arena, l2_pxp[0])))"

## selfbuild/src/l2src/l2_frontend_useplan.lm2
4937 | "(cast: (@: Lmx) "

## dev/pointer_forms/sonnet/src/l2src/l2_frontend_values.lm2
3383 | "(cast: (char) lmx_char_value_known("

l1src/port_parser.py (писатель в инструменте порта L1):
101 | lambda m: f"(cast: (@@: {m.group(1)})" if m.group(1) in PTR else m.group(0),
106 | lambda m: f"(cast: (@: {m.group(1)})" if m.group(1) in PTR else m.group(0),

Отрицательные результаты по указанным в задаче местам (писателей формы нет; все вхождения литерала - программный текст, ни одного в строковом литерале):
- печать чистого графа dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2 - 1880 вхождений, 0 в литералах
- toLmx-подобная печать dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2 (раздел с :5028) - 775 вхождений, 0 в литералах; dev/pointer_forms/haiku/s5/src/l2src/lmx_walk_values.lm2 - 1718, 0 в литералах
- L1-backend selfbuild/src/l2src/l1_backend_emit.lm2 - 2740, l1_backend_state_helpers.lm2 - 603, l1_backend_text.lm2 - 475, l1_backend_platform_win.lm2 - 8, l1_backend_platform_posix.lm2 - 5; везде 0 в литералах
- генератор заголовков dev/pointer_forms/sonnet/s5/tools/build.lm2 - 74 вхождения, форматов с литералом нет; 4 литерала - поисковые ключи c.strstr/c.strlen/присваивания (читатели, не писатели): :400 key := "(cast: (@: void) l2_entry_leaf), "; :423 и :435 c.strstr(..., "lmx_source_name_set(l2_program_arena, (cast: (@: void) l2_nsp["); :425 c.strlen("lmx_source_name_set(l2_program_arena, (cast: (@: void) l2_nsp[")

Исключено как артефакты разбора кавычек (реальных литералов с формой в этих файлах нет): dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2, selfbuild/tools/docs_pairs.lm2. Диагностические строки (lm_p0_set_diagnostic, c.lm_compiler_error) с формой в программном тексте писателями не считались.

A4 счёт

Число - вхождения литерала "(cast: (" в файл (все роли: программный текст, форматы, строители). Просмотрено: 107 активных копий src/l2src+tools, 16 файлов l1src, 205 файлов selfbuild/tests/dyn, плюс 8 путей без активной копии (их копии selfbuild). Таблица: файл | число (только файлы с числом > 0):

dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2 | 7112 | V1=5956 V2=700
dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2 | 7020 | V1=5343 V2=1247
dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2 | 6476 | V1=4931 V2=1322
selfbuild/src/l2src/l1_backend_emit.lm2 | 2740 | V1=2491 V2=49
dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2 | 1880 | V1=149 V2=1691
dev/pointer_forms/haiku/s5/src/l2src/lmx_walk_values.lm2 | 1718 | V1=170 V2=1529
dev/pointer_forms/sonnet/src/l2src/l2_frontend_resolve.lm2 | 1651 | V1=1406 V2=157
selfbuild/src/l2src/l2_frontend_useplan.lm2 | 1616 | V1=1405 V2=135
dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2 | 1342 | V1=921 V2=317
dev/pointer_forms/sonnet/src/l2src/l2_frontend_values.lm2 | 1226 | V1=877 V2=271
selfbuild/src/l2src/l2_frontend_context.lm2 | 1007 | V1=843 V2=133
dev/pointer_forms/sonnet/s5/src/l2src/lmx_implements.lm2 | 859 | V1=236 V2=620
dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2 | 775 | V1=85 V2=643
selfbuild/src/l2src/l2_frontend_coords.lm2 | 773 | V1=713 V2=24
dev/pointer_forms/sonnet/src/l2src/l2_frontend_types.lm2 | 732 | V1=537 V2=168
selfbuild/src/l2src/l2_driver.lm2 | 714 | V1=288 V2=259
selfbuild/src/l2src/l1_backend_state_helpers.lm2 | 603 | V1=462 V2=130
dev/pointer_forms/helper/s5/src/l2src/lmx_graph_copy_owned.lm2 | 585 | V1=104 V2=466
selfbuild/src/l2src/l1_backend_text.lm2 | 475 | V1=357 V2=96
dev/pointer_forms/sonnet/src/l2src/l2_frontend_views.lm2 | 469 | V1=406 V2=46
dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2 | 457 | V1=83 V2=364
dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2 | 412 | V1=13 V2=387
selfbuild/src/l2src/l2_frontend_intern.lm2 | 381 | V1=228 V2=145
dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2 | 338 | V1=65 V2=264
dev/pointer_forms/sonnet/s5/src/l2src/lmx_types.lm2 | 256 | V1=12 V2=238
selfbuild/tests/dyn/exact_scalar_storage.lm2 | 217 | V1=49 V2=163
dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2 | 199 | V1=36 V2=148
dev/pointer_forms/sonnet/s5/src/l2src/convert_impl.lm2 | 187 | V1=9 V2=163
dev/pointer_forms/sonnet/src/l2src/lmx_reparent.lm2 | 170 | V1=29 V2=140
selfbuild/tests/dyn/graph_fn_data_typed.lm2 | 160 | V1=7 V2=152
selfbuild/src/l2src/lmx_root.lm2 | 158 | V1=25 V2=131
selfbuild/src/l2src/l2_frontend_alloc.lm2 | 155 | V1=109 V2=43
dev/pointer_forms/sonnet/s5/src/l2src/lmx_arena.lm2 | 154 | V1=1 V2=148
selfbuild/src/l2src/lmx_merge_owned.lm2 | 149 | V1=24 V2=125
dev/pointer_forms/sonnet/s5/src/l2src/lmx_gc_graph.lm2 | 144 | V1=5 V2=136
selfbuild/tests/dyn/graph_scalar_working.lm2 | 134 | V1=36 V2=98
selfbuild/tests/dyn/graph_call_values.lm2 | 126 | V1=21 V2=105
dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_graph.lm2 | 122 | V1=2 V2=119
selfbuild/tests/dyn/graph_mutation.lm2 | 118 | V1=12 V2=71
selfbuild/src/l2src/lmx_post.lm2 | 91 | V1=9 V2=77
selfbuild/tests/dyn/execution_gc_roots.lm2 | 90 | V1=3 V2=86
selfbuild/tests/dyn/native_descriptor_storage.lm2 | 89 | V1=16 V2=70
selfbuild/tests/dyn/index_integer_value.lm2 | 87 | V1=19 V2=68
selfbuild/tools/suite.lm2 | 84 | V1=21 V2=59
dev/pointer_forms/sonnet/s5/src/l2src/lmx_call.lm2 | 83 | V1=5 V2=77
selfbuild/tools/os_windows_paths.lm2 | 81 | V1=4 V2=77
dev/pointer_forms/sonnet/s5/src/l2src/lmx_value_owned.lm2 | 80 | V1=2 V2=74
selfbuild/src/l2src/l2_graph_retype.lm2 | 80 | V1=8 V2=69
dev/pointer_forms/sonnet/s5/src/l2src/lmx_pool.lm2 | 78 | V1=4 V2=68
selfbuild/tools/docs_unicode.lm2 | 78 | V1=76 V2=2
dev/pointer_forms/sonnet/s5/tools/build.lm2 | 74 | V1=4 V2=53
selfbuild/tools/replay.lm2 | 74 | V1=16 V2=58
selfbuild/tools/lmxtool_methods.lm2 | 72 | V1=8 V2=64
selfbuild/tools/docs_json.lm2 | 71 | V1=9 V2=58
selfbuild/src/l2src/l2_consumer_uses.lm2 | 70 | V1=0 V2=70
dev/pointer_forms/sonnet/s5/src/l2src/lmx_arena_refs.lm2 | 67 | V1=1 V2=65
selfbuild/src/l2src/lmx_thread.lm2 | 64 | V1=7 V2=57
selfbuild/tools/migrate.lm2 | 57 | V1=2 V2=54
selfbuild/src/l2src/lmx_source_names.lm2 | 47 | V1=5 V2=42
dev/leaf_writer/opus/l1/tree1c/src/l2src/lmx_range.lm2 | 39 | V1=0 V2=38
selfbuild/src/l2src/lmx_list_owned.lm2 | 39 | V1=0 V2=39
l1src/parser.lm1 | 37 | V1=1 V2=36
selfbuild/src/l2src/lmx_service.lm2 | 34 | V1=2 V2=32
selfbuild/tests/dyn/common_numeric_value.lm2 | 32 | V1=12 V2=20
selfbuild/src/l2src/lmx_ids.lm2 | 30 | V1=8 V2=20
selfbuild/src/l2src/lmx_scratch.lm2 | 29 | V1=0 V2=26
selfbuild/tools/docs_equal.lm2 | 29 | V1=3 V2=23
selfbuild/tests/dyn/graph_structure_result.lm2 | 28 | V1=1 V2=27
selfbuild/src/l2src/lmx_manager_running.lm2 | 27 | V1=0 V2=27
selfbuild/src/l2src/p0_own.lm2 | 27 | V1=3 V2=24
selfbuild/tests/dyn/declared_source_interface.lm2 | 26 | V1=2 V2=24
dev/pointer_forms/sonnet/s5/src/l2src/lmx_array_owned.lm2 | 24 | V1=0 V2=24
selfbuild/tests/dyn/graph_place_spec.lm2 | 23 | V1=0 V2=23
selfbuild/src/l2src/lmx_manager_running_lane.lm2 | 22 | V1=1 V2=20
selfbuild/tests/dyn/frame_description_gc.lm2 | 22 | V1=1 V2=20
selfbuild/tests/dyn/graph_call_explicit_roots.lm2 | 22 | V1=1 V2=21
selfbuild/src/l2src/lmx_child.lm2 | 20 | V1=0 V2=20
selfbuild/tools/docs_check_grammar.lm2 | 20 | V1=2 V2=16
selfbuild/tools/docs_pairs.lm2 | 20 | V1=0 V2=20
selfbuild/tools/os_paths.lm2 | 19 | V1=1 V2=18
selfbuild/src/l2src/l2_receiving_source.lm2 | 18 | V1=3 V2=15
selfbuild/tools/docs_text.lm2 | 18 | V1=1 V2=17
selfbuild/tools/docs_check_eol.lm2 | 16 | V1=2 V2=13
selfbuild/tests/dyn/graph_context_ownership.lm2 | 15 | V1=9 V2=6
selfbuild/tools/docs_check_links.lm2 | 15 | V1=0 V2=15
selfbuild/tools/os_filesystem.lm2 | 15 | V1=1 V2=14
selfbuild/src/l2src/l2_copy_uses.lm2 | 14 | V1=0 V2=14
selfbuild/tests/dyn/arena_hot_subsequence.lm2 | 14 | V1=0 V2=14
selfbuild/tests/dyn/graph_place_owner.lm2 | 14 | V1=1 V2=13
selfbuild/tools/winargs.lm2 | 14 | V1=0 V2=14
selfbuild/tests/dyn/graph_call_frames.lm2 | 13 | V1=1 V2=12
l1src/l1trans.lm1 | 12 | V1=0 V2=12
selfbuild/src/l2src/lmx_manager.lm2 | 12 | V1=0 V2=12
selfbuild/tools/docs_body.lm2 | 12 | V1=2 V2=10
selfbuild/tests/dyn/graph_merge_receivers.lm2 | 11 | V1=1 V2=10
selfbuild/tools/docs_check_parser.lm2 | 11 | V1=0 V2=10
selfbuild/src/l2src/lmx_chars.lm2 | 10 | V1=1 V2=9
selfbuild/tests/dyn/graph_private_binding.lm2 | 10 | V1=1 V2=9
selfbuild/tests/dyn/types_ref_prefix.lm2 | 10 | V1=1 V2=9
selfbuild/tools/docs_grammar.lm2 | 10 | V1=0 V2=10
selfbuild/tools/lmxchild.lm2 | 10 | V1=0 V2=10
selfbuild/tools/sha256.lm2 | 10 | V1=4 V2=3
selfbuild/tests/dyn/graph_name_lifetime.lm2 | 9 | V1=3 V2=6
selfbuild/tests/dyn/public_scalar_resolver.lm2 | 9 | V1=2 V2=7
selfbuild/tools/docs_matcher.lm2 | 9 | V1=1 V2=8
selfbuild/tools/docs_semantics.lm2 | 9 | V1=0 V2=9
selfbuild/tools/text.lm2 | 9 | V1=2 V2=7
selfbuild/src/l2src/l1_backend_platform_win.lm2 | 8 | V1=0 V2=8
selfbuild/src/l2src/lmx_gc.lm2 | 8 | V1=0 V2=8
selfbuild/tests/dyn/graph_input_pass.lm2 | 8 | V1=3 V2=5
selfbuild/tools/os_file_open.lm2 | 8 | V1=0 V2=8
selfbuild/tools/unicode_lower.lm2 | 8 | V1=1 V2=7
selfbuild/tests/dyn/free_c_abi.lm2 | 7 | V1=2 V2=5
selfbuild/tests/dyn/head_index_typed.lm2 | 7 | V1=0 V2=7
selfbuild/tools/docs_render.lm2 | 7 | V1=0 V2=7
selfbuild/src/l2src/lmx_settle.lm2 | 6 | V1=0 V2=6
selfbuild/tests/dyn/code_write_words.lm2 | 6 | V1=0 V2=6
selfbuild/tests/dyn/numeric_unavailable_norow.lm2 | 6 | V1=0 V2=6
dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2 | 5 | V1=0 V2=3
selfbuild/src/l2src/l1_backend_platform_posix.lm2 | 5 | V1=1 V2=4
selfbuild/tests/dyn/bound_order_axby.lm2 | 5 | V1=0 V2=5
selfbuild/tests/dyn/bound_typed_reception.lm2 | 5 | V1=1 V2=4
selfbuild/tests/dyn/graph_copy_names.lm2 | 5 | V1=1 V2=4
selfbuild/tests/dyn/head_index_old.lm2 | 5 | V1=0 V2=5
selfbuild/tests/dyn/types_arena_drop.lm2 | 5 | V1=0 V2=5
dev/pointer_forms/sonnet/s5/src/l2src/lmx_checks.lm2 | 4 | V1=0 V2=4
selfbuild/src/l2src/lmx_clock.lm2 | 4 | V1=0 V2=4
selfbuild/src/l2src/p0_text.lm2 | 4 | V1=0 V2=3
selfbuild/tests/dyn/graph_typed_terminal.lm2 | 4 | V1=1 V2=3
selfbuild/tests/dyn/types_attach.lm2 | 4 | V1=0 V2=4
selfbuild/tests/dyn/types_compositions.lm2 | 4 | V1=0 V2=4
selfbuild/tests/dyn/types_rollback.lm2 | 4 | V1=0 V2=4
selfbuild/tools/docs_check_fences.lm2 | 4 | V1=0 V2=4
selfbuild/src/l2src/lmx_array_ref_owned.lm2 | 3 | V1=0 V2=3
selfbuild/src/l2src/lmx_chars_owned.lm2 | 3 | V1=1 V2=2
selfbuild/tools/docs_check.lm2 | 3 | V1=3 V2=0
selfbuild/tools/l2trans.lm2 | 3 | V1=0 V2=3
selfbuild/tools/os_native_path.lm2 | 3 | V1=0 V2=3
l1src/port_parser.py | 2 | V1=0 V2=0
selfbuild/src/l2src/l2_libc.lm2 | 2 | V1=0 V2=2
selfbuild/src/l2src/lmx_turn.lm2 | 2 | V1=0 V2=2
selfbuild/tests/dyn/formal_defaults.lm2 | 2 | V1=0 V2=2
selfbuild/tests/dyn/free_c_pointer.lm2 | 2 | V1=1 V2=1
selfbuild/tests/dyn/free_value_consumers.lm2 | 2 | V1=0 V2=2
selfbuild/tests/dyn/named_actuals_selected.lm2 | 2 | V1=0 V2=2
selfbuild/tests/dyn/types_arena_release.lm2 | 2 | V1=0 V2=2
selfbuild/tools/docs_check_opening.lm2 | 2 | V1=0 V2=2
selfbuild/tools/graph_trans.lm2 | 2 | V1=0 V2=2
selfbuild/tools/lmxtool.lm2 | 2 | V1=0 V2=2
selfbuild/src/l2src/l2_machine_types.lm2 | 1 | V1=0 V2=1
selfbuild/src/l2src/lmx_orphan.lm2 | 1 | V1=0 V2=1
selfbuild/src/l2src/lmx_process_deadline.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/address_of_local.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/code_write_walked.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/formal_default_type_refused.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/free_field_places.lm2 | 1 | V1=1 V2=0
selfbuild/tests/dyn/free_held_receive.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/free_slot_rebind.lm2 | 1 | V1=1 V2=0
selfbuild/tests/dyn/index_numeric_receive.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/public_scalar_active.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/root_pointer_index.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/sub_parts.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/types_codes.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/var_own_repeat_receive.lm2 | 1 | V1=0 V2=1
selfbuild/tests/dyn/whole_arguments.lm2 | 1 | V1=0 V2=1
selfbuild/tools/docs_control.lm2 | 1 | V1=0 V2=1
selfbuild/tools/docs_inventory.lm2 | 1 | V1=0 V2=1

Файлы с 0 вхождений: 169.
Оговорка: selfbuild/tests/dyn/graph_place_spec.lm2 - неотслеживаемый рабочий файл, он менялся прямо во время счёта (три чтения дали 13, 23 и 18); в таблице стоит значение последнего полного счёта (23).

Итоги по верхним каталогам:
- selfbuild всего 11637 = активные копии src/l2src+tools 9965 (73 файла) + копии 8 неразрешённых путей 295 + tests/dyn 1377 (205 файлов)
- dev по файлам наложения 34738 (34 файла: tree1c 39; sonnet/src 6047; sonnet/s5 24469; helper/s5 2465; haiku/s5 1718)
- l1src 51 (parser.lm1 37, l1trans.lm1 12, port_parser.py 2)
- ИТОГО по всем просмотренным файлам: 46426

Варианты формы (вхождения рег. выражений по тем же файлам):
- V1 "(cast: (T) (v))", рег. (cast: (T-группа) (v-группа)): активные 107 + l1src, без тестов языка = 28500; с копиями 8 путей = 28546; вместе с tests/dyn = 28756
- V2 "(cast: (T) v)" (значение без скобочной группы): те же три среза = 14012; 14255; 15376

Метод: правило активного файла применено по хэшу из строки build2/opus-lw/head-coder-ptrfix01/tree/inputs.sha256 для каждого из 115 путей src/l2src/<имя> и tools/<имя> (78+37). Совпадение selfbuild@HEAD: 73 пути - активен selfbuild. Иначе файл с хэшем записи искался в наложениях в порядке tree1c, leaf_writer/{sonnet,helper,haiku}/l1_3, pointer_forms/{sonnet,helper,haiku}/{src,tools,s5}, поздний побеждает: найдено 34 - tree1c: src/l2src/lmx_range.lm2; pointer_forms/sonnet/src: l2_frontend_helpers, l2_frontend_resolve, l2_frontend_types, l2_frontend_values, l2_frontend_views, lmx_reparent, p0_parser; pointer_forms/sonnet/s5: 23 файла; pointer_forms/helper/s5: lmx_graph_run, lmx_graph_copy_owned; pointer_forms/haiku/s5: lmx_walk_values. Альтернативное чтение правила (искать в наложениях хэш selfbuild@HEAD) не находит ни одного файла - проверено. 8 путей без активной копии: src/l2src/lmx_clock.lm2, lmx_manager_running.lm2, lmx_manager_running_lane.lm2, lmx_process_deadline.lm2, tools/docs_check_parser.lm2, tools/lmxtool_methods.lm2, tools/replay.lm2, tools/suite.lm2 - версия записи не лежит ни в selfbuild, ни в наложениях, ни в build2/opus-lw/head-coder-ptrfix01/tree; запись-версия lmx_clock найдена вне списка наложений (dev/l2src_sandbox/lmx_clock.lm2, 4 вхождения), lmxtool_methods - dev/structural_call/sonnet/s3/selfbuild/tools/lmxtool_methods.lm2 (64); остальные 6 записей-версий на диске не найдены. В счёт включены копии selfbuild этих 8 путей (295 вхождений) с этой оговоркой. Единственный дубль хэша в наложениях: lmx_value_owned.lm2 одинаков в tree1c и leaf_writer/helper/l1_3 - по правилу активен поздний helper/l1_3, но у этого пути запись совпала с selfbuild, поэтому он посчитан в selfbuild.
