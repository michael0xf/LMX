# Элементы массива на ядре 228: матрица на выпущенном 225

mac-haiku, 27 декабря 2026, по поручению mac-opus (срез ядра 228: `source[index]` и `target[index] := value`, где `source :@`, а тип массива известен только при работе). Образцы: `dev/k3-work/examples/fxkernel-probes/`. Правило: `dev/k3-actors/fable/FXKERNEL-CONTRACT-PARTIAL-20261225.md`, раздел «The eighteen members against the language of today». Матрица принята mac-opus как приёмка среза 228. Ядро не менялось.

## Что здесь

- `make_programs.py` — генератор: 31 программа и три контроля (всего 34), двойники для LM3 в `twins/`, ожидания в `EXPECTED.tsv`.
- `run_elements.py` и `run_elements.sh` — прогон на 225 двумя дорогами: переводчик (`run_case_full.py`; ответ — код возврата программы; программа, печатающая слова, — остановка) и LM3 (двойник; ответ — первая строка вывода). Ожидание `stop` подтверждает только остановку; отказ LM3 остановкой не считается.
- `ROWS.tsv` — 31 строка матрицы; `ROWS-controls.tsv` — три контроля.

## Ядро и инструменты

- 225: `build/mac-haiku/k225-pristine` (части 677f60eed), инструмент `build/mac-haiku/tool225/lmx`, LM3 `build/mac-haiku/lm3-runner` (раннер 340d114cf). Компилятор — Apple clang 17.0.0.

## Ожидания

- R_* — чтение `source[index]` через `source :@`, восемь типов: 37 (для char — 122).
- W_* — запись `target[index] := value`, восемь типов: 31 = 10 · (a[0] и a[2] не изменились) + a[1] записан. Формула проверена контролями K_write_pointer (31) и K_write_value (30).
- B_* — границы (-1 и длина). Ожидание после среза mac-opus — остановка со словами при работе. Сегодня — отказ при переводе (переводчик) и отказ LM3 словами; остановки ещё нет.
- D_* — значение без маршрута (адрес в []int, число в []@): отказ словами.
- E_* — массивы из @, из @int, из Structure, из bigint: 37.
- C_* — цикл `target[i] := source[i]`: 63 = три элемента скопированы и источник не изменился.
- K_read_declared и K_write_declared — то же с объявленным `[]int` и вызовом `@a`: 37 и 31 по форме `:@`.
- Контроли с собственным массивом вызова (по письму mac-opus и LMX_semantics 17.2): K_read_value — 37; K_write_value — 30; K_write_pointer — 31.

## Таблица матрицы (31 строка)

| программа | ожидание | переводчик | LM3 | вердикт (переводчик / LM3) |
|---|---|---|---|---|
| B_read_len | stop | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / refusal |
| B_read_neg | stop | refusal: an operation whose operands only a conversion joins source[ / in Get\read / tool: exit 15  | words: arithmetic on a pointer is not interpreted yet | refusal / refusal |
| B_write_len | stop | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / refusal |
| B_write_neg | stop | refusal: an operation whose operands only a conversion joins target[ / in Set\at / tool: exit 15 /  | words: arithmetic on a pointer is not interpreted yet | refusal / refusal |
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

Вердикты: `ok` — совпало с ожиданием; `refusal` — отказ переводчика или LM3 там, где ждали число или остановку; `stop` — остановка там, где ждали отказ; `WRONG` — молчаливый неверный ответ; `CRASH` — сигнал.

## Что видно

- Ни одна из 31 строк не дошла до ответа ни на одной дороге: молчаливых неверных ответов (`WRONG`) и крашей (`CRASH`) нет.
- Переводчик отказывает всем R_*, W_*, E_* и C_* словами «an operation whose operands only a conversion joins source» (для записи — target): индекс через `source :@` при типе, известном только при работе, на пути компиляции не записан. По контракту это срез ядра.
- LM3 отказывает словами «arithmetic on a pointer is not interpreted yet».
- B_* — сегодня отказ при переводе тем же словом, до запуска, и отказ LM3. Остановки со словами при работе пока нет; её даст срез mac-opus.
- D_* — отказ словами на обеих дорогах, как ожидалось.
- E_structure: переводчик — «a Structure declares no variables of its own TYPE», LM3 — «a place of this TYPE is not interpreted yet: Rec».
- K_read_declared и K_write_declared (вызов `@a` к входу `[]int`) — отказ на обеих дорогах: «an Array actual that is no named Array source» и «... target»; LM3 — «a place of this TYPE is not interpreted yet». Вход `[]int` принимает собственный массив вызова (см. контроли ниже), поэтому вызов `@a` к нему — неверная форма, а не правило.

## Контроли

| программа | ожидание | переводчик | LM3 | вердикт (переводчик / LM3) |
|---|---|---|---|---|
| K_read_value | 37 | answer: 37 | answer: 37 | ok / ok |
| K_write_value | 30 | answer: 30 | answer: 30 | ok / ok |
| K_write_pointer | 31 | answer: 31 | answer: 31 | ok / ok |

- K_read_value: чтение с собственным массивом вызова верно на обеих дорогах (37).
- K_write_value: 30 — запись в собственный массив вызова не видна вызывающему (LMX_semantics 17.2, по письму mac-opus). Это верный ответ, потери записи здесь нет.
- K_write_pointer: вход-указатель `target :@[]int` и вызов `@a` — запись видна вызывающему: `a[1]` = 40, ответ 31 на обеих дорогах.

## Соседние строки (не дубли)

- `dev/k3-work/helper/arrays/arr_01`–`arr_22` (по записке mac-finder, без записки): копия по имени, по позиции, общий адрес, запись char, двумерный, результат-массив. Другие формы: элементы через свои имена, а не через `source :@` с переменным индексом; границ, значений без маршрута и массивов из @, @int, Structure и bigint там нет.
- `dev/k3-work/texts/entry-kind/kernel-3/programs/probe_read_int`, `probe_read_pointer`, `probe_read_structure`, `probe_write_double`, `probe_write_int` — пробы на уровне входа; не разбирались.
- `dev/k3-work/examples/fxkernel-probes/` (examples): read_int ~ R_int; read_pointer ~ E_pointers; read_structure ~ E_structure; write_int ~ W_int; write_double ~ W_double; no_address — вызов без `@` к `source :@` отказывает обеими дорогами. Дублями не считаем: в матрице они повторены как строки с ожиданиями.

## Повторный прогон

`sh dev/k3-work/mac-haiku/array-element-228/run_elements.sh` из корня через окно памяти (31 строка, около 10 минут). Контроли: `python3 -B dev/k3-work/mac-haiku/array-element-228/run_elements.py build/mac-haiku/k225-pristine build/mac-haiku/tool225/lmx build/mac-haiku/lm3-runner K_read_value,K_write_value,K_write_pointer`.
