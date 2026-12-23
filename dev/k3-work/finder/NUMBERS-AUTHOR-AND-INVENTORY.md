# Числа: слова автора и опись (для агента `numbers`)

Заказчик: fable_pc, сообщение от 23 декабря 2026 года. Только факты с путями и номерами строк; оценок нет.

Обозначения. «Позже» — было ли слово автора позже, которое изменило эту запись. «[журнал]» — запись из журнала до 2 декабря, взята из `git show 3324c44b8^:LMX_blog/<файл>`. Строки книги (`html/LMX_semantics.en.md`) — не слова автора, а текст спецификации; помечены как «книга».

Отдельные таблицы с полными списками лежат в той же папке:
- `dev/k3-work/finder/NUMBERS-INVENTORY-APPENDIX.tsv` — все строки ядра, тестов, книги и `src/` с этими словами (847 строк);
- `dev/k3-work/finder/NUMBERS-LIBRARY-SIGNATURES.tsv` — объявления функций библиотек из `third_party` (строка, файл, номер строки, объявление).

---

## A. Слова автора

| Тема | Слова автора (дословно) | Где | Дата | Позже изменено? |
|---|---|---|---|---|
| Типы, которых нет в C; библиотечные методы | «В языке есть типы которых нет в Си -- real, decimal и тп. И мы используем библиотечные методы для операций с ними.» | `LMX_blog/2026-12-23-operator-implementation-by-type.md:8` (тот же текст: `q/power-numeric-contract-20261222.md:30`) | 23.12 | Нет. Это последнее слово по теме. |
| Выбор реализации оператора по типу | «Оператор принимает тип выражения и не привязан возвращаемым типом к чему-то одному, в языке есть все механизмы типизации примитивов и выбор ареализации (если не хватает скажи об этом)» | `2026-12-23-operator-implementation-by-type.md:8` | 23.12 | Нет по библиотечным методам. Общий тип см. ниже. |
| Общий тип двух операндов | «Общий тип это lmx -- дескриптор любого общего типа. … в конкретных выражениях нам достаточно опираться на имеющиеся типы и на таблицу конвертации.» | `q/operators-by-type-missing-20261223.md:29-33` (ответ автора на предложение Opus) | 23.12 | Это ответ на предложение Opus о `decimal + double`, не на числа вообще. |
| Слово `bigint` | Автор сам слова `bigint` в `LMX_blog` не писал. В записях `bigint` стоит в тексте агентов (например, `2026-12-17-author-numbers-table-overflow.md:41`, `q/operators-by-type-missing-20261223.md:17`). | — | — | — |
| Слово `decimal` как тип числа | «я надеюсь этоне строка?» — о записи `{typeDecimal value}`; слова автора от 30.11 в `2026-11-30-data-and-assignment.md` (строки 93, 133 — не прочитаны, только найдены) | `2026-12-17-author-numbers-table-overflow.md:27-30` | 17.12 | Нет известного изменения. |
| Слово `real` | Автор в своих словах `real` как тип не писал. Есть `real` как имя поля в тесте `c_words` (см. B5). | — | — | — |
| Точность / precision | Числового смысла слова «точность» у автора не найдено. «в точности» в `LMX_blog/2026-11-23.md:199` относится к восстановлению кода. | — | — | — |
| Округление / rounding, «рациональн» | Не найдено ни в `LMX_blog`, ни в журнале до 2 декабря [журнал]. | — | — | — |
| «дробь», «дробная свёртка» | «Вопрос про дробную свёртку остаётся за вами: оставить точный десятичный счёт или вернуть long double.» (вопрос агента, на который автор отвечает) | `2026-12-17-author-numbers-table-overflow.md:38` | 17.12 | Ответ автора в той же записи, `:38` и `:46`. |
| Длинная арифметика, arbitrary precision | Не найдено. | — | — | — |
| Голое число и его тип: ответ автора | «Для голых чисел я уже просил записывать правило в документации -- просто используем весь ассортимент максимальноточныхтипов которые есть в языке (там куча либ подключается). Делайте общие реения и не сводите все к какому-то одному типу.» | `2026-12-17-author-numbers-table-overflow.md:38` | 17.12 | Да, в той же записи: `:46` уточняет, что это таблица, не один тип. |
| Голое число: таблица | «Невозможно придумать универсальный тип для всех возможных числовых записей -- надо сделать максимально полную коллекцию возможных записей голых чисел и группировщик будет те группы, которые вычсляются, считать по стандартным правилам приведения соответствующих примитивных типов …» | `2026-12-17-author-numbers-table-overflow.md:46` | 17.12 | Последнее слово по голым числам из найденных. Запись «одна таблица, 20.12» есть в моём индексе памяти, но в `LMX_blog/2026-12-20-*` строки о числах не найдено — поэтому не ссылаюсь. |
| Голое число без суффикса: «никаких привязок» | «Никаких привзок ни к какому int! Делайте нормальный разбор как он в нормальных языках!» | `LMX_blog/2026-11-22.md:18` | 22.11 | Нет. |
| Голое число: «самое большое и точное» | «Последний вопрос я кому то уже предложил просто брать самое большое и точное чтобы вычислять» | `LMX_blog/2026-12-14-native-l2-checks-nothing.md:27` | 14.12 | Да: `2026-12-17-author-numbers-table-overflow.md:46` заменяет «самое большое» таблицей. |
| Число в выражении не хранится как double | «числа в выражениях точно не хранятся как double а вообще хранятся типизированными строками» | `LMX_blog/2026-12-14-numeric-spellings.md:6` | 14.12 | Не повторено; вопрос «где хранятся» не закрыт в словах автора. |
| Точная свёртка выражения | «выражение при подготовке графа вычисляется тем же группировщиком что и при интерпретации, как аналогичное скомпилированное в Си выражение (после трансляции, а не просто скопированное -- разумеется).» | `2026-12-17-author-numbers-table-overflow.md:38` | 17.12 | Нет. |
| `1.0 / 3.0`, дробная константа | Слов автора с этим примером не найдено. | — | — | — |
| Степень `**`: ассоциативность и приоритет | Вопрос автора: «ассоциативность ** и приоритет можно сделать как в Python?» [журнал: `2026-11-07.md:89`]. Пояснения «`-2 ** 2` есть `-(2 ** 2)`» и т.д. — текст Codex (там же, строки 91–101), не слова автора. | `git show 3324c44b8^:LMX_blog/2026-11-07.md:89-101` | 07.11 [журнал] | Да: 23.12 (ниже) сказано, что степень подчиняется общему правилу операторов. |
| Степень как все операторы | «здесь подход тот же самый что мы применяли при вычислении выражений, спроси у fable. Я не понял твоего вопроса, почему ты спрашиваешь только про степень? А все остальные операторы?» | `2026-12-23-operator-implementation-by-type.md:8` | 23.12 | Это последнее слово. Отдельного правила для `**` нет. |
| Отрицательная степень, `2 ** -2` | Слов автора нет. Предложение Opus (целое в отрицательной степени — отказ или `double`) в `q/power-numeric-contract-20261222.md:20-21`; ответ автора — только «то же, что остальные операторы». | — | — | Не отвечено. |
| `0 ** 0` | Слов автора о результате нет. | — | — | — |
| `-2 ** 2` | Слов автора нет (строки книги `:541`, `:547`, `:548`). | — | — | — |
| Переполнение и младшие разряды | «переполнение используется в алгоритмах везде, какую еще операцию вы запретили? Число 13 не запретили?» | `2026-12-17-author-numbers-table-overflow.md:24` | 17.12 | Нет. |
| Переполнение: ответ | «Про переполнение нашел ответ? Оно везде используется в алгоритмах -- компилируем с ключом который позволяет его». | `q/integer-overflow-20261217.md:22` (цитата из 18.12) | 18.12 | Нет. |
| Переполнение: предел проверок | «L2 интерп и L3 проверяют не больше чем проверяет JVM. Это и есть максимум» | `LMX_blog/2026-12-16-checks-no-more-than-jvm.md:7` | 16.12 | Нет. |
| Фраза «Интерпретатор отказывает…» | Фраза 22.11 «Интерпретатор отказывает всякий раз, когда точный результат не помещается в тип: первая строка тоже отказывает.» — текст вопроса агента. Автор ответил: «это не мой стиль выражаться. Дай ссылку на файл и номер строки». | `2026-12-17-author-numbers-table-overflow.md:13-19`; `2026-11-22.md:18` | 17.12 | Да: основанием не служит (17.12). Книга `:2317` и `:209` — ответ «не проверяется». |
| Низкие разряды целого | В записях `LMX_blog` 21.12 не найдено. В моём индексе памяти есть запись от 21.12; строку не цитирую. | — | — | — |
| Математические адаптеры как образец стиля | «я тебе показывал тот патч еще чтобы вы освоили стиль программирования LMX -- иначе Си подобный код получается ужасен. Изучи как там адаптеры переделали LMX\docs\core_catalog\bindings\math.lm2 (было с дебильным capi который сейчас в комментах там остался)» | Цитата в `q/coder-self-answers-20261205.md:657` (внутри ответа агента); дата 05.12 | 05.12 | Нет известного изменения; принцип К33 «в силе» там же, `:660`. |

