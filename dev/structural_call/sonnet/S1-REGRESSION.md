# S1: регрессия `bind_private_receiver` (7 → 11)

Sonnet, 29 ноября 2026, поручение `OPUS-SONNET-S1-REGRESSION-20261129-18`. Прогоны
`graph_trans run` под gdb в слоте sandbox-build; ничего не собирал и не менял.

- Программа — `selfbuild/tests/graph/bind_private_receiver.lm3`.
- База — `coder-p0a402-graph02` (`graph_trans-prod.exe` `d1da669c`), ядро
  `build2/coder-grammar-20261127/stage-p0a4-02/src/l2src/lmx_graph_run.lm2`; ответ `seen 7`.
- Кандидат — `opus-s1k02-graph02` (`3aef36e9`), ядро
  `build2/opus-s1/stage-s1k02/src/l2src/lmx_graph_run.lm2` (`7ed43b29`); ответ `seen 11`.
- Трассы — `build2/sonnet-s1base/private-01/` (`base.trace.txt` `ae2ffbd9`,
  `s1k02.trace.txt` `5b7e31a1`); скрипт [trace_private.py](regression/trace_private.py).

Номера строк ниже — по ядру кандидата, если не сказано «база».

## Причина

- `lmx_graph_data_visible` для объявления под модификатором отдаёт держателем запись
  модификатора, а позицией — место внутри неё (`:2443-2446`).
- `lmx_graph_lexical_binding` берёт `declared` как `get_in(holder, at)` (`:2979`):
  это внутренняя `int: x 7` (вид 1), а не запись `private`.
- `lmx_graph_lexical_private` проверяет этот `declared`
  (`lmx_graph_declared_private`, `:3045`, `:189`) и получает 0.
- `lmx_graph_select_binding` тогда не обрывает обход активаций (`:2821-2822`) и берёт
  строку `x = 11` из кадра `f`.
- В базе `declared` — само поле `Lib`, то есть запись `private` (база `:2876`);
  `declared_private` отвечает 1, и обход обрывается (база `:2724-2725`).

## Кадр `read`

- Код — объект метода `read`; его `parent` — запись объявления `fn` (трасса, событие 6
  кандидата).
- DATA вызова — собственная часть `data` метода `read`, а не `Lib`; `parent(data)` —
  `read`.
- Тело — отдельная запись-блок; `lexical_scope` равен телу.
- Код не является прямым полем `Lib`: лексический путь идёт `read` → запись `fn` → `Lib`.
- `lmx_graph_field_limit` в кандидате встроен (своей точки останова нет); его ответы
  видны как `limit` вызовов `work_data_visible`: на `read` — 3, на записи `fn` — 4, на
  `Lib` — 1 (перед веткой `fn` в `Lib` одно поле, запись `private`).

## Порядок поиска `x` в кандидате

| № в трассе | Функция | Аргументы | Ответ |
| --- | --- | --- | --- |
| 8 | `select_binding` | из кода `read`, `prepare 1` | в конце: строка `f`, `declared` — `int: x 11` |
| 9–10 | `input_row`, `work_row_scope` | кадр `read`, `dynamic 0` | строки нет |
| 11 | `work_data_visible` | `owner` = DATA `read`, `limit 0`, `dynamic 0` | `count 0` |
| 12 | `space_binding` | DATA `read`, `dynamic 0` | нет |
| 13–14 | `work_method_scope`, `space_binding` | тело `read`, `dynamic 0` | нет |
| 15 | `lexical_binding` (вопрос `lexical_private`, `prepare 0`) | из `read` | см. ниже |
| 16 | `work_data_visible` | `read`, `limit 3`, `dynamic 0` | `count 0` |
| 17 | `work_data_visible` | запись `fn`, `limit 4`, `dynamic 0` | `count 0` |
| 18 | `work_data_visible` | `Lib`, `limit 1`, `dynamic 0` | `count 1`, держатель — запись `private`, `at 0`, объявление `int: x 7` |
| 19 | `declared_private` | `declared` = `int: x 7` | **0** |
| 20–21 | `input_row`, `work_row_scope` | кадр `f`, **`dynamic 1`** | строка найдена |
| 22 | `declared_private` | `declared` = `int: x 11` кадра `f` | 0 |

## Порядок в базе, где расходится

- События 9–18 базы те же по смыслу (`work_data_find_scope` вместо `work_data_visible`).
- Событие 19: `work_data_find_scope` в `Lib` отвечает `count 1`, `at 0`, объявление —
  запись `private`.
- Событие 20: `declared_private` отвечает **1**; строки кадра `f` не спрашиваются.
- Дальше `lexical_binding` (`prepare 1`) читает `x = 7`.

## `dynamic` и `private`

- Лексические уровни спрашиваются с `dynamic 0`: кандидат передаёт 0 буквально
  (`:2975`), база берёт `work_data_find` без `dynamic` (база `:2872`).
- При `dynamic 0` `lmx_graph_data_visible` не вызывает `lmx_graph_field_private`
  (`:2432`): запись `private` не пропускается, и это нужно для самого `read`.
- `dynamic 1` — только на кадре вызывающего (событие 20).

## Что поправить (предложение, правки не делал)

- `declared` должен остаться полем уровня, а не объявлением внутри модификатора: пусть
  `lexical_binding` берёт для `declared` поле `current`, в котором стоит держатель
  (значение по-прежнему читается через `holder`, `at`).
- Другой путь — чтобы `declared_private` видел цепочку модификаторов над объявлением.
- То же касается любого другого читателя `declared` после `data_visible`: модификатор
  теперь теряется не только для `private`.

## Норма

- Ресивер `private` удалён: «Переход, 2026-11-29» в
  [`#private-binding`](../../../docs/spec/LMX_semantics.ru.md#private-binding); там же —
  непомеченные принимающие имена по умолчанию лексические.
- Проба [former_without_private.lm3](regression/former_without_private.lm3): прежний
  текст без слова `private:` отвечает `seen 11` **на обоих** инструментах. Значит,
  лексическое умолчание перехода в принятой связке ещё не действует, и без `private`
  тест 7 не даёт.
- Перенесённый вариант (партия 06 Helper, `x` в DATA области) отвечает 7 на кандидате,
  но этот путь не проверяет: там `x` лежит в DATA самого вызова.
