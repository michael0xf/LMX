# S1: пять трасс для расписки (кандидат `s1k04`)

Sonnet, 29 ноября 2026, поручение `OPUS-SONNET-S1-RECEIPT-TRACES-20261129-19`. gdb в
слоте sandbox-build; ничего не собирал, замок не брал.

- Инструмент — `opus-s1k04-graph02/graph_trans-prod.exe` (`c4e6487d`), ядро этапа
  `lmx_graph_run.lm2` (`23fa8859`, совпадает с `s1-kernel/tree4`).
- Скрипт — [trace_receipt.py](receipt/trace_receipt.py); трассы и `summary.txt` —
  `build2/sonnet-s1base/receipt-s1k04-01/`.
- Номера строк — по ядру этапа.
- Native и forced пунктов 2 и 4 сняты на бинарниках набора
  (`s1k04/graph-set/graph-rows/`), трассы — `build2/sonnet-s1base/receipt-s1k04-02/`.
  Маршруты сравнены построчно, адреса заменены порядком первого появления.
- **Для пункта 4:** старая ветвь неоднозначности `:815` берётся во всех трёх маршрутах;
  чтение она не отказывает. Расхождения маршрутов в поиске имени нет.

## 1. `entry_path`: база пути `Case\seen` из `run` (interp, строка проходит: `seen 5`, выход 0)

| № | Вызов | Ответ |
| --- | --- | --- |
| 19–20 | `work_data_visible` / `data_visible`, `owner` = `Case` (DATA запуска), `limit 1` | `count 0` (полей 2) |
| 21–23 | `space_binding` (DATA и тело `run`), `work_method_scope` | нет |
| 27–28 | лексический уровень `Case`, `limit 1` | `count 0` |
| 29–30 | лексический уровень корня, `limit 0` | `count 1`, держатель — корень, `at 0`, `field 0`, объявление `Case` |
| 16 | `select_binding` из `run` | значение и `declared` — `Case`, статус 0 |

- `limit 0` на корне — позиция самой ветви `Case`; она отвечает, потому что граница
  включает собственное имя ветви.
- Запись идёт в `Case`: `store_path_int` и `replace_leaf`, `owner Case`, слот 0
  (события 35–36).

## 2. `bind_private_receiver` (interp и native: `seen 7`)

- Трасса native совпадает с interp: 146 строк, различий нет. Строка набора проходит:
  interp, native и forced — `PASS`. Трасса forced не снималась (Opus её не спрашивал).

- Событие 23–24: на уровне `Lib`, `limit 1`: `count 1`, держатель — запись `private`,
  `at 0`, объявление `int: x 7`, `field 0` — сама запись `private`.
- Событие 18: `lexical_binding` отдаёт значение `int: x 7`, `declared` — **запись
  `private`** (поле уровня).
- Событие 25: `declared_private` на этом `declared` отвечает **1**. Спрашивает это
  `lmx_graph_select_binding` (`:2834-2835` → `lexical_private`), перейдя к кадрам
  вызывающих; на ответ «private» поиск по ним обрывается (`:2836-2837`).
- Строки кадра `f` не спрашиваются: событий `dynamic 1` для `x` нет; ответ `x = 7`.

### Кто читает пометку выбранной записи через `declared`

| Место | Что читает |
| --- | --- |
| `lmx_graph_lexical_private` `:3061-3062` → `declared_private` `:189-193`; зовёт только `select_binding` `:2835` | `private` по `declared[0]` от `lexical_binding`: закрывает строки вызывающих |
| `lmx_graph_work_capture_context` `:859` берёт `declared` из `select_binding`, `:901` кладёт в `row\declared` | дальше пометку читают из строки (две строки ниже) |
| `lmx_graph_row_private` `:197-199`; зовут `work_row_scope` `:133`, `:149`, `:160` | `private` строки при `dynamic` |
| проверка `const` `:1743` (`record_mark(row\declared, …, const)`) | `const` строки |

- Берут `declared`, но не читают его: `resolve_binding_context` `:3069`,
  `lmx_graph_eval_record` `:6146`, `lmx_graph_block_required` `:11311`.
- Сами выставляют `declared` из строки или поля, а не из поиска: `select_binding`
  `:2853`, `:2870`, `:2896`; `lexical_binding` `:2978`, `:2996`, `:3008-3037`.
- `lmx_graph_space_binding` читает `private` по своей записи (`:678`),
  `lmx_graph_work_autofill` — по записанной (`:11257`).

## 3. `sc_input_default_nested`: отказ имени `C` из `run` (interp: ответ 3, `seen 0`)

- Событие 20–21: `work_data_visible`, `owner` = `Outer` (DATA запуска), `limit 2` —
  `count 0` при 4 полях (`C` стоит полем 3, после `run`).
- Событие 28–29: лексический уровень `Outer`, `limit 2` — `count 0`.
- Событие 30–31: корень, `limit 0` — `count 0`.
- Событие 25 и 17: `lexical_binding` и `select_binding` отвечают 0; событие 10:
  `operand_read name C` — **статус 3**.
- Входов в `C` — **0**: из `invoke_data_value` в трассе только `run` (событие 5);
  `call_candidates C` — `candidates 0` (событие 9).
