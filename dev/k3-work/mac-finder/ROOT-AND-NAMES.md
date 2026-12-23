# Корень программы: запись, чтение, обходы и имена, которые программа не пишет

Запрос mac-sonnet, сужённый (сообщение mac-sonnet → mac-finder). Только чтение; код и документы не менялись. Ядро — `lmx-dev/kernel-3/kernel/` на текущем HEAD этого чекаута (`git log -1`); `git pull --ff-only` в этом сеансе не прошёл (`unable to update local ref`), поэтому номера строк — тот снимок, что на диске.

## 1. Где инструмент берёт граф и пишет его текст в `<имя>.lmx`

- **Корень собирается из исходников текстом.** `tool.lm2:406–504` (`arena_components_folder_path_whole_index_root\read`): сначала файлы всех компонентов рецепта одним текстом (`L1Graph\arena_bytes_count_refusal\read`, `tool.lm2:447–448`), затем файлы программы продолжают тот же корень (`Builder\arena_root_bytes_count_refusal\continued`, `tool.lm2:~463–466` и `tool.lm2:~478–479`). Итог — `root_out@` (`tool.lm2:503`).
- **Компиляция программы** — `tool.lm2:655` (`Tool\arena_root_made\compile(home root unchanged @made_read)`); её граф — `made`, отдельно от `root`.
- **Текст.** `tool.lm2:668–669`: `said := answer\compared_text`, а если его нет — `said := sys.toLmx(home root)`. То есть печатается **корень исходников** (`root`), не `made`. Имя файла: `tool.lm2:712–730`, `Stub\program_bytes_count\name` (`stub.lm2:55–74`) меняет окончание последней части на `.lmx` (`lmx` → `lmx.lmx`).
- **Куда положить Structure до записи.** Два пути, оба обычный текст: (а) файл компонента, который читает `arena_components_folder_path_whole_index_root\read` (его текст попадает в корень раньше файла программы); (б) файл программы. Структуру внутрь корня из кода инструмента между `root_out@` (`tool.lm2:503`) и `toLmx` (`tool.lm2:668`) не вставлял; там корень только компилируется (`tool.lm2:655`) и печатается.
- Записи текста таблиц арены в `writer.lm2` нет (`grep Tables\ writer.lm2` — 0); `writer.lm2` печатает только граф (его шапка: «the text of a graph»).

## 2. Старт: чтение `<бинарь>.lmx`, граф готов, программа ещё не начата

- `stub.lm2:77–107` `program_to_ref_lmx\read`: путь бинаря → `Stub\program_bytes_count\name` (`stub.lm2:50–75`) → `Platform\path_out_count\read(name)` (`stub.lm2:88–89`) → `L1Graph\arena_bytes_count_refusal\read(arena text count)` (`stub.lm2:98`) — читалка, затем построитель, как у `sys.fromLmx`. Ответ — корень графа; при отказе `stub.lm2:99–103` печатает место отказа.
- `stub.lm2:113–128` `load\graph`: вызывает `program_to_ref_lmx\read(arena path)` (`stub.lm2:127`) и возвращает корень. **Граф готов здесь**, программа ещё не начата.
- `stub.lm2:150–`, `begin\run`: корень проверяется (`stub.lm2:~160`), создаётся Thread над корнем `Message\arena_graph\thread(arena root)` (`stub.lm2:~166`). Запуск программы — после этого.

## 3. Кто обходит ячейки корня

Найдено по `length(root)`, `arena\root`, `Walk\arena_rooted_to_ref_ref\groups(arena root …)` и по именам из запроса:

| место | что перебирает | для чего |
|---|---|---|
| `interpreter.lm2:117–131` `declared_in_graph` | цепочка групп кадра (`state\frame\group`), поля по `Names\arena_slot\lookup` | имя объявления в текущих группах |
| `interpreter.lm2:770–778` `modeled` | `Walk\state_name_to_ref_lmx\structure(walking name)` — структура по имени в корне (`walk.lm2:1960`) | модель имени для вызова; `named != 1` — отказ |
| `interpreter.lm2:263, 286, 372, 1349, 1493, 1502, 1839, 2681, 2683` | вызовы `declared_in_graph` и `modeled` | поиск имени при интерпретации |
| `walk.lm2:50–90` `state_to_int\system_method` | ячейки корня до `arena\system_end` (`walk.lm2:69`) | системный ли метод (`system_end` выставляет `tool.lm2:436–438`) |
| `walk.lm2:398–410` | ячейки кадра теста `test`, не корня | правило имени `test` |
| `unit.lm2:60–105, 140–214, 258–298, 405–429` | `Walk\arena_rooted_to_ref_ref\groups(arena root …)`, `state_root_key_to_int`, `root` как `segments` | обход модулей и групп для записи C, проверка «начало программы в дереве» (`unit.lm2:298`) |
| `unit.lm2:1452–1537` | `Unit\state_slot_key_to_int\root` | ключ ячейки корня для операндов |
| `collection.lm2:82–89` | `root := arena\root`, `index < length(root)` | сборка мусора по корню |
| `builder.lm2:129–135` | `old := length(root)` | рост корня при досборке |
| `splice.lm2:177–179` | `items > length(root)` | разрезание корня (сравнение ядра) |
| `message.lm2:150` | форма корня | проверка сообщения |
| `tool.lm2:438, 481` | `length(root)` | граница системной части и `before_out` |

`sys.translate` как отдельный обход: в `unit.lm2:78` сказано, что Structure без своего имени, стоящая в графе, — «источник, который прочитал парсер (`sys.translate`)». Самостоятельного перебора корня с именем `sys.translate` в этих файлах не нашёл; перебор идёт через `unit.lm2` выше.

Не прослежено: кто именно вызывает `interpreter.lm2:2681–2683` и `1839` (дальше первого уровня); полный обход `arena_rooted_to_ref_ref` (`walk.lm2`).

## 4. Имена, которые программа не может написать

- **Книга, закон синтаксиса.** `html/LMX_grammar.en.md` §1.2 «Names in data»: в данных имя может содержать любые символы, кроме знаков структуры и выражения; **зарезервированных имён в структурной грамматике нет** (`html/LMX_grammar.ru.md:188`).
- **В исполняемом коде** без обратных кавычек имя — `[A-Za-z_][A-Za-z0-9_]*` (`html/LMX_grammar.en.md`, раздел «Names in executable code»). Остальное — только в обратных кавычках (`` `…` ``, раздел «Exact names»). Это ограничение написания, не резерв.
- **Имя `test`.** `html/LMX_semantics.en.md:1468` («A stored `test:` form remains data…»); в коде `walk.lm2:398–410`: с ссылкой среди полей кадр с именем `test` — проверка.
- **Двоеточие и точка.** Точка внутри слова — часть имени; `c.*` и `py.*` — двери (`html/LMX_grammar.en.md:1192–1199`).
- **Слова C.** Зарезервированные слова C99 ядро отвергает только при печати C: `l1_emit_expr.lm2:84–85, 393–394`, `l1_receivers.lm2:32, 161`. В LMX такие имена пишутся; `unit.lm2:1252` — `static`, `inline` не именуются единицей.
- **Служебные имена ядра.** В книгах и в коде не найдено закрытого списка имён, которые программа не может написать, кроме перечисленного. Служебные таблицы арены (`Tables`, `arena_key`, `native_row`, `tables.lm2`) именами не адресуются — ключ там адрес Structure, а не имя; поэтому их текстом не записать без нового соглашения. Это вывод по коду, не цитата.

## Что не сделано

- Вызывающие `Walk\arena_rooted_to_ref_ref` и `interpreter.lm2:2681–2683` прослежены только на один уровень.
- Пути `<бинарь>.lmx` в Windows (`a\lmx.exe`) сказано в `stub.lm2:55` и не проверялось.
