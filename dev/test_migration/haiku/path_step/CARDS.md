# Карточки строк с изменённым исходом (набор pwn05c)

Запрос: SONNET-HAIKU-PATHSTEP-CARDS-20261130-01 (sonnet). Только карточки: черновики программ не писались, исходные тесты не менялись, ничего не запускалось.

Источники: `dev/path_step/opus/counter5/lists/OUTCOMES-pwn05c.md` (таблица исходов), `dev/path_step/opus/counter5/lists/pwn05c-lines.tsv` (строки счётчика), канонические тексты в `selfbuild/tests/graph/*.lm3` и `*.expected`, самопроверки в `selfbuild/tests/dyn/`.

В группе A путь `S\private[0]\x` — новый исход непереведённого текста; при переносе по правилу 13, когда обёртка private убирается, путь остаётся `S\x`.

## Итог по группам

- A (приватная группа): 5 карточек — construction_private_ref, private_binding, private_data_write, private_path_write, graph_private_binding (самопроверка).
- B (путь к вычисляемому int): 3 карточки — own_initializer, received_field_read_refused, uninit_reference_visibility.
- C (запись по пути в объявление без значения): 5 карточек — uninit_reference_visibility, sc_input_path_written_uninit, k3_reference_places, checks_reference_path_int_takes_structure, graph_mutation (самопроверка).
- Всего уникальных карточек: 12 (uninit_reference_visibility есть в B и C, одна карточка).

## Карточки

### construction_private_ref

- Группа: A. Тег(и) счётчика: PS-THROUGH private 0/1 1 group (10 строк, 3 режима).
- Исходник: `selfbuild/tests/graph/construction_private_ref.lm3`
- Назначение (своими словами): Наблюдение явной записью: локалы функции не публикуются. Конструкция `D` держит `private` группу из трёх снимков (`data_snapshot`, `args_snapshot`, `code_snapshot`); значения читаются и пишутся путём `D\data_snapshot\value`.
- Строки с этой формой (текст скопирован из файла):
  - `selfbuild/tests/graph/construction_private_ref.lm3:17` — `@: D (private: (@: data_snapshot f\data); @: args_snapshot f\args; @: code_snapshot f\code)`
  - `selfbuild/tests/graph/construction_private_ref.lm3:28` — `D\data_snapshot\value := 11`
- Прежнее ожидание: `construction_private_ref.expected`: Observed — initial 11, args_deferred 2, code_deferred 2, first 8, after_first 11, changed 11, second 9, after_second 11, current 9.
- Новое ожидание по таблице: По таблице: меняется. Путь `D\data_snapshot\value` идёт к полю внутри `private` группы; в таблице сказано, что `S\x` такого поля не находит, путь — `S\private[0]\x`. Новые значения в таблице не выписаны; не вычисляю.

### private_binding

