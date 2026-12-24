# C-CALLS-KEYS: вызовы c.name в программах, которые стоят на вызове C (mac-finder, только поиск)

Основа: `main` (после `git pull --ff-only`), последний прогон счёта: `dev/k3-work/haiku/count/RESULT-f9373e0f9-root.tsv` (12:04). Ничего не менялось и не собиралось.

## Что показал прогон (важно для списка)

- На вызове C стоят **11** программ (первый `c.…` из причины отказа): writer_marks (`c.fprintf`), decimal_result (`c.decQuadToString`), include_inside (`c.isdigit`), hex_reader (`c.memcpy`), memory_returned (`c.getrusage`), decimal_field (`c.printf`), decimal_fold_quantum (`c.printf`), decimal_field_minus (`c.printf`), graph_tool_types (`c.fflush`), float_midpoint (`c.strtof`), float_printer (`c.memcpy`). Это `RESULT-f9373e0f9-root.tsv`, столбец `words`.
- Программы из письма mac (parser_random, definition_collision_check, collision_assertions, l1_unit, join_index, signs_table, running_endless, running_operation, mail_admit_ends и др.) **в этом прогоне на C не останавливаются**: их причина — «a pointer to what the interpreter holds no record of» или «a path through a pointer to no Structure is not interpreted yet». Они включены в таблицу только там, где в их файле есть `c.name(` (метка в колонке «прогон»).
- Список «десяти программ», на который ссылается opus, в файлах не записан; найти его не удалось. Ближайший по данным — одиннадцать выше.

## Область и метод

- Учтены `c.name(` в файле самой программы (`lmx-dev/kernel-3/tests/…` или `programs/…`), в коде, не в строках. Методы других файлов, которые программа вызывает, **не** обходились: это отдельная трассировка.
- TYPE аргумента: литерал-строка → `char *`; литерал-число → `int` (`U` → unsigned int, `L` → long, с точкой → double); имя с объявлением `имя :TYPE` в том же файле → C-тип этого TYPE (`int`, `char *`, `size_t`, …); `(cast: (T) …)` → T; иначе «выражение (?)» — тип не разрешён.
- Как берётся результат: `не берётся` (стоит отдельной строкой), `объявление :TYPE`, `присваивание (тип места: ?)` (тип места не разрешался), `return (TYPE метода)` (по строке `return:` метода), `сравнение знак число`, `другое`.

## Вызовы по программам

