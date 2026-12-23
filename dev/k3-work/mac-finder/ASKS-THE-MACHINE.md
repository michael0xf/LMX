# Что решает машина инструмента: размеры системных типов и знак char

Запрос mac-opus (texts), по поручению opus: места в модулях, которые решают, какой C пишется, и которые зависят от размера системного типа или знака `char`. Только чтение, код не менялся. Снимок main `502b8db74`, `lmx-dev/kernel-3/kernel/`.

Модули: walk, static, admission, conversion*, literal, modifiers, interpreter, l1_*, unit*. Поиск: `Types\item\bytes`, `sizeof(...)` системных типов, `width_rank`, пределы `INT_MAX`, `SIZE_MAX`, `CHAR_BIT`, сравнения размеров.

**Итог.** Решающих мест — **24** (строки таблицы ниже). Исключено как выделение и копирование записей процесса — 7 групп. Вызывающие для текста C прослежены не у всех: в колонке «вызывающие» — где проследил, остальное помечено.

**Что уже видно.** Самые важные решения: (1) повышение и обычные арифметические преобразования (`static.lm2:119`, `150–152`, `walk.lm2:3541–3546`) — тип операции зависит от ширин системных типов, которые `width_rank` и `bytes` берут на машине инструмента (`types.lm2:513–522`); (2) значение константы и её суффикс (`static.lm2:209–277`, `literal.lm2:282–284`, `l1_emit_expr.lm2:767–793`); (3) допуск широкого литерала `literal.lm2:215, 368` — на машине с 2-байтным `wchar_t` символы выше 0xFFFF отвергаются, на Mac и Linux — нет. Это тот случай, который opus назвал: решение должно браться от платформ продукта.

