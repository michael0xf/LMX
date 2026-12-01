# S2: трассы запусков для расписки (кандидат `s2k01`)

Sonnet, 29 ноября 2026, поручение `OPUS-SONNET-S2-RECEIPT-TRACES-20261129-21` (Fable
21.5 и Codex). gdb в слоте sandbox-build; ничего не собирал, замок не брал.

- Кандидат — `build2/opus-s2/stage-s2k01/opus-s2k01-graph02/graph_trans-prod.exe`
  (`fbcbcfe7`), ядро этапа `lmx_graph_run.lm2` (`3c061d21`); native —
  `build2/opus-s2/s2k01/accept/native/<имя>/p-prod.exe`.
- База — `build2/opus-s1/stage-s1k04/opus-s1k04-graph02/graph_trans-prod.exe`
  (`c4e6487d`), ядро `23fa8859`, только interp.
- Команды: interp `graph_trans-prod.exe 0 entry 0 -- run <исходник>`; native
  `p-prod.exe 0 entry N` (N: `z1_bare_const` 7, `stmt_named_const` и `stmt_bare_const`
  12, `c1_detached` 11, `ptr_positive` 7, `call2_args` 251, `v1_later_in_record` и
  `v2_later_after` 7, `p2_path_const` 0).
- Программы — `dev/structural_call/opus/s2-controls/` и `s1-controls/c1_detached.lm2`.
- Скрипты — [trace_launch.py](receipt/trace_launch.py), отказ пункта `p2` —
  [trace_inside.py](receipt/trace_inside.py), этот документ собирает
  [gen_s2_doc.py](receipt/gen_s2_doc.py). Сырые трассы — `build2/sonnet-s2/launch-05` …
  `launch-08`, `build2/sonnet-s1base/inside-08` и `inside-10`.
- Номера строк — по ядру названного этапа.

## 1. Имя `Later`, написанное позже: какой маршрут отвечает

`v2_later_after` на `s2k01` и `v2_plain_twin` (`f3e7fc31`) на `s1k04` отвечают 7 по одному
и тому же маршруту (interp; у `v2_later_after` трасса native совпадает с interp с
точностью до адресов).

| Шаг (из `operand_read name Later` в `Inner`) | Ответ |
| --- | --- |
| кадр `Inner`: строка, DATA (`limit` по позиции), `space_binding`, `work_method_scope` | ничего |
| `lexical_binding` из `Inner`: уровни `const`, `D`, `@`, `L2` с границами | 0 |
| переход к кадру вызывающего `Call` (`dynamic 1`): `input_row` | строки нет |
| DATA `Call` = `D`, `limit 2`: `data_visible` | `count 0` — верно: `Later` в поле 3 |
| тот же уровень: `lmx_graph_space_binding(D, Later, dynamic 1)` | **`Later`** |

- Вызов: `lmx_graph_select_binding`, `value := lmx_graph_space_binding(g, active_frame\data,
  name, dynamic, declared)` — `s2k01` `:2980`, `s1k04` `:2921`.
- В `space_binding` ветвь `dynamic != 0` зовёт
  `lmx_graph_work_data_find_scope(g, 0, scope, name, @ at, 1)` (`:662`): кадра нет и
  **границы нет**; `data_find_scope` (`n 0`) находит `Later` в поле 3;
  `lmx_graph_binding_read`, возврат `:669`.
- Дальше `Later` запускается с `parent` `D` и DATA `D`.
- `v2_direct_twin` (тот же `Inner`, запущенный путём, без `Call`) на `s1k04` отказывает 3:
  кадра вызывающего нет.
- `lmx_graph_work_capture_context` перед этим тоже смотрит DATA без границы (`D`,
  `count 1 at 3`), но по этому только не заводит строку; ответ даёт шаг выше.

## 2. `v1_later_in_record`: поиск `Later` из `Inner` (interp и native, маршрут один)

| Шаг | Ответ |
| --- | --- |
| `capture_context` в кадре `Inner` зовёт `select_binding` (`prepare 0`) | |
| кадр `Inner`: строка; DATA `const`, `limit 0`; DATA `D`, `limit 1`; `space_binding`, `work_method_scope` | ничего |
| `lexical_binding` из `Inner`: `const`, `D`, `@`, `L2` с границами | 0 |
| кадр `Call` (`dynamic 1`): строка | нет |
| DATA `Call` = `D`, `limit 2`: `work_data_visible` | **`count 1`**, держатель — запись `const` (поле 1 в `D`) |
| `select_binding` возвращает `Later` (`:2977`); `capture_context` заводит строку | |
| повторный `select_binding` из `operand_read` (`prepare 1`) | строка кадра `Inner` |

- Реестр самого `Inner` (`dynamic 0`) `Later` не даёт; отвечает уровень кадра вызывающего.
- Запись `const` стоит ниже границы (1 < 2), поэтому в неё входят все её объявления, и
  `Later`, написанный в ней ниже `Inner`.
- `Later` запускается с `parent` `const` и DATA `D`.

## 3. `p2_path_const`: точка отказа

- Путь `D\const\Inner()` передаёт запуску DATA = запись `const`.
- `lmx_graph_launch_prepared`: `lmx_graph_structure_result(g, data, …)` (`:8442`) не даёт
  ни результата, ни описания; при `want_result` — `return: 5` (`:8444-8445`). В
  `invoke_data_value` для `Inner` дело не доходит: входа в `Inner` нет.
- То же в interp и в native; native-программа сообщает «R0 was stopped» и выходит с 1.

## 4. Прочее по заданным ожиданиям

- `z1_bare_const`, `stmt_named_const`, `stmt_bare_const` на `s2k01`: `Inner` получает
  DATA = `D`. На `s1k04` в `z1_bare_const` и `stmt_bare_const` — DATA = запись `const`.
- `stmt_named_const`: на `s1k04` отказ 5 до запуска `Inner` (`eval_structural`), на
  `s2k01` выход 12, то есть фактический 12 заполнил `x`.
- `c1_detached`: на `s2k01` `C` с `parent` 0 получает DATA 0; на `s1k04` DATA был самим `C`.
- `ptr_positive` и `call2_args`: `Run` и `Sum` получают DATA = `D`, своего физического
  родителя; на обоих ядрах.