---

## B. Опись (только факты)

### B1. `third_party/`

Папка одна: `third_party/lmx_c99_compact/` (README: `README.md:66-68`, `README_RU.md:66-68`). Лицензии по таблице `README_RU.md` и `extensions/numeric_extra/README.ru.md:25-34`. Сам архив — `LICENSE.integration`: Zero-Clause BSD, «Copyright (C) 2026 LMX C99 bundle contributors».

| Библиотека | Папка (файлы, байты) | Лицензия (файл) | Функции (имена в публичном заголовке) | Только libc? |
|---|---|---|---|---|
| decNumber (`decimal`, большие десятичные) | `vendor/decnumber/`: 23 файла, 991 824 Б | `ICU-license.html` | `decNumber.h`: 67 имён (`decNumberFromString(decNumber *, const char *, decContext *)` и т.д.) | Заголовки и `.c` включают libc и свои (`decNumberLocal.h`). |
| mpdecimal (`decimal`) | `vendor/mpdecimal/`: 34 файла, 593 033 Б | `COPYRIGHT.txt` (Stefan Krah, 2008–2025, текст BSD-подобный; SPDX не сверял) | `mpdecimal.h.in`: 340 имён `mpd_*` (`void mpd_add(mpd_t *result, const mpd_t *a, const mpd_t *b, mpd_context_t *ctx);`, строка 601) | Видно `<stdio.h>`, `<stdlib.h>`, `<string.h>`, `<assert.h>`, `<limits.h>` и свои заголовки. Условные `<intrin.h>` в `bits.h`, `typearith.h`; `<cinttypes>`, `<cstdint>` в `mpdecimal.h.in` (шаблон, условие не проверено). |
| LibTomMath (большие целые) | `vendor/libtommath/`: 161 файл, 322 533 Б | `LICENSE` (public domain) | `tommath.h`: 188 имён `mp_*` (`mp_err mp_init(mp_int *a) MP_WUR;`, строка 268) | Нет. Платформенный генератор случайных чисел `bn_s_mp_rand_platform.c` включает `<windows.h>`, `<wincrypt.h>`, `<sys/random.h>` (условие не проверено). |
| IMath (большие целые и рациональные) | `vendor/imath/`: 7 файлов, 127 451 Б | `LICENSE` (MIT) | `imath.h`: 66 имён `mp_int_*`; `imrat.h`: 45 имён `mp_rat_*` (`mp_result mp_int_add(mp_int a, mp_int b, mp_int c);`, строка 166) | `README.lmx.md` есть; по заголовкам — libc. |
| LibBF (произвольная двоичная точность, `real`) | `vendor/libbf/`: 7 файлов, 272 725 Б | `LICENSE` (MIT, Fabrice Bellard 2017–2025) | `libbf.h`: 78 имён `bf_*` (`int bf_add(bf_t *r, const bf_t *a, const bf_t *b, limb_t prec, bf_flags_t flags);`, строка 282) | `libbf.c` включает `<immintrin.h>` (условие не проверено). |
| SoftFloat 3e (IEEE binary16/32/64/80/128) | `vendor/softfloat/`: 310 файлов, 1 236 634 Б | `COPYING.txt` (BSD-3, Hauser) | `softfloat.h`: 76 имён `f16_*`…`f128_*` | Да (по заголовкам). |
| LibTomFloat (экспериментальная арифметика) | `vendor/libtomfloat/`: 57 файлов, 61 650 Б | `LICENSE` (public domain OR WTFPL) | `tomfloat.h`: 56 имён `mpf_*`/`tomfloat_*` | Файлы `mpf_*.c` включают `<tomfloat.h>`; libc не проверял построчно. |
| cephes, mbedtls (`bignum.c`, 69 936 Б), другие | `vendor/cephes/` — функции спецфункций, не числа; `vendor/mbedtls/` — `bignum.h`, `bignum_core.c` (Apache-2.0 OR GPL-2.0-or-later) | — | — | — |

