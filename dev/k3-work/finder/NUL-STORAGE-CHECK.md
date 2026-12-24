# Поиск: `…\storage` с кастом к `@char`, переданный в метод, читающий текст до NUL

Запрос opus. База 2e15fd470 (рабочая копия `lmx-dev/kernel-3/kernel/`). Только чтение.

## Что считал «читающим до NUL»

- `Printer\arena_name_word\equals` (`printer.lm2:910–914`): параметр `word :@char`, длина берётся через `Memory\text\measure(word)` (строка 914) — читает до NUL.
- `Memory\text\measure` (`memory.lm2:51`) — читает до NUL по определению.
- `LowerOut\text_word_to_int\add` (`lower_text.lm2`) — тело не разбирал; в списке как «вероятно NUL», не подтверждено.
- `c.strcmp`, `c.strlen`, `%s`: в `lmx-dev/kernel-3/kernel` вызовов с `…\storage` не найдено (поиск по строке).
- Методы с явной длиной (`Memory\left_right_count\compare`, `Names\arena_bytes_count\intern`, `Printer\state_bytes_count\write`, `…text_count…`, `…bytes_count…`, `Memory\destination_source_count\copy`, `L1Text\words\equals\text`, `Target\name_count\condition`) — читают по длине, не отнесены к риску.

## Счёт (скрипт `scratchpad/nul_scan.py`, все строки `(cast: (@char) X\storage)` в `lmx-dev/kernel-3/kernel/*.lm2`)

- всего вхождений 378 (включая ложные: `"\\storage"` внутри строк LMX-текста, в генераторах C-текста);
- вхождение как аргумент вызова: 250; как объявление локала `имя :@char (cast …)`: 107; прочее (индекс, сравнение): 21.
- аргументы вызовов, где рядом с кастом нет длины: около 60 строк, почти все — индексация `[at]`, `Text\value\is_sign`, или длина стоит в другом аргументе (проверено по строкам: `writer.lm2:1495`, `1256`, `tool.lm2:171`, `platform.lm2:205`, `reader.lm2:2927`, `l1_headers.lm2:949`, `956`, `records.lm2:250`, `l1_headers.lm2:178`, `walk.lm2:3086`, `9331`).

## Результат для lmx-dev/kernel-3/kernel

- Совпадений, где `(cast: (@char) X\storage)` или локал из него идёт в `arena_name_word\equals`, `Memory\text\measure` или `text_word_to_int\add` без длины, не найдено.
- Проверенные локалы из каста, которые доходят до читателя NUL:
  - `splice.lm2:282–285`: `text_name :@char Stub\program_bytes_count\name((cast: (@char) first\storage) length(first))`, затем `Memory\text\measure(text_name)`. Безопасно: `stub.lm2:127` — `name` возвращает блок с замыкающим нулём («the name of the TEXT of the program on a heap block with a closing zero»).
  - `tool.lm2:759–762`: то же (`product\storage`, `Stub\program_bytes_count\name`), безопасно по той же причине.
  - `l1_unit.lm2:183–187`: `element_prefix` и `named_prefix` — результат `L1Text\words\spelled_prefix\of(...)`, не кастом из `storage`; безопасно по источнику.
- Известный случай opus: `Exchange\arena_handler_name_to_int\declares` в base 2e15fd470 под `lmx-dev` отсутствует. Он в дереве `dev/k3-work/texts/kernel-3/kernel/exchange.lm2:1229–1244`: строка 1243 — `if: declared != 0 && Printer\arena_name_word\equals(arena declared (cast: (@char) name\storage)) != 0`. Здесь `name` — вход `@KernelLmx: handler name` (строка 1231), то есть структура-имя; кастом получается байтовый блок без нуля, а `equals` читает его до NUL. Это тот же класс ошибки.
- В `lmx-dev` той же формы нет: `unit.lm2:908` и `unit_declarations.lm2:385` передают в `Target\name_count\condition` пару `(…) length(name)` (длина есть), `equals` там получает литерал `"default"`.

## Не проверено

- Тела `LowerOut\text_word_to_int\add` и `Printer\state_bytes_count\write` (читают ли до NUL).
- Локалы из каста, которые передаются дальше чем на 40 строк после объявления (скан ограничен окном).
- Вызовы через макросы/`c.*` двери с именем `%s` (в kernel такого не найдено).
