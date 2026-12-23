# Имя в DATA ссылается вперёд? Слова автора, книга, подсчёт

Запрос fable_pc. Только чтение. Факты с путями и строками; решений не принимаю.

Скрипт подсчёта: `dev/k3-work/finder/forward_ref_count.py` (вывод: `dev/k3-work/finder/FORWARD-REFERENCE-RESULT.txt`). Запуск: `.venv/lmx-dev/Scripts/python.exe -I dev/k3-work/finder/forward_ref_count.py`.

## A. Слова книги и автора

### Книга (`html/LMX_semantics.en.md`)

- `:847` — «A declaration introduces a name; a use does not. DATA declarations become visible in order at their lexical level.»
- `:853` — «A method described earlier in DATA can use a later sibling after that DATA has been completed before the method's execution. This does not permit an earlier direct DATA atom to refer forward to a declaration not yet visible, nor make a future CODE local available before its declaration is reached.»
- `:856` — «A direct reference atom can resolve backward and upward through the visible lexical tree, including self and ancestors. An explicit path starting from an already available object can reach a later field of that object; the path's first segment must already be available. An unresolved word does not retroactively become a reference because a matching declaration later appears.»
- `:463` — «An unresolved B in `A: B` does not become a reference merely because B is declared later; available bases and explicit paths con…» (строка обрезана при выводе; полный текст — `html/LMX_semantics.en.md:463`).
- `:3635` — «A future declaration is not hoisted before its source position.»
- `:3581` — «B needs no forwarding declaration for a name it does not consume.» (цепочка вызовов, не DATA)

`html/LMX_grammar.en.md`: прямых предложений о «позже объявленном» имени не найдено (поиск: forward, later, before its, not yet).

### Спецификация (`docs/spec`, не книга, но та же норма)