| # | файл:строка | метод | что спрашивается | что решается | кто вызывает для текста C |
|---|---|---|---|---|---|
| 1 | `static.lm2:119` | `Static\arena_type_to_ref_lmx\promoted (114)` | `bytes(type) < bytes(integer)`: узкий ли тип, чем int | TYPE операнда после целочисленного повышения (int или сам тип) | static.lm2:146–147, 518, 624, 913, 931; walk.lm2:3547, 3606; через них — арифметика в walk.lm2:3685, 3695, 8978 (текст операций C) |
| 2 | `static.lm2:150–152` | `Static\arena_left_right_to_ref_lmx\arithmetic (123)` | какой из двух системных типов шире по `bytes` | TYPE результата обычных арифметических преобразований двух операндов | static.lm2:626, 844, 933; fold.lm2:231; walk.lm2:3685, 3695, 8978 |
| 3 | `walk.lm2:3541–3546` | `Walk\arena_type_to_ref_lmx\promoted, ветка wchar_t (3538)` | `bytes < sizeof(int)`; `bytes = sizeof(int)` и знак | TYPE wchar_t в операции: int, uint или сам wchar_t (зависит от его ширины на машине инструмента) | walk.lm2:3606 (и отсюда арифметика в walk.lm2:3685, 3695) |
| 4 | `static.lm2:209–211` | `Static\arena_type_negative_magnitude_to_int\fits (203)` | `bytes(type) = 0` или `> sizeof(ulonglong)`; помещается ли число в ширину типа | отказ или допуск числа в тип (целое, `long`, `longlong`, `ulonglong`) | static.lm2:243–249 (holding), 455, 494 |
| 5 | `static.lm2:235–245` | `Static\arena_negative_magnitude_to_ref_lmx\holding (235)` | первый из int, long, longlong, ulonglong, который вмещает число | какое имя типа получит число без суффикса в тексте C (C99 6.4.4.1) | static.lm2:617, 619 (arena_code_left_right_result_to_int@587); static.lm2:973 → `arena_value_to_ref_lmx\carrier` (static.lm2:967), который берут fold.lm2:222, 226 (list_values_slot_operand_to_int@53) и static.lm2:923, 925, 940 |
| 6 | `static.lm2:230` | `Static\arena_type_negative_magnitude_to_ulonglong\bits (221)` | маска по `8 * bytes(type)` (дополнение до двух) | битовый образ целого константы: значение константы при сворачивании | static.lm2:451, 490, 577, 778; fold.lm2:234; interpreter.lm2:923, 1922, 1989 |
| 7 | `static.lm2:260` | `Static\arena_type_bits_to_ulonglong\extended (253)` | ширина `bytes(type)`; знаковое расширение, если старший бит стоит | значение константы в 64 битах (знак по типу) | static.lm2:795–796, 834, 848–849 |
| 8 | `static.lm2:277` | `Static\arena_type_bits_result_to_int\stored (269)` | ширина `bytes(type)`; отрицательно ли, если старший бит стоит | значение результата константы (знак и усечение) | static.lm2:452, 491, 583, 818, 839; fold.lm2:236; interpreter.lm2:1990 |
| 9 | `static.lm2:824` | `Static\arena_code_left_right_result_to_int\wrapped_shift (822)` | `width_bits = 8 * bytes(result\type)` | значение сдвига константы: счётчик по ширине типа результата | static.lm2:587 (арена `wrapped`, 634, 934) |
| 10 | `static.lm2:844` | `Static\arena_code_left_right_result_to_int\wrapped_compared (843)` | общий тип по `arithmetic` двух операндов сравнения | сравнение целых по младшим битам общего типа — результат сравнения константы | static.lm2:587, 934 |
| 11 | `literal.lm2:282–284` | `Literal\arena_radix_value_suffix\target (274)` | `greatest` по `bytes` системного типа; число помещается ли | какой тип получит целое без суффикса (или с U/L) и допустимо ли оно | literal.lm2:310; fold.lm2:313; numbers.lm2:104; printer.lm2:796; walk.lm2:7883 |
| 12 | `literal.lm2:215, 368` | `Literal\text_count_units\wide (197); Literal\arena_literal_text_count\character (358)` | `sizeof(wchar_t) = 2 && code > 65535` | допуск символа или строки литерала с кодом выше 0xFFFF; на машине с 2-байтным wchar_t — отказ | literal.lm2:190–215 (text_count_units), 292 (arena_literal_text_count) — далее не проследил |
| 13 | `literal.lm2:419–422` | `Literal\arena_type_text_count_negate\place (383)` | `bytes(type) = sizeof(float)` или `sizeof(double)` | число знаков, с которыми читается дробный литерал (точность), то есть печатаемые цифры константы C | arena_type_text_count_negate@383 — дальше не проследил |
| 14 | `l1_emit_expr.lm2:633, 645–647` | `L1EmitExpr\floating_number\write (623)` | `bytes(target) = sizeof(float)` | округление до float и суффикс f в тексте дробной константы C | l1_emit_expr.lm2:723, 766 (digits@697) |
| 15 | `l1_emit_expr.lm2:767–768` | `L1EmitExpr\digits\write (700)` | `bytes(target) < sizeof(int)` | без суффикса (plain) для целого константы C | l1_emit_expr.lm2:545 (literal_number@532), 877 (literal_text@858); literal_number: l1_emit_expr.lm2:1119, 1268 (one@1026); literal_text: l1_emit_stmt.lm2:511 (local_at@432) |
| 16 | `l1_emit_expr.lm2:778–780` | `L1EmitExpr\digits\write, ветка else (716)` | `bytes(target) <= sizeof(int)` | суффикс U или ничего для целого константы C | то же, что строка выше (digits@697) |
| 17 | `l1_emit_expr.lm2:793` | `L1EmitExpr\digits\write (700)` | ширина `bytes(target)` для записи байтов числа | число, печатаемое в C (ulonglong, младшие байты) | то же, что строка выше (digits@697) |
| 18 | `l1_emit_decl.lm2:528–530` | `L1EmitDecl\enum_value\write (508)` | ширина цели через Printer\source_width; `number > 2147483647` | отказ, если значение перечисления не вмещается в int | enum_def@536 (write, l1_emit_decl.lm2:567) ← enum_def_text (l1_emit_decl.lm2:782) ← l1_emit_header.lm2:334 (parts@208) |
| 19 | `interpreter.lm2:922–932` | `Interpreter\state_type_record_value_to_int\stored (892)` | ширина `bytes(type)`; сравнение с sizeof(uchar), ushort, uint | усечение значения, записанного в место типа, при интерпретации программы на переводе (значение выражения для C) | state_type_record_value_to_int@833 (Interpreter) — дальше не проследил |
| 20 | `interpreter.lm2:1502` | `Interpreter\state_slot_to_int\sized, ветка else (1490)` | `bytes(kind)` для скалярного типа | число читаемых байт значения при интерпретации | state_slot_to_int@1100 |
| 21 | `conversion_table.lm2:170–172` | `ConversionTable\arithmetic_rank\of (166)` | `width_rank` типа, заданный при измерении на машине инструмента (types.lm2:513–522) | ранг арифметического типа для преобразования: какой тип и в какую сторону | conversion_table.lm2:186–187 (arithmetic_kind@175); conversion_table.lm2:126 — дальше не проследил |
| 22 | `admission.lm2:47` | `Admission\arena_type_literal_negate\address (39)` | ширина `bytes(type)` для усечения адреса числа | стоит ли число (значение литерала) в TYPE после усечения | arena_type_literal_negate@11 — дальше не проследил |
| 23 | `admission.lm2:142–144` | `Admission\arena_type_written_number\record, ветка pointer/else (112)` | `width = 0 || width > sizeof(ulonglong)` | допуск записанного числа в системный тип | arena_type_written_number@112 — дальше не проследил |
| 24 | `admission.lm2:678` | `Admission\arena_left_right_to_int\same (664)` | `bytes(one) != bytes(other)` при одинаковом numeric-классе | совпадают ли два числовых типа (совместимость, условное выражение) | arena_left_right_to_int@654 — дальше не проследил |

