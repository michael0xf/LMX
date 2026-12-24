# Части (2) запроса coder: отказ `group_of_many`, присваивание группе, TYPE результата, построение Structure при исполнении

Только чтение, main (lmx-dev/kernel-3/kernel). Строки проверены grep/sed.

## 1. Где обход встречает `return: (x y z)` — отказ `group_of_many`

| место | внутри метода | что |
| --- | --- | --- |
| `walk.lm2:9243` | `state_slot_out_to_int:` (определение `walk.lm2:8988`) | `return: Walk\state_form_to_int\note(state "group_of_many")` — группа с числом элементов ≠ 1 там, где ждётся одно выражение (ветка «группа, которая не обёртка») |
| `walk.lm2:13740` | `state_slot_text_to_int:` (определение `walk.lm2:13393`), ветка `grouped:` | `if: length(inner) != 1U` → `group_of_many`: группа с несколькими элементами, для текста со скобками |

Смысл: группа из нескольких элементов не выражение; в `return: (x y z)` поле `return` несёт группу, и её обход отказывает именно здесь, если не выполнено условие «одно выражение».

## 2. Присваивание группе `(a b c) := …`

| место | что |
| --- | --- |
| `walk.lm2:2025` | `state_many_text_to_int:` — «-1 where the pair is no assignment of a group, else 0 written, 1 refused, 2 memory short» |
| `walk.lm2:2063` | отказ: «the two sides of a group assignment have different numbers of places (html #group-assign…)» |
| `walk.lm2:2055–2062` | группа-вызов с группой справа: «a group returned by a call, assigned to a group» (note `state_form_to_int`) |
| `walk.lm2:6608–6611` | при разборе правой части `:=` с группой слева — вызов `Walk\state_many_text_to_int\assigned` (`walk.lm2:6610`) |
| `walk.lm2:6604–6612` | комментарий: «a group at the left, or the bare name of a Structure there: the group assignment» |

Литеральные списки и Array (`[n]T` с `:=` по элементам) есть в `arrays.lm2` и `interpreter.lm2`; поиска по словам «literal list» в `walk`/`builder` с совпадениями не было.

## 3. Где выводится TYPE результата метода

| место | что |
| --- | --- |
| `walk.lm2:12340–12352` | `state_group_to_int\declares_result` — есть ли в группе поле `return` (`Printer\field\frame` + имя `return`) → 1/0 |
| `walk.lm2:12359–12368` | `state_group_to_ref_lmx\result` — берёт описание результата группы (поле `return`) |
| `walk.lm2:3380` | `state_group_to_ref_lmx\result` (первое определение в состоянии `state_…`; вызывается из `walk.lm2:7624`–`7632`) |
| `walk.lm2:7624–7632` | `state_holder_text_to_int\result_type` — текст типа результата в заголовке C: `@KernelLmx` для `@Model` (стр. 7628–7629) |
| `walk.lm2:3459`, `5438`, `7567`, `11427` | вызовы `declares_result` (в `state_data_to_ref_lmx`, `state_slot_indent_text_to_int`, `state_holder_text_to_int`, `state_name_to_ref_lmx`) |
| `l1_emit_fn.lm2:362–366` | `return_child:` — «the result of a method is its return: child (section 11): a Structure that holds one is a method» |

## 4. Как метод СТРОИТ Structure во время исполнения (существующие записи в арене)

Компилируемый C обращается к ядру через `RuntimeRecords\…\make` и `Graph\…\create`; это writers, которые создают Structure/запись в арене при исполнении:

| место | что создаёт |
| --- | --- |
| `calls.lm2:80` | `fields\body := RuntimeRecords\arena_value_to_ref_ref\make(arena body)` — тело вызова |
| `callback.lm2:24–31`, `202–209` | поля записи обратного вызова (`entry`, `argument`, `status`, …) через `RuntimeRecords\…\make` |
| `checkpoint.lm2:19–23` | `saved\arena`, `saved\last`, `saved\first`, `saved\used`, `saved\owned` — точка сохранения |
| `builder.lm2:727` | `copy :@KernelLmx Graph\arena_parent_count\create(arena 0 length(body))` — копия тела |
| `builder.lm2:836`, `860`, `1467`, `1523` | `axes` / `one` / `made` — Structure `Graph\arena_parent_count\create` |
| `builder.lm2:1367` | `rest :@KernelLmx Graph\arena_parent_count\create(arena 0 length(name) - skipped)` |
| `admission.lm2:483` | `axes :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)` |
| `arrays.lm2:315` | `return: Graph\arena_parent_count\create(arena 0 rank)` — Array-дескриптор |
| `native_rows.lm2:173` | `row :@KernelLmx Graph\arena_parent_count\create(arena 0 1U)` — строка таблицы |

Записи через `RuntimeRecords\arena_value_to_ref_*\make` идут в поля, которые тут же заполняются (`fields\x := …`).

## Оговорки

- В пункте 4 перечислены записи ядра (компилятор и интерпретатор), а не строки печати C в `l1_emit_*`: в `l1_emit_*` создания Structure в C не найдено по словам `make`/`create`/`copy` (проверено выборочно: только `Memory\count_size\allocate` для буферов).
- Граница «скомпилированный C» → «ядро» в этих файлах не прослежена построчно.
