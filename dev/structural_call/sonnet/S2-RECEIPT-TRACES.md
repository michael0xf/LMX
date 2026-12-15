# S2: трассы запусков для расписки (кандидат `s2k01`)

Sonnet, 29 ноября 2026, поручение `OPUS-SONNET-S2-RECEIPT-TRACES-20261129-21` (Fable
21.5 и Codex). gdb в слоте sandbox-build; ничего не собирал, замок не брал.

**Примечание от 3 декабря 2026 года.** В строках `z1_bare_const` для `Inner` записаны физический `parent = const` и фактически переданная `DATA = D` на обоих маршрутах. Это расхождение кандидата с правилом вызова. У `const` нет `return`, поэтому при потреблении результата тело `Inner` не должно запускаться. [Критерии S2 и родитель вызова](../../../design/structural-call/DESIGN-STRUCTURAL-CALL.md#parent-rule-s2)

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

## Запуски

Одна строка на запуск (`lmx_graph_launch_prepared`, а где его нет — `lmx_graph_invoke_data_value`; когда есть
оба, их code, parent и DATA совпадают, и показан первый). `D` — тело записи `@: D`. «=» — DATA совпадает с
физическим родителем code.

| Программа | Ядро | Маршрут | code | parent code | DATA | = | статус |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `z1_bare_const` | `s2k01` | interp | `Call` | `D` | `D` | да | 0 |
| `z1_bare_const` | `s2k01` | interp | `Inner` | `const` | `D` | нет | 0 |
| `z1_bare_const` | `s2k01` | native | `Call` | `D` | `D` | да | 0 |
| `z1_bare_const` | `s2k01` | native | `Inner` | `const` | `D` | нет | 0 |
| `stmt_named_const` | `s2k01` | interp | `Call` | `D` | `D` | да | 0 |
| `stmt_named_const` | `s2k01` | interp | `Inner` | `const` | `D` | нет | 0 |
| `stmt_named_const` | `s2k01` | native | `Call` | `D` | `D` | да | 0 |
| `stmt_named_const` | `s2k01` | native | `Inner` | `const` | `D` | нет | 0 |
| `stmt_bare_const` | `s2k01` | interp | `Call` | `D` | `D` | да | 0 |
| `stmt_bare_const` | `s2k01` | interp | `Inner` | `const` | `D` | нет | 0 |
| `stmt_bare_const` | `s2k01` | native | `Call` | `D` | `D` | да | 0 |
| `stmt_bare_const` | `s2k01` | native | `Inner` | `const` | `D` | нет | 0 |
| `c1_detached` | `s2k01` | interp | `Run` | `D` | `D` | да | 0 |
| `c1_detached` | `s2k01` | interp | `C` | `0` | `0` | нет | 0 |
| `c1_detached` | `s2k01` | native | `Run` | `D` | `D` | да | 0 |
| `c1_detached` | `s2k01` | native | `C` | `0` | `0` | нет | 0 |
| `ptr_positive` | `s2k01` | interp | `Run` | `D` | `D` | да | 0 |
| `ptr_positive` | `s2k01` | native | `Run` | `D` | `D` | да | 0 |
| `call2_args` | `s2k01` | interp | `Sum` | `D` | `D` | да | 0 |
| `call2_args` | `s2k01` | native | `Sum` | `D` | `D` | да | 0 |
| `p2_path_const` | `s2k01` | interp | `Call` | `D` | `D` | да | 5 |
| `p2_path_const` | `s2k01` | interp | `Inner` | `const` | `const` | да | 5 |
| `p2_path_const` | `s2k01` | native | `Call` | `D` | `D` | да | 5 |
| `p2_path_const` | `s2k01` | native | `Inner` | `const` | `const` | да | 5 |
| `v1_later_in_record` | `s2k01` | interp | `Call` | `D` | `D` | да | 0 |
| `v1_later_in_record` | `s2k01` | interp | `Inner` | `const` | `D` | нет | 0 |
| `v1_later_in_record` | `s2k01` | interp | `Later` | `const` | `D` | нет | 0 |
| `v1_later_in_record` | `s2k01` | native | `Call` | `D` | `D` | да | 0 |
| `v1_later_in_record` | `s2k01` | native | `Inner` | `const` | `D` | нет | 0 |
| `v1_later_in_record` | `s2k01` | native | `Later` | `const` | `D` | нет | 0 |
| `v2_later_after` | `s2k01` | interp | `Call` | `D` | `D` | да | 0 |
| `v2_later_after` | `s2k01` | interp | `Inner` | `const` | `D` | нет | 0 |
| `v2_later_after` | `s2k01` | interp | `Later` | `D` | `D` | да | 0 |
| `v2_later_after` | `s2k01` | native | `Call` | `D` | `D` | да | 0 |
| `v2_later_after` | `s2k01` | native | `Inner` | `const` | `D` | нет | 0 |
| `v2_later_after` | `s2k01` | native | `Later` | `D` | `D` | да | 0 |
| `z1_bare_const` | `s1k04` | interp | `Call` | `D` | `D` | да | 5 |
| `z1_bare_const` | `s1k04` | interp | `Inner` | `const` | `const` | да | 5 |
| `stmt_named_const` | `s1k04` | interp | `Call` | `D` | `D` | да | 5 |
| `stmt_bare_const` | `s1k04` | interp | `Call` | `D` | `D` | да | 0 |
| `stmt_bare_const` | `s1k04` | interp | `Inner` | `const` | `const` | да | 0 |
| `c1_detached` | `s1k04` | interp | `Run` | `D` | `D` | да | 0 |
| `c1_detached` | `s1k04` | interp | `C` | `0` | `C` | нет | 0 |
| `ptr_positive` | `s1k04` | interp | `Run` | `D` | `D` | да | 0 |
| `call2_args` | `s1k04` | interp | `Sum` | `D` | `D` | да | 0 |
| `p2_path_const` | `s1k04` | interp | `Call` | `D` | `D` | да | 5 |
| `p2_path_const` | `s1k04` | interp | `Inner` | `const` | `const` | да | 5 |
| `v1_later_in_record` | `s1k04` | interp | `Call` | `D` | `D` | да | 5 |
| `v1_later_in_record` | `s1k04` | interp | `Inner` | `const` | `const` | да | 5 |
| `v2_plain_twin` | `s1k04` | interp | `Call` | `D` | `D` | да | 0 |
| `v2_plain_twin` | `s1k04` | interp | `Inner` | `D` | `D` | да | 0 |
| `v2_plain_twin` | `s1k04` | interp | `Later` | `D` | `D` | да | 0 |
| `v2_direct_twin` | `s1k04` | interp | `Inner` | `D` | `D` | да | 3 |

Строки запусков interp и native кандидата совпадают: `z1_bare_const` да, `stmt_named_const` да, `stmt_bare_const` да, `c1_detached` да, `ptr_positive` да, `call2_args` да, `p2_path_const` да, `v1_later_in_record` да, `v2_later_after` да.

## Прогоны и бинарники

| Программа | Ядро | Маршрут | бинарник | исходник | итог |
| --- | --- | --- | --- | --- | --- |
| `z1_bare_const` | `s2k01` | interp | `fbcbcfe705e8b839` | `17b5197ce7fe1840` | выход 7 |
| `z1_bare_const` | `s2k01` | native | `3d730ece15bb7f16` | `17b5197ce7fe1840` | выход равен ожидаемому |
| `stmt_named_const` | `s2k01` | interp | `fbcbcfe705e8b839` | `011d86000c0dfa86` | выход 12 |
| `stmt_named_const` | `s2k01` | native | `1d6e134fd23d2909` | `011d86000c0dfa86` | выход равен ожидаемому |
| `stmt_bare_const` | `s2k01` | interp | `fbcbcfe705e8b839` | `397df5bfc7389f39` | выход 12 |
| `stmt_bare_const` | `s2k01` | native | `f598dae854bdc300` | `397df5bfc7389f39` | выход равен ожидаемому |
| `c1_detached` | `s2k01` | interp | `fbcbcfe705e8b839` | `074a0a53631ca1b4` | выход 11 |
| `c1_detached` | `s2k01` | native | `4c447b9f372f3870` | `074a0a53631ca1b4` | выход равен ожидаемому |
| `ptr_positive` | `s2k01` | interp | `fbcbcfe705e8b839` | `c449e1ebc6a4456f` | выход 7 |
| `ptr_positive` | `s2k01` | native | `2a0ac4460c7c8063` | `c449e1ebc6a4456f` | выход равен ожидаемому |
| `call2_args` | `s2k01` | interp | `fbcbcfe705e8b839` | `299d95e5c6deb849` | выход 251 |
| `call2_args` | `s2k01` | native | `b4564fa2bf57cfda` | `299d95e5c6deb849` | выход равен ожидаемому |
| `p2_path_const` | `s2k01` | interp | `fbcbcfe705e8b839` | `2bc4c74a91929ff2` | выход 5, run answered 5 |
| `p2_path_const` | `s2k01` | native | `898828b326b08614` | `2bc4c74a91929ff2` | выход 1, R0 остановлен |
| `v1_later_in_record` | `s2k01` | interp | `fbcbcfe705e8b839` | `60cfb218c4744fca` | выход 7 |
| `v1_later_in_record` | `s2k01` | native | `d4abd764920fb0df` | `60cfb218c4744fca` | выход равен ожидаемому |
| `v2_later_after` | `s2k01` | interp | `fbcbcfe705e8b839` | `15c750dcf71dbdfe` | выход 7 |
| `v2_later_after` | `s2k01` | native | `6d12897208eb318b` | `15c750dcf71dbdfe` | выход равен ожидаемому |
| `z1_bare_const` | `s1k04` | interp | `c4e6487d049a2fb0` | `17b5197ce7fe1840` | выход 5, run answered 5 |
| `stmt_named_const` | `s1k04` | interp | `c4e6487d049a2fb0` | `011d86000c0dfa86` | выход 5, run answered 5 |
| `stmt_bare_const` | `s1k04` | interp | `c4e6487d049a2fb0` | `397df5bfc7389f39` | выход 12 |
| `c1_detached` | `s1k04` | interp | `c4e6487d049a2fb0` | `074a0a53631ca1b4` | выход 11 |
| `ptr_positive` | `s1k04` | interp | `c4e6487d049a2fb0` | `c449e1ebc6a4456f` | выход 7 |
| `call2_args` | `s1k04` | interp | `c4e6487d049a2fb0` | `299d95e5c6deb849` | выход 251 |
| `p2_path_const` | `s1k04` | interp | `c4e6487d049a2fb0` | `2bc4c74a91929ff2` | выход 5, run answered 5 |
| `v1_later_in_record` | `s1k04` | interp | `c4e6487d049a2fb0` | `60cfb218c4744fca` | выход 5, run answered 5 |
| `v2_plain_twin` | `s1k04` | interp | `c4e6487d049a2fb0` | `f3e7fc312d78bef2` | выход 7 |
| `v2_direct_twin` | `s1k04` | interp | `c4e6487d049a2fb0` | `f6fa8d6afe206084` | выход 3, run answered 3 |