Полный список объявлений — в `dev/k3-work/finder/NUMBERS-LIBRARY-SIGNATURES.tsv` (строка, файл, номер строки, объявление): imath 111, libbf 78, libtommath 166, libtomfloat 55, mpdecimal 338, softfloat 114, decnumber 57 строк. Не все строки — функции: в decnumber и mpdecimal есть макросы и комментарии; проверял только по шаблону имени.

Что не сделано: построчной проверки, что каждый `.c` без зависимостей, кроме libc; проверки условий `#if` для платформенных include.

### B2. Математические адаптеры

- Сейчас: `docs/core_catalog/bindings/math.lm2` (41 238 строк). Это адаптер математики; адаптеры чисел — в разделе B2a ниже.
- Нет в `lmx-dev/kernel-3/` и `src/`. В `lmx-dev/old/` найден только `bootstrap/tests/fixtures/c_math_door.lm2` (не адаптер).
- Форма одного адаптера (`math.lm2:21–32`, дословно):

```
math:
    cephes:
        case:
            double:
                a:
                    a :double
                    return: double
                    # Arguments:
                    #   a (double): Evaluation point of the complementary Gaussian error function.
                    # Usage and sources: help/base_cephes.md#method-capi_2244a9b566f386bc
                    erfc:
                        return: c.lmx_cephes_erfc(a)
```

