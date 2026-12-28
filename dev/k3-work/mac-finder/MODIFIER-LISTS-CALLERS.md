# Вызовы групп `head_address` и `arena_head_address` и таблицы меток ядра

Задание mac-opus: доказать, что `lmx-dev/kernel-3/kernel/modifiers.lm2` :46–100 не вызывает никто, прежде чем вырезать группы `head_address` (метод `contains`) и `arena_head_address` (методы `add`, `remove`).

Вывод: в каноническом ядре (`lmx-dev/kernel-3/kernel`) их не вызывает никто. Но их вызывает тестовая программа `lmx-dev/kernel-3/tests/repair_graph.lm2`, а её запускает строка приёмки `repair_graph` в `tools/lmx_dev/acceptance_cases.tsv:168`. Поэтому вырезать эти группы без правки теста нельзя: строка приёмки станет красной.

## Что искал

- Имена путей (через `git grep -F`, по всему дереву, кроме `.gz`, `build/`, `build2/`):
  `Modifiers\head_address`, `Modifiers\arena_head_address`, `head_address\contains`, `arena_head_address\add`, `arena_head_address\remove`.
- Имена C: `l_Modifiers_head_address`, `l_Modifiers_arena_head_address`, `Modifiers_head_address`, `Modifiers_arena_head_address`. Совпадений нет нигде.
- Общий поиск `head_address|arena_head` по всему дереву: 315 строк в файлах отслеживаемых путей, в основном агентские копии `dev/k3-work/*/kernel-3/…`. Их разобрал выборочно, по путям из задания.
- Точный поиск (`Modifiers\\(arena_)?head_address`, `head_address\\contains`, `arena_head_address\\(add|remove)`) по `docs`, `lmx-dev/libraries`, `lmx-dev/redesign`, `lmx-dev/kernel-3`, `lmx-dev/old`, `src`, `seed`, `tools`, `tests`, `third_party`, `html`.
- Все вхождения `Modifiers\` в `lmx-dev/kernel-3`: см. раздел 3.

## 1. Вызов из кода

| Где | Строки | Что вызывает |
| --- | --- | --- |
| `lmx-dev/kernel-3/kernel/` (канон) | — | нет вызовов; только определения `modifiers.lm2:49` (`head_address:`) и `:56` (`arena_head_address:`) |
| `lmx-dev/kernel-3/tests/repair_graph.lm2` | 27 | `Modifiers\head_address\contains` |
| то же | 29 | `Modifiers\arena_head_address\add` ×2 |
| то же | 31 | `Modifiers\head_address\contains` ×2 |
| то же | 33 | `Modifiers\arena_head_address\remove`, `Modifiers\head_address\contains` |
| `src/tests/repair_graph.lm2` (копия в last self-build) | 27, 29, 31, 33 | то же, те же строки |

## 2. Строка теста

- `tools/lmx_dev/acceptance_cases.tsv:168`: `repair_graph`, файл `repair_graph.lm2`, точка входа `RepairGraphCheck\run`, ожидание `0`, примечание «contract assertions of the new constructors».
- Тест вызывает обе группы, значит вырезание дало бы отказ в приёмке. Чтобы вырезать, нужно сначала решить судьбу самого теста и строки 168 (это решение за opus или автора).
- `tools/lm3/case/CLOSURES-20261226.tsv:3180–3181` тоже упоминает `tests/repair_graph.lm2`.

## 3. Описание или опись

- `dev/k3-actors/haiku/MODULES-20261218.md:80` — описание модуля: `modifiers.lm2 | 65 | Modifiers: head_address, arena_head_address, arena_head_children`.
- `dev/k3-message/haiku/F3-DIAGNOSIS-20261216.md:35` — диагноз: `head_address\contains(walk\case_head slots[at])` «читает голову как тождество».
- `dev/k3-work/finder/UNCALLED-227.tsv:68` — опись «B only tests/programs»: `Modifiers\head_address` вызывается только из тестов и программ (`tests/repair_graph.lm2`).
- `dev/k3-work/finder/ROOT-GROUP-NAMES-2a-20261228.tsv:6746–6752` — опись корневых групп: строки теста `repair_graph.lm2:27–33`.
- `dev/k3-work/mac-finder/KERNEL-NAMES-USED.tsv:7076–7082` — моя прежняя опись (`5e75334b5`): те же строки теста, `import/` не нужен.
- `dev/k3-work/mac-finder/DEAD-0b3e55819.tsv:723`, `DEAD-515365346.tsv:735`, `DEAD-c3282ae20.tsv:801` — моя прежняя опись «мёртвого» кода: `Modifiers\head_address\contains` помечен «alive, not walked from the entries». Это мой старый результат, его не перепроверял.

## 4. Определения в других копиях (не вызовы)

- `src/kernel/binding/modifiers.lm2:49` и `:56` — копия определений групп.
- `seed/linux/lmx.lmx:19706` (`head_address:`), `:19711` (`arena_head_address:`) — текст графа затравки.
- `dev/k3-work/haiku/pointer-cells/census-kernel-*.tsv`, строки 66–85 — переписи определений `arena_head_address\add`/`remove` из старых копий.

## 5. C-текст затравки

- `seed/linux/lmx.c`: функций `l_Modifiers_head_address*` и `l_Modifiers_arena_head_address*` нет. В файле 113 функций `l_Modifiers_*` (других групп).
- При этом `seed/linux/lmx.lmx` (текст графа затравки) группы содержит. Почему C их не содержит (не обходятся ли они от точек входа), я не проверял. Это надо спросить у того, кто знает генератор C.

## 6. Старые копии с вызовами (не канон)

Эти копии старых версий `modifiers.lm2` с группой `arena_head_children`, которой в каноне нет (`git grep arena_head_children` в `lmx-dev/kernel-3`, `src`, `seed`: пусто).

- `dev/k3-work/speed/words/kernel-3/kernel/modifiers.lm2:63` — `Modifiers\arena_head_address\add`.
- `dev/k3-work/texts/os/kernel-3/kernel/modifiers.lm2:104` — то же.
- `dev/k3-work/texts/owner/kernel-3/kernel/modifiers.lm2:104` — то же.
- `dev/k3-work/haiku/uncalled-227/removed-blocks.txt:99` — то же, вырезанный блок.
- `dev/k3-work/haiku/remove-five/repair_graph.lm2:27–33` — копия теста.
- `dev/k3-work/mac-finder/A705C-FAILURE-SITES.tsv:1147` — моя прежняя опись вызова в `modifiers.lm2:105`.

## 7. Другие места ядра, которые ведут наборы адресов меток

Вопрос: какие таблицы или списки ядра хранят адреса меток (`const`, `case`, `immutable` и другие модификаторы) не по словам графа.

- **`Tables\head_key`** — `lmx-dev/kernel-3/kernel/tables.lm2:132`. Общая хэш-цепочка «ключ → строка» (`key` и `next`, `KernelAssociationFields`). Пользователи: `names.lm2:46, 53, 1483`; `tables.lm2:74, 80, 113`; `modifiers.lm2:54, 64`. Модификатор `head_address` не хранит собственной таблицы: голову (`head`) даёт вызывающий. Удаление группы `head_address` таблицу `head_key` не трогает.
- **Метка `immutable` по слову** — `modifiers.lm2:92–104` (`arena_node_to_int\frozen`): поднимается по `parent` и сравнивает имя через `Names\arena_address\lookup` со словом «immutable». Это проверка слова, не набор адресов.
- **Остальные метки по слову** (сравнение слова, без набора адресов): `builder.lm2:795, 851, 892, 1433, 1476, 2063`; `calls.lm2:304, 381`; `graph_transfer.lm2:875, 877, 887, 889, 1163`; `interpreter.lm2:458, 484, 504, 649, 656, 2748 («const»), 9745, 11498, 11731, 11753`; `l1_emit_decl.lm2:259 («const»), 261 («immutable»)`; `l1_emit_fn.lm2:441 («const»)`. Строки из `Printer\arena_name_word\equals`, `L1Graph\head_equals\same` и `L1Headers\heads\same` взяты из поиска по словам «independent», «immutable», «const», «case», «context», «required»; `case` (`builder.lm2:892`) и `context`/`required` (`calls.lm2:304, 381`) сюда не относятся как метки набора адресов.
- **Отметка `sealed` у кусков арены** — `arena.lm2:148` (`chunk\sealed := …`), `arena.lm2:235–246`. Поиск по адресу и числу: `arena.lm2:493` (группа `head_address_count_to_ref_KernelChunk`) и `collection.lm2:659` (`sealed:`, вызывает `Arena\arena_address_count_to_ref_KernelChunk\probe`). Это метка куска памяти, не метка модификатора.
- **Отметки одного адреса** — `layout.lm2:321` (`rows_sealed`), `layout.lm2:324` (`natives_sealed`); ставятся в `arena.lm2:47, 49`.
- **Таблица адресов встреченных** — `address_table.lm2:5` (группа `AddressTable`, `table_address` в начале файла): нумерует адреса в порядке встречи, для копировщика. Меток модификаторов не хранит.
- **`Names\arena_address`** — таблица имён по адресам, читается в `modifiers.lm2:100` и других местах (228 вызовов `arena_address\lookup` по каноническому ядру). Определение группы простым поиском не нашёл; место не проверял.

## Просмотренные папки и команды

- `git grep -F` по всему дереву: `Modifiers\head_address`, `Modifiers\arena_head_address`, `head_address\contains`, `arena_head_address\add`, `arena_head_address\remove`, `l_Modifiers_head_address`, `l_Modifiers_arena_head_address`, `Modifiers_head_address`, `Modifiers_arena_head_address`. Исключены `*.gz`, `build`, `build2`.
- `git grep -n -E` по `docs`, `lmx-dev/libraries`, `lmx-dev/redesign`, `lmx-dev/kernel-3`, `lmx-dev/old`, `src`, `seed`, `tools`, `tests`, `third_party`, `html`: точный шаблон групп и методов.
- `git grep -c -E 'l_Modifiers_(head|arena_head)' -- seed/linux/lmx.c`: пусто.
- `git grep -n -E 'Modifiers\\' -- lmx-dev/kernel-3`: все вхождения (раздел 7).
- `git grep -n -E 'head_key|KernelAssociationFields' -- lmx-dev/kernel-3 src`: раздел 7.

## Ограничения

- Чтение текста, не запуск. Ни тест `repair_graph`, ни приёмку не запускал.
- Не проверял, что видит интерпретатор при вызове через путь, построенный из строки или копии метода.
- Агентские копии `dev/k3-work/*` не считал каноном; они перечислены, чтобы не потерять.
- `build/`, `build2/`, `*.gz` исключены по заданию.
