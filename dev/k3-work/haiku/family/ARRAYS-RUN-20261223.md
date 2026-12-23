# Прогон таблицы форм массивов и структур (haiku, 23 декабря 2026)

Корень: `/tmp/k3-root-haiku-e24cc66e0-084130` (HEAD e24cc66e0, 101 модуль); инструмент: общий, коммит 85ed3443f. Одно окно WSL, по одной программе за раз, скрипт `family/run_family.sh`. Журнал (scratch): `family-run/arrays4-0843.log`, `family-run/arrays3-0842.log`.

Порядок чтения, как велел opus: сначала код выхода, потом строка с названием формы (строки «the part of a graph» — отчёт graph_part, при коде 0 и при отказе они не причина).

## Семья (15 ячеек: m01–m06, m08–m13, m15–m18)

| программа | перевод | прогон | расхождения |
|---|---|---|---|
| `tests/family/arrays_family.lm2` | exit 0, 9 с | exit 1 | `arrays_copy_int 1` (ожидалось 6) |
| `tests/control/arrays_control.lm2` | exit 0, 8 с | exit 1 | `arrays_declaration_int 3` (контроль ждёт 4), `arrays_copy_int 1` |

Из четырнадцати ячеек без расхождений: объявление, чтение, запись и адрес для Structure (m15–m18), все формы int, кроме копирования (m05), и все формы указателей, кроме m11.

Расхождение `m05` (копирование int): `u :[]int [0 0 0]`, `b :[3]int` со значениями 6, 4, 3, `u := b`, затем `b[0] := 1`, `return: u[0]`. Ожидалось 6, получено 1: `u` разделяет хранилище с `b`. Книга, 12.1.3: «An actual Array copy has separate backing». Ожидание не менял.

## Одиночные строки (отказ переводчика по названию формы)

| файл | перевод | строка с названием формы |
|---|---|---|
| `single/arrays_growth_int_m07.lm2` (int, `sys.resize`) | exit 11, 7 с | `the sys operations are not written in this slice (section 7l)` |
| `single/arrays_growth_pointer_m14.lm2` (pointer, `sys.resize`) | exit 11, 8 с | то же |
| `single/arrays_growth_structure_m20.lm2` (Structure, `sys.resize`) | exit 11, 7 с | то же |
| `single/arrays_pointer_depth_m11.lm2` (`pp :@(2)int @p`) | exit 15, 8 с | `a form is not written yet: array_of_structure pp in Cell\calc` |
| `single/arrays_element_copy_m19.lm2` (`xs[0] := xs[1]`) | exit 15, 8 с | `a form is not written yet: a whole element of an Array of Structures held by value xs in Cell\calc` |
| `single/arrays_list_structs.lm2` (`arr :[]Model [Model Model]`) | exit 15, 7 с | `a form is not written yet: a written list of Structures held by value n in Cell\calc` |

Строки `iso/arrays_iso_m15..m20` — отдельные файлы для каждой структурной ячейки; они не переводились, потому что семья уже дала название каждой отвергнутой ячейки.

## Повтор на общем инструменте c1a19fc8d (копирование в элемент)

Корень: `/tmp/k3-root-haiku-b440a2abc-091004` (HEAD b440a2abc); инструмент c1a19fc8d, коммит «A COPY INTO AN ELEMENT of an Array of Structures held by value, `xs[k] := m`». Журнал (scratch): `family-run/c1-0910.log`. Порядок чтения тот же: код выхода, затем строка с названием формы.

| программа | перевод | прогон | результат |
|---|---|---|---|
| семья (15 ячеек) | exit 0, 10 с | exit 1 | одно расхождение: `arrays_copy_int 1` (m05, ожидалось 6) |
| контроль | exit 0, 10 с | exit 1 | `arrays_declaration_int 3` (контроль) и `arrays_copy_int 1` (m05) |
| `single/arrays_element_copy_m19.lm2` (копирование в элемент) | exit 0, 10 с | exit 0 | зелёный: расхождений нет |
| `single/arrays_growth_structure_m20.lm2` (рост структур) | exit 11, 9 с | не запускалась | `the sys operations are not written in this slice (section 7l)` |
| `single/arrays_growth_int_m07.lm2` | exit 11, 10 с | не запускалась | то же |
| `single/arrays_growth_pointer_m14.lm2` | exit 11, 9 с | не запускалась | то же |
| `single/arrays_pointer_depth_m11.lm2` | exit 15, 8 с | не запускалась | `a form is not written yet: array_of_structure pp in Cell\calc` |
| `single/arrays_list_structs.lm2` | exit 15, 8 с | не запускалась | `a form is not written yet: a written list of Structures held by value n in Cell\calc` |

Итог: m19 зелёный на c1a19fc8d; m20 ждёт sys-операций (раздел 7l); m05 — единственное расхождение семьи.

## Пара 8bfd70b30 (дерево и инструмент из одного коммита, 09:21–09:22)

Корень: `/tmp/k3-root-haiku-8bfd70b30-092148` (дерево коммита 8bfd70b30); инструмент 8bfd70b30. Журнал (scratch): `family-run/p8-0921.log`. Таблица в табличном виде: семья из 17 ячеек (m01–m06, m08–m10, m12–m13, m15–m19, m21), контроль, четыре одиночные строки.

| программа | перевод | прогон | результат |
|---|---|---|---|
| семья (17 ячеек, с m19 и списком m21) | exit 0, 10 с | exit 1 | одно расхождение: `arrays_copy_int 1` (m05) |
| контроль | exit 0, 12 с | exit 1 | `arrays_declaration_int 3` (контроль) и `arrays_copy_int 1` (m05) |
| `single/arrays_growth_int_m07.lm2` | exit 11, 8 с | не запускалась | `the sys operations are not written in this slice (section 7l)` |
| `single/arrays_growth_pointer_m14.lm2` | exit 11, 9 с | не запускалась | то же |
| `single/arrays_pointer_depth_m11.lm2` | exit 15, 8 с | не запускалась | `a form is not written yet: array_of_structure pp` |
| `single/arrays_growth_structure_m20.lm2` | exit 11, 9 с | не запускалась | `the sys operations are not written in this slice (section 7l)` |

На этой паре зелёные m19 (копирование в элемент) и список структур (m21, записанный): в семье без расхождений. m05 остаётся до пары с исправлением Соннета (join124).

## Пара 95a739610 (ядро 7f54b4715, инструмент 7f54b4715; 09:42–09:44)

Корень `k3-root-haiku-95a739610-094057`. Семья (17 ячеек, с `m19` и списком `m21`): перевод exit 0, прогон exit 0, расхождений нет — `m05` (копирование int) зелёный. Контроль: перевод exit 0, прогон exit 1, одна строка `arrays_declaration_int 3`. Подробности и отказы ControlCalls — в `CONTROL-CALLS-RUN-20261223.md`.
