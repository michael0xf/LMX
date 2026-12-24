# Арена и построитель в скомпилированном C метода программы (запрос coder, база main 4bc257d23)

Только чтение. Образец — скомпилированный C ядра (`/home/mtk/k3-tool/lmx.c`, COMMIT 4bc257d23): программа компилируется тем же путём, что и ядро. Строки — `lmx-dev/kernel-3/kernel/`, если не сказано иначе.

## 1. Какой метод walk печатает арену метода

- Параметр арены в заголовке: `walk.lm2` печатает `arena :@KernelArena` в первом положении, `lm0_graph` — вторым у метода, которому нужен граф (`walk.lm2:8515` в `state_entry_text_to_int`: `"    lm0_graph :@KernelLmx "`; `walk.lm2:10677` в `state_slot_indent_text_to_int_piece_block`: `"    lm0_graph :@KernelLmx (cast: (@KernelLmx) lm_px["`).
- В теле записи `lm0_graph, ` (указатель на граф передаётся скрытым формалом): `walk.lm2:16348` (`state_owner_text_to_int`), `walk.lm2:16575` (`state_owner_leaf_text_to_int`), `walk.lm2:13587`.
- Если владелец без родителя, `walk.lm2:17599` (`state_owner_text_text_to_int\graph_owner`) печатает только `lm0_graph`.
- Арену, которую метод получает во время выполнения от потока, печатает `walk.lm2:11404` (`state_type_text_to_int`): `Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "item_to_ref_KernelArena" "arena")` — и `walk.lm2:16078` (`state_slot_binding_text_to_int`): то же.

## 2. Какое выражение даёт арену из `lm0_graph`

- Арена не выводится из `lm0_graph`. Скомпилированный C берёт её из потока: `Thread\item_to_ref_KernelArena\arena` (`thread.lm2:150–160`): `fields` из `item` → `slot` (расписание) → `slot\arena`. В сгенерированном C — `l_Thread_item_to_ref_KernelArena_arena_69cd85bb43a11eea(item)` (`lmx.c:11075–11085`); 61 вызов в `lmx.c`.
- `lm0_graph` в C получает корень лексического графа: `KernelLmx * lm0_graph = l_Calls_lexical_graph_root_550780e4f4f15da7(lexical)` (`lmx.c:11970`, `33671`); определение `Calls\lexical_graph\root` — `calls.lm2:26`, в `lmx.c:28823`.
- Арена передаётся параметром (`KernelArena * arena`): `l_Tool_arena_launch_run_...(KernelLmx * lm0_graph, KernelArena * arena, KernelLmx * launch)` — порядок: сначала `lm0_graph`, затем `arena`.

## 3. Построитель и записи Structure, уже вызываемые из скомпилированного кода

Ниже — вызовы в исходнике ядра, которые печатаются в C как вызовы методов (в `lmx.c` они остаются вызовами функций):

| место | что |
| --- | --- |
| `calls.lm2:80` | `fields\body := RuntimeRecords\arena_value_to_ref_ref\make(arena body)` — письмо `post:` несёт тело вызова |
| `callback.lm2:24–31`, `202–209` | поля записи обратного вызова через `RuntimeRecords\…\make` |
| `checkpoint.lm2:19–23` | `saved\arena` и др. через `RuntimeRecords\arena_value_to_ref_ref\make` |
| `arrays.lm2:315` | `Graph\arena_parent_count\create(arena 0 rank)` — дескриптор Array |
| `builder.lm2:1216` | `target :@KernelLmx Arrays\arena_description\dense(arena Records\value\type_of(...))` — создание Array-описания в построителе |
| `deliver.lm2:50` | `arena_postman_letter_destination_donor` — отправка письма (`post:`); вызов из `interpreter.lm2:4333` (`Deliver\arena_postman_letter_destination_donor\send(arena service answered asker donor)`) |
| `walk.lm2:15974` | комментарий: «A LETTER TO A MADE THREAD MAY NAME ANY METHOD OF ITS STRUCTURE (`sys.thread(@S)`)» — письмо созданному Thread (THREAD-MODE, 24 декабря) |
| `walk.lm2:3620–3626` | `@Thread` и `@Message` берут адрес записи (`lmx`, что отвечает `sys.thread`); `Types\arena_to_ref_lmx\thread_pointer` |

`sys.toLmx` в C: в `lmx.c`/ядре writer под этим именем не найден (поиск `toLmx`/`to_lmx` в `.lm2` ядра — только `recipe.lm2` и `operand.lm2`, без записи программы).

## Оговорки

- Образец — скомпилированный C ядра из `lmx.c` (коммит 4bc257d23), не C отдельной программы: сгенерированного C программы в этой проверке не открывал.
- Вызовов `RuntimeRecords\…\make` **из walk** (печать программы) нет: в `walk*.lm2` слово `RuntimeRecords` не встречается (0). Вызовы идут из исходников ядра, а не из текста, который печатает walk.
- Не проверено построчно, какой метод walk печатает `post:` (письмо) и `sys.thread` в C программы — только комментарии и места выше.
