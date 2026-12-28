# Девять методов Walk: что читают у вызываемого метода

Таблица: `CALLEE-NINE-QUESTIONS.tsv` (9 строк). Дерево: `build/texts/mc/k281/kernel`, в основном `walk.lm2`. Только чтение.

## Что найдено

| метод | что читает у callee | что пишет или ведёт | кэш |
| --- | --- | --- | --- |
| `kept` (17963) | ничего, только сравнивает адрес | — | нет |
| `address` (17971) | ничего, только адрес | таблица `by_address` | нет |
| `direct` (18025) | ничего; `direct_making` выбирает 2 или 4 | таблица `directs` | нет |
| `guarded` (39434) | `kernel_cell(callee)`, `of(callee)` (родитель), `of_group` (ячейки группы) | — | нет |
| `recorded` (39441) | ничего | таблица `guarded` | нет |
| `due` (18412) | `kernel_cell`, `of(callee)`, ячейки предков группы (метка record), `doubtful\inside`, `doubtful\brought`, `hidden\taken` | — | нет |
| `wrapped` (18444) | ничего | таблица `owned` | нет |
| `declares` (39152) | ячейки группы `holder`: ищет frame с именем `throws` | — | нет у `declares` |
| `kernel_cell` (38484) | `node\parent`, цепочка `top\parent`, ячейки корня | — | нет |

- Бит строки `lm_native_rows` (takes, shape, entry, address) ни один из девяти не читает. Поиска по этим словам около native в этих телах не нашёл.
- Кэш есть у соседнего метода `any` (39165–): он хранит `state\fault_holder` и `state\fault_answer`. `declares` сам не кэширует. Это записал по обоим.

## Неясно (не угадывал)

- `Walk\state_covering_to_ref_lmx\taker` (39404–39411) дальше вызывает `state_name_list_to_ref_lmx\handler`: не читал.
- `of_group` (26656) — после строки 26676 не читал.
- `doubtful\brought` (29196–29206) — читает `state\want_*`, дальше не читал.
- `hidden\taken` (29307) вызывает `needed`, `shadow\between`, `passed` (29316): не читал.

## Проверено

- Чтением тел девяти методов и строк с номерами.
- Вызовы первого уровня, для них читал тела до первого чтения callee.
- Поиск по `takes|shape|entry|address` рядом с native: в этих телах и первом уровне пусто.