- Наблюдение: `lmx_graph_work_capture_context` дважды смотрит DATA без границы чтения
  (`work_data_find` `:815`, события 12–13, и `:852`, события 15–16: `count 1 at 3`) и по
  этому только решает не заводить строку (`:856`); ответа на чтение это не даёт.

## 4. `ambig_place_structure`: какое объявление `x` выбрано

### interp (ответ **4**; закреплённый в наборе ответ строки — 3)

- Событие 7–8: `owner` = DATA `wrong`, `limit 2`: `data_visible` видит **2** объявления,
  отдаёт держатель — эту DATA, `at 1`, `field 1` — Structure `x` (`x(int: y 1)`);
  `work_data_visible` отвечает 1.
- Выбрана Structure, а не формал `int: x` (поле 0). Она записана до читающего кода:
  поле 1 при границе 2.
- `select_binding` отдаёт эту Structure (событие 4, статус 0); ветви неоднозначности
  (`found > 1U`, `:2891`, `:2993`) на пути не берутся: из данных приходит 1.
- **Старая ветвь неоднозначности берётся:** `lmx_graph_work_capture_context` `:815`
  (`work_data_find(…) > 1U`) видит в DATA оба объявления без границы чтения (`count 2`,
  события 11–12) и возвращает 3 (0 для optional), строку не заводит. Единственный
  вызывающий, `lmx_graph_input_take`, превращает 3 в 0 (`:954-955`), и чтение идёт через
  `select_binding` (событие 13). Отказа чтению эта ветвь здесь не даёт.
- Итог: `invoke_data_value` отвечает 4 (событие 2) — Structure там, где результат `int`.

### native и forced

- События 1–34 во всех трёх маршрутах одни и те же: те же поиски, тот же выбор
  (Structure, держатель — DATA `wrong`, `at 1`, `field 1`), та же ветвь `:815`
  (события 11–12).
- Различие только в событии 2: `invoke_data_value` отвечает interp **4**, forced **4**,
  native **1**. На `s1k02` те же три числа. Откуда берётся 1 и что отвечает база —
  в пункте 6.
- Обе программы печатают `R0 was stopped: its turn failed` и выходят с 0 при закреплённом
  `entry 1`. Строка набора: interp `FAIL` (ответ 4, закреплён 3), native и forced
  `PASS`.

## 5. `regression/former_without_private.lm3` (interp: `seen 11`)

- Ответ тот же, что на базе и на `s1k02`: S1 его не меняет.
- Событие 25: `declared_private` на `declared` из `Lib` отвечает 0, дальше строка `x`
  вызывающего берётся с `dynamic 1` (событие 26).

## 6. `ambig_place_structure`: ответ native базы и откуда берётся 1 на `s1k04`

Поручение `OPUS-SONNET-AMBIG-NATIVE-20261129-20`. Бинарники строки из наборов, под gdb в
слоте sandbox-build; ничего не собирал. Скрипт —
[trace_inside.py](receipt/trace_inside.py) (точки останова после каждого `call` названной
функции, внутри запуска `wrong`); трассы — `build2/sonnet-s1base/inside-04` … `inside-07`.

- База — native из `build2/coder-grammar-20261127/p0mix-a2/a2-05/accept/graph/`
  (`p-prod.exe` `3d8a6efd`, `p.lm1` `2b5cb12e`). Своего native этой строки под `p0a402` не
  нашёл (`build2`, каталоги строки с `p0a4` в пути, до глубины 6).
- Кандидат — `s1k04` native (`c609de1c`, `p.lm1` `7d732c20`) и forced (`8a310a33`).

| Маршрут | `lmx_graph_invoke_data_value(wrong)` | Что внутри |
| --- | --- | --- |
| база native | **1** | `lm_graph_body0`: `lmx_graph_eval_record` отвечает **3** → `return: 1` (`p.lm1:23-24`) |
| `s1k04` native | **1** | `lm_graph_body0`: `eval_record` 0, `lmx_graph_result_receive` отвечает **4** → `return: 1` (`p.lm1:25-26`) |
| `s1k04` forced | **4** | `lmx_native_entry` 0; `lmx_graph_method_run_value` отвечает 4, ответ идёт наружу как есть |

- Цепочка native: `lm_graph_body0` = 1 → `lm_graph_method0` отдаёт тот же статус
  (`lmx_graph_work_finish`, `p.lm1:53-55`) → `lmx_call_prim_values_origins` = 1 →
  `invoke_data_value` = 1.
- Отвечает 1 сгенерированное тело `lm_graph_body0`. Пишет это генератор:
  `l2_graph_tool.lm2:1990-1991` (`lm_graph_emit_leave_text(leave_failure, temps[1], 1)` —
  без метки выхода это строка `return: 1`), для результата `return` — `:2214`. Так же
  завершается отказ `eval_record`: `:469-470` и `:476`.
- Значит, native-тело заменяет любой ненулевой статус на 1: на базе 3, на `s1k04` 4.
  По числу 1 эти два отказа не различить; изменение S1 (3 → 4) в native видно только по
  тому, какой вызов отказал.