Коротко: `math` → `cephes` → `case` → группа по форме `double:` → группа DATA `a:` (поле `a :double`, `return: double`) → метод `erfc:`, чей `return:` вызывает C-функцию `c.lmx_cephes_erfc(a)`. Имена входов — именованные поля DATA; вызов передаёт их позиционно (`c.lmx_cephes_igami(a y0)`, строка 46–48).
### B2a. Числовые адаптеры: `number.lm2` и расширения (дополнение по просьбе fable_pc)

Адаптеры чисел кроме `math.lm2`: `docs/core_catalog/bindings/number.lm2` и пять файлов в `bindings/extensions/`, пример в `examples/`. Все пути в `docs/core_catalog/`.

| Файл | Размер, строки | Что держит |
|---|---|---|
| `bindings/number.lm2` | 1 658 813 Б | Главный адаптер чисел. Группа `number:` с пятью семействами (строки верхнего уровня): `bigint:` (стр. 12; подгруппы `imath:`, `libtommath:`), `decimal:` (стр. 3612; `decnumber:`, `mpdecimal:`), `fixed:` (стр. 12327; `libfixmath:`), `float:` (стр. 12910; `fp16:`, `softfloat:`), `real:` (стр. 15789 до конца файла; `libbf:`, `libtomfloat:`). Включает девять заголовков `lmx_native/…` (строки 1–9): base_decnumber, base_libtommath, base_mpdecimal, numeric_extra_fp16, _imath, _libbf, _libfixmath, _libtomfloat, _softfloat. |
| `bindings/extensions/base_decnumber.lm2` | 11 строк, 329 Б | Дополнения к `decnumber`: `include: "../number.lm2"`; вызов `DEC_INIT_DECIMAL64` как значение `decimal64Context`. |
| `bindings/extensions/base_mpdecimal.lm2` | 32 строки, 925 Б | Дополнения к `mpdecimal`: режим округления `RoundHalfEvenCall` (`c.MPD_ROUND_HALF_EVEN`) и флаг `MPD_Rounded`. |
| `bindings/extensions/base_libtommath.lm2` | 11 строк, 248 Б | Дополнения к LibTomMath: код `MP_OKAY` как вызов `okay`. |
| `bindings/extensions/numeric_extra_libbf.lm2` | 19 строк, 646 Б | Дополнения к LibBF (`real`): режим округления `BF_RNDN` (`roundToNearest`, тип `number\real\libbf\bf_flags_t`) и вызов realloc; включает `examples/more_science_real_allocator.h`. |
| `bindings/extensions/numeric_extra_imath.lm2` | 11 строк, 245 Б | Дополнения к IMath: код `MP_OK` как вызов `okay`. |
| `examples/more_science_decimal_invoice.lm3` | 18 строк, 736 Б | Пример: сумма `0.10 + 0.20` в `decimal` через decNumber (`decDoubleFromString`, `decDoubleAdd`, `decDoubleToString`), проверка `"0.30"` через `Standard\assert`. Подключает `bindings/standard.lm2` и `bindings/extensions/base_decnumber.lm2`. |