- Группа: A. Тег(и) счётчика: PS-FN 1 (3), PS-THROUGH private 0/1 1 group (1).
- Исходник: `selfbuild/tests/graph/private_binding.lm3`
- Назначение (своими словами): Маркер приватного поля переживает обычный образ графа; значение читается лексически и явным путём; динамический источник его не подменяет (книга #binding-decisions). Библиотека `Library` держит `private: (int: x 10)`; `main` читает приватное `x` путём `shared\Library\x`.
- Строки с этой формой (текст скопирован из файла):
  - `selfbuild/tests/graph/private_binding.lm3:5` — `private: (int: x 10)`
  - `selfbuild/tests/graph/private_binding.lm3:37` — `shared\Observed\library_source := shared\Library\x`
- Прежнее ожидание: `private_binding.expected`: private_result 2110, public_result 2110, library_source 10, header_result 2010.
- Новое ожидание по таблице: По таблице: меняется. Путь `shared\Library\x` (строка 37) к приватному полю не находит: правильный путь `shared\Library\private[0]\x` (правило 13: обёртка private при переносе убирается). Новые значения в таблице не выписаны.

### private_data_write

- Группа: A. Тег(и) счётчика: PS-FN 1 (3), PS-THROUGH private 0/1 1 group (1).
- Исходник: `selfbuild/tests/graph/private_data_write.lm3`
- Назначение (своими словами): Тот же маркер приватного поля, что в `private_binding`, но с записью данных: `DataPrivate` принимает `private: (int: x 20)` и пишет `x := 21`. Чтение `library_source` идёт путём `shared\Library\x`.
- Строки с этой формой (текст скопирован из файла):
  - `selfbuild/tests/graph/private_data_write.lm3:5` — `private: (int: x 10)`
  - `selfbuild/tests/graph/private_data_write.lm3:33` — `shared\Observed\library_source := shared\Library\x`
- Прежнее ожидание: `private_data_write.expected`: private_result 2110, public_result 2110, library_source 10, header_result 2110.
- Новое ожидание по таблице: По таблице: меняется. Путь `shared\Library\x` (строка 33) не находит приватное поле; путь — `shared\Library\private[0]\x`. Новые значения в таблице не выписаны.

### private_path_write

- Группа: A. Тег(и) счётчика: PS-FN 1 (3), PS-THROUGH private 0/1 1 group (1), 2 group (1).
- Исходник: `selfbuild/tests/graph/private_path_write.lm3`
- Назначение (своими словами): Явная запись по пути в приватное поле: `main` пишет `shared\Library\x := 33`, затем читает `library_source := shared\Library\x`. Проверяет, что путь записи и путь чтения видят одно и то же приватное поле.
- Строки с этой формой (текст скопирован из файла):
  - `selfbuild/tests/graph/private_path_write.lm3:5` — `private: (int: x 10)`
  - `selfbuild/tests/graph/private_path_write.lm3:30` — `shared\Library\x := 33`
  - `selfbuild/tests/graph/private_path_write.lm3:33` — `shared\Observed\library_source := shared\Library\x`
- Прежнее ожидание: `private_path_write.expected`: private_result 2133, public_result 2133, library_source 33, header_result 2033.
- Новое ожидание по таблице: По таблице: меняется. Запись `shared\Library\x := 33` (строка 30) и чтение (строка 33) по имени `x` не находят приватное поле; путь — `shared\Library\private[0]\x`. Новые значения в таблице не выписаны.

### graph_private_binding (самопроверка)

- Группа: A. Тег(и) счётчика: PS-FN 1 (11), PS-THROUGH private 0/1 1 group (8), 2 group (2) — suite run-root0/1.
- Исходник: `selfbuild/tests/dyn/graph_private_binding.lm2`
- Назначение (своими словами): C-самопроверка. Строит программы `.lm3` строками через `c.fputs` и проверяет значения через API. Печатает только ошибки (`private binding %d: …`); при успехе строк PASS нет.
- Строки с этой формой (текст скопирован из файла):
  - `selfbuild/tests/dyn/graph_private_binding.lm2:128` — `if: c.fputs("private: (int: x 7)\n\nPrivateCounter:\n    int: calls 0\n    int: local 0\nend: PrivateCounter\n\nLibrary:\n    private: (int: x 10)\n    fn: read () int\n        return: x\n    end: read\nend: Library\n\nfn: CodePrivate () int\n    private: (int: x 20)\n    x := 21\n    return: x * 100 + Library\\read()\nend: CodePrivate\n\nfn: CodePublic () int\n    int: x 20\n    x := 21\n    return: x * 100 + Library\\read()\nend: CodePublic\n\nfn: DataPrivate (private: (int: x 20)) int\n    return: x * 100 + Library\\read()\nend: DataPrivate\n\nfn: DataPrivateSource () int\n    return: DataPrivate\\data\\x\nend: DataPrivateSource\n", file) < 0`
  - `selfbuild/tests/dyn/graph_private_binding.lm2:137` — `if: c.fputs("\nfn: explicit_relay (int: x) int\n    Library\\x := 10\n    return: Library\\read()\nend: explicit_relay\n\nfn: Explicit () int\n    private: (int: x 99)\n    Library\\x := 30\n    int: direct Library\\x\n    int: passed explicit_relay(Library\\x)\n    return: direct * 100 + passed\nend: Explicit\n\nfn: LibrarySource () int\n    return: Library\\x\nend: LibrarySource\n", file) < 0`
  - `selfbuild/tests/dyn/graph_private_binding.lm2:152` — `if: c.fputs("\nfn: Eligible (private: (int: x 20); int: x 30) int\n    return: Library\\read()\nend: Eligible\n", file) < 0 || c.fclose(file) != 0`
  - Формы находятся внутри строковых литералов `c.fputs(...)` самопроверки; строки: 128, 137, 147, 152.
- Прежнее ожидание: Ожидание — отсутствие строк `private binding …` на stderr (проверки проходят).
- Новое ожидание по таблице: По таблице: группа A меняется. Строки с путём `Library\\x` (строка 137) внутри `fputs` не найдут приватное поле по имени; самопроверка должна проверять путь `Library\\private[0]\\x`. Что именно выведет самопроверка после изменения, в таблице не записано.

### own_initializer

- Группа: B. Тег(и) счётчика: PS-DECL int 1 exec (1).
- Исходник: `selfbuild/tests/graph/own_initializer.lm3`
- Назначение (своими словами): Инициализатор данных — исполняемое содержимое графа: публикация заменяет его один раз, в отличие от кода тела. `cached` объявляет `int: seeded tick()` и `int: dependent seeded + 1`; `main` читает `cached\data\dependent`.
- Строки с этой формой (текст скопирован из файла):
  - `selfbuild/tests/graph/own_initializer.lm3:8` — `int: dependent seeded + 1`
  - `selfbuild/tests/graph/own_initializer.lm3:21` — `int: dependent cached\data\dependent`
- Прежнее ожидание: `own_initializer.expected`: first 1, second 1, calls 1, dependent 2.
- Новое ожидание по таблице: По таблице: меняется. Чтение по пути `cached\data\dependent` (строка 21) вычисляемого `int` (строка 8) больше не исполняет выражение; такого поля нет; отказ, код 3. Значение 2 из ожидания не воспроизводится.

### received_field_read_refused

- Группа: B. Тег(и) счётчика: PS-DECL int 1 exec (1).
- Исходник: `selfbuild/tests/graph/received_field_read_refused.lm3`
- Назначение (своими словами): Чтение вычисляемого поля по пути исполняет его написанное объявление (#call-frame-20261115); число не является значением Structure, поэтому `length` отказывает. Поле `Holder\p` объявлено `int: p touch()`.
- Строки с этой формой (текст скопирован из файла):
  - `selfbuild/tests/graph/received_field_read_refused.lm3:12` — `@: Holder (int: p touch())`
  - `selfbuild/tests/graph/received_field_read_refused.lm3:18` — `int: observed length(Holder\p)`
- Прежнее ожидание: `received_field_read_refused.expected`: Observed before 1; у глобального `int: calls` в ожидании 1 (путь исполнил `touch()`).
- Новое ожидание по таблице: По таблице: меняется. Путь `Holder\p` (строка 18) не исполняет `touch()`, такого поля нет, исход — отказ, код 3. Счётчик `node\calls` по таблице не увеличивается; значение `calls 1` из ожидания пересматривается.

### uninit_reference_visibility

- Группа: B и C. Тег(и) счётчика: B: PS-DECL int 1 exec (4); C: PW-UNINIT 8 0/1 (3 строки), 8 1 native.
- Исходник: `selfbuild/tests/graph/uninit_reference_visibility.lm3`
- Назначение (своими словами): typeof объявленной ссылки `@: p int` внутри `build` в трёх состояниях: до записи (uninit: только код типа), после ненулевой ссылки, после типизированного null. Записи по пути `D\p := …` и чтение `\(D\p)`.
- Строки с этой формой (текст скопирован из файла):
  - `selfbuild/tests/graph/uninit_reference_visibility.lm3:16` — `@: p int`
  - `selfbuild/tests/graph/uninit_reference_visibility.lm3:25` — `D\p := @(data\i)`
  - `selfbuild/tests/graph/uninit_reference_visibility.lm3:27` — `data\seen := \(D\p)`
  - `selfbuild/tests/graph/uninit_reference_visibility.lm3:28` — `D\p := 0`
- Прежнее ожидание: `uninit_reference_visibility.expected`: before_write 1001028, after_set 1001025, after_null 1001025, seen 7.
- Новое ожидание по таблице: По таблице: группа B — чтение по пути вычисляемого `int` не исполняет его, отказ 3; группа C — запись по пути в объявление без значения (`@: p int` до записи) — отказ. Какая строка даёт каждый из четырёх `PS-DECL int` и какая из `PW-UNINIT 8`, по тексту однозначно не сопоставлено: счётчик это не печатает по строкам.

### sc_input_path_written_uninit

- Группа: C. Тег(и) счётчика: PW-UNINIT 3 0 и 3 1 (interp, forced, native).
- Исходник: `selfbuild/tests/graph/sc_input_path_written_uninit.lm3`
- Назначение (своими словами): `D` объявляет `int: x` без значения. Путь `D\x := 9` даёт графу фрагмент `{int 9}`, поэтому вход `x` класса `C` видит значение 9. Тест фиксирует, что запись по пути в место без значения проходит (книга #frame-and-graph-assignment, #uninit-zero-payload).
- Строки с этой формой (текст скопирован из файла):
  - `selfbuild/tests/graph/sc_input_path_written_uninit.lm3:6` — `int: x`
  - `selfbuild/tests/graph/sc_input_path_written_uninit.lm3:12` — `D\x := 9`
- Прежнее ожидание: `sc_input_path_written_uninit.expected`: D — int: x 9, int: seen 9; Main — D\x := 9.
- Новое ожидание по таблице: По таблице: группа C — запись по пути в объявление без значения (`int: x`, строка 6) — отказ: места под значение нет. Значения 9 в ожидании не будет.

### k3_reference_places

- Группа: C. Тег(и) счётчика: PS-DECL @ 1 exec (2); PW-UNINIT 8 0/1, 9 0/1 (interp, forced); 8 1, 9 1 (native).
- Исходник: `selfbuild/tests/graph/k3_reference_places.lm3`
- Назначение (своими словами): Явная запись по пути достигает место, которое объявление создало: `@: name` (без значения), `@: name int` (типизированное, без кандидата) и `@: name 0` (явный null — значение). Чтение идёт через место.
- Строки с этой формой (текст скопирован из файла):
  - `selfbuild/tests/graph/k3_reference_places.lm3:7` — `@: plain`
  - `selfbuild/tests/graph/k3_reference_places.lm3:8` — `@: typed int`
  - `selfbuild/tests/graph/k3_reference_places.lm3:24` — `sink\Observed\plain := build\data\h`
  - `selfbuild/tests/graph/k3_reference_places.lm3:25` — `sink\Observed\typed := @n`
- Прежнее ожидание: `k3_reference_places.expected`: seen_plain 1, seen_typed 5, seen_zero 1; места plain, typed, zero заполнены.
- Новое ожидание по таблице: По таблице: группа C — запись по пути в место без значения (`@: plain`, `@: typed int`, строки 24–25) — отказ. Какая из строк даёт PW-UNINIT 8 и какая 9, по тексту не сопоставлено. Строка 26 (`zero`, с значением 0) по таблице не выделена.

### checks_reference_path_int_takes_structure

- Группа: C. Тег(и) счётчика: PW-UNINIT 8 0 (interp, forced).
- Исходник: `dev/test_migration/helper/batches/20/selfbuild/tests/graph/checks_reference_path_int_takes_structure.lm3`
- Канонического файла в `selfbuild/tests/graph/` нет. Найдены: копия helper `dev/test_migration/helper/batches/20/selfbuild/tests/graph/checks_reference_path_int_takes_structure.lm3` и ожидание opus `dev/physical_write/opus/expectations/tests/graph/checks_reference_path_int_takes_structure.expected`. Карточка по копии helper.
- Назначение (своими словами): Путь `A[0]` в ссылку на `int`: слайс C2, отказ 4. Ссылка `@: q int` в `Observed` получает запись по пути `Observed\q := A[0]`, где `A[0]` — Structure `B`.
- Строки с этой формой (текст скопирован из файла):
  - `dev/test_migration/helper/batches/20/selfbuild/tests/graph/checks_reference_path_int_takes_structure.lm3:4` — `@: q int`
  - `dev/test_migration/helper/batches/20/selfbuild/tests/graph/checks_reference_path_int_takes_structure.lm3:15` — `Observed\q := A[0]`
- Прежнее ожидание: opus expectation: Observed — seen 1, `@: q B` (ссылка берёт Structure B).
- Новое ожидание по таблице: По таблице: группа C — запись по пути в объявление без значения (`@: q int`, строка 4) — отказ. Ожидание `@: q B` не воспроизводится.

### graph_mutation (самопроверка)

- Группа: C. Тег(и) счётчика: PW-UNINIT 3 1 (suite run-root0/1, native и forced).
- Исходник: `selfbuild/tests/dyn/graph_mutation.lm2`
- Назначение (своими словами): C-самопроверка мутаций графа. Вызывает API `c.lmx_graph_*` из C и печатает `MUTATION-CHECK … PASS/FAIL` (строк с этим текстом 3 в файле).
- Строки с этой формой: НЕ НАЙДЕНЫ в исходнике (см. «новое ожидание»).
- Прежнее ожидание: Ожидание — PASS по всем проверкам.
- Новое ожидание по таблице: По таблице: группа C меняется. В исходнике LMX-формы записи по пути в место без значения НЕ НАЙДЕНО: проверки вызывают API из C; единственные LMX-подобные строки — `fputs` в строках 273–277 (`p\y`, чтение). Исход PW-UNINIT 3 1 идёт из логов `selftests/selftests/graph_mutation-*/run-root*.log`, по строкам программы не сопоставлен.

