# C-CALLS: `c.name(…)` calls in kernel-3 (mac-finder, read only)

Для mac. Только поиск, ничего не менялось и не собиралось. Дата: 2026-12-24. Основа: `main` после `git pull --ff-only`, коммит `debbf87d8` (счёт пересчитан: в коде 566 вызовов, а не 468 из прошлой версии этой страницы; разница — изменения kernel-3 в более новых коммитах).

## Область и счётчики

- Просмотрено: `lmx-dev/kernel-3/kernel/**` и `lmx-dev/kernel-3/tests/**` (расширения `.lm2`, `.lmx`, `.json`, `.tsv`).
- Найдено вхождений `c.name(`: 586. В коде: **566**. В строковых литералах: 17. В комментариях: 3.
- Различных имён в коде: **128**; файлов с вызовами в коде: 71.
- Не учтены: `.txt`-корпуса `tests/pair-corpus.txt` (7 вхождений, включая `c.field(b)`) и `tests/walk-own-reference.txt`: это данные, не программа.
- `c.name` без скобок (например `c.stdout`, `c.L1CUses`, `c.SLJIT_SP`, `c.MoveFileExA` как значение) не считаются вызовами.

## Как считалось (эвристика, проверяйте по строкам)

- **Аргументы.** LMX-вызов пишет аргументы через пробел или через запятую. Если на верхнем уровне есть запятая — делим по ней, иначе по пробелам с учётом бинарных операторов (`buffer + out`). Арность поэтому может быть неверной у сложных выражений с пробелами внутри одного аргумента.
- **Виды аргументов (shape):** `str` строка, `char`, `num` число (с суффиксом или без), `id` имя или путь через `\`, `index` `x[i]`, `cast` `(cast: T) …`, `cname` значение `c.X`, `expr` любое другое выражение.
- **Результат.** `discarded` — вызов стоит отдельной строкой, значение не берётся. `used:return` — после `return:`. `used:condition` — внутри `if:`/`while:`. `used:assign` — `имя :тип c.f(…)` или `:=`. `used:expr` — в другом выражении. Многострочные выражения могут попасть не в тот класс.

## Отдельно: builtins компилятора

Имена `__atomic_*`; `__builtin_*` в коде нет.

| имя | вызовов | арность | пример |
|---|---|---|---|
| `c.__atomic_load_4` | 3 | 2:3 | `lmx-dev/kernel-3/kernel/memory.lm2:676` |
| `c.__atomic_store_4` | 3 | 3:3 | `lmx-dev/kernel-3/kernel/memory.lm2:687` |
| `c.__atomic_load_8` | 1 | 2:1 | `lmx-dev/kernel-3/kernel/memory.lm2:675` |
| `c.__atomic_store_8` | 1 | 3:1 | `lmx-dev/kernel-3/kernel/memory.lm2:685` |
| `c.__atomic_exchange_4` | 1 | 3:1 | `lmx-dev/kernel-3/kernel/memory.lm2:710` |
| `c.__atomic_fetch_add_8` | 1 | 3:1 | `lmx-dev/kernel-3/tests/prototype_result.lm2:41` |
| `c.__atomic_store_1` | 1 | 3:1 | `lmx-dev/kernel-3/tests/prototype_result.lm2:45` |
| `c.__atomic_store` | 0 |  | `-` |

## Отдельно: variadic (переменное число аргументов)

| имя | вызовов | арность | формы | результат | пример |
|---|---|---|---|---|---|
| `c.snprintf` | 18 | 3:1, 4:3, 5:10, 6:3, 9:1 | `id,num,str,id,id`×3; `id,num,id,cast,cast`×3; `expr,num,str,id,id,id`×2 | discarded:16, used:assign:1, used:return:1 | `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:618` |
| `c.printf` | 18 | 2:8, 3:5, 4:3, 5:2 | `str,id`×8; `str,id,id`×4; `str,id,id,id`×2 | discarded:18 | `lmx-dev/kernel-3/kernel/platform.lm2:62` |
| `c.fprintf` | 6 | 3:1, 4:2, 5:1, 6:1, 8:1 | `cname,str,cast`×1; `cname,str,cast,cast`×1; `cname,str,index,index,index,index`×1 | discarded:6 | `lmx-dev/kernel-3/kernel/arrays.lm2:511` |
| `c.sprintf` | 1 | 5:1 | `id,str,id,id,id`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/interpreter.lm2:791` |

