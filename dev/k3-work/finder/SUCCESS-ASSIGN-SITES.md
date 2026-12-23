# Присвоение `success := 1` и имена клеток Thread: где ядро это решает (main, `lmx-dev/kernel-3/kernel`)

Запрос fifth. Только чтение; код не менял. Номера строк по текущему `main`; «цепочка» — заголовки методов по отступам.

## 1. Walk: `name := value`, где имя нигде не объявлено

| место | метод (цепочка) | что делает |
|---|---|---|
| `walk.lm2:8277–8281` | `state_slot_out_to_int › word` | имя не найдено по одному уровню (`seen != 1`) → `state_word_to_int\undeclared` → **`refuse "the name is not declared"`** (8280); иначе `note "name"` (8281) |
| `walk.lm2:11257–11258` | `state_slot_text_to_int › named` | то же для имени, которое никто не разрешил (`seen = 0`) → **`refuse "the name is not declared"`** (11258); проверка на «слово после `c.`» — 11255–11256 |
| `walk.lm2:8268–8270` | `state_slot_out_to_int › word` | `names_no_type` (имя типа без типа) → `refuse "the TYPE of the place names nothing"` |
| `walk.lm2:1858` | `state_many_size_text_to_int › held` | левая часть присваивания, которая не место → `refuse "the left side of an assignment is a place …"` |
| `walk.lm2:3369–3381` | `state_form_to_int › note` | общий механизм «форма не записана»: первая форма пишется в `state\form`, имя — `state\form_name := state\wanted` (3377) |

**Текст «a form is not written yet: name <n>» для присваивания** собирает `unit.lm2:1467–1476` (`refuse`): префикс `a form is not written yet: ` (1470), форма, затем имя `state\form_name` (1472–1474). Ветка `note "name"` (8281) даёт именно такую форму; ветка `refuse "the name is not declared"` (8280, 11258) — отказ с текстом правила, без «not written yet».

**Модель для «это клетка Thread»:** в walk есть три слова, которые именуют что-то у текущего Thread или системы, и каждое обработано отдельной веткой:
- `parent` — `walk.lm2:8349–8350` (метка вызова `parent` → `queried()`), `8474–8482` (`queried`: длина пути 1, иначе `note "call_parent"`/`"depth"`);
- `throws` — `walk.lm2:5706–5707` (`listing`), `13301`, `13446` (`Names\arena_bytes_count\intern(arena "throws" 6U)`), `interpreter.lm2:1281` (пропуск при `throws`);
- `sys.endturn` — не в walk, а в `interpreter.lm2:1471–1472`: `Printer\arena_name_word\equals(arena word "sys.endturn") && length(holder) = 0U` → `Interpreter\flows\ended`.

Для `running` и `success` **нет ни одной ветки в walk.lm2 и interpreter.lm2** (поиск `"running"`, `"success"` в кавычках пуст). Поля есть только в `layout.lm2:279` (MessageFields: `running`, `success`, `handoff_ready`) и `layout.lm2:282` (ThreadFields: то же). Ближайшая модель «клетка Thread, видимая из кода» — `sys.*` (`Walk\lmx_system_to_int\is` и `Walk\state_sys_to_ref_lmx\method`, `walk.lm2:8352–8354`) плюс `parent`.

## 2. Interpreter: «запись в то, что не место активации»

| место | метод (цепочка) | что делает |
|---|---|---|
| `interpreter.lm2:1771–1773` | `state_slot_to_int › targeted` | имя не найдено среди мест активации (`found = 0`) → **`refuse "a write to what is no place of an activation is not interpreted yet"`** (1773) |
| `interpreter.lm2:1846–1848` | `state_slot_to_int › addressed` | то же для адреса: `"the address of what is no place of an activation is not interpreted yet"` (1848) |
| `interpreter.lm2:1751–1843` | `state_slot_to_int › targeted` (поиск) | имя ищется `Names\arena_slot\lookup`; `state_name_to_ref_ref\visible` возвращает место (см. строку 1843; до этого — ветка `single` через `state_name_to_int\selected`, если не `flows\next`) |

Цепочка для `targeted` и `addressed`: `state_slot_to_int` → (`targeted`, `addressed`). Место выбирается по `Names\arena_slot\lookup` и `state_name_to_ref_ref\visible` (строка 1843).

## 3. Где ядро ставит флаг `success` сегодня

Запись `1` в `success`:

| место | метод (цепочка) | что пишет |
|---|---|---|
| `post.lm2:443` | `Post › arena_target › received` | `Memory\flag_value\store(message\success 1)` — **только** для обычного письма (`Message\item_to_int\is_message(target) && is_thread(target) = 0`); это единственная запись `1` в `success` в ядре |

Записи `0` или присвоения `success := …` из программы в ядре **нет**: `message.lm2:105` и `service.lm2:221` создают поле `success` (`make(arena 0)`), `thread.lm2`, `stub.lm2`, `executor.lm2`, `child.lm2` поле не пишут.

Чтения:

| место | метод (цепочка) | что читает |
|---|---|---|
| `thread.lm2:479`, `:499` | `Thread › …enter / …` (`Memory\flag\load(fields\running) = 0 \|\| …success != 0`) | остановка |
| `thread.lm2:520` | `Thread › item_to_int › retire` | копирует `success` в запись службы `(entry\success)@` |
| `turn.lm2:12–16` | `turn › item_to_int › successful` | `running = 0 && success = 0` → 0; иначе 1 |
| `turn.lm2:20–32` | `turn › item_to_int › finish` | `item_to_int\successful`; при `body_status != 0` → `success := 0` (локальная переменная, 30) |
| `executor.lm2:156–162` | `Executor › root_end › success` | запись службы `facts\success`, иначе `Memory\flag\load(root\success)` |
| `executor.lm2:226` | `item_entry › run` (цикл R0) | `root_end\success(thread) = 0` |
| `executor_mail.lm2:277` | `… r0\success` | чтение |
| `settle.lm2:121` | `… success :int Memory\flag\load(fields\success)` | чтение |
| `orphan.lm2:169` | `Orphan › maintain` | `Memory\flag\load(thread\success) != 0` |

**Есть ли метод «текущий Thread успешен»?** В `thread.lm2` и `turn.lm2` такого метода **нет**. Ближайшее: `turn.lm2:12` `successful` (только читает оба флага и возвращает 0/1), `turn.lm2:20` `finish` (использует `successful`). Установки `success` для текущего Thread нет; поэтому книга «`success = 1` stops the Thread at the end of the turn» (`LMX_semantics.en.md:2974–2975`) в ядре не имеет точки записи для Thread, только для письма (`post.lm2:443`).

## Одной строкой

Walk отказывает именам без объявления («the name is not declared», `walk.lm2:8280`, `11258`) и даёт форму «not written yet» через `note` (`walk.lm2:8281`); interpreter отказывает записи вне мест активации (`interpreter.lm2:1773`); единственная запись `success := 1` в ядре — `post.lm2:443` для письма; для Thread метода установки нет, `turn.lm2:12` только читает.
