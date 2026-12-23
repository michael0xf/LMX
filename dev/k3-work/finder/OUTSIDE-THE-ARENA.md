# Память вне арены и пары захват-освобождение в ядре

Запрос fable_pc (первый срез). Только чтение; факты по строкам файлов ядра `lmx-dev/kernel-3/kernel/*.lm2`.

Скрипт: `outside_arena_scan.py` (в этой папке). Таблицы: `OUTSIDE-ARENA-KIND1.tsv`, `OUTSIDE-ARENA-KIND3.tsv`, `OUTSIDE-ARENA-LOCK-PAIRS.tsv`.

**Как считано.** «Единица» — ближайший именованный заголовок группы (`name:`) и её собственные строки; блок вроде `if:` тоже считается единицей, поэтому «метод» в таблицах может быть блоком внутри метода. Захват — `Memory\count_size\allocate`, `Memory\bytes\allocate`, `LowerOut\to_ref_text\new()`, `path_out_count\read`, `c.malloc`, `c.calloc`, `c.realloc`. Освобождение — `Memory\address\free`, `text_to_int\release`, `\release(`, `document\close`, `\close(`, `c.free`, `free(`. Между ними «вызов» — любое `имя(` или `имя\имя(` в собственной строке единицы; «цикл» — строка `while:`, `each:`, `for:`, `until:`.

## Три числа

1. **Вид 1 (захват и освобождение в одной единице):** **15 единиц, 37 пар захват→освобождение.** Между захватом и освобождением есть вызов или цикл в **27 из 37** пар (в 11 единицах).
2. **Вид 2 (захват блокировки и её освобождение):** в одной единице найдена **1 пара** (`post.lm2`, `shut`: `box_to_int\enter(box)` строка 116, `box_to_int\leave(box)` строка 147; вызова или цикла между ними нет: «no»). Остальные `\enter(` (31 строка) и `\leave(` (36 строк) в ядре стоят в разных методах; пары между методами я не сопоставлял. Мьютексов `c.pthread_mutex_*` в ядре не найдено.
3. **Вид 3 (память, не освобождённая в той же единице):** **316 строк захвата в 236 единицах.** Из них: 4 возвращены (`return:`), 40 записаны в поле записи (`… \field := …`), 12 записаны в локальную переменную через `:=`, остальные ≈260 — объявления `имя :@T (cast: … allocate(…))`, где память живёт в локальной переменной; где её освобождают, я не проверял.

Вопрос «есть ли вызов или цикл между захватом и освобождением» для вида 2 даёт 0 из 1 пары (одна пара в одной единице).

## Примеры вида 3 (30 из 316), дословно, с файлом и строкой

| файл | единица | строка | захват (строка кода) |
|---|---|---|---|
| address_table.lm2 | made | 14 | `made :@size_t (cast: (@size_t) Memory\count_size\allocate(room sizeof(size_t)))` |
| address_table.lm2 | grown | 60 | `grown :@@ (cast: (@@) Memory\count_size\allocate(wider sizeof(@)))` |
| admission.lm2 | wider | 353 | `wider :@AdmissionRow (cast: (@AdmissionRow) Memory\count_size\allocate(2U * walk\room, sizeof(AdmissionRow)))` |
| arena.lm2 | create | 15 | `arena := Memory\count_size\allocate(1U sizeof(KernelArena))` |
| arena.lm2 | allocate | 103 | `chunk := Memory\count_size\allocate(1U sizeof(KernelChunk))` |
| arena.lm2 | bytes | 106 | `bytes :@byte Memory\bytes\allocate(capacity)` |
| arena.lm2 | else | 426 | `pages := (cast: (@KernelPages) Memory\count_size\allocate(1U sizeof(KernelPages)))` |
| arena.lm2 | else | 429 | `pages\keys := (cast: (@uintptr_t) Memory\count_size\allocate(size sizeof(uintptr_t)))` |
| arena.lm2 | else | 430 | `pages\chunks := (cast: (@@KernelChunk) Memory\count_size\allocate(size sizeof(@)))` |
| builder.lm2 | steps | 34 | `steps :@BuilderStep (cast: (@BuilderStep) Memory\count_size\allocate(capacity sizeof(BuilderStep)))` |
| builder.lm2 | grown | 51 | `grown :@BuilderStep (cast: (@BuilderStep) Memory\count_size\allocate(2U * capacity, sizeof(BuilderStep)))` |
| builder.lm2 | made | 604 | `made :@char (cast: (@char) Memory\count_size\allocate(marks + length(word) 1U))` |
| builder.lm2 | lists | 883 | `lists :@@ (cast: (@@) Memory\count_size\allocate(room sizeof(@)))` |
| builder.lm2 | nexts | 884 | `nexts :@size_t (cast: (@size_t) Memory\count_size\allocate(room sizeof(size_t)))` |
| builder.lm2 | grown_lists | 936 | `grown_lists :@@ (cast: (@@) Memory\count_size\allocate(wider sizeof(@)))` |
| builder.lm2 | grown_nexts | 937 | `grown_nexts :@size_t (cast: (@size_t) Memory\count_size\allocate(wider sizeof(size_t)))` |
| executor_mail.lm2 | buffer | 28 | `buffer :@char (cast: (@char) Memory\count_size\allocate(4096U 1U))` |
| fold.lm2 | values | 40 | `values :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(3U sizeof(StaticValue)))` |
| fold.lm2 | buffer | 490 | `buffer :@char (cast: (@char) Memory\count_size\allocate(48U 1U))` |
| fold.lm2 | buffer | 533 | `buffer :@char (cast: (@char) Memory\count_size\allocate(96U 1U))` |
| graph_put.lm2 | made | 31 | `made :@GraphPutState (cast: (@GraphPutState) Memory\count_size\allocate(1U sizeof(GraphPutState)))` |
| graph_put.lm2 | put | 34 | `made\objects := (cast: (@@) Memory\count_size\allocate((cells + 1U) sizeof(@)))` |
| graph_put.lm2 | put | 35 | `made\stack := (cast: (@@) Memory\count_size\allocate(2U * (depth + 1U) sizeof(@)))` |
| graph_put.lm2 | bytes | 874 | `bytes :@char (cast: (@char) Memory\count_size\allocate(4U 1U))` |
| graph_put.lm2 | bytes | 894 | `bytes :@char (cast: (@char) Memory\count_size\allocate(8U 1U))` |
| graph_put.lm2 | bytes | 918 | `bytes :@char (cast: (@char) Memory\count_size\allocate(16U 1U))` |
| graph_put.lm2 | given | 1021 | `given :@char (cast: (@char) Memory\count_size\allocate(16U 1U))` |
| graph_tool.lm2 | chain | 440 | `chain :@@ (cast: (@@) Memory\count_size\allocate(room sizeof(@)))` |
| graph_tool.lm2 | wider | 451 | `wider :@@ (cast: (@@) Memory\count_size\allocate(2U * room sizeof(@)))` |
| graph_tool.lm2 | kept | 558 | `kept :@@ (cast: (@@) Memory\count_size\allocate(state\held\met_count + 1U sizeof(@)))` |

