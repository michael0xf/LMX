# S0, строка 13: неоднозначность `call(C)` уже есть

Sonnet, 29 ноября 2026, поручение `OPUS-SONNET-S0-ROW13-20261129-15`. Кода не менял,
сборок не делал. Связка прогонов та же, что в [S0-CONTROLS](S0-CONTROLS.md).

Исходники — `selfbuild/src/l2src/lmx_graph_run.lm2`; номера строк ниже без имени файла
относятся к нему.

## Итог

- Строка 13 выполняется: `call(Pair)` отвечает 3 до эффектов, когда поля `Pair`
  подходят к `call(args code)`.
- Мой вывод «строка 13 не выполняется» в первой редакции S0-CONTROLS был неверен.
- Неверной была проба: оба поля `d_row13` — записи присваивания, а такие поля к
  `[args, code]` не привязываются.
- Менять общий выбор не нужно, и по этой строке S0 срезом кода не становится.

## Прогоны

Программы — [row13/](row13/), выходы и трассы — `build2/sonnet-s0/row13-01/`.

| Проба | `Pair` и вызов | Ответ | `a`, `b` |
| --- | --- | --- | --- |
| `row13/d_row13d` | `@: Pair ((int: x 2); (Counter\a := 1))`, `call(Pair)`, затем `Counter\b := 1` | 3 | 0, 0 |
| `row13/d_group` | та же группа, записанная прямо в `call(…)` | 3 | 0, 0 |
| `row13/d_row14d` | та же `Pair`, `call(code := Pair)`, затем `Counter\b := 1` | выход 0 | 0, 1 |
| `s0/d_row13` | поля — два присваивания, `call(Pair)` | выход 0 | 1, 1 |
| `s0/d_row13c` | поля — `First:` и `Second:`, `call(Pair)` | 3 | 0, 0 |
| `s0/d_row14b` | поля — `Args:` и присваивание, `call(code := Pair)` | 3 | 0, 0 |

В графовом наборе строка 13 уже представлена: `declsel_c02` (две ссылки полями),
`call_computed_single_ambiguity` (значение, полученное исполнением); строки «W и E
подходят одному объявлению» — `declsel_c11`, `declsel_c12`. Эти четыре строки в этом
поручении я не прогонял.

Трасса `d_row13d`:

```text
lmx_graph_application_head head_name Main head_expr -
lmx_graph_operand_read name Main
    <- lmx_graph_operand_read returns 0
    <- lmx_graph_application_head returns 0
lmx_graph_eval_explicit_call_value 
lmx_graph_receiver_form_of expression call{Pair}
    <- lmx_graph_receiver_form_of returns 0x15612dcf520 status 0
lmx_graph_call_record_reading head call expression call{Pair}
lmx_graph_operand_read name Pair
    <- lmx_graph_operand_read returns 0
lmx_graph_receiver_opened head call value kind6
lmx_graph_receiver_form_of expression {{{1}}; {{1}}}
    <- lmx_graph_receiver_form_of returns 0x15612dcf9e0 status 0
lmx_graph_field_structure field {{kind1}}
    <- lmx_graph_field_structure returns 1
lmx_graph_field_structure field {{{3}}}
    <- lmx_graph_field_structure returns 1
    <- lmx_graph_receiver_opened returns 1
    <- lmx_graph_call_record_reading returns 3
    <- lmx_graph_eval_explicit_call_value returns 3
exit 1
```

## 1. Выбор формы записи `call`

- Две формы `call` — отдельные объявления: `[code]` создаётся в строке 10174, `[args, code]` — в 10176.
- `lmx_graph_eval_explicit_call_value` (8089) сначала привязывает записанные фактические к формам вызовом `lmx_graph_launch_formals` (8123).
- `lmx_graph_launch_formals` (6886) зовёт общий связыватель `lmx_graph_receiver_form_of` (6906).
- Связыватель берёт первую форму, все формальные которой даны без остатка (10516–10535), поэтому один позиционный фактический даёт `[code]`.
- Затем вызывается `lmx_graph_call_record_reading` с признаком «запись W привязалась» (8124).
- Раскрытое чтение E при одном фактическом взвешивается: `lmx_graph_call_record_reading` (8007) зовёт `lmx_graph_receiver_opened` (8023).
- `lmx_graph_receiver_opened` (7937) привязывает поля Structure к формам того же ресивера тем же связывателем (7961).
- Он требует, чтобы каждое поле, кроме формального `return`, было Structure (7964–7968).
- При успехе `lmx_graph_call_record_reading` отвечает 3 (8025).
- Ответ 3 становится ответом вызова (8125–8126), цикл операндов не начинается (8130), `lmx_graph_call_explicit` не зовётся (8171).
- E не взвешивается, когда W не привязалась или фактических не один (8012–8013), и когда фактический назван (8015–8016).
- Фактический с эффектом не исполняется: ответ 5 или 3 даётся по описанию (8017–8020).

Почему `d_row13` исполнился:

- Поле `Counter\a := 1` связыватель читает как именованный фактический, потому что это запись `:=` (3249–3250).
- Имя берётся из второго элемента записи (3251); у пути это не слово, и связыватель отвечает 5 (3252–3253).
- `lmx_graph_receiver_form_of` по полям `Pair` вернул 0 со статусом 5, `lmx_graph_receiver_opened` — 0 (трасса `d_row13`).
- Остаётся одно чтение W, и `Pair` исполняется.

