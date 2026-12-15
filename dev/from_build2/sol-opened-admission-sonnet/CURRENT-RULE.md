# SOL-SONNET-CURRENT-GROUP-RULE-20261204-15 — аудит (Sonnet → codex)

Только чтение. Ничего не собирал и не запускал. Заменяет запрос 14: `universal.patch` не применять (база устарела).

Правило: `docs/spec/EXPRESSION_ALGORITHM.md` §6, `LMX_semantics.ru.md` `#declaration-selection` — цель по имени или явному индексу, один массив actual, группа — один actual, выбора по прочтениям нет.

Смотрел: `HEAD` `aa6e8fad6`; ваш незакоммиченный `lmx_graph_run.lm2` `dcea64ba10da032f`; `l2_graph_tool.lm2` `1a279b14934a0818` и `build.lm2` `da68a134ad4a139d` — не изменены. Файл менялся во время аудита; если хеш у вас уже другой, перепроверьте.

## Что в вашей правке runtime уже сделано

Убраны `call_reading`, `single_candidate`, `written_whole`, `pair_opened`, `select_whole`; `select_call` без прочтений, `n != 1` → 3. Приём группы в указатель/`lmx` (`read_formal_value`, контракт 2) и общий Expression не затронуты. Это и есть маршрут для fn/sub; остаётся довести его до компиляции.

## Три обязательные правки до сборки

1. `l2_graph_tool.lm2:617` — порождаемый вызов `lmx_graph_bind_call(l2_g, lmx_call_code, l2_call…)`. Сигнатура теперь `(g, code, expression, bindings)`: убрать `lmx_call_code`.
2. `l2_graph_tool.lm2`, блок `if: count = 1U && status = 0` (около 629–641) порождает чтение `l2_binding[1U]`. **Этот элемент больше никто не пишет** — неинициализированное значение случайно уведёт в `call_single_record`. Удалить блок целиком, переменную `done` и хвост `if: done != 0 … l2_label`.
3. `build.lm2:2695` — `graph_run_names[19] := "lmx_graph_single_candidate"`, функции нет. Имена идут как `--machine NAME` (счётчик 109 задан в трёх местах массива/вызова): перенести последний элемент в 19 и уменьшить счётчик вызова. Реакцию фронтенда на имя без определения я не проверял.

Других ссылок на удалённые или изменённые функции в `sonnet/s5` и `helper/s5` (lm2, c, h, sh, py) не нашёл.

## Мёртвое после п.2

`call_single` → `call_single_value` → `call_single_record` держат только друг друга (и эмиттер из п.2); в `tests/dyn`, `dev/acceptance`, `dev/pointer_forms/sonnet` других вызовов не видно. Удалить вместе с экспортами `[20]`, `[61]`, `[69]`. У `bind_fields_mode` значение `mode = 1` больше никто не передаёт.

## Оставить: это явный материал, а не неявное раскрытие

- `call(A C)`: `call_explicit` + `pair_structural_opened` (имя можно потом сменить).
- Структурный запуск `S(…)`, `launch_value` с поданными args: `bind_fields_mode`, `eval_structural_fields`.
- `receiver_bind` (`bind_fields`) — формы объявляющих получателей.
- `selection_applies` / `eval_selected`: при одном кандидате нужны для эффектов, при нескольких дают 3. В них и в `preflight_selection` `n = 0` не доходит (там бы вышло 3 вместо 5); прочих вызывающих `select_call` на это не проверял.

## Отдельно от fn/sub — решите, брать ли сейчас

- `call`: `call_record_reading` (`call_diagnosis`, `preflight_launch`, `receiver_opened`) всё ещё читает единственный actual двумя способами и отвечает 3. Семантика у таблицы `call` прямо говорит, что выбора чтениями «целиком/раскрыть» нет.
- `receiver_reading` — для `fncall`, а встроенные `fncall` и `sub` сняты нормой 2026-11-19.

## Контроли и ожидания (не запускались)

| Запись | Ожидание |
| --- | --- |
| `sum((1, 2))`, `sum(a, b)` required | 5 до эффектов; `sys\check` — диагностика 5 |
| `sum(1, 2)`, `sum((1), (2))` | 3 как значение суммы |
| `f((1 2))` при `@: x` | принят один actual — группа из двух |
| две `choose`, любой actual | 3; `S\[1]choose(…)` выбирает |
| `h((5))` | 5 как значение actual |

Прежние пробы `sys-check-opened-next`: `opened_ok` и `opened_bad` теперь по одной диагностике 5, `ambiguous` — 3. Мои `universal-controls.lm3` больше ничего не доказывают: 3 там дают уже сами одноимённые методы.

## Программы, ждущие старого поведения (кандидаты)

- Раскрытие: `selfbuild/tests/graph` — `construction_shape_presence`, `grouped_actual_contract` (`join((int: right 7))` — проверить отдельно, это ещё и объявление среди actual), `receiving_whole_read`, `receiving_whole_read_list`; `dev/pointer_forms/sonnet/s5/tests/graph/uninit_reference_places.lm3:27` `take(S)`; `p2911/sys-check-admission.lm3` `pair((1 2))` (вы его уже правите).
- Одноимённые методы верхнего уровня: 22 файла в `selfbuild/tests/graph`, 6 в `dev/names_p1_2/opus`, 6 в `dev/test_migration/haiku/part6/d53`, `sys-check-admission`. Не все обязательно зависят от выбора по типу.

Искал только записи `имя((…` и повторы `fn:`/`sub:` в первой колонке. Передачи вида `f(S)` по имени так не находятся — их покажет прогон.