## Пары вида 1 (все 37, сжато)

| файл | единица | строка захвата | строка освобождения | вызов или цикл между | что |
|---|---|---|---|---|---|
| admission.lm2 | walked | 188 | 210 | yes | Arrays\arena_description\dense( |
| admission.lm2 | walked | 196 | 210 | yes | Memory\count_size\allocate( |
| admission.lm2 | walked | 197 | 210 | no |  |
| graph_tool.lm2 | emitted | 1853 | 1961 | yes | Memory\count_size\allocate( |
| graph_tool.lm2 | emitted | 1854 | 1961 | yes | Memory\count_size\allocate( |
| graph_tool.lm2 | emitted | 1855 | 1961 | yes | Memory\count_size\allocate( |
| graph_tool.lm2 | emitted | 1856 | 1961 | yes | LowerOut\to_ref_text\new( |
| graph_tool.lm2 | emitted | 1858 | 1961 | yes | GraphWalk\arena_structure\open( |
| graph_tool.lm2 | alike | 2439 | 2464 | yes | Memory\count_size\allocate( |
| graph_tool.lm2 | alike | 2440 | 2464 | no |  |
| interpreter.lm2 | entered | 2234 | 2260 | yes | Memory\count_size\allocate( |
| interpreter.lm2 | entered | 2235 | 2260 | yes | Memory\count_size\allocate( |
| interpreter.lm2 | entered | 2236 | 2260 | yes | Interpreter\state_group_to_ref_InterpreterFrame\active( |
| interpreter.lm2 | run | 2288 | 2317 | yes | Memory\count_size\allocate( |
| interpreter.lm2 | run | 2289 | 2317 | yes | Platform\stack_left\read( |
| l1_headers.lm2 | unit | 779 | 890 | yes | Memory\count_size\allocate( |
| l1_headers.lm2 | unit | 780 | 890 | yes | Memory\count_size\allocate( |
| l1_headers.lm2 | unit | 781 | 890 | yes | Memory\count_size\allocate( |
| l1_headers.lm2 | unit | 783 | 890 | yes | Memory\count_size\allocate( |
| l1_headers.lm2 | unit | 784 | 890 | yes | Memory\count_size\allocate( |
| l1_headers.lm2 | unit | 785 | 890 | no |  |
| l1_headers.lm2 | if | 830 | 846 | yes | Memory\count_size\allocate( |
| l1_headers.lm2 | if | 831 | 846 | yes | Memory\count_size\allocate( |
| l1_headers.lm2 | if | 832 | 846 | yes | Memory\count_size\allocate( |
| l1_headers.lm2 | if | 834 | 846 | yes | Memory\count_size\allocate( |
| l1_headers.lm2 | if | 835 | 846 | yes | Memory\count_size\allocate( |
| l1_headers.lm2 | if | 836 | 846 | no |  |
| numbers.lm2 | shortest | 873 | 954 | yes | Memory\count_size\allocate( |
| numbers.lm2 | shortest | 874 | 954 | no |  |
| printer.lm2 | text | 62 | 77 | no |  |
| tool.lm2 | translate | 557 | 700 | no |  |
| translator.lm2 | if | 164 | 169 | yes | Memory\destination_source_count\copy( |
| translator.lm2 | run | 439 | 484 | no |  |
| unit.lm2 | if | 446 | 481 | yes | LowerOut\text_word_to_int\add( |
| writer.lm2 | if | 97 | 106 | no |  |
| writer.lm2 | write | 168 | 202 | yes | Memory\count_size\allocate( |
| writer.lm2 | write | 169 | 202 | no |  |

## Одна строка

Вид 1: 37 пар в 15 единицах, из них 27 с вызовом или циклом между захватом и освобождением; вид 2: 1 пара в одной единице, без вызова; вид 3: 316 захватов без освобождения в той же единице.
