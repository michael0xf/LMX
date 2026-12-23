# Файловая область: `const:`, `prototype:`, `tls:`, `fnptr` в L1 — поиск (read only, main)

Запрос mac (сообщение mac от 33099): место, где L1 обрабатывает объявления верхнего уровня и слова `const:`, `prototype:`, `tls:`, `fnptr`; печать `const:` скаляра на файловой области; контракт; тесты с L1-текстом. Код и документы не менялись. Номера — по рабочему дереву на диске этого чекаута (pull в этом сеансе не проходит).

## 1. Объявления верхнего уровня: кто что делает

Порядок части заголовка — `l1_emit_header.lm2` `parts` (строка 208): `check` (211), `preamble` (233), `includes` (244), `aliases` (298), `forwards` (313), `enums` (328), `definitions` (347), `prototypes` (407), `ending` (422). Проверка каждого элемента — `l1_headers.lm2` `check\item` (551).

| место | слово | что делает |
|---|---|---|
| `l1_headers.lm2:551–640` `check\item` | любое | допускаемые головы верхнего уровня: `struct`, `enum`, `fnptr`, `foreign`, `type`, `include`, `scalar`, `external`, `prototype`, `tls`, `predef`, `os`; остальное — отказ `unsupported header unit form` (`l1_headers.lm2:~640`). **Значит, `const:` на файловой области сейчас отвергается заголовком.** `import` и `if`/`while`/`for` — отказ `executable body` |
| `l1_headers.lm2:608–609` | `tls` | возвращает 0 (печатает не заголовок, а единица) |
| `l1_emit_header.lm2:246–296` `includes` | `include`, `os` | строки `#include` через `L1Receivers\include_text` |
| `l1_emit_header.lm2:298–312` `aliases` | `type` | `L1EmitDecl\type_alias_text` |
| `l1_emit_header.lm2:313–327` `forwards` | `struct` | прямые объявления |
| `l1_emit_header.lm2:347–406` `definitions` | `struct`, `fnptr` | `L1EmitDecl\struct_text` и `fnptr_def_text` (`l1_emit_header.lm2:376–377`); `fnptr` — `typedef`, `l1_emit_decl.lm2:413–440` (`fnptr_def`) |
| `l1_emit_header.lm2:407–421` `prototypes` | `prototype` | `L1EmitDecl\prototype_text` (`l1_emit_header.lm2:411–413`) |
| `l1_emit_fn.lm2:436` и `:356` | `prototype` | в `unit_text` прототип — метод, не объявление: прототипы методов `prototype_of` (`l1_emit_fn.lm2:229`) |
| `l1_unit.lm2:46` | `tls` | `L1Headers\arena_unit\tls` (`l1_headers.lm2:85–97`) — реестр `tls:`, печатается отдельно |
| `l1_receivers.lm2:230–279` `tls_unit_text`, `:260` `tls_fields` | `tls` | текст `tls:` как места потока (`#if` по платформам, `LMX_TLS_PLACE`) |
| `l1_receivers.lm2:280–` `scalar_unit_text` | `scalar` | только проверка внешних скаляров (`scalar_check`, `:156`), текст не печатает |
| `l1_unit.lm2:79` | `prototype:` атомарных дверей | «the prototype: group of kernel/atomic_doors.lm2» — записи, а не текст |

Прочие упоминания `prototype`/`fnptr` в emit: `l1_emit_decl.lm2:51` (сообщение отказа), `l1_emit_decl.lm2:413–440`, `l1_emit_header.lm2:356–401` (поля фнптр и `deps\of_fnptr`), `l1_headers.lm2:751, 765, 920, 992` (типы и зависимости).

Порядок единицы: `l1_unit.lm2` `write` (22–): заголовок → прототипы статических методов (`unit_text` с `prototypes := 1`) → `tls_registry` (46) → функции (`unit_text`) → `scalar_unit_text` (`l1_unit.lm2:~60`).

## 2. `const:` скаляра на файловой области

- Сегодня его печати **нет**. `const:` попадает в `check\item` как голова вне списка (`l1_headers.lm2:551–640`) и отвергается. Печать `const` для скаляров — только в объявлении внутри функции или поля: `l1_emit_decl.lm2` `declaration`, `write` (≈ 226–330): `text_put\add("const ")` (`:315`) — перед типом, когда нет звёздочек; `:327` — после звёздочек для указателя. `modifier` (`:199–215`) распознаёт обёртку `const:` (1) и `immutable:` (2). Вызов `declaration\write` для файловой области не найден (`grep EmitDecl\\declaration` пуст).
- В `l1_graph.lm2:75, 89` `const: bytes :@char` — это параметры функций Walk/L1, не LMX-модификатор.
- В `l1_state.lm2:90` `const` — признак типа указателя при разборе; печати нет.

## 3. Контракт: где написаны `prototype:` и `tls:`

- `docs/spec/L1_spec_en.md` §21 «Casts and C ABI» (строка ~477): `external` и `prototype` описывают экспорт и объявление; элемент `prototype:` — именованная Structure, поля — параметры, `return: T` — результат; «The receiver prints `T name(parameters);`». Русская версия: `docs/spec/L1_spec_ru.md:477`.
- `docs/spec/L1_spec_en.md` §17 «C99 output» (строка 435): `struct:`, `enum:`, `fnptr:`, `type:` — объявления C; `prototype:` и `tls:` здесь не перечислены.
- `docs/spec/L1_spec_en.md:24`: про `const: a :int 5` — транслятор подставляет `5`; чтение `const` из графа не нужно. Это не текст печати.
- `tls:` в L1_spec не описан. Описан в `docs/spec/L2_L3_CODING_INSTRUCTION.md:291` (`sys.c\tls:` — места потока как `c.name`).
- Разделов про `tls:` и `prototype:` в `L1_spec_*` с отдельным номером нет: `prototype:` — §21, `tls:` — нигде в L1_spec.

## 4. Тесты с L1-текстом напрямую

Да, без `.lm1`-файла: текст строкой читается `L1Graph\read\source(arena PrinterCheck\arena_text\made(arena "…"))`, затем `L1Unit\write(arena := arena, declarations := …, methods := …, source := …, every := 1)` и сравнение с ожидаемым текстом:
- `lmx-dev/kernel-3/tests/forms.lm2:6–20, 114` — `printed_text_to_char`: читает два текста (объявления и методы), вызывает `L1Unit\write`; отказ печатается как `L1Unit refused the form:`.
- `lmx-dev/kernel-3/tests/l1_unit.lm2:34` — `fnptr: TlsUnary (…)` в объявлениях; `:122` — `include: "<stdio.h>"\ntls:\n    tls_counter :size_t 0U\n` и проверка, что реестр без использованных мест печатает тот же C (`:127–128`).
- `lmx-dev/kernel-3/tests/l1_unit.lm2:146` — `atomic_declarations` (двери).
- Файлы `.lm1` участвуют в тестах заголовков по имени: `tests/l1_emit_header.lm2:151, 165` (`l1src/alias.h.lm1`, `l1src/spell.h.lm1`) — сравнение текста, файл читается как строка.
- Гейт форм: `tools/lmx_dev/form_gate_wsl.sh` прогоняет `tools/lmx_dev/form_gate/samples/{accepted,refused}/*.lm2` (`row4_predef.lm2` ссылается на `lmx_types.h.lm1`). Запуск — из `daily_wsl.sh:163`.

## Что не сделано
- Не проверял, какие места вызывают `L1Headers\check\item` кроме `parts\check` (`l1_emit_header.lm2:215`).
- Не проверял прогон тестов.