`sscanf`, `fscanf`, `scanf` в коде не вызываются.

## Отдельно: макросы и не-функции

- `SLJIT_S(i)`, `SLJIT_ARG_RETURN(type)`, `SLJIT_ARG_VALUE(type, idx)` — **макросы** (`#define`) в `third_party/sljit/sljit_src/sljitLir.h`: строки 205, 413, 414.
- `SLJIT_MEM1` — по именам в этой заголовке не найден ни `#define`, ни объявление функции (проверено `grep MEM1` по `sljitLir.h`). Вызывается с аргументом-`cname` `c.SLJIT_SP`; вероятно макрос из другого заголовка, не проверял.
- `setjmp`, `isdigit` — часто макросы в libc; по этому дереву не проверял, что вызов разворачивается.
- `lmx_undeclared_probe` — тест неявного объявления (`tests/implicit_declaration.lm2:9`), не настоящая функция.
- `c.stdout` (значение, не вызов): `door.lm2:148` аргумент `fflush`.

## Отдельно: вызовы не из кода

- В строковых литералах (исходник тестовых программ внутри `"…"`): `__atomic_store` lmx-dev/kernel-3/tests/l1_unit.lm2:149, `abort` lmx-dev/kernel-3/kernel/unit.lm2:2018, `exit` lmx-dev/kernel-3/kernel/walk.lm2:1921, `exit` lmx-dev/kernel-3/kernel/walk.lm2:6633, `fflush` lmx-dev/kernel-3/tests/graph_tool.lm2:394, `fputs` lmx-dev/kernel-3/kernel/unit.lm2:2014, `fputs` lmx-dev/kernel-3/kernel/walk.lm2:1918, `fputs` lmx-dev/kernel-3/kernel/walk.lm2:6630, `labs` lmx-dev/kernel-3/tests/l1_emit_expr.lm2:208, `labs` lmx-dev/kernel-3/tests/l1_emit_stmt.lm2:153, `setjmp` lmx-dev/kernel-3/kernel/unit.lm2:450, `strcmp` lmx-dev/kernel-3/tests/refused_rows_f.lm2:46, `tls_counter` lmx-dev/kernel-3/tests/l1_unit.lm2:65, `tls_target` lmx-dev/kernel-3/tests/l1_unit.lm2:37.
- В комментариях: `calloc` walk.lm2:9906, `free` unit.lm2:1691, `strcmp` tests/array_to_c.lm2:4.

## Таблица всех имён в коде

Класс: `libc/POSIX`, `pthread`, `Windows API`, `sljit` (функции sljit), `decNumber` (библиотека), `builtin`, `variadic`, `macro?`, `probe`.

