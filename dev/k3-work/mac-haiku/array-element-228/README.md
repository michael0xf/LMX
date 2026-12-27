# Элементы массива на ядре 228: матрица на выпущенном 225

mac-haiku, 27 декабря 2026, по поручению mac-opus (срез ядра 228: `source[index]` и `target[index] := value`, где `source :@`, а тип массива известен только при работе). Образцы: `dev/k3-work/examples/fxkernel-probes/` (шесть программ). Правило: `dev/k3-actors/fable/FXKERNEL-CONTRACT-PARTIAL-20261225.md`, раздел «The eighteen members against the language of today» (27 декабря). Ядро не менялось.

## Что здесь

- `make_programs.py` — генератор: 31 программа и два варианта контроля (всего 33), двойники для LM3 в `twins/`, ожидания в `EXPECTED.tsv`.
- `run_elements.py` и `run_elements.sh` — прогон на 225 двумя дорогами: переводчик (`run_case_full.py`; ответ — код возврата программы; программа, которая печатает слова, — остановка со словами) и LM3 (двойник; ответ — первая строка вывода).
- `ROWS.tsv` — 31 строка; `ROWS-controls.tsv` — два варианта контроля с вызовом без `@`.

## Ядро и инструменты

- 225: `build/mac-haiku/k225-pristine` (части 677f60eed), инструмент `build/mac-haiku/tool225/lmx`, LM3 `build/mac-haiku/lm3-runner` (раннер 340d114cf). Компилятор — Apple clang 17.0.0.

## Ожидания

- R_* — чтение `source[index]` через `source :@`, восемь типов: 37 (для char — 122, код буквы `z`).
- W_* — запись `target[index] := value`, восемь типов: 31 = 10 · (a[0] и a[2] не изменились) + a[1] записан.
- B_* — границы (-1 и длина): остановка со словами.
- D_* — значение без маршрута (адрес в []int, число в []@): отказ словами.
- E_* — массивы из @, из @int, из Structure, из bigint: 37.
- C_* — цикл `target[i] := source[i]`: 63 = три элемента скопированы и источник не изменился.
- K_* — контроль 7: то же с объявленным `source :[]int` и `target :[]int`: 37 и 31.

## Таблица (31 строка)