## 2. Взвешивание W против E в остальных вызовах

- Вызов имени с объявлениями `fn`/`sub` идёт в `lmx_graph_eval_selected` (7549), когда это велит `lmx_graph_selection_applies` (11375).
- Кандидатов даёт `lmx_graph_call_candidates` (6986).
- Считает `lmx_graph_select_call` (7424): чтений два, когда единственный фактический — Structure не из вызываемых (7444–7447).
- Каждый кандидат проверяется в каждом чтении (7459–7476): W — `lmx_graph_pair_written` (7090), E — `lmx_graph_pair_opened` (7189).
- Больше одной допущенной пары — 3 (7491–7492); всё это происходит до исполнения фактических.
- Структурный вызов `C(A)` считает в `lmx_graph_eval_structural` (7619): W — `lmx_graph_pair_structural` (7681), E — `lmx_graph_pair_structural_opened` (7690), две пары — 3 (7700–7701).
- Запись `call` через эти счётчики не идёт: оба её чтения считает сама `lmx_graph_call_record_reading` (8007).
- Транслятор спрашивает то же: `lm_graph_call_record_reading` (`l2_graph_tool.lm2:943–947`) зовёт `lmx_graph_call_diagnosis` (8033), а тот — `lmx_graph_call_record_reading` (8061).

## 3. Чтения, которые требует норма

Источники: [структурный вызов](../../../docs/spec/L2_spec_ru.md#structural-call),
[выбор объявления](../../../docs/spec/LMX_semantics.ru.md#declaration-selection),
[таблица примеров](../../../docs/spec/LMX_semantics.ru.md#selection-examples).

| Запись | Кандидаты по норме | Где в коде |
| --- | --- | --- |
| `call(C)` | `[code]` в чтении W; `[code]` в E, когда у `C` одно подходящее поле; `[args, code]` в E, когда их два | 8123, 8023–8025 |
| `call(code := C)` | только `[code]` в W: названный фактический E не имеет, а `[args, code]` требует `args` | 8015–8016 |
| `call(A C)` | только `[args, code]` в W: E бывает лишь при одном фактическом | 8012–8013 |

Для `call(C)` больше одного допущенного кандидата — неоднозначность.

## 4. Откуда ответ 3 в `d_row13c` и `d_row14b`

- В `d_row13c` поле `First:` — именованная запись, и `lmx_graph_field_structure` (7906) судит её как вызов (7915–7919).
- Имя `First` из области вызова не разрешается, поле — не Structure, E отклонено, остаётся W.
- Выбранная `Pair` исполняется, и первая её запись `First:` исполняется как вызов головы `First`.
- `lmx_graph_application_head` читает имя головы (6943), `lmx_graph_operand_read` (1594) значения не находит и отвечает 3 (1625–1626).
- В `d_row14b` то же с головой `Args`; E там не взвешивалось, потому что фактический назван.
- Это ответ «имя головы не найдено», а не неоднозначность.

Трасса `d_row13c`:

```text
lmx_graph_application_head head_name Main head_expr -
lmx_graph_operand_read name Main
    <- lmx_graph_operand_read returns 0
    <- lmx_graph_application_head returns 0
lmx_graph_eval_explicit_call_value 
lmx_graph_receiver_form_of expression call{Pair}
    <- lmx_graph_receiver_form_of returns 0x24056da5ab0 status 0
lmx_graph_call_record_reading head call expression call{Pair}
lmx_graph_operand_read name Pair
    <- lmx_graph_operand_read returns 0
lmx_graph_receiver_opened head call value Pair{First{kind1}; Second{{3}}}
lmx_graph_receiver_form_of expression Pair{First{kind1}; Second{{3}}}
    <- lmx_graph_receiver_form_of returns 0x24056daf170 status 0
lmx_graph_field_structure field First{kind1}
    <- lmx_graph_field_structure returns 0
    <- lmx_graph_receiver_opened returns 0
    <- lmx_graph_call_record_reading returns 0
lmx_graph_operand_read name Pair
    <- lmx_graph_operand_read returns 0
lmx_graph_call_explicit chosen Pair{First{kind1}; Second{{3}}}
lmx_graph_application_head head_name First head_expr -
lmx_graph_operand_read name First
    <- lmx_graph_operand_read returns 3
    <- lmx_graph_application_head returns 3
    <- lmx_graph_call_explicit returns 3
    <- lmx_graph_eval_explicit_call_value returns 3
exit 1
```

## Что не проверено

- Пробы `row13/` прогнаны только интерпретатором: по поручению сборок нет, поэтому
  native и forced для них не проверены.
- Норма разделов выше прямо не говорит, может ли запись присваивания служить полем,
  подходящим к `code` или `args`; ядро её не допускает.
- Раскрытие отказывает цели, которая является вызываемым (7951, 7207, 7363); пробы на
  это я не делал.
- В `d_row14d` присваивание внутри поля-группы не исполнилось (`a` 0); норму для
  группы в позиции оператора я не проверял.

## Наименьшее изменение

Изменения общего выбора не требуется. Предлагаю только добавить пару
`row13/d_row13d` и `row13/d_row14d` строками графового набора, если конкретная
`Structure` с двумя группами нужна отдельным пином к `declsel_c02`.
