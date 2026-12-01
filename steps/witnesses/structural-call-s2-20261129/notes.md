# S2 структурного вызова: имя по объявлению и code.parent = data — расписка

Срез S2 первого приоритета v3 ([структурные вызовы](../../../next_core_tasks_v3.md#call-semantics-first-20261129); три
общих правила — [начало плана](../../../next_core_tasks_v3.md#three-general-rules-20261129)). Дизайн —
`dev/structural_call/opus/DESIGN-STRUCTURAL-CALL.md`, раздел 5 (черновик 14, `3327081c…`). Fable согласовал механизм и
патч в разделах 21–24 своего ревью `dev/structural_call/fable/REVIEW-DESIGN-STRUCTURAL-CALL.md`. Условия Codex:
`LMX-OPUS-S2-FABLE-PUBLISHED-CHECK-20261129-01`, `LMX-OPUS-S2-EXPORT-DECISION-20261129-01`,
`LMX-OPUS-S2-BUILD-AND-NULL-PARENT-BASELINE-20261129-01`. Промежуточная независимая сверка native — Codex,
`LMX-OPUS-S2K01-INDEPENDENT-NATIVE-20261129-01`, `build2/codex-s2k01-verify-otclk1pm`. Исполнители: ядро и эмиттер —
opus; трассы — Sonnet; контроли `v1`–`v4` — Fable.

**Независимая приёмка — Codex** (`LMX-OPUS-S2-INDEPENDENT-ACCEPTANCE-20261129-01`): `s2k01` принят как срез
структурного вызова. Codex сам запустил все 31 штатный бинарник `accept2` из `.lm2` и сверил хеши 284 файлов цепочки и
артефактов (`build2/codex-s2k01-final-run-x4r_2u9s`; трассы — `build2/codex-s2k01-final-trace-i4q42zko/`).
- `v4` в native: `Inner` запущена в `D`, `operand_read` для `Later` даёт 3, входов в `Later` 0; `v4t` — 7 и вход в
  `Later`.
- `c1` — 11: общий запуск с `parent = 0` и DATA = 0.
- `ptr_const`: тот же адрес `Inner`, DATA = `parent` (запись `const`), отказ 5 до входа.
- `ptr_positive` — 7, DATA = `parent` `Run`.
- `call2_args` — 251: один фактический 5 в формал 0, DATA = `parent` `Sum`.
- Все 665 файлов вердиктов сравнены побайтно (167 из повтора части 1 и 498), изменений к S1 нет; отчёт dyn 17/17 сверен.
- `v1` и `v2` остаются документированным дефектом шага связывания; ожидаемый отказ `v2` на 7 не переустанавливается.
- Хеши двух модулей и `inputs.sha256` в стадии совпали с `tree1`; построитель S1 уже в `main` и совпадает.

## Что сделано

`selfbuild/src/l2src/lmx_graph_run.lm2` (`3c061d21…`). Генератор — `dev/structural_call/opus/s2-kernel/make_s2.py`
(`07d7c548…`), патч — `dry2/s2.patch` (`8763c0a7…`).
- `lmx_graph_walk_passes` — шаг подъёма. Запись проходится, когда она — запись модификаторов как поле своего родителя
  (вид 4, класс приёмника 3, `lmx_graph_marked_count` не 0). Это тот же признак, что раскрывает запись в поиске S1.
- `lmx_graph_walk_data` — подъём от `code->parent` сквозь такие записи до первого узла, который записью не является. Под
  `independent` подъём даёт 0.
- `lmx_graph_callee_data(g, code, by_name)` — исключения для `parent = 0` нет.
  - Голова, привязанная к самому объявлению, получает DATA из подъёма.
  - Любая другая голова (указатель, явный путь, `call(A C)`) получает `code->parent` как есть, 0 включительно.
  - Объект пула FN и Structure внутри `fn`/`sub` остаются над собой до K6.
- `lmx_graph_head_bound` — признак головы, привязанной к объявлению: голова — слово; прочитанное значение — сама
  Structure (`lmx_graph_target(raw) = raw`); оно носит написанное имя. Флаг ставит `lmx_graph_application_head` (новый
  выходной параметр `bound`, может быть 0) и передаёт в запуск: `lmx_graph_eval_structural(…, by_name)` и
  `lmx_graph_launch_structure_value(s)(…, by_name)`. Указатель на DATA между головой и запуском не хранится.
- `lmx_graph_structural_diagnosis(…, head_name, resolved)` вычисляет тот же признак по имени и разрешённому значению.
- `lmx_graph_call_data` сохраняет C-подпись: его вызывают три программы `selfbuild/tests/dyn` и маршрут точки входа.
  Сокращённая форма идёт с флагом 0.
- Реестр DATA запуска в `lmx_graph_select_binding` идёт по уровням подъёма, если DATA — те, к которым приводит подъём:
  - сначала записи модификаторов между кодом и DATA, ближняя первой, каждая с границей по ветви подъёма;
  - затем сами DATA с границей по записи, держащей код.
  `declared[0]` — поле DATA, держащее цепочку записей, как у строки входа.
- `lmx_graph_eval_launch_record` (вызывающих нет) передаёт 0 и стоит в списке удаления.

`selfbuild/src/l2src/l2_graph_tool.lm2` (`242bc66d…`). Признак при исполнении берётся из ядра, текст образа его заново
не выводит.
- `:5172` — `int: l2_bN` и `lmx_graph_application_head(…, @ l2_vN, @ l2_bN)`.
- `:5197` — запись с фактическими: `lmx_graph_eval_structural(…, @ l2_cvN, l2_bN)`.
- `:5193` — запись без фактических: теперь
  `lmx_graph_eval_structural(l2_g, lmx_call_code, l2_vN, 0, 0, @ l2_cvN, l2_bN)`
  с ветвью `count = 0` к общей подготовке.
- `:972` — диагноз при трансляции: `lmx_graph_structural_diagnosis(…, actuals, name, resolved)`.
- Маршрут точки входа (`:2487`, `:2875`) — `bound` 0, запуск по частям с явными DATA.

Экспорт не меняется: список `graph_run_names` и `selfbuild/tools/build.lm2` прежние. В машинных объявлениях
изменились ровно три подписи: `lmx_graph_application_head`, `lmx_graph_eval_structural`,
`lmx_graph_structural_diagnosis`. Объявлений 98, как прежде. Сверка —
`dev/structural_call/opus/s2-set/receipts/machine-declarations-s1k04-s2k01.diff` (`0a4ee3e8…`).

`selfbuild/inputs.sha256` (`4129399c…`) — строки двух модулей.

## Кандидат

Сценарии в `dev/structural_call/opus/`:
- `s2_build.sh` (`ff5d551e…`). Основа — принятая стадия S3 `stage-s3-01`, инструмент S3 `00e52004…`. Дерево —
  `s2-kernel/tree1/` (ядро и эмиттер патча 2 и правило построителя S1 `cacc5edb…`).
- `s2_accept.sh` (`170c38ef…`; ожидания записаны в нём до прогона).
- `s2_graph_set.sh` (`9a04a345…`), `s2_graph_part.sh` (`1ad8a31a…`), `s2_selftests.sh` (`48d66efd…`).

`s2k01`: graph `fbcbcfe705e8b839`, frontend `1fc43ce0b32a1c57`, runtime `driver.o` `a30f4fc8c1ef4feb` и
`driver-observe.o` `364faa5a0d742c49` (rt02 = rt01). Расписка сборки — `build2/opus-s2/s2k01.out` (`98b06dcc…`): дерево
сверено с файлами стадии, `verify` по `inputs.sha256` — 42 проверки.

## Приёмка (`build2/opus-s2/s2k01-accept2.out` `ae78be7c…`; первый прогон `s2k01-accept.out` `1433eaef…`)

Исходники — `dev/structural_call/opus/s1-controls/` и `s2-controls/`. Interp — `graph_trans run`. Native —
`graph-program` и запуск `p-prod.exe 0 entry N`: ожидаемый код даёт выход 0, следующий код — не 0. Отказ в бинарнике —
выход 1 с `R0 was stopped`. T — судится трассой, выход записывается. Все 15 контролей S1 проходят с ожиданиями S1,
`c1_detached` — 11.

| Контроль S2 | Ожидание | interp | native |
| --- | --- | --- | --- |
| `z1_bare_const` — `Call(return: Inner())`, `Inner` под `const:` | 7 | 7 | 7 |
| `z2_bare_plain` | 7 | 7 | 7 |
| `p1_path_no_field` — `D\Inner()` | отказ шага пути | отказ 3 | R0 остановлен |
| `p2_path_const` — `D\const\Inner()` | отказ допуска результата | отказ 5 | R0 остановлен |
| `ptr_const` | отказ допуска результата | отказ 5 | R0 остановлен |
| `ptr_positive` | 7 | 7 | 7 |
| `call2_args` — `call(Args D\Sum)` | 251 | 251 | 251 |
| `v1_later_in_record` | T | 7 | 7 |
| `v2_later_after` | T (по правилу — отказ имени) | 7 | 7 |
| `v2t_later_before` | 7 | 7 | 7 |
| `v3_shadow_in_record` | 2 | 2 | 2 |
| `stmt_named_const` — `Inner(x := 12)`, `Inner` под `const:` | 12 | 12 | 12 |
| `stmt_named_plain` | 12 | 12 | 12 |
| `stmt_bare_const` — `Inner()` без фактических | 12 | 12 | 12 |
| `v4_caller_other_data` — вызывающий в другом DATA, `Later` ниже записи | отказ имени | отказ 3 | R0 остановлен |
| `v4t_caller_other_data_before` | 7 | 7 | 7 |

База этих контролей: interp принятой стадии p0a4-02 — `build2/opus-s2/base01/`, `base02/`; для `v4`, `v4t` и двойников
`v2` — `build2/opus-s2/v4/`, `s1k04` и база. `z1` на базе даёт 5; `stmt_named_const` на базе — отказ 5; `v4`/`v4t` на
`s1k04` — 5 и 5.

Бинарники двух прогонов приёмки различаются только путём каталога расписок, вписанным в текст образа: `p.lm1` и `p.c`
равны после замены пути.

## Трассы (Sonnet; `dev/structural_call/sonnet/S2-RECEIPT-TRACES.md` `870a14b1…`, `7595f8c61`)

Строка трассы на каждый запуск: `code`, его `parent`, переданные DATA. Interp и native дают одно и то же.
- `z1`, `stmt_named_const`, `stmt_bare_const`: `Inner` — `parent` = запись `const`, DATA = `D`.
- `c1`: `C` — `parent` 0, DATA 0.
- `ptr_positive`: `Run` — DATA = `D`, её физический `parent`.
- `call2_args`: `Sum` — DATA = `D`.
- `p2`: `Inner` — DATA = запись `const`. Отказ в `lmx_graph_launch_prepared` (`:8442-8445`) до входа в `Inner`.
- `v1`: `Later` отвечает реестр вызывающего `Call`. DATA `D` с границей 2; запись `const` (поле 1 < 2) раскрыта.
- `v2`: `Later` отвечает запасная ветвь `lmx_graph_space_binding` с `dynamic = 1` в кадре `Call` (`:2980` → `:662`):
  она ищет по всем полям DATA вызывающего без границы. Собственный реестр, уровни подъёма и лексический подъём `Inner`
  не дают ничего.

Codex независимо (`build2/codex-s2k01-verify-otclk1pm`): `c1` — `launch_prepared` → `invoke_data_value` с
`C.parent = 0` и DATA = 0; `ptr_positive` — 7; `ptr_const` — адрес `Inner`, прочитанный для присваивания, и цель `p()`
совпадают, флаг имени 0, отказ 5 до входа; `call2_args` — 251, один фактический в формал 0, `D\x` остался 1; `v2` native
— 7 тем же переходом; `v4`/`v4t` interp — 3 и 7.

## Счётчик на принятом ядре (`dev/structural_call/opus/s2-set/COUNTER-LISTS.md` `aca9f10d…`, `30c158555`)

Сборка счётчика `s2n02` — ядро S1 с двумя строками stderr в `lmx_graph_callee_data`: ветвь `owner = 0` и запись
модификаторов, отданная как DATA. 665 строк набора и 17 самопроверок ядра. Оба списка пусты. Счётчик срабатывает на `c1`
и `z1`, вписан во все 637 + 17 бинарников, логи interp хранят stderr. Ожидание, записанное до прогона S2: набор равен
`s1k04` построчно, самопроверки проходят.

## Набор графа (665 строк)

- Первый прогон (`build2/opus-s2/s2k01/graph-set`, `s2k01-graph-set.out` `771e416c…`) шёл при нехватке памяти: защита
  памяти сессии остановила цепочку в 19:20. Части 2–4 равны `s1k04` побайтно по файлам вердиктов, 498 строк. В части 1
  у 166 строк инструмент не запустился (выход `0xC0000142`, сбой инициализации DLL). Прогон сохранён как свидетельство
  отказа запуска; результатом S2 он не является.
- Повтор части 1 с разрешения пользователя сессии (его требует защита памяти; `build2/opus-s2/s2k01/graph-part1-02`,
  `s2k01-part1-02.out` `413a2f2d…`): при 2596 МБ свободной памяти фиксации все 167 строк запустились и равны `s1k04`
  побайтно.
- Итог: 665 строк равны `s1k04` побайтно. Против принятых вердиктов A4 — 663 равны и две строки списка решения с
  исходами S1 (`ambig_place_structure`, `sc_input_default_nested`). Ожидания набора не меняются.

## Самопроверки ядра (`build2/opus-s2/s2k01-selftests.out` `ed048719…`)

17 строк `dyn/graph_*` и `dyn/arena_hot_subsequence`, 0 отказов.

## Наблюдения и долги

- Кадр вызывающего спрашивается дважды: реестром — с границей по коду вызывающего с S1 — и запасной ветвью
  `lmx_graph_space_binding` с `dynamic = 1` (`:662`) без границы. Вторая делает границу первой пустой для вызывающих:
  `v2_later_after` и `v2_plain_twin` — 7, `v2_direct_twin` (без вызывающего) — отказ. Это долг шага связывания, вместе с
  `fwd_through_caller` и `v1`. Ожидание `v2` — отказ имени — остаётся. Требование к проекту шага связывания записано
  в разделе 8 дизайна.
- Слово `node` под записью модификаторов (`lmx_graph_node_space`, `code\parent`) — третий потребитель подъёма, не
  измерено; после S2.
- `lmx_graph_eval_launch_record` — вызывающих нет, список удаления.
- Ловушка l2trans в сборке счётчика: C-вызов, у которого два фактических — результаты вызовов, отвергается
  (`lmx_graph_run.lm2:1435` первой сборки `s2n01`); имена вынесены в локальные.
- Долги раздела 8 дизайна — прежние: два места одного имени с именованным фактическим, лексическое умолчание,
  `const:` в CODE, условия модификаторов на маршруте физической записи (§21.18 плана — следующий шаг).

## Что этим не заявлено

- Шаг связывания: кадр вызывающего, правило последнего объявления у связывателей, `dynamic: x`.
- Ожидания набора в этом коммите не меняются: две строки списка решения S1 остаются у Codex.
- §21.18 плана (снятие проверок типа и модификаторов с физической записи) — после S2.

## Исправление: буферы связывания (`s2k04`)

Дефект нашёл контроль Fable (раздел 25 ревью, его 22.4); Codex независимо воспроизвёл его на опубликованном `s2k01`
(`LMX-OPUS-S2-NULL-PARENT-ACTUAL-REGRESSION-20261129-01`, `build2/codex-s2-null-parent-actual-lmqe93un/`).
- `s2-controls/c2_detached_actual.lm2` (`C` под `independent`, `Run(C(x := 1))`) на `s2k01` завершает `graph_trans`
  с `0xC0000374` (стек: `free` в `lmx_graph_eval_structural`), вместо отказа формы 5.
- Причина: `lmx_graph_eval_structural` выделял `values` и `bindings` на `width + 1`, а `lmx_graph_pair_structural`
  обнуляет `count + 1` записей `bindings` (`:7476`). У DATA 0 нет входов (`width` 0), одного фактического хватает.
  Дефект старше S2 (Fable, раздел 26): он стоит в каждом структурном вызове, где фактических больше, чем входов у
  данных; S2 его открыл, потому что запуск без `parent` теперь идёт этой веткой.
- Исправление (`dev/structural_call/opus/s2-fix/make_s2_fix.py`, патч `s2-fix/tree/s2-fix.patch`, ядро
  `ea55840d…`): буферы — на `max(width, count) + 1`, как у `lmx_graph_structural_diagnosis`; `width` сохраняет своё
  второе назначение (корни допущенных значений). Комментарий `lmx_graph_pair_structural` называет нужный ему размер
  буферов (рекомендация Fable, раздел 26).
- Кандидат `s2k04` (`build2/opus-s2/s2k04.out` `f3b04f73…`): graph `b0fea39b7e4542ad`, frontend `a4812356901b02be`,
  runtime `driver.o` `0175b542dbd7db40` и `driver-observe.o` `e35ce683f4a54b2a` (rt02 = rt01); `inputs.sha256`
  `080f952b…`. Окно сборки — решение Codex (`LMX-OPUS-S2-FIX-RESOURCES-20261130-01`). Кандидаты `s2k02` (без
  комментария) и `s2k03` (остановлен сторожем памяти на `build-frontend-host`) — не кандидаты.
- Контроли (`build2/opus-s2/s2k04-accept.out` `6aa93242…`): 35, interp и native, `S2-ACCEPT PASS`. Новые:
  `c2_detached_actual` — отказ 5 без падения (native: R0 остановлен); `c2t_detached_bare` (`Run(C())`) — 12;
  `c3_extra_actual` (`C(x := 12; y := 2)` над `D` с одним входом `x`) — отказ 5; `c4_more_actuals` (данные только с `C`,
  два фактических) — отказ 5. `c4` отвечает 5 и на базе, `s1k04`, `s2k01` без падения; почему там нет падения, не
  измерено: дефект до S2 показан чтением, наблюдён только при DATA 0.
- Прогоны до исправления — interp, `graph_trans run`, по одному файлу на ядро в `build2/opus-s2/c2/`
  (`<контроль>.<ядро>.txt`; база — `coder-p0a402-graph02`, затем `opus-s1k04-graph02`, `opus-s2k01-graph02`):
  `c2_detached_actual` — 5, 5 и падение на `s2k01` (вывод обрывается после печати графа); `c2t_detached_bare` — 12 на
  всех трёх; `c3_extra_actual` — 5 на всех трёх; `c4_more_actuals` — 5 на всех трёх. Native на ядрах до исправления
  не снимался.
- Самопроверки ядра (`build2/opus-s2/s2k04-selftests.out` `bb73b161…`): 17 строк, 0 отказов.
- Набор графа (665 строк) на `s2k04` — четыре части `dev/structural_call/opus/s2_graph_part.sh s2k04 N graph-partN`
  в окнах Codex (`LMX-OPUS-S2-FIX-RESOURCES-20261130-01`). Сводка — `build2/opus-s2/chain11.out` (`a604f299…`); части —
  `build2/opus-s2/s2k04-part1.out` … `-part4.out` (`39ab5140…`, `daf72815…`, `4b4987ab…`, `f68fafce…`), квитанции строк
  — `build2/opus-s2/s2k04/graph-part1` … `graph-part4`.
  - Часть 1 — 05:27–05:45 (строка `control_flow` — тайм-аут 900 с, как на `s1k04`). Часть 2 сначала отказалась
    стартовать: свободный commit 1902 МиБ ниже порога 2500. После освобождения памяти Codex дал окно, и части 2–4 прошли
    05:47–05:56. Пройденная часть 1 не повторялась.
  - Итог по файлам вердиктов: 167 + 166 + 166 + 166 = 665 строк, все побайтно равны `s1k04`, расхождений нет, строк,
    где инструмент не запустился, нет. Против принятых вердиктов A4 — то же, что у S1: 663 равны и две строки списка
    решения с исходами S1.