## Исключено (выделение и копирование записей процесса)

- admission.lm2:68, 373, 378, 424, 453, 483 — копирование и выделение элементов массива в записи процесса (по правилу mac-opus: не нужно)
- interpreter.lm2:487, 885, 909–916, 984, 1011 — копирование и заполнение записей процесса
- interpreter.lm2:1182 — адрес элемента в памяти интерпретатора (раскладка процесса); решение принимает не он, а усечение в 922–932
- static/literal/unit/l1_headers/walk: `sizeof(size_t|int|...)` в `allocate` и `copy` — выделение своих записей
- walk.lm2:511, 637, 7295 — проверка «размер нулевой» для записей типов LMX (не системного типа)
- l1_platform.lm2:94 — `INT_MAX/2` как предел буфера getcwd процесса (не решает текст C)
- l1_emit_stmt.lm2:653, 660 — `sizeof(byte)` для записи управляющих кодов

## Чего не сделано

- Вызывающие для текста C прослежены только у части мест (см. колонку). Не прослежены дальше первого уровня: `state_type_record_value_to_int` (interpreter.lm2:833 и выше), `arena_type_written_number` и `arena_type_literal_negate` (admission), `arena_radix_value_suffix` кроме перечисленных мест, `fits` дальше `holding`, `arena_value_to_ref_lmx\carrier` дальше fold.lm2 (до текста C), `bits`/`extended`/`stored` дальше static.lm2 и fold.lm2.
- Знак `char` в этих модулях: проверено только сравнения (char-comparisons.tsv, ответ от знака не меняется). Преобразования `char` → `int` значения байта (чтение литерала, escape) в списке не искал.
- `types.lm2:513–522` (`width_rank`, `bytes`): там записывается ширина системного типа, измеренная на машине инструмента; сам этот файл вне списка модулей, но он источник всех ширин в таблице.
- Глубина: вызывающие прослежены до первого уровня, дальше — нет.