| имя | класс | вызовов | в строке/коммент. | файлов | арность (число:кол-во) | формы (top 3) | результат | пример |
|---|---|---|---|---|---|---|---|---|
| `c.sljit_emit_op1` | sljit | 49 | 0 | 1 | 6:49 | `index,cname,cname,num,cname,num`×16; `index,id,cname,num,cname,num`×12; `index,cname,cname,num,cname,id`×4 | discarded:49 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:101` |
| `c.strcmp` | libc/POSIX | 40 | 3 | 24 | 2:40 | `expr,str`×23; `expr,id`×9; `id,str`×5 | used:condition:26, used:expr:13, used:return:1 | `lmx-dev/kernel-3/kernel/interpreter.lm2:2580` |
| `c.sljit_set_label` | sljit | 29 | 0 | 1 | 2:29 | `id,cname`×22; `id,id`×3; `cname,index`×2 | discarded:29 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:236` |
| `c.decQuadToString` | decNumber | 28 | 0 | 15 | 2:28 | `cast,expr`×28 | discarded:28 | `lmx-dev/kernel-3/tests/decimal_signs.lm2:18` |
| `c.decQuadFromString` | decNumber | 27 | 0 | 13 | 3:27 | `cast,str,expr`×25; `cast,id,expr`×2 | discarded:27 | `lmx-dev/kernel-3/tests/decimal_signs.lm2:13` |
| `c.strstr` | libc/POSIX | 26 | 0 | 5 | 2:26 | `id,str`×25; `cast,str`×1 | used:expr:17, used:condition:9 | `lmx-dev/kernel-3/tests/l1_unit.lm2:60` |
| `c.sljit_emit_label` | sljit | 26 | 0 | 1 | 1:26 | `index`×26 | used:expr:22, used:assign:4 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:236` |
| `c.fflush` | libc/POSIX | 24 | 2 | 9 | 1:24 | `cname`×24 | discarded:24 | `lmx-dev/kernel-3/kernel/door.lm2:148` |
| `c.SLJIT_MEM1` | macro? | 23 | 0 | 1 | 1:23 | `cname`×23 | used:expr:23 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:104` |
| `c.snprintf` | variadic | 18 | 0 | 10 | 3:1, 4:3, 5:10, 6:3, 9:1 | `id,num,str,id,id`×3; `id,num,id,cast,cast`×3; `expr,num,str,id,id,id`×2 | discarded:16, used:assign:1, used:return:1 | `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:618` |
| `c.printf` | variadic | 18 | 0 | 8 | 2:8, 3:5, 4:3, 5:2 | `str,id`×8; `str,id,id`×4; `str,id,id,id`×2 | discarded:18 | `lmx-dev/kernel-3/kernel/platform.lm2:62` |
| `c.decContextDefault` | decNumber | 16 | 0 | 14 | 2:16 | `expr,cname`×16 | discarded:16 | `lmx-dev/kernel-3/tests/decimal_signs.lm2:11` |
| `c.sljit_emit_op2` | sljit | 16 | 0 | 1 | 8:16 | `index,cname,cname,num,cname,num,cname,num`×8; `index,cname,cname,num,cname,num,cname,id`×3; `index,id,cname,num,cname,num,cname,num`×3 | discarded:16 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:313` |
| `c.memcmp` | libc/POSIX | 13 | 0 | 8 | 3:13 | `expr,expr,expr`×7; `cast,cast,num`×2; `cast,cast,expr`×2 | used:condition:6, used:expr:5, used:return:1, used:assign:1 | `lmx-dev/kernel-3/kernel/memory.lm2:40` |
| `c.sljit_emit_jump` | sljit | 13 | 0 | 1 | 2:13 | `index,cname`×13 | used:assign:10, used:expr:3 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:235` |
| `c.fputs` | libc/POSIX | 12 | 3 | 2 | 2:12 | `str,cname`×7; `id,cname`×4; `id,id`×1 | discarded:11, used:return:1 | `lmx-dev/kernel-3/kernel/records.lm2:234` |
| `c.memcpy` | libc/POSIX | 10 | 0 | 3 | 3:10 | `expr,expr,expr`×7; `id,id,id`×1; `expr,expr,num`×1 | discarded:10 | `lmx-dev/kernel-3/kernel/memory.lm2:20` |
| `c.sljit_emit_cmp` | sljit | 10 | 0 | 1 | 6:10 | `index,cname,cname,num,cname,num`×5; `index,id,cname,num,cname,num`×1; `index,id,cname,num,cname,id`×1 | used:assign:9, used:return:1 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:225` |
| `c.exit` | libc/POSIX | 9 | 2 | 5 | 1:9 | `num`×8; `id`×1 | discarded:9 | `lmx-dev/kernel-3/kernel/platform.lm2:67` |
| `c.memset` | libc/POSIX | 6 | 0 | 5 | 3:6 | `expr,num,expr`×2; `cast,num,num`×2; `id,num,id`×1 | discarded:6 | `lmx-dev/kernel-3/kernel/arena.lm2:298` |
| `c.fprintf` | variadic | 6 | 0 | 2 | 3:1, 4:2, 5:1, 6:1, 8:1 | `cname,str,cast`×1; `cname,str,cast,cast`×1; `cname,str,index,index,index,index`×1 | discarded:6 | `lmx-dev/kernel-3/kernel/arrays.lm2:511` |
| `c.strtod` | libc/POSIX | 5 | 0 | 3 | 2:5 | `id,id`×4; `id,cname`×1 | used:return:3, used:assign:2 | `lmx-dev/kernel-3/kernel/memory.lm2:231` |
| `c.decQuadFromInt32` | decNumber | 4 | 0 | 3 | 2:4 | `cast,num`×3; `cast,id`×1 | discarded:4 | `lmx-dev/kernel-3/tests/decimal_place_refused.lm2:11` |
| `c.__atomic_load_4` | builtin | 3 | 0 | 1 | 2:3 | `id,id`×3 | used:assign:3 | `lmx-dev/kernel-3/kernel/memory.lm2:676` |
| `c.__atomic_store_4` | builtin | 3 | 0 | 1 | 3:3 | `id,cast,id`×3 | discarded:3 | `lmx-dev/kernel-3/kernel/memory.lm2:687` |
| `c.pthread_mutex_destroy` | pthread | 3 | 0 | 1 | 1:3 | `cast`×3 | discarded:3 | `lmx-dev/kernel-3/kernel/platform.lm2:488` |
| `c.pthread_mutex_lock` | pthread | 3 | 0 | 1 | 1:3 | `id`×3 | used:condition:3 | `lmx-dev/kernel-3/kernel/platform.lm2:505` |
| `c.pthread_mutex_unlock` | pthread | 3 | 0 | 1 | 1:3 | `id`×3 | discarded:3 | `lmx-dev/kernel-3/kernel/platform.lm2:515` |
| `c.pthread_self` | pthread | 3 | 0 | 1 | 0:3 | `()`×3 | used:assign:3 | `lmx-dev/kernel-3/kernel/platform.lm2:522` |
| `c.strtof` | libc/POSIX | 3 | 0 | 3 | 2:3 | `id,cname`×2; `id,id`×1 | used:assign:2, used:return:1 | `lmx-dev/kernel-3/tests/float_midpoint.lm2:16` |
| `c.sljit_emit_return` | sljit | 3 | 0 | 1 | 4:3 | `index,id,cname,num`×1; `index,expr,cname,num`×1; `id,expr,cname,num`×1 | discarded:3 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:330` |
| `c.memmove` | libc/POSIX | 2 | 0 | 2 | 3:2 | `expr,expr,cast`×1; `id,id,id`×1 | discarded:2 | `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:633` |
| `c.setjmp` | macro? | 2 | 1 | 2 | 1:2 | `cast`×2 | used:assign:1, used:condition:1 | `lmx-dev/kernel-3/kernel/interpreter.lm2:4344` |
| `c.strlen` | libc/POSIX | 2 | 0 | 2 | 1:2 | `id`×1; `expr`×1 | used:return:1, used:expr:1 | `lmx-dev/kernel-3/kernel/memory.lm2:52` |
| `c.strtold` | libc/POSIX | 2 | 0 | 2 | 2:2 | `id,id`×2 | used:return:2 | `lmx-dev/kernel-3/kernel/memory.lm2:287` |
| `c.strncmp` | libc/POSIX | 2 | 0 | 1 | 3:2 | `expr,id,id`×2 | used:condition:2 | `lmx-dev/kernel-3/kernel/interpreter_numbers.lm2:42` |
| `c.abort` | libc/POSIX | 2 | 1 | 1 | 0:2 | `()`×2 | discarded:2 | `lmx-dev/kernel-3/kernel/platform.lm2:48` |
| `c.puts` | libc/POSIX | 2 | 0 | 2 | 1:2 | `id`×1; `str`×1 | discarded:2 | `lmx-dev/kernel-3/kernel/platform.lm2:38` |
| `c.fwrite` | libc/POSIX | 2 | 0 | 2 | 4:2 | `id,num,id,id`×1; `id,num,expr,cname`×1 | used:return:1, discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:98` |
| `c.CloseHandle` | Windows API | 2 | 0 | 1 | 1:2 | `cast`×1; `expr`×1 | used:expr:1, discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:281` |
| `c.Sleep` | Windows API | 2 | 0 | 1 | 1:2 | `num`×1; `id`×1 | discarded:2 | `lmx-dev/kernel-3/kernel/platform.lm2:353` |
| `c.pthread_mutex_init` | pthread | 2 | 0 | 1 | 2:2 | `cast,cname`×2 | used:condition:2 | `lmx-dev/kernel-3/kernel/platform.lm2:484` |
| `c.pthread_cond_init` | pthread | 2 | 0 | 1 | 2:2 | `cast,cname`×1; `cast,expr`×1 | used:condition:1, used:expr:1 | `lmx-dev/kernel-3/kernel/platform.lm2:487` |
| `c.clock_gettime` | libc/POSIX | 2 | 0 | 1 | 2:2 | `cname,expr`×2 | discarded:1, used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:594` |
| `c.pthread_attr_destroy` | pthread | 2 | 0 | 1 | 1:2 | `expr`×1; `id`×1 | discarded:2 | `lmx-dev/kernel-3/kernel/platform.lm2:616` |
| `c.atoi` | libc/POSIX | 2 | 0 | 1 | 1:2 | `id`×2 | used:assign:2 | `lmx-dev/kernel-3/tests/service_text.lm2:58` |
| `c.SLJIT_S` | macro? | 2 | 0 | 1 | 1:2 | `id`×2 | used:expr:2 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:101` |
| `c.isdigit` | macro? | 2 | 0 | 2 | 1:2 | `num`×2 | used:expr:2 | `lmx-dev/kernel-3/tests/include_unreached.lm2:8` |
| `c.calloc` | libc/POSIX | 1 | 1 | 1 | 2:1 | `id,id`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/memory.lm2:575` |
| `c.MoveFileExA` | Windows API | 1 | 0 | 1 | 3:1 | `id,id,num`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/l1_platform.lm2:35` |
| `c.rename` | libc/POSIX | 1 | 0 | 1 | 2:1 | `id,id`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/l1_platform.lm2:61` |
| `c.sprintf` | variadic | 1 | 0 | 1 | 5:1 | `id,str,id,id,id`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/interpreter.lm2:791` |
| `c.malloc` | libc/POSIX | 1 | 0 | 1 | 1:1 | `id`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/memory.lm2:581` |
| `c.free` | libc/POSIX | 1 | 1 | 1 | 1:1 | `id`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/memory.lm2:586` |
| `c.InterlockedExchange` | Windows API | 1 | 0 | 1 | 2:1 | `cast,id`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/memory.lm2:637` |
| `c.__atomic_load_8` | builtin | 1 | 0 | 1 | 2:1 | `id,id`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/memory.lm2:675` |
| `c.__atomic_store_8` | builtin | 1 | 0 | 1 | 3:1 | `id,id,id`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/memory.lm2:685` |
| `c.__atomic_exchange_4` | builtin | 1 | 0 | 1 | 3:1 | `id,cast,id`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/memory.lm2:710` |
| `c.longjmp` | libc/POSIX | 1 | 0 | 1 | 2:1 | `expr,num`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/thread.lm2:487` |
| `c.putchar` | libc/POSIX | 1 | 0 | 1 | 1:1 | `char`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:56` |
| `c.getenv` | libc/POSIX | 1 | 0 | 1 | 1:1 | `id`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/platform.lm2:73` |
| `c.fopen` | libc/POSIX | 1 | 0 | 1 | 2:1 | `id,id`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/platform.lm2:82` |
| `c.fclose` | libc/POSIX | 1 | 0 | 1 | 1:1 | `id`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:87` |
| `c.rewind` | libc/POSIX | 1 | 0 | 1 | 1:1 | `id`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:89` |
| `c.fread` | libc/POSIX | 1 | 0 | 1 | 4:1 | `id,num,id,id`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/platform.lm2:96` |
| `c.CreateEventA` | Windows API | 1 | 0 | 1 | 4:1 | `cname,num,num,cname`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:273` |
| `c.SetEvent` | Windows API | 1 | 0 | 1 | 1:1 | `cast`×1 | used:expr:1 | `lmx-dev/kernel-3/kernel/platform.lm2:279` |
| `c.WaitForSingleObject` | Windows API | 1 | 0 | 1 | 2:1 | `cast,cast`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:289` |
| `c.VirtualQuery` | Windows API | 1 | 0 | 1 | 3:1 | `expr,expr,expr`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:301` |
| `c.GetCurrentThreadId` | Windows API | 1 | 0 | 1 | 0:1 | `()`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:308` |
| `c.QueryPerformanceFrequency` | Windows API | 1 | 0 | 1 | 1:1 | `expr`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:317` |
| `c.QueryPerformanceCounter` | Windows API | 1 | 0 | 1 | 1:1 | `expr`×1 | used:expr:1 | `lmx-dev/kernel-3/kernel/platform.lm2:317` |
| `c._setmode` | Windows API | 1 | 0 | 1 | 2:1 | `cname,cname`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:328` |
| `c._fileno` | Windows CRT | 1 | 0 | 1 | 1:1 | `cname`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:328` |
| `c.ReadFile` | Windows API | 1 | 0 | 1 | 5:1 | `cname,id,cast,expr,cname`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:341` |
| `c.GetStdHandle` | Windows API | 1 | 0 | 1 | 1:1 | `cname`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:341` |
| `c.GetLastError` | Windows API | 1 | 0 | 1 | 0:1 | `()`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:342` |
| `c.CreateThread` | Windows API | 1 | 0 | 1 | 6:1 | `cname,id,expr,id,cname,cname`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:374` |
| `c._getcwd` | Windows API | 1 | 0 | 1 | 2:1 | `id,cast`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/platform.lm2:390` |
| `c.GetModuleFileNameA` | Windows API | 1 | 0 | 1 | 3:1 | `num,id,cast`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:393` |
| `c.TlsAlloc` | Windows API | 1 | 0 | 1 | 0:1 | `()`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:403` |
| `c.TlsGetValue` | Windows API | 1 | 0 | 1 | 1:1 | `cname`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/platform.lm2:412` |
| `c.TlsSetValue` | Windows API | 1 | 0 | 1 | 2:1 | `cname,id`×1 | used:expr:1 | `lmx-dev/kernel-3/kernel/platform.lm2:419` |
| `c.FindFirstFileA` | Windows API | 1 | 0 | 1 | 2:1 | `id,id`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:437` |
| `c.FindClose` | Windows API | 1 | 0 | 1 | 1:1 | `expr`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:452` |
| `c.FindNextFileA` | Windows API | 1 | 0 | 1 | 2:1 | `expr,id`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:466` |
| `c.pthread_cond_timedwait_relative_np` | pthread | 1 | 0 | 1 | 3:1 | `id,id,expr`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:512` |
| `c.pthread_get_stackaddr_np` | pthread | 1 | 0 | 1 | 1:1 | `id`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:523` |
| `c.pthread_get_stacksize_np` | pthread | 1 | 0 | 1 | 1:1 | `id`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:524` |
| `c._NSGetExecutablePath` | macOS | 1 | 0 | 1 | 2:1 | `id,expr`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:535` |
| `c.pthread_condattr_init` | pthread | 1 | 0 | 1 | 1:1 | `expr`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:551` |
| `c.pthread_condattr_setclock` | pthread | 1 | 0 | 1 | 2:1 | `expr,cname`×1 | used:expr:1 | `lmx-dev/kernel-3/kernel/platform.lm2:551` |
| `c.pthread_condattr_destroy` | pthread | 1 | 0 | 1 | 1:1 | `expr`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:555` |
| `c.pthread_cond_signal` | pthread | 1 | 0 | 1 | 1:1 | `cast`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:570` |
| `c.pthread_cond_destroy` | pthread | 1 | 0 | 1 | 1:1 | `cast`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:575` |
| `c.pthread_cond_timedwait` | pthread | 1 | 0 | 1 | 3:1 | `id,id,expr`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:601` |
| `c.pthread_getattr_np` | pthread | 1 | 0 | 1 | 2:1 | `cname,expr`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:611` |
| `c.pthread_attr_getstack` | pthread | 1 | 0 | 1 | 3:1 | `expr,expr,expr`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:615` |
| `c.read` | libc/POSIX | 1 | 0 | 1 | 3:1 | `num,id,id`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:648` |
| `c.sched_yield` | libc/POSIX | 1 | 0 | 1 | 0:1 | `()`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/platform.lm2:659` |
| `c.nanosleep` | libc/POSIX | 1 | 0 | 1 | 2:1 | `expr,cname`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:667` |
| `c.pthread_attr_init` | pthread | 1 | 0 | 1 | 1:1 | `expr`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:684` |
| `c.pthread_attr_setstacksize` | pthread | 1 | 0 | 1 | 2:1 | `id,id`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:687` |
| `c.pthread_create` | pthread | 1 | 0 | 1 | 4:1 | `id,id,expr,id`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:689` |
| `c.pthread_detach` | pthread | 1 | 0 | 1 | 1:1 | `expr`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:694` |
| `c.getcwd` | libc/POSIX | 1 | 0 | 1 | 2:1 | `id,id`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/platform.lm2:706` |
| `c.readlink` | libc/POSIX | 1 | 0 | 1 | 3:1 | `str,id,expr`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:711` |
| `c.pthread_key_create` | pthread | 1 | 0 | 1 | 2:1 | `expr,cname`×1 | used:condition:1 | `lmx-dev/kernel-3/kernel/platform.lm2:720` |
| `c.pthread_getspecific` | pthread | 1 | 0 | 1 | 1:1 | `cname`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/platform.lm2:727` |
| `c.pthread_setspecific` | pthread | 1 | 0 | 1 | 2:1 | `cname,id`×1 | used:expr:1 | `lmx-dev/kernel-3/kernel/platform.lm2:733` |
| `c.opendir` | libc/POSIX | 1 | 0 | 1 | 1:1 | `id`×1 | used:return:1 | `lmx-dev/kernel-3/kernel/platform.lm2:739` |
| `c.closedir` | libc/POSIX | 1 | 0 | 1 | 1:1 | `id`×1 | discarded:1 | `lmx-dev/kernel-3/kernel/platform.lm2:744` |
| `c.readdir` | libc/POSIX | 1 | 0 | 1 | 1:1 | `id`×1 | used:assign:1 | `lmx-dev/kernel-3/kernel/platform.lm2:751` |
| `c.getrusage` | libc/POSIX | 1 | 0 | 1 | 2:1 | `cname,cast`×1 | discarded:1 | `lmx-dev/kernel-3/tests/memory_returned.lm2:59` |
| `c.labs` | libc/POSIX | 1 | 2 | 1 | 1:1 | `num`×1 | used:assign:1 | `lmx-dev/kernel-3/tests/c_call_one_actual.lm2:11` |
| `c.decQuadAdd` | decNumber | 1 | 0 | 1 | 4:1 | `cast,cast,cast,expr`×1 | discarded:1 | `lmx-dev/kernel-3/tests/decimal_add.lm2:20` |
| `c.sljit_free_code` | sljit | 1 | 0 | 1 | 2:1 | `id,num`×1 | discarded:1 | `lmx-dev/kernel-3/tests/sljit_int.lm2:347` |
| `c.__atomic_fetch_add_8` | builtin | 1 | 0 | 1 | 3:1 | `expr,num,num`×1 | used:assign:1 | `lmx-dev/kernel-3/tests/prototype_result.lm2:41` |
| `c.__atomic_store_1` | builtin | 1 | 0 | 1 | 3:1 | `expr,num,num`×1 | discarded:1 | `lmx-dev/kernel-3/tests/prototype_result.lm2:45` |
| `c.sljit_emit_op0` | sljit | 1 | 0 | 1 | 2:1 | `index,cname`×1 | discarded:1 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:409` |
| `c.sljit_emit_op2u` | sljit | 1 | 0 | 1 | 6:1 | `index,cname,cname,num,cname,num`×1 | discarded:1 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:431` |
| `c.sljit_create_compiler` | sljit | 1 | 0 | 1 | 1:1 | `num`×1 | used:assign:1 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:1299` |
| `c.SLJIT_ARG_RETURN` | macro? | 1 | 0 | 1 | 1:1 | `expr`×1 | used:assign:1 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:1305` |
| `c.SLJIT_ARG_VALUE` | macro? | 1 | 0 | 1 | 2:1 | `id,id`×1 | used:expr:1 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:1310` |
| `c.sljit_emit_enter` | sljit | 1 | 0 | 1 | 6:1 | `id,num,id,num,id,num`×1 | discarded:1 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:1311` |
| `c.sljit_generate_code` | sljit | 1 | 0 | 1 | 3:1 | `id,num,num`×1 | used:assign:1 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:1316` |
| `c.sljit_free_compiler` | sljit | 1 | 0 | 1 | 1:1 | `id`×1 | discarded:1 | `lmx-dev/kernel-3/tests/sljit_emit.lm2:1320` |
| `c.lmx_undeclared_probe` | probe (undeclared) | 1 | 0 | 1 | 1:1 | `num`×1 | used:assign:1 | `lmx-dev/kernel-3/tests/implicit_declaration.lm2:9` |

Строки без кода (только в строке или в комментарии): `c.tls_target`, `c.tls_counter`, `c.__atomic_store`.

## Сравнения с записанным числом (добавлено по запросу mac)

- Вызовов `c.name(` в коде: **566** (коммит `debbf87d8`). Из них стоят одной стороной сравнения `=`, `!=`, `<`, `<=`, `>`, `>=` с записанным числом по другую сторону: **109**.
- По знаку: `!=` — 63, `=` — 46, `<` / `<=` / `>` / `>=` — 0 каждый. Сторона: число справа у всех 109; слева ни одного.
- По числу: `0` — 108, `-1` — 1. Других чисел нет.
- Разных ключей: (имя, арность, формы, знак, число) — **39**; (имя, знак, число) — 31; (имя, арность, формы) — 37; имён — 29.

По контексту (`C-CALLS` прежней схемы: вызов отдельной строкой / в объявлении или присваивании / на входе `if:`/`while:` / в `return` / в `cast` / внутри выражения):

| контекст | все вызовы в коде | из них сравнение с числом |
|---|---|---|
| отдельной строкой | 318 | 0 |
| объявление/присваивание | 49 | 1 |
| вход (if/while) | 65 | 64 |
| return | 34 | 0 |
| cast | 1 | 0 |
| внутри выражения | 99 | 44 |
| **итого** | **566** | **109** |

Пояснения: «на входе» понимается как условие `if:` / `while:` / `elif:` (проверка результата сразу). «Внутри выражения» — вызов, у которого слева или справа стоит что-то кроме сравнения с числом (например, сравнение с другим вызовом или `||`-цепочка). Классификация по строке, а не по синтаксическому дереву; сложные многострочные выражения могут попасть не в тот класс.