- `docs/spec/LMX_semantics.en.md:1532` — «A method described earlier may call a sibling method described later once the owning DATA is complete … It does not make an early DATA value reference such as `A: B` resolve before `B` is declared, expose future CODE locals, or add a forward initialization pass.»
- `docs/spec/LMX_semantics.en.md:1553` — «The clean graph allows direct reference atoms only backward and upward along the lexical tree … resolution refuses a forward reference atom.»
- `docs/spec/LMX_semantics.en.md:1555` — «So a forward reference is made by a transition: select oneself or any lexical ancestor and reach the needed field through `\`, for example `me\(3)field`.»
- `docs/spec/LMX_semantics_guide.en.md:833` — «Previously written code does not resolve a bare name to a later declaration; a written forward reference …»
- `docs/spec/implementation-notes.en.md:2000` — «A written forward reference …» (та же норма, без отдельного правила)
- `docs/spec/L2_spec_en.md:617` — «A method's body is consumed after its owner's DATA has been completed. It may therefore use a sibling declared later in that DATA … This does not make a later declaration available to an earlier direct DATA reference atom.»

### Слова автора

Индексы: `dev/k3-work/finder/AUTHOR-WORDS.md` (строки 76, 236), `dev/k3-work/mac-finder/AUTHOR-WORDS.md` (раздел 4). Текущий `LMX_blog/`:

- `LMX_blog/2026-11-29-lexical-name-visibility.md:9` — «чистый граф позволяет непосредственные ссылки-атомы только по лексическому дереву назад и вверх.» (подтверждено)
- `LMX_blog/2026-11-29-lexical-name-visibility.md:13` — «Можно выбрать какой угодно лексический предок и так же пройтись по дереву веред» (подтверждено; «веред» — опечатка в тексте автора, цитата дословная)
- `LMX_blog/2026-12-02-structures-are-data.md:52` — «То есть отсылка назад и вверх (область видимости) и логика переходов по узлам "\" это грамматика, но в грамматике не запрещены неизвестные атомы» (подтверждено)
- `LMX_blog/2026-12-16-elementary-structures-one-pass-reader.md:14` — «элементарный однопроходных парсер с видимостью назад и вверх(!!!!).» (подтверждено)
- `LMX_blog/2026-12-06-no-locks-in-arenas.md:53, 57, 61` — «не ищите с конца» (о `parent`, не о DATA; подтверждено)
- `LMX_blog/q/coder-self-answers-20261212.md:292` — «имени, в том числе вперёд; имя, которое никуда не разрешается, — существующий отказ неизвестного имени.» Это слова агента (coder), не автора; помечаю как чужие.
- `LMX_blog/q/coder-self-answers-20261212.md:437` — «значение читает запись, объявленную раньше; позже объявленная запись ему недоступна, второго прохода и опережающей инициализации нет» — слова агента, в тексте про норму.

Слов «вперёд», «forward», «ещё не объявлен», «взаимные ссылки», «объявлен позже» от автора в `LMX_blog/` не найдено (поиск по всем трём формам). Журнал до 2 декабря (`git show 3324c44b8^`): тех же слов нет.

## B. Подсчёт в коде

Объединённый текст: `lmx-dev/kernel-3/kernel/*.lm2` в байтовом порядке имён (99 файлов; `tool.lm2`, `folder_name_text_index`, строки 134–150: «every source … in the order of their names compared as bytes»). Тесты (`lmx-dev/kernel-3/tests/*.lm2`, 329 файлов) — каждый отдельно: тест — свой текст, соединения не видно. Тесты акцептанса не разобраны отдельно: в их таблице нет указания на соединение.

**Честная оговорка о DATA и CODE.** Скрипт относит к CODE строки под заголовками `run:` и управляющими словами (`if`, `while`, `else`, `until`, `for`, `each`, `retryable`, `catch`, `finally`, `return`). Этого недостаточно: локальные `x :@T expr` внутри кода без управляющего слова считаются DATA (пример: `graph_put.lm2:719 value :longlong`, `l1_emit_decl.lm2:454 first :@@ L1Headers\cells\nth(...)`). Поэтому счёт пункта 2 ниже — верхняя граница; настоящий DATA-список нужно сверять вручную.

Счётчики (kernel, joined):

| пункт | счёт | примечание |
|---|---|---|
| 1. DATA, TYPE объявлен позже в том же или внешнем уровне того же файла | **16** | все в `layout.lm2` (C-раскладки группы `layout:`) |
| 2. TYPE объявлен позже в другом файле (объединённый текст) | **1720** | 1695 из них — TYPE из `layout.lm2` (`KernelLmx`, `KernelArena`, …); 25 — из других файлов |
| 3. `import: @X`, X объявлен позже | **39** строк | distinct X: **1** (`layout`) |
| «не сказано» (not told) | **2** (kernel), **3** (tests) | см. ниже |

Тесты: DATA-имя со ссылкой вперёд внутри файла — 0; «не сказано» — 3.

### Пункт 1: 16 строк (все)

| файл:строка | объявление | TYPE | объявлен |
|---|---|---|---|
| layout.lm2:112 | arena :@KernelArena, scratch :@KernelArena | KernelArena | layout.lm2:180 |
| layout.lm2:125 | arena :@KernelArena, scratch :@KernelArena | KernelArena | layout.lm2:180 |
| layout.lm2:126 | open :@ReadList | ReadList | layout.lm2:145 |
| layout.lm2:129 | template :@OperationList | OperationList | layout.lm2:616 |
| layout.lm2:152 | ops :@OperationList | OperationList | layout.lm2:616 |
| layout.lm2:186 | context :@KernelContext | KernelContext | layout.lm2:225 |
| layout.lm2:190 | pages :@KernelPages | KernelPages | layout.lm2:193 |
| layout.lm2:426 | signs :@OperationList | OperationList | layout.lm2:616 |
| layout.lm2:463 | body :@LowerText | LowerText | layout.lm2:965 |
| layout.lm2:574 | list :@OperationList | OperationList | layout.lm2:616 |
| layout.lm2:575 | frame :@InterpreterFrame | InterpreterFrame | layout.lm2:595 |
| layout.lm2:588 | names :@WalkState | WalkState | layout.lm2:760 |
| layout.lm2:781 | rows :@LowerText | LowerText | layout.lm2:965 |
| layout.lm2:798 | unit :@LowerText | LowerText | layout.lm2:965 |
| layout.lm2:867 | graph_text :@LowerText | LowerText | layout.lm2:965 |
| layout.lm2:928 | heads :@LowerText | LowerText | layout.lm2:965 |

### Пункт 2: примеры вне layout.lm2 (20 из 25)

| файл:строка | объявление | TYPE | объявлен в |
|---|---|---|---|
| graph_put.lm2:719 | value :longlong | longlong | static.lm2:828 |
| graph_put.lm2:779 | value :wchar_t | wchar_t | literal.lm2:370 |
| graph_tool.lm2:323 | value :longlong | longlong | static.lm2:828 |
| interpreter.lm2:483 | whole_part :longlong (cast: (longlong) value\real) | longlong | static.lm2:828 |
| l1_emit_decl.lm2:454 | first :@@ L1Headers\cells\nth(arena value 0U) | L1Headers | l1_headers.lm2:8 |
| l1_emit_decl.lm2:463 | part :@@ L1Headers\cells\nth(arena value at) | L1Headers | l1_headers.lm2:8 |
| l1_emit_expr.lm2:1353 | cell :@@ L1Graph\slot_at\address(list index) | L1Graph | l1_graph.lm2:9 |
| l1_emit_expr.lm2:1367 | cell :@@ L1Graph\slot_at\address(list index) | L1Graph | l1_graph.lm2:9 |
| l1_emit_expr.lm2:1431 | call_cell :@@ L1Graph\slot_at\address(list call) | L1Graph | l1_graph.lm2:9 |
| l1_emit_expr.lm2:1433 | child_slot :@@ L1Graph\slot_at\address(call_value 0U) | L1Graph | l1_graph.lm2:9 |
| l1_emit_expr.lm2:1468 | child_slot :@@ L1Graph\slot_at\address(value 0U) | L1Graph | l1_graph.lm2:9 |
| l1_emit_expr.lm2:1485 | child_slot :@@ L1Graph\slot_at\address(value 0U) | L1Graph | l1_graph.lm2:9 |
| l1_emit_header.lm2:152 | item :@@ L1Headers\cells\nth(arena fields at) | L1Headers | l1_headers.lm2:8 |
| l1_emit_header.lm2:161 | params_cell :@@ L1Headers\cells\nth(arena value 1U) | L1Headers | l1_headers.lm2:8 |
| l1_emit_header.lm2:174 | ret_cell :@@ L1Headers\cells\nth(arena value 2U) | L1Headers | l1_headers.lm2:8 |
| l1_emit_header.lm2:213 | item :@@ L1Headers\top\nth(arena unit 0U) | L1Headers | l1_headers.lm2:8 |
| l1_emit_header.lm2:246 | item :@@ L1Headers\top\nth(arena unit 0U) | L1Headers | l1_headers.lm2:8 |
| l1_emit_header.lm2:300 | item :@@ L1Headers\top\nth(arena unit 0U) | L1Headers | l1_headers.lm2:8 |
| l1_emit_header.lm2:315 | item :@@ L1Headers\top\nth(arena unit 0U) | L1Headers | l1_headers.lm2:8 |
| l1_emit_header.lm2:330 | item :@@ L1Headers\top\nth(arena unit 0U) | L1Headers | l1_headers.lm2:8 |

Пункт 2, всего вне layout.lm2: 25. Из них TYPE `L1Headers` (12, из `l1_headers.lm2`), `L1Graph` (8, из `l1_graph.lm2`), `longlong` (3, из `static.lm2`), `wchar_t` (1, из `literal.lm2`), `Walk` (1, из `walk.lm2`).

### Пункт 3: import: @layout (39 строк)

- address_table.lm2:7 `import: @layout` (layout объявлен в layout.lm2:5)
- admission.lm2:10 `import: @layout @numbers` (layout объявлен в layout.lm2:5)
- arena.lm2:7 `import: @layout` (layout объявлен в layout.lm2:5)
- array_commit.lm2:7 `import: @layout` (layout объявлен в layout.lm2:5)
- array_snapshot.lm2:7 `import: @layout` (layout объявлен в layout.lm2:5)
- arrays.lm2:5 `import: @layout` (layout объявлен в layout.lm2:5)
- builder.lm2:10 `import: @layout` (layout объявлен в layout.lm2:5)
- callback.lm2:7 `import: @layout` (layout объявлен в layout.lm2:5)
- calls.lm2:3 `import: @layout` (layout объявлен в layout.lm2:5)
- cdoor.lm2:4 `import: @layout` (layout объявлен в layout.lm2:5)
- checkpoint.lm2:5 `import: @layout` (layout объявлен в layout.lm2:5)
- child.lm2:3 `import: @layout` (layout объявлен в layout.lm2:5)
- collection.lm2:7 `import: @layout` (layout объявлен в layout.lm2:5)
- conversion_index.lm2:6 `import: @layout` (layout объявлен в layout.lm2:5)
- conversion_table.lm2:14 `import: @layout` (layout объявлен в layout.lm2:5)
- deliver.lm2:3 `import: @layout` (layout объявлен в layout.lm2:5)
- execution_roots.lm2:3 `import: @layout` (layout объявлен в layout.lm2:5)
- executor.lm2:3 `import: @layout` (layout объявлен в layout.lm2:5)
- executor_mail.lm2:7 `import: @layout` (layout объявлен в layout.lm2:5)
- fold.lm2:34 `import: @layout` (layout объявлен в layout.lm2:5)
- frame_types.lm2:10 `import: @layout` (layout объявлен в layout.lm2:5)
- graph.lm2:5 `import: @layout` (layout объявлен в layout.lm2:5)
- graph_put.lm2:22 `import: @layout` (layout объявлен в layout.lm2:5)
- graph_tool.lm2:17 `import: @layout` (layout объявлен в layout.lm2:5)
- graph_transfer.lm2:9 `import: @layout` (layout объявлен в layout.lm2:5)
- graph_walk.lm2:8 `import: @layout` (layout объявлен в layout.lm2:5)
- interpreter.lm2:13 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_emit_decl.lm2:15 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_emit_expr.lm2:16 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_emit_fn.lm2:10 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_emit_header.lm2:12 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_emit_stmt.lm2:11 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_graph.lm2:10 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_headers.lm2:9 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_path.lm2:8 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_receivers.lm2:11 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_state.lm2:8 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_text.lm2:8 `import: @layout` (layout объявлен в layout.lm2:5)
- l1_unit.lm2:10 `import: @layout` (layout объявлен в layout.lm2:5)

Distinct X: layout (один).

### Не сказано (not told)

- kernel: literal.lm2:193 `units :@wchar_t` — declared later in file, not in a visible container
- kernel: types.lm2:584 `rank_address :@ rank` — declared later in file, not in a visible container
- tests: array_snapshot_reason.lm2:50 `storage :@ source\storage` — declared later in file, not in a visible container
- tests: ownership.lm2:619 `absent :@ slots[2]` — declared later in file, not in a visible container
- tests: signed_numbers.lm2:12 `wide_edge :longlong -9223372036854775808` — declared later in file, not in a visible container

## Что не сделано

- DATA/CODE разделены эвристикой (см. выше): ручной просмотр пункта 2 не сделан.
- Тесты акцептанса отдельно не разобраны (соединения не видно).
- Цепочка `import: @X` вне `layout` не проверялась отдельно (в тексте только `layout`).