Заметка: `number.lm2` — адаптер; тесты его не читали. Адаптеры `signature_adapters/base_libtommath.lm2`, `base_mpdecimal.lm2`, `numeric_extra_libbf.lm2` тоже есть, но не просматривал. История: последний коммит файла `number.lm2` — `9ed9cbd2d`.

### B3. Ядро: файлы с числами (`lmx-dev/kernel-3/kernel/`)

| Файл | Строк | Что держит (по первой строке комментария) | Упоминаний (термины B3) |
|---|---|---|---|
| `numbers.lm2` | 1127 | Таблица записей голых чисел: каждой записи без суффикса — автоматически присвоенный тип | 49 |
| `fold.lm2` | 568 | Свёртка одного читателя: `+ - * /`, `% << >> & ^ \| ~`, сравнения; результат — открытое число | 26 |
| `static.lm2` | 1205 | Целые, известные переводчику до запуска: размер и выравнивание типа, статические операции C | 10 |
| `conversion_table.lm2` | 216 | Таблица преобразований канонических типов; строки `bigint`, `decimal`, `real` не написаны (комментарий, строка 3) | 1 |
| `operations.lm2` | 743 | Операции одного списка выражений (этап 1a) | 0 термина; 4 `**` |
| `types.lm2` | 1838 | Закрытый набор типов | 58 |
| `frame_types.lm2` | 59 | Границы материализации | 0 |
| `operand.lm2` | 86 | Операнды в выражении | 0 |
| `conversion_index.lm2` | 178 | Подготовленный индекс преобразований | 0 |

