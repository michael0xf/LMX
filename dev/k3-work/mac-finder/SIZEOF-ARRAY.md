# `sizeof` от Array: кто его берёт сейчас

Запрос mac-numbers. Поиск по тексту, только чтение. Снимок: HEAD `cbaa3cc6d` (рабочее дерево этого чекаута). Область: `lmx-dev/` (kernel-3, библиотеки, примеры, их тесты и `lmx-dev/old/`), `tools/`, `dev/k3-work/*/`, включая `dev/k3-work/*/kernel-3/tests`. Корневой `tests/` и `.lm3`/`.lm1` не смотрел.

## Что искал

- `sizeof(X)` в `.lm2`, где `X` — имя, объявленное как Array: `x :[N]T`, `x :[]T`, `[N]T: x` / `[]T: x` (форма «TYPE: имя»), либо строка `m[i]` двумерного Array; и где `X` — записанный Array-TYPE `[N]T`, `[]T`, `[2][]@int`, `[](3)byte`.
- Скалярные и записные TYPE (`sizeof(int)`, `sizeof(KernelLmx)`, `sizeof(c.pthread_mutex_t)`) не включены.
- Всего `sizeof` в просмотренной области: 704 файла, 8 121 строка.

## Таблица

| файл:строка | форма | объявление (строка) | форма объявления |
|---|---|---|---|
| `lmx-dev/old/bootstrap/tests/fixtures/sizeof_prefix_types.lm2:13` | `sizeof(array)` ×3 в одной строке (`probe\Seen\arrays := …`) | `:10` | `[]int: array [1 2 3]` — TYPE-Array `[]int`, имя `array`, значение `[1 2 3]` |
| `lmx-dev/old/bootstrap/tests/fixtures/sizeof_prefix_types.lm2:13` | `sizeof([]int)`, `sizeof([2][]@int)`, `sizeof([](3)byte)` | — | записанные Array-TYPE, без имени (сравниваются с `sizeof(array)`) |
| `lmx-dev/old/bootstrap/tests/fixtures/sizeof_prefix_types.lm2:12` | `sizeof(@[]int)` | — | указатель на записанный Array-TYPE; размер — размер указателя, не Array |
| `lmx-dev/old/bootstrap/tests/fixtures/operator_type_sizes.lm2:15` | `sizeof(("abc"))` | `:12` | `[sizeof("abc")]char: text` — строковый литерал (массив символов) |

Больше ни одного совпадения: ни `x :[N]T` с `sizeof(x)`, ни поля TYPE Array (`S\field`), ни `m[i]`-строки, ни записанный Array-TYPE в `sizeof` в `lmx-dev/kernel-3`, `lmx-dev/libraries`, `lmx-dev/examples`, `tools/`, `dev/k3-work/*/kernel-3/tests`.

## Что похоже, но не Array (отмечено, чтобы не путать)

- `lmx-dev/kernel-3/tests/fold_random.lm2:43–122` и `dev/k3-work/helper/fold/fold_random_*.lm2` — `sizeof((выражение))`: размер значения выражения (скаляры). Массивов в этих файлах нет.
- `lmx-dev/old/bootstrap/tests/fixtures/sizeof_unevaluated.lm2:12` — `sizeof(1 + source\tick())`: выражение, не имя.
- `dev/k3-work/mac-numbers/probes/place_sum.lm2:15` — `sizeof(s)` с `s :c.decQuad`: C-запись, не Array.
- `lmx-dev/kernel-3/tests/l1_emit_expr.lm2:122` и `lmx-dev/kernel-3/kernel/interpreter.lm2:1726` — `sizeof(items[0])` и `sizeof(T)` встречаются в строках-ожиданиях и комментариях, не как код про Array; `dev/k3-work/helper/sonnet-unset/unset_16_sizeof_no_read.lm2` — `sizeof(a)` с `a :int`.
- `lmx-dev/kernel-3/tests/interpreter_check.lm2:213` и `dev/k3-work/texts/kernel-3/tests/interpreter_check.lm2:213` — `sizeof(x)` внутри строки, текст тестируемой программы (`x :int 5`), не Array.

## Вывод

Сейчас `sizeof` от Array по имени в просмотренной области берут **только** фикстуры старого bootstrap (`lmx-dev/old/bootstrap/tests/fixtures/`): `sizeof_prefix_types.lm2:12–13` и `operator_type_sizes.lm2:15`. В живом ядре (`lmx-dev/kernel-3/kernel`, `lmx-dev/kernel-3/tests`) и в библиотеках/примерах таких мест нет. Эти фикстуры проверяют именно то, что сейчас неверно: `sizeof(array)` ожидается равным `sizeof` указателя (8), то есть `[]int` для них — указатель на Array.

Ограничения: поиск по тексту (`sizeof(` + имя), объявления ищутся по форме строки. Имя, объявленное Array через отдельную строку ТИП-от-переменной в другом файле, не свяжу; кроме того, размер строки-литерала/выражения я не сверял по значению.
