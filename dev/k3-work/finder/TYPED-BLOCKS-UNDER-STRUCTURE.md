# Блоки DATA с головой-TYPE и значениями `имя := значение` прямо под Structure (или в корне)

Запрос coder (по Opus). Что изменит форму (станет плотным Array). Только чтение. Коммит страницы — ниже.

## Что считалось

- Блок: строка-голова `TYPE:` (`int`, `size_t`, `double`, `@KernelLmx`, `@ThreadFields`, … — встроенные и `@`-типы, `c.*`, имена с заглавной), все строки блока вида `имя := значение` (или `имя :`=`…`).
- «Под Structure»: ближайшая строка выше с меньшим отступом — заголовок Structure с заглавной буквы (`R0:`, `Object:`, `L1Path:`). Заголовки с маленькой буквы (`run:`, `pointer_string:`, `admitted:`) — тела методов; блоки в них исключены.
- Скан: `lmx-dev/kernel-3` (`kernel`, `tests`, `programs`) и `dev/k3-work/examples/programs`. Отброшены папки агентов (`fifth`, `helper`, `texts`, `mac*`, `sonnet`, `haiku`, `coder`, `fable*`, `build`, `.venv`). Примеров библиотек вне этих папок не нашёл: библиотеки `numbers` лежат в `dev/k3-work/mac-numbers/lmx-dev/libraries/` (агентская папка, не скан-ировалась).
- Всего блоков `TYPE:` с `:=`-значениями по скану: **450**. Из них под Structure с заглавной: **8**. Остальные 442 — внутри тел методов (заголовок с маленькой буквы) и не входят в перечень.

## Перечень (8)

| файл:строка | Structure | TYPE | имена := значения | литеральные / вычисляемые |
| --- | --- | --- | --- | --- |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2:20` | `L1EmitFn:` (9) | `@KernelLmx` | `function_data := 0`, `function_code := 0`, `function_method := 0` | 3 литеральных |
| `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2:14` | `L1EmitStmt:` (10) | `size_t` | `first := 0U`, `last := 0U`, `indent := 0U` | 3 литеральных |
| `lmx-dev/kernel-3/kernel/l1_path.lm2:10` | `L1Path:` (7) | `@KernelLmx` | `unit_body := 0`, `structure := 0`, `leaf := 0` | 3 литеральных |
| `lmx-dev/kernel-3/tests/book_e067.lm2:5` | `Object:` (4) | `int` | `count := …`, `limit := …` | 2 литеральных |
| `lmx-dev/kernel-3/tests/executor.lm2:38` | `R0:` (33) | `@KernelArena` | `arena := …`, `canonical := …`, `parent_arena := …` | 3 литеральных |
| `lmx-dev/kernel-3/tests/executor.lm2:43` | `R0:` (33) | `@ThreadFields` | `thread := …`, `stub := …` | 2 вычисляемых |
| `dev/k3-work/examples/programs/e067.lm2:5` | `Object:` (4) | `int` | `count := …`, `limit := …` | 2 литеральных |
| `dev/k3-work/examples/programs/p_e067_remaining.lm2:5` | `Object:` (4) | `int` | `count := …`, `limit := …` | 2 литеральных |

Литеральные значения в файлах: `0`, `0U`, `0`, значения `count`/`limit` `e067` — числа; значения `tests/executor.lm2:38,43` — указатели/нулевые значения (точные выражения — см. файлы; скан классифицировал по виду «число или `(…)`»).

## Что не вошло

- 442 блока внутри тел методов (например `admission.lm2:614`, `walk.lm2`, `static.lm2`, `tests/ownership.lm2`) — не DATA под Structure.
- Блоки с головой-TYPE, где строки не `:=` (например `int: x 5`) — скан требовал `:=` во всех строках блока; таких может быть больше.

Коммит страницы: см. сообщение отправителю.
