# SOL-SONNET-TRANSLATE-REVIEW-20261204-18 — обзор пути `sys\translate` (Sonnet → codex)

Только чтение: ничего не собирал и не запускал, отслеживаемые файлы и Git не трогал. `lmx_graph_run.lm2` `a473a6958ff23a37`, `l2_graph_emit.lm2` `ab28c7c4cd086160` — те же, что в стадии `stage-s5-sys-translate-20261204-022546`.

## 1. `return:` со значением в обычной Structure не эмитируется (из чтения, существенно)

- `lm_graph_emit_block`, ветвь `head = w_return` (`emit:2673–2687`): при значении `if: lmx_graph_has_result(g, code) = 0 → return: 5`.
- `has_result` истинно только для объекта `fn` (`lmx_graph_method` требует `fn_result`).
- У `Outer\Target` и `Indexed\[N]body` результат описан в DATA (`parent`), сами они не методы. Значит `translate` ответит `errors {code 5}` с пустым `l1`.
- Это расходится с ожиданиями `Trial\direct`, `stored`, `first`, `second`, `repeated` (и `bound`, если там дойдёт до эмиссии `return`). Если W4 покажет по ним DIFF — причина эта.

Вторая половина того же: даже после эмиссии `return` кадр entry0 не знает типа результата. `lmx_graph_work_open_data` для не-метода передаёт в `work_open_parts` `result = 0` и только `data_structure(data)`; `lmx_graph_result_type`/`result_reference` берут слово из `frame~result`. Интерпретатор делает иначе: `run_prepared` берёт `lmx_graph_structure_result(g, data, @result, @described)`.

**Исправление (то же правило, что у интерпретатора):**
- в `work_open_data` ветвь не-метода открывает кадр с `result`/`described` из `lmx_graph_structure_result(g, data, …)`;
- эмиттер считает «есть результат» для CODE, чей DATA (`code~parent`) его описывает — и в ветви `return`, и в хвосте `lm_graph_emit_method_body` (`return: %d`; сейчас для Structure с результатом падение мимо `return` будет успехом).

`work_open_data` — общий; других его пользователей с не-методом я не проверял.

## 2. `translate_body` пропускает отбор по получающему контексту (расхождение с `emit_program`)

- `emit_program` сначала зовёт `lm_graph_native_methods` (`emit:3074`): методы с `context_walk != 1` получают обходчика, 0 — отказ 2. Для кода файла отдельно `root_context := lm_graph_context_walk(…)` (`3085`): 0 → 2, `< 0` → `lmx_graph_run`.
- `translate_body` (`3287`) эмитирует нативные тела **всех** собранных методов и самой цели (`direct = 1`) без этой классификации.
- Комментарий дерева прямо говорит, что при неизвестном получающем контексте код выполняется обходчиком целиком. Конкретный неверный вывод я не получал.

**Исправление:** до эмиссии `lm_graph_native_methods(g, methods, @count)` и та же проверка контекста для цели. Какую ветвь обходчика дать цели в entry0 при `< 0` (`method_run_value` для не-метода я не проверял) — решать вам.

## 3. Проверено, правок не предлагаю

- **Изоляция пространства имён.** У `LmxGraphSpace` пять полей (`rows, count, cap, root, prior`) — `translation_open` переносит всё; строки копируются, новые объявления уходят с `space_pop`. Замены значения в существующей строке пространства на этом пути я не нашёл. Сборщик мусора видит обе цепочки.
- **Кадры вызывающего** остаются видимыми. Ваши пробы `bound`/`unbound` ждут именно это — считаю намеренным.
- **Исполнение.** Эмиттер не вызывает ни `eval`, ни запуск; `resolve` идёт с `prepare = 0`; статический допуск идёт по ветви `proof`. Producer, test и инициализаторы не запускаются.
- **Установка входов.** В пути нет `lmx_native_install` и не эмитируется `l2_program_build`; свежее пространство не открывает `receivers_open`/`system_open`. Единственное: обход объявлений может создать временные объекты методов, а `fn_make` делает им `lmx_native_bind` с дескриптором объявления.
- **ABI.** entry0 `(owner, refs, nargs, dest, out, arena, code, input, result)`: DATA = `owner`, CODE = `code`; завершение через `work_finish` и `lmx_call_result_value` — как у прочих методов.
- **`{l1, errors}`.** Результат ставится в ячейку до наполнения; массив длины 0 допустим (при `count = 0` память под ячейки не берётся); `methods` держатся строками свежего пространства до конца эмиссии; различие «нет ресурса» / «диагностика» выдержано. Временный файл закрывается и удаляется на всех путях.

## Мелочи

- Отказ эмиттера из-за памяти (статус 1 при `resource = 0`) попадёт в `errors` как `code 1`.
- `sys\check` по-прежнему делит пространство вызывающего (`space_open`), в отличие от `translate`. Это прежнее поведение.
- `check_system_check.py` проверяет в тексте только подстроку `fn: lm_graph_method0`; сам L1 не транслируется. Прогон `translate-direct.lm1` через `l1trans` и `gcc -c` проверил бы ABI по-настоящему.
