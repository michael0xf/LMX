# Вызов соседнего метода, объявленного ниже: что уже приготовлено

Sonnet, 30 ноября 2026. Правило 47 с исключением — [RULES.md](RULES.md). Основание — письмо Fable
`FABLE-OPUS-VISIBILITY-AT-CALL-20261130-01`. Здесь перечень; тексты и карточки не переписывались, прогонов не было.

## Отказные контроли, приготовленные Haiku

Расписка `../haiku/part6/forward/receipt-47.md`: контроль — прежний текст с коротким ранним именем, в расписке у него
`run answered 3`. Во всех четырёх вызывающий объявлен на уровне корня R0, не внутри Structure-владельца.

| контроль (`../haiku/part6/forward/`) | вызывающий → поздний сосед | карточка (`tests/l2/os_twins/`) |
| --- | --- | --- |
| calls_unit_below_unit.ctrl.lm2 | тело `os_run` → `helper` | B, Q18 |
| calls_unit_below_os.ctrl.lm2 | тело `os_run` под `os:` → `helper` | B, Q18 |
| named_call_below_unit.ctrl.lm2 | тело `Counter` → `os_bump` | B, Q18 |
| named_call_below_os.ctrl.lm2 | тело `Counter` под `os:` → `os_bump` | B, Q18 |

Классы даны по `../haiku/cards.tsv`. Расписка `receipt-47.md` позже ставит `calls_unit_below_unit` класс A
(положительный вариант с путём через `D`); `cards.tsv` этим не обновлён.

Рядом, без отказного контроля: `forward_header_unit`, `forward_header_os` (B, Q18; `early` → `os_twice`) и
`method_above_unit`, `method_above_os` (B, Q18; `early` → `os_twice`; у `method_above_unit` контроль уже проходит, 7).
Остальные ранние вызовы расписки (`root_colon_above_*`, `root_vertical_above_*`) — из CODE корня R0, исключение их не
касается.

Карточки называют пути `tests/l2/os_twins/`; после редакции `e35b03a4e` те же файлы лежат в
`tests/l2/history/call_data_revision_2026-11-30/os_twins/`, копии есть в `selfbuild/tests/os_twins/`.

## Вопрос Fable

Относится ли исключение к соседним методам, объявленным на уровне корня R0, как в этих программах, или только к
методам внутри DATA Structure-владельца (как `D\first` → `second`)?

## Прочие прежние тесты с этим случаем

`forward_sibling.py` ищет в прежних текстах `fn:`/`sub:`, тело которых коротким именем вызывает объявленный ниже сосед
того же уровня. Это поиск по тексту, а не разбор: список — кандидаты. Найдено 53 файла, в основном модульные тесты
`l2src/tests` и `dev/l2src_sandbox/tests` (карточек на них нет). В графовой и динамической части, где карточки есть:

- `selfbuild/tests/graph/computed_data_producer_shadow_caller.lm3` (`caller` → `outer`), B у Helper;
- `selfbuild/tests/dyn/source_occurrences.lm2` (`heads` → `branch_if` и другие), B у Helper;
- `selfbuild/tests/os/os_bodies.lm2` (B) и `os_walk_values.lm2` (A), карточки Haiku, вызовы внутри веток `os:`.

Ни один из них не приготовлен как отказной контроль этого случая.