| программа (файл) | file:line | вызов | число аргументов | TYPE аргументов | результат | первый c-стоп в прогоне |
|---|---|---|---|---|---|---|
| decimal_field (tests/decimal_field.lm2) | tests/decimal_field.lm2:78 | `c.decContextDefault` | 2 | выражение (?); выражение (?) | не берётся | c.printf |
| decimal_field (tests/decimal_field.lm2) | tests/decimal_field.lm2:80 | `c.decQuadFromString` | 3 | pointer to c.decQuad (cast); char *; выражение (?) | не берётся | c.printf |
| decimal_field (tests/decimal_field.lm2) | tests/decimal_field.lm2:81 | `c.memcmp` | 3 | void * (cast); void * (cast); выражение (?) | сравнение != 0 | c.printf |
| decimal_field (tests/decimal_field.lm2) | tests/decimal_field.lm2:82 | `c.printf` | 2 | литерал-строка (char *); char * | не берётся | c.printf |
| decimal_field (tests/decimal_field.lm2) | tests/decimal_field.lm2:210 | `c.printf` | 2 | литерал-строка (char *); int | не берётся | c.printf |
| decimal_field_minus (tests/decimal_field_minus.lm2) | tests/decimal_field_minus.lm2:22 | `c.decContextDefault` | 2 | выражение (?); выражение (?) | не берётся | c.printf |
| decimal_field_minus (tests/decimal_field_minus.lm2) | tests/decimal_field_minus.lm2:24 | `c.decQuadFromString` | 3 | pointer to c.decQuad (cast); char *; выражение (?) | не берётся | c.printf |
| decimal_field_minus (tests/decimal_field_minus.lm2) | tests/decimal_field_minus.lm2:25 | `c.memcmp` | 3 | void * (cast); void * (cast); выражение (?) | сравнение != 0 | c.printf |
| decimal_field_minus (tests/decimal_field_minus.lm2) | tests/decimal_field_minus.lm2:26 | `c.printf` | 2 | литерал-строка (char *); char * | не берётся | c.printf |
| decimal_field_minus (tests/decimal_field_minus.lm2) | tests/decimal_field_minus.lm2:40 | `c.printf` | 2 | литерал-строка (char *); int | не берётся | c.printf |
| decimal_fold_quantum (tests/decimal_fold_quantum.lm2) | tests/decimal_fold_quantum.lm2:29 | `c.strcmp` | 2 | выражение (?); char * | сравнение != 0 | c.printf |
| decimal_fold_quantum (tests/decimal_fold_quantum.lm2) | tests/decimal_fold_quantum.lm2:30 | `c.printf` | 3 | литерал-строка (char *); char *; выражение (?) | не берётся | c.printf |
| decimal_fold_quantum (tests/decimal_fold_quantum.lm2) | tests/decimal_fold_quantum.lm2:68 | `c.printf` | 3 | литерал-строка (char *); int; double | не берётся | c.printf |
| decimal_fold_quantum (tests/decimal_fold_quantum.lm2) | tests/decimal_fold_quantum.lm2:70 | `c.printf` | 2 | литерал-строка (char *); int | не берётся | c.printf |
| decimal_result (tests/decimal_result.lm2) | tests/decimal_result.lm2:17 | `c.decContextDefault` | 2 | выражение (?); выражение (?) | не берётся | c.decQuadToString |
| decimal_result (tests/decimal_result.lm2) | tests/decimal_result.lm2:19 | `c.decQuadFromInt32` | 2 | pointer to c.decQuad (cast); int | не берётся | c.decQuadToString |
| decimal_result (tests/decimal_result.lm2) | tests/decimal_result.lm2:27 | `c.decQuadToString` | 2 | pointer to c.decQuad (cast); выражение (?) | не берётся | c.decQuadToString |
| decimal_result (tests/decimal_result.lm2) | tests/decimal_result.lm2:28 | `c.strcmp` | 2 | выражение (?); литерал-строка (char *) | сравнение != 0 | c.decQuadToString |
| decimal_result (tests/decimal_result.lm2) | tests/decimal_result.lm2:33 | `c.decQuadToString` | 2 | pointer to c.decQuad (cast); выражение (?) | не берётся | c.decQuadToString |
| decimal_result (tests/decimal_result.lm2) | tests/decimal_result.lm2:34 | `c.strcmp` | 2 | выражение (?); литерал-строка (char *) | сравнение != 0 | c.decQuadToString |
| float_midpoint (tests/float_midpoint.lm2) | tests/float_midpoint.lm2:16 | `c.strtof` | 2 | char *; выражение (?) | объявление :float | c.strtof |
| float_midpoint (tests/float_midpoint.lm2) | tests/float_midpoint.lm2:17 | `c.memcmp` | 3 | выражение (?); выражение (?); выражение (?) | сравнение != 0 | c.strtof |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:41 | `c.strtof` | 2 | char *; pointer to @char | return (LMX c.strtof(text) | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:48 | `c.strtod` | 2 | char *; pointer to @char | return (LMX c.strtod(text) | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:55 | `c.strtold` | 2 | char *; pointer to @char | return (LMX c.strtold(text) | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:78 | `c.snprintf` | 5 | ?; литерал-число (unsigned int); литерал-строка (char *); int; LMX ldouble | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:95 | `c.strcmp` | 2 | ?; ? | сравнение != 0 | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:105 | `c.printf` | 4 | литерал-строка (char *); int; ?; ? | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:113 | `c.snprintf` | 5 | ?; литерал-число (unsigned int); литерал-строка (char *); int; LMX ldouble | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:123 | `c.printf` | 5 | литерал-строка (char *); int; ?; int; ? | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:126 | `c.snprintf` | 4 | ?; литерал-число (unsigned int); литерал-строка (char *); LMX ldouble | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:132 | `c.strcmp` | 2 | ?; ? | сравнение != 0 | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:136 | `c.printf` | 3 | литерал-строка (char *); ?; ? | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:199 | `c.memcpy` | 3 | выражение (?); выражение (?); выражение (?) | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:203 | `c.memcpy` | 3 | выражение (?); выражение (?); выражение (?) | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:214 | `c.memset` | 3 | выражение (?); литерал-число (int); выражение (?) | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:216 | `c.memcpy` | 3 | выражение (?); выражение (?); литерал-число (unsigned int) | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:217 | `c.memcpy` | 3 | выражение (?); выражение (?); литерал-число (unsigned int) | не берётся | c.memcpy |
| float_printer (tests/float_printer.lm2) | tests/float_printer.lm2:221 | `c.memcpy` | 3 | выражение (?); выражение (?); выражение (?) | не берётся | c.memcpy |
| graph_tool_types (tests/graph_tool_types.lm2) | tests/graph_tool_types.lm2:98 | `c.fflush` | 1 | выражение (?) | не берётся | c.fflush |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:28 | `c.strtod` | 2 | char *; выражение (?) | объявление :double | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:30 | `c.strtof` | 2 | char *; выражение (?) | объявление :float | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:31 | `c.memcmp` | 3 | выражение (?); выражение (?); выражение (?) | сравнение != 0 | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:31 | `c.memcmp` | 3 | выражение (?); выражение (?); выражение (?) | сравнение != 0 | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:32 | `c.printf` | 4 | литерал-строка (char *); char *; double (cast); double (cast) | не берётся | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:45 | `c.memcpy` | 3 | выражение (?); выражение (?); выражение (?) | не берётся | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:47 | `c.printf` | 2 | литерал-строка (char *); char * | не берётся | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:52 | `c.memcpy` | 3 | выражение (?); выражение (?); выражение (?) | не берётся | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:54 | `c.printf` | 2 | литерал-строка (char *); char * | не берётся | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:163 | `c.memcpy` | 3 | выражение (?); выражение (?); выражение (?) | не берётся | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:166 | `c.memcpy` | 3 | выражение (?); выражение (?); выражение (?) | не берётся | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:168 | `c.strlen` | 1 | выражение (?) | другое (внутри выражения) | c.memcpy |
| hex_reader (tests/hex_reader.lm2) | tests/hex_reader.lm2:170 | `c.printf` | 4 | литерал-строка (char *); ?; ?; ? | не берётся | c.memcpy |
| include_inside (tests/include_inside.lm2) | tests/include_inside.lm2:8 | `c.isdigit` | 1 | литерал-число (int) | сравнение = 0 | c.isdigit |
| memory_returned (tests/memory_returned.lm2) | tests/memory_returned.lm2:59 | `c.getrusage` | 2 | выражение (?); void * (cast) | не берётся | c.getrusage |
| writer_marks (tests/writer_marks.lm2) | tests/writer_marks.lm2:44 | `c.fprintf` | 6 | выражение (?); литерал-строка (char *); выражение (?); выражение (?); выражение (?); выражение (?) | не берётся | c.fprintf |
| writer_marks (tests/writer_marks.lm2) | tests/writer_marks.lm2:87 | `c.memcmp` | 3 | выражение (?); литерал-строка (char *); литерал-число (unsigned int) | сравнение != 0 | c.fprintf |
| writer_marks (tests/writer_marks.lm2) | tests/writer_marks.lm2:122 | `c.fprintf` | 4 | выражение (?); литерал-строка (char *); int (cast); char * | не берётся | c.fprintf |
| writer_marks (tests/writer_marks.lm2) | tests/writer_marks.lm2:129 | `c.fprintf` | 5 | выражение (?); литерал-строка (char *); int; int (cast); char * | не берётся | c.fprintf |
| writer_marks (tests/writer_marks.lm2) | tests/writer_marks.lm2:140 | `c.fprintf` | 8 | выражение (?); литерал-строка (char *); int (cast); char *; int (cast); char *; int (cast); char * (cast) | не берётся | c.fprintf |
| join_index (tests/join_index.lm2) | tests/join_index.lm2:35 | `c.snprintf` | 9 | char *; литерал-число (unsigned int); литерал-строка (char *); int; int; int; int; выражение (?); int | не берётся | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:60 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:60 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:60 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:60 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:60 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:71 | `c.strcmp` | 2 | char *; литерал-строка (char *) | сравнение != 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:102 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:102 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:102 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение != 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:102 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение != 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:133 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:133 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:133 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:142 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:153 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение != 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:153 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| l1_unit (tests/l1_unit.lm2) | tests/l1_unit.lm2:153 | `c.strstr` | 2 | char *; литерал-строка (char *) | сравнение = 0 | нет (в прогоне: указатель/путь) |
| mail_admit_ends (tests/mail_admit.lm2) | tests/mail_admit.lm2:23 | `c.exit` | 1 | литерал-число (int) | не берётся | нет (в прогоне: указатель/путь) |
| mail_admit_ends (tests/mail_admit.lm2) | tests/mail_admit.lm2:78 | `c.exit` | 1 | литерал-число (int) | не берётся | нет (в прогоне: указатель/путь) |
| running_endless (programs/running_endless.lm2) | programs/running_endless.lm2:19 | `c.exit` | 1 | литерал-число (int) | не берётся | нет (в прогоне: указатель/путь) |
| running_operation (programs/running_operation.lm2) | programs/running_operation.lm2:23 | `c.exit` | 1 | литерал-число (int) | не берётся | нет (в прогоне: указатель/путь) |

## Таблица различных ключей (имя, TYPE аргументов, чем берётся) и число мест

| имя | TYPE аргументов | чем берётся | мест |
|---|---|---|---|
| `c.strstr` | char *; литерал-строка (char *) | сравнение = 0 | 13 |
| `c.memcpy` | выражение (?); выражение (?); выражение (?) | не берётся | 7 |
| `c.printf` | литерал-строка (char *); char * | не берётся | 4 |
| `c.exit` | литерал-число (int) | не берётся | 4 |
| `c.decContextDefault` | выражение (?); выражение (?) | не берётся | 3 |
| `c.memcmp` | выражение (?); выражение (?); выражение (?) | сравнение != 0 | 3 |
| `c.printf` | литерал-строка (char *); int | не берётся | 3 |
| `c.strstr` | char *; литерал-строка (char *) | сравнение != 0 | 3 |
| `c.decQuadToString` | pointer to c.decQuad (cast); выражение (?) | не берётся | 2 |
| `c.strcmp` | выражение (?); литерал-строка (char *) | сравнение != 0 | 2 |
| `c.strtof` | char *; выражение (?) | объявление :float | 2 |
| `c.decQuadFromString` | pointer to c.decQuad (cast); char *; выражение (?) | не берётся | 2 |
| `c.memcmp` | void * (cast); void * (cast); выражение (?) | сравнение != 0 | 2 |
| `c.snprintf` | ?; литерал-число (unsigned int); литерал-строка (char *); int; LMX ldouble | не берётся | 2 |
| `c.strcmp` | ?; ? | сравнение != 0 | 2 |
| `c.memcpy` | выражение (?); выражение (?); литерал-число (unsigned int) | не берётся | 2 |
| `c.fprintf` | выражение (?); литерал-строка (char *); выражение (?); выражение (?); выражение (?); выражение (?) | не берётся | 1 |
| `c.memcmp` | выражение (?); литерал-строка (char *); литерал-число (unsigned int) | сравнение != 0 | 1 |
| `c.fprintf` | выражение (?); литерал-строка (char *); int (cast); char * | не берётся | 1 |
| `c.fprintf` | выражение (?); литерал-строка (char *); int; int (cast); char * | не берётся | 1 |
| `c.fprintf` | выражение (?); литерал-строка (char *); int (cast); char *; int (cast); char *; int (cast); char * (cast) | не берётся | 1 |
| `c.decQuadFromInt32` | pointer to c.decQuad (cast); int | не берётся | 1 |
| `c.isdigit` | литерал-число (int) | сравнение = 0 | 1 |
| `c.strtod` | char *; выражение (?) | объявление :double | 1 |
| `c.printf` | литерал-строка (char *); char *; double (cast); double (cast) | не берётся | 1 |
| `c.strlen` | выражение (?) | другое (внутри выражения) | 1 |
| `c.printf` | литерал-строка (char *); ?; ?; ? | не берётся | 1 |
| `c.getrusage` | выражение (?); void * (cast) | не берётся | 1 |
| `c.strcmp` | выражение (?); char * | сравнение != 0 | 1 |
| `c.printf` | литерал-строка (char *); char *; выражение (?) | не берётся | 1 |
| `c.printf` | литерал-строка (char *); int; double | не берётся | 1 |
| `c.fflush` | выражение (?) | не берётся | 1 |
| `c.strtof` | char *; pointer to @char | return (LMX c.strtof(text) | 1 |
| `c.strtod` | char *; pointer to @char | return (LMX c.strtod(text) | 1 |
| `c.strtold` | char *; pointer to @char | return (LMX c.strtold(text) | 1 |
| `c.printf` | литерал-строка (char *); int; ?; ? | не берётся | 1 |
| `c.printf` | литерал-строка (char *); int; ?; int; ? | не берётся | 1 |
| `c.snprintf` | ?; литерал-число (unsigned int); литерал-строка (char *); LMX ldouble | не берётся | 1 |
| `c.printf` | литерал-строка (char *); ?; ? | не берётся | 1 |
| `c.memset` | выражение (?); литерал-число (int); выражение (?) | не берётся | 1 |
| `c.snprintf` | char *; литерал-число (unsigned int); литерал-строка (char *); int; int; int; int; выражение (?); int | не берётся | 1 |
| `c.strcmp` | char *; литерал-строка (char *) | сравнение != 0 | 1 |

Всего вызовов: 82; различных ключей: 42.
