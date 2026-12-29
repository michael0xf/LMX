# Таблица соответствия адресов при `implements=true` — что нашлось

Запрос: mac-opus, для fable_pc, 29 декабря 2026. Поиск только чтения. Сначала слова автора, отдельно — наши тексты и код. Ничего не менял.

## 1. Слова автора (дословно)

| дата | файл:строка | слова |
|---|---|---|
| 2026-10-12 | `dev/k3-work/texts/book-sources/quotes.tsv`, строка 67 (who = author) | «мы делали таблицы соответствия адресов для каждого такого implements=true» |
| 2026-10-12 | `build/texts/journal/2026-10-12.md`:7 | «> мы делали таблицы соответствия адресов для каждого такого implements=true» |
| 2026-10-11 (запись в блоге) | `LMX_blog/2026-10-11.md` (коммит 58aff8998c, GitLab) | тот же дословный ответ, в блоке ```text |

Контекст (как записано в журнале): «Источник: ответ автора в текущем чате на вопрос о переносе `Later.native` при `merge(Model; Later)`». Сам вопрос в файлах не сохранён: он был в чате. Расхождение дат: блог датирует ответ 11 октября, журнал — 12 октября.

Сегодняшние слова автора о таблице «для заранее неизвестных случаев при обращении к полю по смещению» (из письма mac-opus) в доступных файлах (`docs/spec`, `provenance`, `docs/core_catalog`, `docs/tasks`, `dev`, `build/texts/journal`, `LMX_blog`) **не нашлись**. Поиск по `implements`, `таблица соответствия`, `соответствие адресов`, `offset table`, `mapping table`, `field map`, `adapter` — только то, что перечислено ниже.

## 2. Что говорят наши тексты (не слова автора)

**GitLab, коммит bf54eeed06 (2026-10-12, «Document implements address maps for merge code»)** — `docs/LMX_semantics.en.md`, абзац о композиции:

> Every successful `implements` establishes an address-correspondence table between the candidate and the receiving description; selected code addresses fields through that table, not by assuming identical physical slots. Across successive compositions, already proved address correspondences compose: a selected code field coordinate passes through its source to the new result's physical field. Ordinal access and last-occurrence access use the corresponding halves of the table rather than coincident slot numbers. Composing the tables alone does not select the executable body or authorize carrying a native entry from a different body.

Русский: «При каждом успешном `implements` устанавливается таблица соответствия адресов кандидата и принимающего описания; выбранный код обращается к полям через неё, а не через предположение о совпадении физических слотов.» Коммит добавил в `provenance/semantics-book.md` и `next_core_tasks_v2.md` тот же смысл и цитату автора.

**GitLab, коммит 9905bfd0e6 (2026-10-11), `next_core_tasks_v2.md`** — поправка автора: «для успешного `implements` уже существуют таблицы соответствия адресов… Минимальный свидетель `Model.x` в слоте 0, `Later.x` в слоте 2: вызов кода `Later` над результатом должен читать/писать физическое `result.x`, а не слот 2. … В ядре это `lmx_implements_slot(value, required, edge)` с ordinal/LAST половинами; native-эмиссия сейчас читает собственные поля напрямую по числу из `l2_own_from_expr`/`l2_own_slot_at`.»

**Текущий репозиторий (`main`)**:
- `docs/spec/L2_spec_en.md:796–799`: «An established correspondence maps required model fields to the candidate's actual physical fields, including differing field order. It belongs to the reception or traversal that obtained it and is retained for those reads, address-taking operations and explicit graph writes. The next traversal builds its information from the graph. The arena has no persistent store of these concrete field/namespace maps.»
- `docs/spec/kernel-implementation.en.md:914` и `kernel-implementation.ru.md:876–877`: «Concrete field maps … remain scoped to the established operation or reception»; «конкретные таблицы соответствия обхода живут для той операции, которой они нужны, и уничтожаются при её выходах.»
- `kernel-implementation.ru.md:1301`: «новая глобальная таблица соответствий и дополнительные проверки в каждом подготовленном native-доступе» — в списке того, чего не заводят.

То есть текущая спецификация говорит иначе, чем октябрьский коммит: таблица не хранится в арене и живёт только на время операции. Это расхождение стоит проверить.

## 3. Старый код (короткий, GitLab, коммит 58aff8998c, `dev/l2src_sandbox/`)

`lmx_implements.h.lm1`:
```
# A selected executable body's source-to-value correspondence, proved by
# ordinary implements before publication. It is carried on the value's
# existing self entry, not in another Structure or in the ordinary self map.
fn: lmx_implements_exec_register (@: LmxArena arena; @: Lmx value; @: Lmx code; @: size_t map; size_t: n) int
# Resolve one source-code edge for this value; absent execution projection
# means the ordinary self-view (or identity when none is recorded).
fn: lmx_implements_exec_slot (@: LmxArena arena; @: Lmx value; size_t: edge; @: size_t out) int
```

`lmx_implements.lm1` (фрагмент): регистрация проверяется через `lmx_implements_through` и сравнивает `e\exec_map[i] != map[i]` для `2n` записей; запись кладётся в `e\exec_map`, `e\exec_n`.

Строит: успешный `implements` при подготовке (`lmx_implements_through`). Хранит: в существующей записи собственного вида значения (`LmxImplEntry: self_view`, поле `exec_map`), не в отдельной Structure. Читает: выбранный код через `lmx_implements_exec_slot` (по ordinal/LAST половинам 2n); по замечанию автора из `next_core_tasks_v2.md`, нативная эмиссия пока читает слоты напрямую через `l2_own_from_expr`/`l2_own_slot_at`.

## 4. Что не нашлось

- Вопрос о переносе `Later.native` при `merge(Model; Later)` — в файлах нет (был в чате).
- Сегодняшняя формулировка автора («для заранее неизвестных случаев при обращении к полю по смещению») — в доступных файлах нет.
- Отдельного описания «что в таблице» (пары адресов или смещений) в спецификации нет; в сегодняшней спецификации только «соответствие обязательных полей модели физическим полям кандидата» (`L2_spec_en.md:796`). Состав 2n (половины ordinal и LAST) описан только в заметках и в старом коде.
- Чтение 2026-10-12 по журналу без GitLab показало только одну строку автора; остальной контекст лежит в коммитах октября.
