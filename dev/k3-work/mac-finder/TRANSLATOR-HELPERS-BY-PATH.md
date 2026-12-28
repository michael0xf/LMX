# Имена членов графа, которые ядро берёт строкой (build/texts/mc/k281/kernel)

Поручение mac-opus (для fable_pc). Таблица: `TRANSLATOR-HELPERS-BY-PATH.tsv`, 141 строка (по одной на пару «метод + член»), 343 места вызова.

## Итог по методам

| метод | членов | мест вызова | что берёт |
| --- | --- | --- | --- |
| `Walk\state_text_text_text_to_ref_lmx\library` | 51 | 82 | метод: модуль, группа, метод (3 строки) |
| `Walk\state_text_text_to_ref_lmx\library` | 48 | 75 | метод группы: модуль, группа (2 строки) |
| `Literal\arena_spelled\system` | 17 | 158 | TYPE системы по написанию (`int`, `ulonglong`…) |
| `Recipe\arena_root_name_to_lmx\field` | 9 | 9 | поле рецепта по имени |
| `Unit\arena_holder_name_to_ref_lmx\cell_of` | 3 | 3 | Structure в поле holder по имени |
| `Types\arena_spelled_description\get` | 3 | 3 | TYPE по написанию |
| `Types\arena_spelled\slot` | 2 | 2 | слот TYPE по написанию |
| `Types\arena_spelling\system` | 2 | 2 | системный TYPE по написанию |
| `L1Headers\kinds\of` | 3 | 6 | константа вида (kind) L1 по слову |
| `integer_suffix\of` | 1 | 1 | константа суффикса |
| `member\of` | 1 | 1 | константа члена |
| `Walk\arena_named_to_ref_ref\found` | 1 | 1 | именованный член под корнем |

Сумма членов: 141. Сумма мест: 343.

## Что берёт каждый метод

- `library` (оба варианта): адрес узла метода (`@KernelLmx`), 0 там, где метода нет. Ищет первый/указанный метод группы в модуле от корня дерева. Комментарий в `walk.lm2:28789–28830`: «the kernel's own library, called by the walk's text».
- `system`: описание TYPE системы (`@KernelLmx`). Комментарий в `literal.lm2:675–680`: «a system TYPE is named in the canonical context».
- `cell_of`, `field`, `found`: адрес Structure или поля (`@KernelLmx`).
- `get`, `slot`, `spelling\system`: описание TYPE по написанию (`@KernelLmx`).
- `kinds\of`, `integer_suffix\of`, `member\of`: значение (`int`) или код вида по слову.

## Проверено скриптом и на глаз

- Скриптом: вызовы с литералами-идентификаторами (`"…"`), группа и метод из пути, входы и `return:` группы из её определения, комментарий над методом. 343 места и 141 пара — счёт сделан скриптом.
- На глаз: `library` (walk.lm2:28749–28830) и `system` (literal.lm2:675) прочитаны. Остальные методы только по определению группы.
- Не сделано: выбор имён `\of` и `\get` по смыслу; вызовы через переменные, а не строку; слова-операторы и сравнения (`equals`, `same`, `among`, `add`) исключены по поручению; `Platform\…`, `Printer\…`, `Memory\…` исключены как не граф.
- Не классифицировано: `Walk\state_word_first_second_type_to_int\head` и `GraphTool\state_text_index\head` (слова `"lm_q"`, `"kept"`) — не понял, граф это или слово.