Дополнительно по термину (число строк): `literal.lm2` 43, `walk.lm2` 31, `printer.lm2` 20, `memory.lm2` 18, `graph_tool.lm2` 13, `l1_emit_expr.lm2` 21, `l1_emit_decl.lm2` 6, `admission.lm2` 6, `layout.lm2` 5, `graph_put.lm2` 5, `builder.lm2` 5.

Строки со словами `bigint|real|decimal|ldouble|precision|rounding|pow` (ядро, первые из найденных; полный список — в TSV):

- `conversion_table.lm2:3` — «(Text, DecimalText, Address, FILE, bigint, decimal, real, categoryFlag, None) is not authored»
- `numbers.lm2:3–4` — «each spelling written without a suffix has a row, and each row an automatically assigned type that holds the spelling exactly»
- `fold.lm2:15` — «An operation of open numbers only is computed EXACTLY … and its result is open»
- `fold.lm2:26` — «not in the long double of the host, which is not the same on every compiler»
- `fold.lm2:27` — «Its result is open: a record of the decimal family over ldouble»
- `fold.lm2:371`, `:474` — метки `real:` (ветви по типу)
- `graph_put.lm2:136` — `return: Types\arena_to_ref_lmx\real(arena)`
- `graph_put.lm2:158` — `return: Types\arena_to_ref_lmx\decimal(arena)`
- `arrays.lm2:330` — `zero :ldouble 0`
- `admission.lm2:267` — «a floating number with no suffix is read …»

Слово `pow`: в ядре `kernel-3/kernel/` строк со словом `pow` (как отдельным словом) не найдено. Слово `**`: 19 строк в 8 файлах (`operations.lm2:145,159,166,169`; `walk.lm2:2251,2269,6947,6949`; `scan.lm2:24,161,212,352`; `l1_emit_expr.lm2`; `reader.lm2:2116`; `printer.lm2`; `writer.lm2:1218`; `l1_graph.lm2:259`). Почти все — текст комментариев или C-указатели `**`, не степень. Реальная степень в `walk.lm2:2251` — список «`:= .: += … **=`» как составные операции, и в `walk.lm2:2269` — список «`?: : -> ** ::`».

`src/` повторяет то же дерево (`src/kernel/types/types.lm2` = 58, `src/kernel/parser/numbers.lm2` = 49 и т.д.).

### B4. Книга (`html/LMX_semantics.en.md`)

Строки с `bigint`, `real`, `decimal`, `precision`, `rounding`, и степенной `**` (английское слово `real` тоже совпадает в TSV, например `:3079`, `:3125`, `:3132` — это не числа):

| Строка | Текст (сокращённо, дословно) |
|---|---|
| 150 | «Meaning can be a count, integer, rational number, profile-precision number, complex number …» |
| 154 | «The numeric contract chain is flag → nonnegative integer → integer → rational → profile-precision number → complex number.» |
| 156 | «decimal notation and machine words become graph values when …» |
| 161 | «`double` is the primitive profile-precision floating-point type.» |
| 172 | «In `x :ldouble 0.1`, the declaration supplies the representation, so the initializer is read directly at `ldouble` precision.» |
| 181 | «…a table of bare-number spellings … gives each spelling written without a suffix an automatically assigned type that holds it exactly, among the machine integers and floating-point types, `bigint`, `decimal` and `real`» |
| 207 | «Calling it performs the conversion and checks the specified range, representation, precision …» |
| 209 | «The built-in conversion between integer types keeps the low bits of the value and does not fail, as on the JVM: `u16(255) → u8` gives 255, and `u16(256) → u8` gives 0.» |
| 346 | «…operations such as `for`, `=`, `**`, `::` and `merge`» |
| 541 | «`**` has priority 131 on the common scale, with a right-hand minimum of 131 … power right-associative» |
| 547–552 | таблица: `-2 ** 2` → −4; `(-2) ** 2` → 4; `2 ** -2` → «admissibility follows the numeric type contract»; `2 ** 3 ** 2` → 512; `2 * 3 ** 2` → 18; `2 ** 3 * 4` → 32 |
| 659 | «In `2 + 3 * 4` … the graph builder can apply both built-in operations and store `14`.» |
| 747, 800, 806, 808 | `[**]` — матричная степень, не числовая |
| 826 | «They include machine integers and floating-point types, `bigint`, `real`, and `decimal`; … A backend library is an implementation choice, while the source contract defines range, precision, rounding, and conversion behavior.» |
| 828 | «The selected method contract defines purity for arithmetic, `sqrt`, `sin`, `cos`, `pow`, `abs`, `gcd`, and rounding.» |
| 832 | «A `real` context can state precision, rounding, status, traps, and required exactness. A `decimal` context additionally specifies exponent limits and quantization.» |
| 834 | «…the extended numeric families, explicit conversions, selected pure functions, and numeric Arrays …» |
| 2315 | «The compound operations are … and `**=`.» |
| 2317 | «Numeric typing applies to all numeric types. … the result keeps the low bits … Powers, negative or fractional exponents, `0 ** 0`, numerical failures and write atomicity follow the selected numeric and write contracts.» |