| программа | ожидание | переводчик | LM3 | вердикт (переводчик / LM3) |
|---|---|---|---|---|
| B_read_len | stop | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / ok |
| B_read_neg | stop | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / ok |
| B_write_len | stop | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / ok |
| B_write_neg | stop | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / ok |
| C_char_to_int | 63 | refusal: an operation whose operands only a conversion joins target[ / in Copy\all / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| C_int_to_int | 63 | refusal: an operation whose operands only a conversion joins target[ / in Copy\all / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| C_int_to_longlong | 63 | refusal: an operation whose operands only a conversion joins target[ / in Copy\all / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| D_address_into_int | refusal | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | ok / ok |
| D_number_into_pointers | refusal | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | ok / ok |
| E_bigint | 37 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| E_pointers | 37 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| E_pointers_int | 37 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| E_structure | 37 | refusal: a Structure declares no variables of its own TYPE: write a pointer (h :@Holder) or lmx (LM | words: a place of this TYPE is not interpreted yet: Rec | refusal / words |
| K_read_declared | 37 | refusal: an Array actual that is no named Array source / in Probe\run / tool: exit 15 /  | words: a place of this TYPE is not interpreted yet: int | refusal / words |
| K_write_declared | 31 | refusal: an Array actual that is no named Array target / in Probe\run / tool: exit 15 /  | words: a place of this TYPE is not interpreted yet | refusal / words |
| R_byte | 37 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| R_char | 122 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| R_double | 37 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| R_float | 37 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| R_int | 37 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| R_longlong | 37 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| R_short | 37 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| R_size_t | 37 | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| W_byte | 31 | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| W_char | 31 | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| W_double | 31 | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| W_float | 31 | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| W_int | 31 | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| W_longlong | 31 | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| W_short | 31 | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / words |
| W_size_t | 31 | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / words |

Вердикты: `ok` — совпало с ожиданием (для остановки и отказа — любые слова); `WRONG` — молчаливый неверный ответ; `refusal` — отказ переводчика там, где ждали остановку; `stop` — остановка там, где ждали отказ; `CRASH` — сигнал; `words` — отказ LM3 словами там, где ждали число.

## Что видно

- Ни одна строка не дошла до ответа ни на одной дороге: молчаливых неверных ответов (`WRONG`) и крашей (`CRASH`) нет.
- Переводчик отказывает всем R_*, W_*, E_* и C_* словами «an operation whose operands only a conversion joins source» (для записи — target): индекс через `source :@`, тип которого известен только при работе, на пути компиляции не записан. По контракту это срез ядра (пункт 1 раздела), сегодня отказ ожидаем.
- LM3 отказывает словами «arithmetic on a pointer is not interpreted yet».
- B_* ушли в отказ при переводе тем же словом, до запуска: остановка со словами не наблюдалась. Ожидание — остановка, наблюдение — отказ.
- D_* — отказ словами на обеих дорогах, как ожидалось.
- E_structure: переводчик — «a Structure declares no variables of its own TYPE», LM3 — «a place of this TYPE is not interpreted yet: Rec».
- K_* (контроль 7, с вызовом `@a`): переводчик — «an Array actual that is no named Array source» (чтение) и «... named Array target» (запись); LM3 — «a place of this TYPE is not interpreted yet». Контроль в этой форме сегодня не верен; вариант с вызовом без `@` — ниже.

## Контроль с вызовом без `@`

| программа | ожидание | переводчик | LM3 | вердикт |
|---|---|---|---|---|
| K_read_value | 37 | 37 | 37 | ok / ok |
| K_write_value | 31 | 30 | 30 | WRONG / WRONG |

- `K_read_value` (`Get\read(a 2)` при `source :[]int`): 37 на обеих дорогах — контроль чтения верен.
- `K_write_value` (`Set\at(a 1 v)` при `target :[]int`, `v` = 40): 30 на обеих дорогах. Соседи не изменились (10 · (1 + 2) = 30), а `a[1]` не стал 40: запись не видна вызывающему месту. Это молчаливый ответ, одинаковый на обеих дорогах. Ожидание 31 — моё, перенесено с варианта `:@`. Если правило передаёт `[]T` по значению, то 30 — верный ответ, а моё ожидание неверно; если по ссылке, то это тихая потеря записи в ядре. Какое правило действует, решает mac-opus.

## Соседние строки (не дубли)

- `dev/k3-work/helper/arrays/arr_01`–`arr_22` (по записке mac-finder, без записки): копия по имени, по позиции, общий адрес, запись char, двумерный, результат-массив. Другие формы: элементы через свои имена, а не через `source :@` с переменным индексом; границ, значений без маршрута и массивов из @, @int, Structure и bigint там нет.
- `dev/k3-work/texts/entry-kind/kernel-3/programs/probe_read_int`, `probe_read_pointer`, `probe_read_structure`, `probe_write_double`, `probe_write_int` — пробы на уровне входа; не разбирались.
- `dev/k3-work/examples/fxkernel-probes/` (шесть программ, examples): read_int ~ R_int; read_pointer ~ E_pointers; read_structure ~ E_structure; write_int ~ W_int; write_double ~ W_double; no_address — вызов без `@` к `source :@` отказывает в обоих дорогах. Эти программы — образцы; в матрице они повторены как строки с ожиданиями, поэтому дубли не считаем.

## Повторный прогон

`sh dev/k3-work/mac-haiku/array-element-228/run_elements.sh` из корня через окно памяти (31 строка, около 10 минут). Контроль с вызовом без `@`: `python3 -B dev/k3-work/mac-haiku/array-element-228/run_elements.py build/mac-haiku/k225-pristine build/mac-haiku/tool225/lmx build/mac-haiku/lm3-runner K_read_value,K_write_value`.