Книга не содержит слов `long double` в числовом разделе; `pow` встречается в строке 828 (как имя функции в контракте метода).

### B5. Тесты (`lmx-dev/kernel-3/tests/`)

Всего 330 файлов. Файлов со словами `bigint|real|decimal|ldouble|precision|rounding` или `**`: 34. Ключевые:

| Файл:строка | Что ожидает |
|---|---|
| `numbers_pairs.lm2:4–5, 26` | Сумма сверх 2^64−1 (`18446744073709551615 + 1`) — это две записи, пока не написан `bigint`; тест станет красным, когда `bigint` появится. Ожидания — по документам. |
| `c_words.lm2:36–38` | `real :int 1`, `decimal :int 2`, `if: real + decimal != 3` → `return: 6`. Здесь `real` и `decimal` — имена полей, не типы. |
| `fold_bases.lm2:4, 41` | Число в base 16 или 8 имеет TYPE в свёртке; десятичная сумма точна («a decimal sum is exact»). |
| `fold_random_gen.lm2:23, 33` | Генератор не включает `double` и значения больше 2^64−1 («bigint is not written»). |
| `pair.lm2:944–955` | Имена результатов: `1.5 + 2.5` записывается `4.0` (decimal над real 8 байт); `1 << 63` — `9223372036854775808`. |
| `fold.lm2:125–188`, `graph_dump.lm2:658–695`, `numbers_pairs.lm2:66–71` | Семейство `decimal`: проверка имени семейства и типа `typeDecimal`. |
| `conversion_table.lm2:91` | Литерал семейства `decimal` преобразуется в целевой тип. |
| `form_gate.lm2:902` | Значение с `decimal` как тип формы. |

Оператор `**` в тестах ядра: в LMX-тестах степени нет; `lexer.lm2:21` содержит `**=x` как текст токена; остальные совпадения — C-указатели в тексте.

Таблица приёмки `tools/lmx_dev/acceptance_cases.tsv`: одна строка с `decimal` — `fold_bases` (строка 308): «a numeral in base 16 or 8 has its TYPE in the fold; a decimal one is exact». Строк с `**`, `real` или `bigint` в таблице нет.

---

## Что не проверено

- Файлы `2026-11-30-data-and-assignment.md`, `2026-12-01-lmx-revision.md`, `2026-12-09-dot-five-and-double-equals.md`, `2026-12-09-no-g-subparser-receivers.md`: найдены поиском по словам, не прочитаны.
- Лицензия mpdecimal по SPDX, условия `#if` для SIMD- и Windows-заголовков, полная проверка libc-only.
- Запись «одна таблица» от 20.12 из индекса памяти: в `LMX_blog` строки о числах не найдено.
