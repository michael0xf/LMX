# Текст

[Все группы операторов](../operators.ru.md)

Группа: `text`.

## Связанные группы

- [Шрифты](text-font.ru.md) — `text\font`.
- [Регулярные выражения](text-regex.ru.md) — `text\regex`.
- [Поиск в тексте](text-search.ru.md) — `text\search`.
- [Unicode](text-unicode.ru.md) — `text\unicode`.

## Стандартные методы

### Поиск и преобразование текста

| Метод | Форма | Действие |
| --- | --- | --- |
| [`text\compare`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L98) | `compare(first, second, order)` | Сравнить байтовые строки лексикографически и вернуть -1, 0 или 1. По умолчанию: `order` — `0`. |
| [`text\format`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L297) | `format(value, base)` | Записать точное целое в системе счисления с основанием от 2 до 36. По умолчанию: `base` — `10`. |
| [`text\indexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L49) | `indexOf(text, part, start, same)` | Найти первое вхождение байтовой подстроки с указанной позиции; вернуть -1 при отсутствии. По умолчанию: `start` — `0`, `same` — `0`. |
| [`text\lastIndexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L60) | `lastIndexOf(text, part, start, same)` | Найти последнее вхождение байтовой подстроки не позже указанной позиции. По умолчанию: `start` — `length(text)`, `same` — `0`. |
| [`text\padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L214) | `padLeft(text, width, fill)` | Дополнить текст слева повторением заполнителя до заданной ширины. |
| [`text\padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L220) | `padRight(text, width, fill)` | Дополнить текст справа повторением заполнителя до заданной ширины. |
| [`text\parse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L327) | `parse(text, base)` | Разобрать целую строку как точное знаковое целое с основанием от 2 до 36. По умолчанию: `base` — `10`. |
| [`text\removePrefix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L281) | `removePrefix(text, affix, same)` | Удалить один совпавший буквальный префикс. По умолчанию: `same` — `0`. |
| [`text\removeSuffix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L287) | `removeSuffix(text, affix, same)` | Удалить один совпавший буквальный суффикс. По умолчанию: `same` — `0`. |
| [`text\translate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L231) | `translate(text, from, to, same)` | Одновременно заменить байты по двум равным по длине алфавитам. По умолчанию: `same` — `0`. |
| [`text\trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L164) | `trim(text, chars, predicate, same)` | Удалить выбранные граничные символы с обоих концов текста. По умолчанию: `predicate` — `0`, `same` — `0`. |
| [`text\trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L176) | `trimEnd(text, chars, predicate, same)` | Удалить выбранные символы в конце текста. По умолчанию: `predicate` — `0`, `same` — `0`. |
| [`text\trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L170) | `trimStart(text, chars, predicate, same)` | Удалить выбранные символы в начале текста. По умолчанию: `predicate` — `0`, `same` — `0`. |

### Профили последовательностей и текста

| Метод | Форма | Действие |
| --- | --- | --- |
| [`text\cycle`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L114) (text) | `cycle(items, count, rejectNegative)` | Повторить текст заданное конечное число раз. По умолчанию: `rejectNegative` — `0`. |
| [`text\join`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L104) (text) | `join(parts, separator)` | Объединить текстовые части с заданным разделителем. |
| [`text\padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L92) (text) | `padLeft(text, width, fill)` | Дополнить текст слева до заданной ширины; профиль предоставляет пробел по умолчанию. `fill` по умолчанию — один пробел. |
| [`text\padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L95) (text) | `padRight(text, width, fill)` | Дополнить текст справа до заданной ширины; профиль предоставляет пробел по умолчанию. `fill` по умолчанию — один пробел. |
| [`text\trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L76) (text) | `trim(text, chars, predicate, same)` | Удалить выбранные символы с обоих концов текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |
| [`text\trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L82) (text) | `trimEnd(text, chars, predicate, same)` | Удалить выбранные символы в конце текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |
| [`text\trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L79) (text) | `trimStart(text, chars, predicate, same)` | Удалить выбранные символы в начале текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

## Библиотеки

- [stb](#library-base-stb)
- [Embedded Artistry libc](#library-bundles-extra-ea-libc)
- [gb](#library-bundles-extra-gb)
- [ryu](#library-core-helpers-ryu)
- [tiny_regex_c](#library-extras-tiny-regex-c)
- [libwapcaplet](#library-netsurf-extra-libwapcaplet)
- [APR](#library-platform-extra-apr)
- [SDL3](#library-platform-extra-sdl3)
- [utf8](#library-text-paths-utf8)

<a id="library-base-stb"></a>
## stb

Утилиты для изображений, текста, геометрии и вспомогательных задач с отдельными макросами реализации. Адаптер следует правилам реализации и владения своего заголовка.

[Справка библиотеки](../../docs/core_catalog/bindings/base_stb.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_stb.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_stb.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\stbsp_set_separators`](../../third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L214) | `extern void stbsp_set_separators ( char comma , char period )` |
| [`text\stbsp_snprintf`](../../third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L211) | `extern int stbsp_snprintf ( char * buf , int count , char const * fmt , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )` |
| [`text\stbsp_sprintf`](../../third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L210) | `extern int stbsp_sprintf ( char * buf , char const * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )` |
| [`text\stbsp_vsnprintf`](../../third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L209) | `extern int stbsp_vsnprintf ( char * buf , int count , char const * fmt , va_list va )` |
| [`text\stbsp_vsprintf`](../../third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L208) | `extern int stbsp_vsprintf ( char * buf , char const * fmt , va_list va )` |
| [`text\stbsp_vsprintfcb`](../../third_party/lmx_c99_compact/vendor/stb/stb_sprintf.h#L213) | `extern int stbsp_vsprintfcb ( STBSP_SPRINTFCB * callback , void * user , char * buf , char const * fmt , va_list va )` |

<a id="library-bundles-extra-ea-libc"></a>
## Embedded Artistry libc

Переносимые libc-подобные операции в пространстве имён lmx_ea_, без конфликтов с libc системы. Операции памяти, потоков и форматирования сохраняют собственные правила владения.

[Справка библиотеки](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) · [Каталог операций](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\lmx_ea_isalnum`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L18) | `int lmx_ea_isalnum ( int ch )` |
| [`text\lmx_ea_isalpha`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L19) | `int lmx_ea_isalpha ( int ch )` |
| [`text\lmx_ea_isascii`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L20) | `int lmx_ea_isascii ( int ch )` |
| [`text\lmx_ea_isblank`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L21) | `int lmx_ea_isblank ( int ch )` |
| [`text\lmx_ea_iscntrl`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L22) | `int lmx_ea_iscntrl ( int ch )` |
| [`text\lmx_ea_isdigit`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L23) | `int lmx_ea_isdigit ( int ch )` |
| [`text\lmx_ea_isgraph`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L24) | `int lmx_ea_isgraph ( int ch )` |
| [`text\lmx_ea_islower`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L25) | `int lmx_ea_islower ( int ch )` |
| [`text\lmx_ea_isprint`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L26) | `int lmx_ea_isprint ( int ch )` |
| [`text\lmx_ea_ispunct`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L27) | `int lmx_ea_ispunct ( int ch )` |
| [`text\lmx_ea_isspace`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L28) | `int lmx_ea_isspace ( int ch )` |
| [`text\lmx_ea_isupper`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L29) | `int lmx_ea_isupper ( int ch )` |
| [`text\lmx_ea_isxdigit`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L30) | `int lmx_ea_isxdigit ( int ch )` |
| [`text\lmx_ea_strchr`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L46) | `char * lmx_ea_strchr ( const char * s , int c )` |
| [`text\lmx_ea_strchrnul`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L47) | `char * lmx_ea_strchrnul ( const char * s , int c )` |
| [`text\lmx_ea_strcmp`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L43) | `int lmx_ea_strcmp ( const char * a , const char * b )` |
| [`text\lmx_ea_strcoll`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L45) | `int lmx_ea_strcoll ( const char * a , const char * b )` |
| [`text\lmx_ea_strcspn`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L52) | `size_t lmx_ea_strcspn ( const char * s , const char * reject )` |
| [`text\lmx_ea_strdup`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L56) | `char * lmx_ea_strdup ( const char * s )` |
| [`text\lmx_ea_strlen`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L41) | `size_t lmx_ea_strlen ( const char * s )` |
| [`text\lmx_ea_strncmp`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L44) | `int lmx_ea_strncmp ( const char * a , const char * b , size_t n )` |
| [`text\lmx_ea_strndup`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L57) | `char * lmx_ea_strndup ( const char * s , size_t n )` |
| [`text\lmx_ea_strnlen`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L42) | `size_t lmx_ea_strnlen ( const char * s , size_t max_n )` |
| [`text\lmx_ea_strnstr`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L50) | `char * lmx_ea_strnstr ( const char * s , const char * needle , size_t n )` |
| [`text\lmx_ea_strpbrk`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L53) | `char * lmx_ea_strpbrk ( const char * s , const char * accept )` |
| [`text\lmx_ea_strrchr`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L48) | `char * lmx_ea_strrchr ( const char * s , int c )` |
| [`text\lmx_ea_strspn`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L51) | `size_t lmx_ea_strspn ( const char * s , const char * accept )` |
| [`text\lmx_ea_strstr`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L49) | `char * lmx_ea_strstr ( const char * s , const char * needle )` |
| [`text\lmx_ea_strtok`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L54) | `char * lmx_ea_strtok ( char * s , const char * delimiters )` |
| [`text\lmx_ea_strtok_r`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L55) | `char * lmx_ea_strtok_r ( char * s , const char * delimiters , char * * state )` |
| [`text\lmx_ea_strtoll`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L72) | `long long lmx_ea_strtoll ( const char * s , char * * end , int base )` |
| [`text\lmx_ea_strtoull`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L73) | `unsigned long long lmx_ea_strtoull ( const char * s , char * * end , int base )` |
| [`text\lmx_ea_toascii`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L31) | `int lmx_ea_toascii ( int ch )` |
| [`text\lmx_ea_tolower`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L32) | `int lmx_ea_tolower ( int ch )` |
| [`text\lmx_ea_toupper`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L33) | `int lmx_ea_toupper ( int ch )` |

<a id="library-bundles-extra-gb"></a>
## gb

C-утилиты памяти, строк, контейнеров и платформенных служб. Учитываются точный профиль платформы и владелец каждой выделенной области.

[Справка библиотеки](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Каталог операций](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\gb_bprintf`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2093) | `GB_DEF char * gb_bprintf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )` |
| [`text\gb_bprintf_va`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2094) | `GB_DEF char * gb_bprintf_va ( char const * fmt , va_list va )` |
| [`text\gb_fprintf`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2090) | `GB_DEF isize gb_fprintf ( gbFile * f , char const * fmt , ... ) GB_PRINTF_ARGS ( 2 )` |
| [`text\gb_fprintf_va`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2091) | `GB_DEF isize gb_fprintf_va ( gbFile * f , char const * fmt , va_list va )` |
| [`text\gb_printf`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2086) | `GB_DEF isize gb_printf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )` |
| [`text\gb_printf_err`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2088) | `GB_DEF isize gb_printf_err ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )` |
| [`text\gb_printf_err_va`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2089) | `GB_DEF isize gb_printf_err_va ( char const * fmt , va_list va )` |
| [`text\gb_printf_va`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2087) | `GB_DEF isize gb_printf_va ( char const * fmt , va_list va )` |
| [`text\gb_snprintf`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2095) | `GB_DEF isize gb_snprintf ( char * str , isize n , char const * fmt , ... ) GB_PRINTF_ARGS ( 3 )` |
| [`text\gb_snprintf_va`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2096) | `GB_DEF isize gb_snprintf_va ( char * str , isize n , char const * fmt , va_list va )` |
| [`text\gb_str_concat`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1384) | `GB_DEF void gb_str_concat ( char * dest , isize dest_len , char const * src_a , isize src_a_len , char const * src_b , isize src_b_len )` |
| [`text\gb_str_has_prefix`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1378) | `GB_DEF b32 gb_str_has_prefix ( char const * str , char const * prefix )` |
| [`text\gb_str_has_suffix`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1379) | `GB_DEF b32 gb_str_has_suffix ( char const * str , char const * suffix )` |
| [`text\gb_str_to_f32`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1390) | `GB_DEF f32 gb_str_to_f32 ( char const * str , char * * end_ptr )` |
| [`text\gb_str_to_f64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1391) | `GB_DEF f64 gb_str_to_f64 ( char const * str , char * * end_ptr )` |
| [`text\gb_str_to_i64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1389) | `GB_DEF i64 gb_str_to_i64 ( char const * str , char * * end_ptr , i32 base )` |
| [`text\gb_str_to_lower`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1363) | `GB_DEF void gb_str_to_lower ( char * str )` |
| [`text\gb_str_to_u64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1388) | `GB_DEF u64 gb_str_to_u64 ( char const * str , char * * end_ptr , i32 base )` |
| [`text\gb_str_to_upper`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1364) | `GB_DEF void gb_str_to_upper ( char * str )` |
| [`text\gb_strcmp`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1368) | `GB_DEF i32 gb_strcmp ( char const * s1 , char const * s2 )` |
| [`text\gb_strcpy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1370) | `GB_DEF char * gb_strcpy ( char * dest , char const * source )` |
| [`text\gb_string_allocation_size`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1540) | `GB_DEF isize gb_string_allocation_size ( gbString const str )` |
| [`text\gb_string_append`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1533) | `GB_DEF gbString gb_string_append ( gbString str , gbString const other )` |
| [`text\gb_string_append_fmt`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1537) | `GB_DEF gbString gb_string_append_fmt ( gbString str , char const * fmt , ... )` |
| [`text\gb_string_append_length`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1534) | `GB_DEF gbString gb_string_append_length ( gbString str , void const * other , isize num_bytes )` |
| [`text\gb_string_append_rune`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1536) | `GB_DEF gbString gb_string_append_rune ( gbString str , Rune r )` |
| [`text\gb_string_appendc`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1535) | `GB_DEF gbString gb_string_appendc ( gbString str , char const * other )` |
| [`text\gb_string_are_equal`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1541) | `GB_DEF b32 gb_string_are_equal ( gbString const lhs , gbString const rhs )` |
| [`text\gb_string_available_space`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1531) | `GB_DEF isize gb_string_available_space ( gbString const str )` |
| [`text\gb_string_capacity`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1530) | `GB_DEF isize gb_string_capacity ( gbString const str )` |
| [`text\gb_string_clear`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1532) | `GB_DEF void gb_string_clear ( gbString str )` |
| [`text\gb_string_duplicate`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1528) | `GB_DEF gbString gb_string_duplicate ( gbAllocator a , gbString const str )` |
| [`text\gb_string_free`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1527) | `GB_DEF void gb_string_free ( gbString str )` |
| [`text\gb_string_length`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1529) | `GB_DEF isize gb_string_length ( gbString const str )` |
| [`text\gb_string_make`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1525) | `GB_DEF gbString gb_string_make ( gbAllocator a , char const * str )` |
| [`text\gb_string_make_length`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1526) | `GB_DEF gbString gb_string_make_length ( gbAllocator a , void const * str , isize num_bytes )` |
| [`text\gb_string_make_reserve`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1524) | `GB_DEF gbString gb_string_make_reserve ( gbAllocator a , isize capacity )` |
| [`text\gb_string_make_space_for`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1539) | `GB_DEF gbString gb_string_make_space_for ( gbString str , isize add_len )` |
| [`text\gb_string_set`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1538) | `GB_DEF gbString gb_string_set ( gbString str , char const * cstr )` |
| [`text\gb_string_trim`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1542) | `GB_DEF gbString gb_string_trim ( gbString str , char const * cut_set )` |
| [`text\gb_string_trim_space`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1543) | `GB_DEF gbString gb_string_trim_space ( gbString str )` |
| [`text\gb_strlcpy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1372) | `GB_DEF isize gb_strlcpy ( char * dest , char const * source , isize len )` |
| [`text\gb_strlen`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1366) | `GB_DEF isize gb_strlen ( char const * str )` |
| [`text\gb_strncmp`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1369) | `GB_DEF i32 gb_strncmp ( char const * s1 , char const * s2 , isize len )` |
| [`text\gb_strncpy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1371) | `GB_DEF char * gb_strncpy ( char * dest , char const * source , isize len )` |
| [`text\gb_strnlen`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1367) | `GB_DEF isize gb_strnlen ( char const * str , isize max_len )` |
| [`text\gb_strrev`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1373) | `GB_DEF char * gb_strrev ( char * str )` |
| [`text\gb_strtok`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1376) | `GB_DEF char const * gb_strtok ( char * output , char const * src , char const * delimit )` |

<a id="library-core-helpers-ryu"></a>
## ryu

Кратчайшая запись числа с плавающей точкой, восстанавливающая исходное значение, а также фиксированный и экспоненциальный форматы. Буферные функции пишут в память вызывающего и возвращают длину без завершающего нуля.

[Справка библиотеки](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/core_helpers_ryu.lm3) · [Каталог операций](../../docs/core_catalog/catalog/core_helpers_ryu.lmx)

### Пример

Запись double со значением 1 в кратчайшем экспоненциальном формате с точным обратным преобразованием.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_core_helpers_ryu\capi_03546f11cfae0158(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `f` | `1.0` — An exactly representable double value. |
| `result` | A writable native char buffer with at least 25 bytes of capacity. |

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/core_helpers_ryu.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\d2exp`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L40) | `char * d2exp ( double d , uint32_t precision )` |
| [`text\d2exp_buffered`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L39) | `void d2exp_buffered ( double d , uint32_t precision , char * result )` |
| [`text\d2exp_buffered_n`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L38) | `int d2exp_buffered_n ( double d , uint32_t precision , char * result )` |
| [`text\d2fixed`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L36) | `char * d2fixed ( double d , uint32_t precision )` |
| [`text\d2fixed_buffered`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L35) | `void d2fixed_buffered ( double d , uint32_t precision , char * result )` |
| [`text\d2fixed_buffered_n`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L34) | `int d2fixed_buffered_n ( double d , uint32_t precision , char * result )` |
| [`text\d2s`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L28) | `char * d2s ( double f )` |
| [`text\d2s_buffered`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L27) | `void d2s_buffered ( double f , char * result )` |
| [`text\d2s_buffered_n`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L26) | `int d2s_buffered_n ( double f , char * result )` |
| [`text\f2s`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L32) | `char * f2s ( float f )` |
| [`text\f2s_buffered`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L31) | `void f2s_buffered ( float f , char * result )` |
| [`text\f2s_buffered_n`](../../third_party/lmx_c99_compact/vendor/ryu/ryu/ryu.h#L30) | `int f2s_buffered_n ( float f , char * result )` |

<a id="library-extras-tiny-regex-c"></a>
## tiny_regex_c

Сопоставление компактного подмножества регулярных выражений с возвратом позиции и длины совпадения. Компиляция использует общее статическое хранилище.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_tiny_regex_c.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_tiny_regex_c.lmx)

### Пример

Поиск a+ в caaab: смещение 1, длина 3 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_tiny_regex_c\capi_25f09bf8f4ed9160(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `pattern` | NUL-terminated ASCII regular expression "a+". |
| `text` | NUL-terminated ASCII text "caaab". |
| `matchlength` | Writable native int initialized to a sentinel before the call. |

Условия примера:

- Serialize overlapping uses of this implementation or use separate isolated instances; re\_compile uses static storage.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\re_compile`](../../third_party/lmx_c99_compact/vendor/tiny_regex_c/re.h#L50) | `re_t re_compile ( const char * pattern )` |
| [`text\re_match`](../../third_party/lmx_c99_compact/vendor/tiny_regex_c/re.h#L58) | `int re_match ( const char * pattern , const char * text , int * matchlength )` |
| [`text\re_matchp`](../../third_party/lmx_c99_compact/vendor/tiny_regex_c/re.h#L54) | `int re_matchp ( re_t pattern , const char * text , int * matchlength )` |

<a id="library-netsurf-extra-libwapcaplet"></a>
## libwapcaplet

Интернирование строк байтов в общей таблице со счётчиком ссылок: равные строки могут иметь одну идентичность.

[Справка библиотеки](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.lm3) · [Каталог операций](../../docs/core_catalog/catalog/netsurf_extra_libwapcaplet.lmx)

### Пример

Интернирование трёх ASCII-байтов LMX и проверка сохранённых длины и содержимого.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libwapcaplet\capi_6ed903f5d6d05d4f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `s` | Three readable ASCII bytes L,M,X. |
| `slen` | `3` — Byte count; input need not include a terminal NUL. |
| `ret` | Writable native lwc\_string pointer slot initialized to null; retain the returned reference until checks finish. |

Условия примера:

- Admit the lwc\_error projection; check and release the returned reference with lwc\_string\_unref after use.
- The intern table is shared state; follow the retained library ownership/concurrency contract rather than copying raw string pointers.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\lwc_intern_string`](../../third_party/lmx_c99_compact/vendor/libwapcaplet/include/libwapcaplet/libwapcaplet.h#L90) | `extern lwc_error lwc_intern_string ( const char * s , size_t slen , lwc_string * * ret )` |
| [`text\lwc_intern_substring`](../../third_party/lmx_c99_compact/vendor/libwapcaplet/include/libwapcaplet/libwapcaplet.h#L105) | `extern lwc_error lwc_intern_substring ( lwc_string * str , size_t ssoffset , size_t sslen , lwc_string * * ret )` |
| [`text\lwc_iterate_strings`](../../third_party/lmx_c99_compact/vendor/libwapcaplet/include/libwapcaplet/libwapcaplet.h#L333) | `extern void lwc_iterate_strings ( lwc_iteration_callback_fn cb , void * pw )` |
| [`text\lwc_string_caseless_hash_value`](../../third_party/lmx_c99_compact/vendor/libwapcaplet/include/libwapcaplet/libwapcaplet.h#L308) | Retrieve a hash value for the caseless content of the string. `static inline lwc_error lwc_string_caseless_hash_value ( lwc_string * str , lwc_hash * hash )` |
| [`text\lwc_string_caseless_isequal`](../../third_party/lmx_c99_compact/vendor/libwapcaplet/include/libwapcaplet/libwapcaplet.h#L243) | Check if two interned strings are case-insensitively equal. `static inline lwc_error lwc_string_caseless_isequal ( lwc_string * str1 , lwc_string * str2 , bool * ret )` |
| [`text\lwc_string_destroy`](../../third_party/lmx_c99_compact/vendor/libwapcaplet/include/libwapcaplet/libwapcaplet.h#L177) | Destroy an unreffed lwc\_string. `extern void lwc_string_destroy ( lwc_string * str )` |
| [`text\lwc_string_ref`](../../third_party/lmx_c99_compact/vendor/libwapcaplet/include/libwapcaplet/libwapcaplet.h#L140) | `static inline lwc_string * lwc_string_ref ( lwc_string * str )` |
| [`text\lwc_string_tolower`](../../third_party/lmx_c99_compact/vendor/libwapcaplet/include/libwapcaplet/libwapcaplet.h#L117) | Optain a lowercased lwc\_string from given lwc\_string. `extern lwc_error lwc_string_tolower ( lwc_string * str , lwc_string * * ret )` |

<a id="library-platform-extra-apr"></a>
## APR

Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. Хеш-таблицы принадлежат пулу.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_apr.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_apr.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `apr_cstr.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\apr_cstr_atoi`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L223) | Parse the C string str into a 32 bit number, and return it in \*n. `APR_DECLARE ( apr_status_t ) apr_cstr_atoi ( int * n , const char * str )` |
| [`text\apr_cstr_atoi64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L212) | Parse the C string str into a 64 bit number, and return it in \*n. `APR_DECLARE ( apr_status_t ) apr_cstr_atoi64 ( apr_int64_t * n , const char * str )` |
| [`text\apr_cstr_atoui`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L274) | Parse the C string str into an unsigned 32 bit number, and return it in \*n. `APR_DECLARE ( apr_status_t ) apr_cstr_atoui ( unsigned int * n , const char * str )` |
| [`text\apr_cstr_atoui64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L262) | Parse the C string str into an unsigned 64 bit number, and return it in \*n. `APR_DECLARE ( apr_status_t ) apr_cstr_atoui64 ( apr_uint64_t * n , const char * str )` |
| [`text\apr_cstr_casecmp`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L161) | Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent. `APR_DECLARE ( int ) apr_cstr_casecmp ( const char * str1 , const char * str2 )` |
| [`text\apr_cstr_casecmpn`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L175) | Perform a case-insensitive comparison of two strings atr1 and atr2, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent. `APR_DECLARE ( int ) apr_cstr_casecmpn ( const char * str1 , const char * str2 , apr_size_t n )` |
| [`text\apr_cstr_count_newlines`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L133) | `APR_DECLARE ( int ) apr_cstr_count_newlines ( const char * msg )` |
| [`text\apr_cstr_match_glob_list`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L104) | `APR_DECLARE ( int ) apr_cstr_match_glob_list ( const char * str , const apr_array_header_t * list )` |
| [`text\apr_cstr_match_list`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L111) | `APR_DECLARE ( int ) apr_cstr_match_list ( const char * str , const apr_array_header_t * list )` |
| [`text\apr_cstr_skip_prefix`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L283) | Skip the common prefix prefix from the C string str, and return a pointer to the next character after the prefix. `APR_DECLARE ( const char * ) apr_cstr_skip_prefix ( const char * str , const char * prefix )` |
| [`text\apr_cstr_split`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L81) | Divide input into substrings, interpreting any char from sep as a token separator. `APR_DECLARE ( apr_array_header_t * ) apr_cstr_split ( const char * input , const char * sep_chars , int chop_whitespace , apr_pool_t * pool )` |
| [`text\apr_cstr_split_append`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L92) | Like apr\_cstr\_split(), but append to existing array instead of creating a new one. `APR_DECLARE ( void ) apr_cstr_split_append ( apr_array_header_t * array , const char * input , const char * sep_chars , int chop_whitespace , apr_pool_t * pool )` |
| [`text\apr_cstr_strtoi64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L198) | Parse the C string str into a 64 bit number, and return it in \*n. `APR_DECLARE ( apr_status_t ) apr_cstr_strtoi64 ( apr_int64_t * n , const char * str , apr_int64_t minval , apr_int64_t maxval , int base )` |
| [`text\apr_cstr_strtoui64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L247) | Parse the C string str into an unsigned 64 bit number, and return it in \*n. `APR_DECLARE ( apr_status_t ) apr_cstr_strtoui64 ( apr_uint64_t * n , const char * str , apr_uint64_t minval , apr_uint64_t maxval , int base )` |
| [`text\apr_cstr_tokenize`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L125) | Get the next token from \*str interpreting any char from sep as a token separator. `APR_DECLARE ( char * ) apr_cstr_tokenize ( const char * sep , char * * str )` |

#### `apr_escape.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\apr_escape_echo`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L322) | Escape control characters in a string, as performed by the shell's 'echo' command. `APR_DECLARE ( apr_status_t ) apr_escape_echo ( char * escaped , const char * str , apr_ssize_t slen , int quote , apr_size_t * len )` |
| [`text\apr_escape_entity`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L253) | Apply entity encoding to a string. `APR_DECLARE ( apr_status_t ) apr_escape_entity ( char * escaped , const char * str , apr_ssize_t slen , int toasc , apr_size_t * len )` |
| [`text\apr_escape_hex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L354) | Convert binary data to a hex encoding. `APR_DECLARE ( apr_status_t ) apr_escape_hex ( char * dest , const void * src , apr_size_t srclen , int colon , apr_size_t * len )` |
| [`text\apr_escape_ldap`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L408) | Apply LDAP escaping to binary data. `APR_DECLARE ( apr_status_t ) apr_escape_ldap ( char * dest , const void * src , apr_ssize_t srclen , int flags , apr_size_t * len )` |
| [`text\apr_escape_path`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L187) | Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808. `APR_DECLARE ( apr_status_t ) apr_escape_path ( char * escaped , const char * path , apr_ssize_t slen , int partial , apr_size_t * len )` |
| [`text\apr_escape_path_segment`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L154) | Escape a path segment, as defined in RFC1808. `APR_DECLARE ( apr_status_t ) apr_escape_path_segment ( char * escaped , const char * str , apr_ssize_t slen , apr_size_t * len )` |
| [`text\apr_escape_shell`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L85) | Perform shell escaping on the provided string. `APR_DECLARE ( apr_status_t ) apr_escape_shell ( char * escaped , const char * str , apr_ssize_t slen , apr_size_t * len )` |
| [`text\apr_escape_urlencoded`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L222) | Urlencode a string, as defined in http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1. `APR_DECLARE ( apr_status_t ) apr_escape_urlencoded ( char * escaped , const char * str , apr_ssize_t slen , apr_size_t * len )` |
| [`text\apr_pescape_echo`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L342) | Escape control characters in a string, as performed by the shell's 'echo' command, and return the results from a pool. `APR_DECLARE ( const char * ) apr_pescape_echo ( apr_pool_t * p , const char * str , int quote )` |
| [`text\apr_pescape_entity`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L267) | Apply entity encoding to a string, returning the result from a pool. `APR_DECLARE ( const char * ) apr_pescape_entity ( apr_pool_t * p , const char * str , int toasc ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`text\apr_pescape_hex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L367) | Convert binary data to a hex encoding, and return the results from a pool. `APR_DECLARE ( const char * ) apr_pescape_hex ( apr_pool_t * p , const void * src , apr_size_t slen , int colon ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`text\apr_pescape_ldap`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L423) | Apply LDAP escaping to binary data, and return the results from a pool. `APR_DECLARE ( const char * ) apr_pescape_ldap ( apr_pool_t * p , const void * src , apr_ssize_t slen , int flags ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`text\apr_pescape_path`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L208) | Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808, returning the result from a pool. `APR_DECLARE ( const char * ) apr_pescape_path ( apr_pool_t * p , const char * str , int partial ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`text\apr_pescape_path_segment`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L165) | Escape a path segment, as defined in RFC1808, returning the result from a pool. `APR_DECLARE ( const char * ) apr_pescape_path_segment ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`text\apr_pescape_shell`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L100) | Perform shell escaping on the provided string, returning the result from the pool. `APR_DECLARE ( const char * ) apr_pescape_shell ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`text\apr_pescape_urlencoded`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L234) | Urlencode a string, as defined in http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1, returning the result from a pool. `APR_DECLARE ( const char * ) apr_pescape_urlencoded ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`text\apr_punescape_entity`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L300) | Decodes html entities or numeric character references in a string. `APR_DECLARE ( const char * ) apr_punescape_entity ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`text\apr_punescape_hex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L394) | Convert hex encoding to binary data, and return the results from a pool. `APR_DECLARE ( const void * ) apr_punescape_hex ( apr_pool_t * p , const char * str , int colon , apr_size_t * len )` |
| [`text\apr_punescape_url`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L140) | Unescapes a URL, leaving reserved characters intact, returning the result from a pool. `APR_DECLARE ( const char * ) apr_punescape_url ( apr_pool_t * p , const char * url , const char * forbid , const char * reserved , int plus ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`text\apr_unescape_entity`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L285) | Decodes html entities or numeric character references in a string. `APR_DECLARE ( apr_status_t ) apr_unescape_entity ( char * unescaped , const char * str , apr_ssize_t slen , apr_size_t * len )` |
| [`text\apr_unescape_hex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L380) | Convert hex encoded string to binary data. `APR_DECLARE ( apr_status_t ) apr_unescape_hex ( void * dest , const char * str , apr_ssize_t slen , int colon , apr_size_t * len )` |
| [`text\apr_unescape_url`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L120) | Unescapes a URL, leaving reserved characters intact. `APR_DECLARE ( apr_status_t ) apr_unescape_url ( char * escaped , const char * url , apr_ssize_t slen , const char * forbid , const char * reserved , int plus , apr_size_t * len )` |

#### `apr_fnmatch.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\apr_fnmatch`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L120) | Try to match the string to the given pattern, return APR\_SUCCESS if match, else return APR\_FNM\_NOMATCH. `APR_DECLARE ( apr_status_t ) apr_fnmatch ( const char * pattern , const char * strings , int flags )` |
| [`text\apr_fnmatch_test`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L128) | Determine if the given pattern is a regular expression. `APR_DECLARE ( int ) apr_fnmatch_test ( const char * pattern )` |
| [`text\apr_match_glob`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L143) | Find all files that match a specified pattern in a directory. `APR_DECLARE ( apr_status_t ) apr_match_glob ( const char * dir_pattern , apr_array_header_t * * result , apr_pool_t * p )` |

#### `apr_getopt.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\apr_getopt`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L122) | Parse the options initialized by apr\_getopt\_init(). `APR_DECLARE ( apr_status_t ) apr_getopt ( apr_getopt_t * os , const char * opts , char * option_ch , const char * * option_arg )` |
| [`text\apr_getopt_init`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L103) | Initialize the arguments for parsing by apr\_getopt(). `APR_DECLARE ( apr_status_t ) apr_getopt_init ( apr_getopt_t * * os , apr_pool_t * cont , int argc , const char * const * argv )` |
| [`text\apr_getopt_long`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L150) | Parse the options initialized by apr\_getopt\_init(), accepting long options beginning with "--" in addition to single-character options beginning with "-". `APR_DECLARE ( apr_status_t ) apr_getopt_long ( apr_getopt_t * os , const apr_getopt_option_t * opts , int * option_ch , const char * * option_arg )` |

#### `apr_lib.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\apr_filepath_name_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L84) | `APR_DECLARE ( const char * ) apr_filepath_name_get ( const char * pathname )` |
| [`text\apr_password_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L189) | Display a prompt and read in the password from stdin. `APR_DECLARE ( apr_status_t ) apr_password_get ( const char * prompt , char * pwbuf , apr_size_t * bufsize )` |
| [`text\apr_vformatter`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L174) | `APR_DECLARE ( int ) apr_vformatter ( int ( * flush_func ) ( apr_vformatter_buff_t * b ) , apr_vformatter_buff_t * c , const char * fmt , va_list ap )` |

#### `apr_strings.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\apr_atoi64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L362) | parse a base-10 numeric string into a 64-bit numeric value. `APR_DECLARE ( apr_int64_t ) apr_atoi64 ( const char * buf )` |
| [`text\apr_collapse_spaces`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L217) | Remove all whitespace from a string `APR_DECLARE ( char * ) apr_collapse_spaces ( char * dest , const char * src )` |
| [`text\apr_cpystrn`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L207) | Copy up to dst\_size characters from src to dst; does not copy past a NUL terminator in src, but always terminates dst with a NUL regardless. `APR_DECLARE ( char * ) apr_cpystrn ( char * dst , const char * src , apr_size_t dst_size )` |
| [`text\apr_itoa`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L301) | create a string representation of an int, allocated from a pool `APR_DECLARE ( char * ) apr_itoa ( apr_pool_t * p , int n )` |
| [`text\apr_ltoa`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L309) | create a string representation of a long, allocated from a pool `APR_DECLARE ( char * ) apr_ltoa ( apr_pool_t * p , long n )` |
| [`text\apr_off_t_toa`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L317) | create a string representation of an apr\_off\_t, allocated from a pool `APR_DECLARE ( char * ) apr_off_t_toa ( apr_pool_t * p , apr_off_t n )` |
| [`text\apr_pmemdup`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L135) | Duplicate a block of memory. `APR_DECLARE ( void * ) apr_pmemdup ( apr_pool_t * p , const void * m , apr_size_t n ) __attribute__ ( ( alloc_size ( 3 ) ) )` |
| [`text\apr_psprintf`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L182) | printf-style style printing routine. `APR_DECLARE_NONSTD ( char * ) apr_psprintf ( apr_pool_t * p , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )` |
| [`text\apr_pstrcat`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L147) | Concatenate multiple strings, allocating memory out a pool `APR_DECLARE_NONSTD ( char * ) apr_pstrcat ( apr_pool_t * p , ... ) __attribute__ ( ( sentinel ) )` |
| [`text\apr_pstrcatv`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L161) | Concatenate multiple strings specified in a writev-style vector `APR_DECLARE ( char * ) apr_pstrcatv ( apr_pool_t * p , const struct iovec * vec , apr_size_t nvec , apr_size_t * nbytes )` |
| [`text\apr_pstrdup`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L95) | duplicate a string into memory allocated out of a pool `APR_DECLARE ( char * ) apr_pstrdup ( apr_pool_t * p , const char * s )` |
| [`text\apr_pstrmemdup`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L109) | Create a null-terminated string by making a copy of a sequence of characters and appending a null byte `APR_DECLARE ( char * ) apr_pstrmemdup ( apr_pool_t * p , const char * s , apr_size_t n ) __attribute__ ( ( alloc_size ( 3 ) ) )` |
| [`text\apr_pstrndup`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L125) | Duplicate at most n characters of a string into memory allocated out of a pool; the new string will be NUL-terminated `APR_DECLARE ( char * ) apr_pstrndup ( apr_pool_t * p , const char * s , apr_size_t n )` |
| [`text\apr_pvsprintf`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L172) | printf-style style printing routine. `APR_DECLARE ( char * ) apr_pvsprintf ( apr_pool_t * p , const char * fmt , va_list ap )` |
| [`text\apr_snprintf`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L279) | snprintf routine based on apr\_vformatter. `APR_DECLARE_NONSTD ( int ) apr_snprintf ( char * buf , apr_size_t len , const char * format , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )` |
| [`text\apr_strfsize`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L372) | Format a binary size (magnitiudes are 2^10 rather than 10^3) from an apr\_off\_t, as bytes, K, M, T, etc, to a four character compacted human readable string. `APR_DECLARE ( char * ) apr_strfsize ( apr_off_t size , char * buf )` |
| [`text\apr_strnatcasecmp`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L87) | Do a natural order comparison of two strings ignoring the case of the strings. `APR_DECLARE ( int ) apr_strnatcasecmp ( char const * a , char const * b )` |
| [`text\apr_strnatcmp`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L76) | Do a natural order comparison of two strings. `APR_DECLARE ( int ) apr_strnatcmp ( char const * a , char const * b )` |
| [`text\apr_strtoff`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L335) | Convert a numeric string into an apr\_off\_t numeric value. `APR_DECLARE ( apr_status_t ) apr_strtoff ( apr_off_t * offset , const char * buf , char * * end , int base )` |
| [`text\apr_strtoi64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L353) | parse a numeric string into a 64-bit numeric value `APR_DECLARE ( apr_int64_t ) apr_strtoi64 ( const char * buf , char * * end , int base )` |
| [`text\apr_strtok`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L247) | Split a string into separate null-terminated tokens. `APR_DECLARE ( char * ) apr_strtok ( char * str , const char * sep , char * * last )` |
| [`text\apr_tokenize_to_argv`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L226) | Convert the arguments to a program from one string to an array of strings terminated by a NULL pointer `APR_DECLARE ( apr_status_t ) apr_tokenize_to_argv ( const char * arg_str , char * * * argv_out , apr_pool_t * token_context )` |
| [`text\apr_vsnprintf`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L291) | vsnprintf routine based on apr\_vformatter. `APR_DECLARE ( int ) apr_vsnprintf ( char * buf , apr_size_t len , const char * format , va_list ap )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `SDL3/SDL_guid.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\SDL_GUIDToString`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_guid.h#L80) | Get an ASCII string representation for a given SDL\_GUID. `extern SDL_DECLSPEC void SDLCALL SDL_GUIDToString ( SDL_GUID guid , char * pszGUID , int cbGUID )` |
| [`text\SDL_StringToGUID`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_guid.h#L98) | Convert a GUID string into a SDL\_GUID structure. `extern SDL_DECLSPEC SDL_GUID SDLCALL SDL_StringToGUID ( const char * pchGUID )` |

#### `SDL3/SDL_locale.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\SDL_GetPreferredLocales`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_locale.h#L109) | Report the user's preferred locale. `extern SDL_DECLSPEC SDL_Locale * * SDLCALL SDL_GetPreferredLocales ( int * count )` |

#### `SDL3/SDL_stdinc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\SDL_asprintf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4263) | This works exactly like asprintf() but doesn't require access to a C runtime. `extern SDL_DECLSPEC int SDLCALL SDL_asprintf ( char * * strp , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 2 )` |
| [`text\SDL_atof`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3668) | Parse a \`double\` from a string. `extern SDL_DECLSPEC double SDLCALL SDL_atof ( const char * str )` |
| [`text\SDL_atoi`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3646) | Parse an \`int\` from a string. `extern SDL_DECLSPEC int SDLCALL SDL_atoi ( const char * str )` |
| [`text\SDL_isalnum`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2211) | Query if a character is alphabetic (a letter) or a number. `extern SDL_DECLSPEC int SDLCALL SDL_isalnum ( int x )` |
| [`text\SDL_isalpha`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2196) | Query if a character is alphabetic (a letter). `extern SDL_DECLSPEC int SDLCALL SDL_isalpha ( int x )` |
| [`text\SDL_isblank`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2226) | Report if a character is blank (a space or tab). `extern SDL_DECLSPEC int SDLCALL SDL_isblank ( int x )` |
| [`text\SDL_iscntrl`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2241) | Report if a character is a control character. `extern SDL_DECLSPEC int SDLCALL SDL_iscntrl ( int x )` |
| [`text\SDL_isdigit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2256) | Report if a character is a numeric digit. `extern SDL_DECLSPEC int SDLCALL SDL_isdigit ( int x )` |
| [`text\SDL_isgraph`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2381) | Report if a character is any "printable" except space. `extern SDL_DECLSPEC int SDLCALL SDL_isgraph ( int x )` |
| [`text\SDL_islower`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2341) | Report if a character is lower case. `extern SDL_DECLSPEC int SDLCALL SDL_islower ( int x )` |
| [`text\SDL_isprint`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2360) | Report if a character is "printable". `extern SDL_DECLSPEC int SDLCALL SDL_isprint ( int x )` |
| [`text\SDL_ispunct`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2289) | Report if a character is a punctuation mark. `extern SDL_DECLSPEC int SDLCALL SDL_ispunct ( int x )` |
| [`text\SDL_isspace`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2311) | Report if a character is whitespace. `extern SDL_DECLSPEC int SDLCALL SDL_isspace ( int x )` |
| [`text\SDL_isupper`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2326) | Report if a character is upper case. `extern SDL_DECLSPEC int SDLCALL SDL_isupper ( int x )` |
| [`text\SDL_isxdigit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2271) | Report if a character is a hexadecimal digit. `extern SDL_DECLSPEC int SDLCALL SDL_isxdigit ( int x )` |
| [`text\SDL_itoa`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3480) | Convert an integer into a string. `extern SDL_DECLSPEC char * SDLCALL SDL_itoa ( int value , char * str , int radix )` |
| [`text\SDL_lltoa`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3594) | Convert a long long integer into a string. `extern SDL_DECLSPEC char * SDLCALL SDL_lltoa ( long long value , char * str , int radix )` |
| [`text\SDL_ltoa`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3536) | Convert a long integer into a string. `extern SDL_DECLSPEC char * SDLCALL SDL_ltoa ( long value , char * str , int radix )` |
| [`text\SDL_snprintf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4159) | This works exactly like snprintf() but doesn't require access to a C runtime. `extern SDL_DECLSPEC int SDLCALL SDL_snprintf ( SDL_OUT_Z_CAP ( maxlen ) char * text , size_t maxlen , SDL_PRINTF_FORMAT_STRING const char * fmt , ... ) SDL_PRINTF_VARARG_FUNC ( 3 )` |
| [`text\SDL_sscanf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4107) | This works exactly like sscanf() but doesn't require access to a C runtime. `extern SDL_DECLSPEC int SDLCALL SDL_sscanf ( const char * text , SDL_SCANF_FORMAT_STRING const char * fmt , ... ) SDL_SCANF_VARARG_FUNC ( 2 )` |
| [`text\SDL_strcasecmp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3912) | Compare two null-terminated UTF-8 strings, case-insensitively. `extern SDL_DECLSPEC int SDLCALL SDL_strcasecmp ( const char * str1 , const char * str2 )` |
| [`text\SDL_strcasestr`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3362) | Search a UTF-8 string for the first instance of a specific substring, case-insensitively. `extern SDL_DECLSPEC char * SDLCALL SDL_strcasestr ( const char * haystack , const char * needle )` |
| [`text\SDL_strchr`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3272) | Search a string for the first instance of a specific byte. `extern SDL_DECLSPEC char * SDLCALL SDL_strchr ( const char * str , int c )` |
| [`text\SDL_strcmp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3854) | Compare two null-terminated UTF-8 strings. `extern SDL_DECLSPEC int SDLCALL SDL_strcmp ( const char * str1 , const char * str2 )` |
| [`text\SDL_strdup`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3164) | Allocate a copy of a string. `extern SDL_DECLSPEC SDL_MALLOC char * SDLCALL SDL_strdup ( const char * str )` |
| [`text\SDL_strlcat`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3146) | `extern SDL_DECLSPEC size_t SDLCALL SDL_strlcat ( SDL_INOUT_Z_CAP ( maxlen ) char * dst , const char * src , size_t maxlen )` |
| [`text\SDL_strlcpy`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3090) | `extern SDL_DECLSPEC size_t SDLCALL SDL_strlcpy ( SDL_OUT_Z_CAP ( maxlen ) char * dst , const char * src , size_t maxlen )` |
| [`text\SDL_strlen`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3037) | This works exactly like strlen() but doesn't require access to a C runtime. `extern SDL_DECLSPEC size_t SDLCALL SDL_strlen ( const char * str )` |
| [`text\SDL_strlwr`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3252) | Convert a string to lowercase. `extern SDL_DECLSPEC char * SDLCALL SDL_strlwr ( char * str )` |
| [`text\SDL_strncasecmp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3952) | Compare two UTF-8 strings, case-insensitively, up to a number of bytes. `extern SDL_DECLSPEC int SDLCALL SDL_strncasecmp ( const char * str1 , const char * str2 , size_t maxlen )` |
| [`text\SDL_strncmp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3884) | Compare two UTF-8 strings up to a number of bytes. `extern SDL_DECLSPEC int SDLCALL SDL_strncmp ( const char * str1 , const char * str2 , size_t maxlen )` |
| [`text\SDL_strndup`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3189) | Allocate a copy of a string, up to n characters. `extern SDL_DECLSPEC SDL_MALLOC char * SDLCALL SDL_strndup ( const char * str , size_t maxlen )` |
| [`text\SDL_strnlen`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3061) | This works exactly like strnlen() but doesn't require access to a C runtime. `extern SDL_DECLSPEC size_t SDLCALL SDL_strnlen ( const char * str , size_t maxlen )` |
| [`text\SDL_strnstr`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3334) | Search a string, up to n bytes, for the first instance of a specific substring. `extern SDL_DECLSPEC char * SDLCALL SDL_strnstr ( const char * haystack , const char * needle , size_t maxlen )` |
| [`text\SDL_strpbrk`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3970) | Searches a string for the first occurrence of any character contained in a breakset, and returns a pointer from the string to that character. `extern SDL_DECLSPEC char * SDLCALL SDL_strpbrk ( const char * str , const char * breakset )` |
| [`text\SDL_strrchr`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3291) | Search a string for the last instance of a specific byte. `extern SDL_DECLSPEC char * SDLCALL SDL_strrchr ( const char * str , int c )` |
| [`text\SDL_strrev`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3210) | Reverse a string's contents. `extern SDL_DECLSPEC char * SDLCALL SDL_strrev ( char * str )` |
| [`text\SDL_strstr`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3311) | Search a string for the first instance of a specific substring. `extern SDL_DECLSPEC char * SDLCALL SDL_strstr ( const char * haystack , const char * needle )` |
| [`text\SDL_strtod`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3834) | Parse a \`double\` from a string. `extern SDL_DECLSPEC double SDLCALL SDL_strtod ( const char * str , char * * endp )` |
| [`text\SDL_strtok_r`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3391) | This works exactly like strtok\_r() but doesn't require access to a C runtime. `extern SDL_DECLSPEC char * SDLCALL SDL_strtok_r ( char * str , const char * delim , char * * saveptr )` |
| [`text\SDL_strtol`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3702) | Parse a \`long\` from a string. `extern SDL_DECLSPEC long SDLCALL SDL_strtol ( const char * str , char * * endp , int base )` |
| [`text\SDL_strtoll`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3770) | Parse a \`long long\` from a string. `extern SDL_DECLSPEC long long SDLCALL SDL_strtoll ( const char * str , char * * endp , int base )` |
| [`text\SDL_strtoul`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3735) | Parse an \`unsigned long\` from a string. `extern SDL_DECLSPEC unsigned long SDLCALL SDL_strtoul ( const char * str , char * * endp , int base )` |
| [`text\SDL_strtoull`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3804) | Parse an \`unsigned long long\` from a string. `extern SDL_DECLSPEC unsigned long long SDLCALL SDL_strtoull ( const char * str , char * * endp , int base )` |
| [`text\SDL_strupr`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3231) | Convert a string to uppercase. `extern SDL_DECLSPEC char * SDLCALL SDL_strupr ( char * str )` |
| [`text\SDL_swprintf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4193) | This works exactly like swprintf() but doesn't require access to a C runtime. `extern SDL_DECLSPEC int SDLCALL SDL_swprintf ( SDL_OUT_Z_CAP ( maxlen ) wchar_t * text , size_t maxlen , SDL_PRINTF_FORMAT_STRING const wchar_t * fmt , ... ) SDL_WPRINTF_VARARG_FUNC ( 3 )` |
| [`text\SDL_tolower`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2417) | Convert low-ASCII English letters to lowercase. `extern SDL_DECLSPEC int SDLCALL SDL_tolower ( int x )` |
| [`text\SDL_toupper`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2399) | Convert low-ASCII English letters to uppercase. `extern SDL_DECLSPEC int SDLCALL SDL_toupper ( int x )` |
| [`text\SDL_uitoa`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3508) | Convert an unsigned integer into a string. `extern SDL_DECLSPEC char * SDLCALL SDL_uitoa ( unsigned int value , char * str , int radix )` |
| [`text\SDL_ulltoa`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3622) | Convert an unsigned long long integer into a string. `extern SDL_DECLSPEC char * SDLCALL SDL_ulltoa ( unsigned long long value , char * str , int radix )` |
| [`text\SDL_ultoa`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3564) | Convert an unsigned long integer into a string. `extern SDL_DECLSPEC char * SDLCALL SDL_ultoa ( unsigned long value , char * str , int radix )` |
| [`text\SDL_vasprintf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4282) | This works exactly like vasprintf() but doesn't require access to a C runtime. `extern SDL_DECLSPEC int SDLCALL SDL_vasprintf ( char * * strp , SDL_PRINTF_FORMAT_STRING const char * fmt , va_list ap ) SDL_PRINTF_VARARG_FUNCV ( 2 )` |
| [`text\SDL_vsnprintf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4213) | This works exactly like vsnprintf() but doesn't require access to a C runtime. `extern SDL_DECLSPEC int SDLCALL SDL_vsnprintf ( SDL_OUT_Z_CAP ( maxlen ) char * text , size_t maxlen , SDL_PRINTF_FORMAT_STRING const char * fmt , va_list ap ) SDL_PRINTF_VARARG_FUNCV ( 3 )` |
| [`text\SDL_vsscanf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4126) | This works exactly like vsscanf() but doesn't require access to a C runtime. `extern SDL_DECLSPEC int SDLCALL SDL_vsscanf ( const char * text , SDL_SCANF_FORMAT_STRING const char * fmt , va_list ap ) SDL_SCANF_VARARG_FUNCV ( 2 )` |
| [`text\SDL_vswprintf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4234) | This works exactly like vswprintf() but doesn't require access to a C runtime. `extern SDL_DECLSPEC int SDLCALL SDL_vswprintf ( SDL_OUT_Z_CAP ( maxlen ) wchar_t * text , size_t maxlen , SDL_PRINTF_FORMAT_STRING const wchar_t * fmt , va_list ap ) SDL_WPRINTF_VARARG_FUNCV ( 3 )` |

<a id="library-text-paths-utf8"></a>
## utf8

Операции строк UTF-8 учитывают кодовую точку и число байтов её кодирования как отдельные величины.

[Справка библиотеки](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/text_paths_utf8.lm3) · [Каталог операций](../../docs/core_catalog/catalog/text_paths_utf8.lmx)

### Пример

Расчёт трёхбайтовой ширины UTF-8 для U+20AC, знака евро.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_paths_utf8\capi_53f1a42c1a9d876a(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_chr` | `8364` — A valid Unicode scalar value U+20AC. |

Условия примера:

- Supply a valid scalar value. This width helper is not a standalone validator for negative values, surrogates or values beyond Unicode's maximum.

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/text_paths_utf8.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`text\utf8casecmp`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L136) | `utf8_constexpr14 utf8_nonnull utf8_pure int utf8casecmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )` |
| [`text\utf8casestr`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L241) | `utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8casestr ( const utf8_int8_t * haystack , const utf8_int8_t * needle )` |
| [`text\utf8cat`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L140) | `utf8_nonnull utf8_weak utf8_int8_t * utf8cat ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src )` |
| [`text\utf8catcodepoint`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L275) | `utf8_nonnull utf8_weak utf8_int8_t * utf8catcodepoint ( utf8_int8_t * str , utf8_int32_t chr , size_t n )` |
| [`text\utf8chr`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L144) | `utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8chr ( const utf8_int8_t * src , utf8_int32_t chr )` |
| [`text\utf8cmp`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L148) | `utf8_constexpr14 utf8_nonnull utf8_pure int utf8cmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )` |
| [`text\utf8codepoint`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L260) | `utf8_constexpr14 utf8_nonnull utf8_int8_t * utf8codepoint ( const utf8_int8_t * utf8_restrict str , utf8_int32_t * utf8_restrict out_codepoint )` |
| [`text\utf8codepointcalcsize`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L265) | `utf8_constexpr14 utf8_nonnull size_t utf8codepointcalcsize ( const utf8_int8_t * str )` |
| [`text\utf8codepointsize`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L268) | `utf8_constexpr14 size_t utf8codepointsize ( utf8_int32_t chr )` |
| [`text\utf8coll`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L429) | `utf8_constexpr14_impl int utf8coll ( const utf8_int8_t * src1 , const utf8_int8_t * src2 )` |
| [`text\utf8cpy`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L153) | `utf8_nonnull utf8_weak utf8_int8_t * utf8cpy ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src )` |
| [`text\utf8cspn`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L158) | `utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8cspn ( const utf8_int8_t * src , const utf8_int8_t * reject )` |
| [`text\utf8dup`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L162) | `utf8_weak utf8_int8_t * utf8dup ( const utf8_int8_t * src )` |
| [`text\utf8dup_ex`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L304) | `utf8_weak utf8_int8_t * utf8dup_ex ( const utf8_int8_t * src , utf8_int8_t * ( * alloc_func_ptr ) ( utf8_int8_t * , size_t ) , utf8_int8_t * user_data )` |
| [`text\utf8fry`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L540) | `utf8_constexpr14_impl utf8_int8_t * utf8fry ( const utf8_int8_t * str )` |
| [`text\utf8islower`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L278) | `utf8_constexpr14 int utf8islower ( utf8_int32_t chr )` |
| [`text\utf8isupper`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L281) | `utf8_constexpr14 int utf8isupper ( utf8_int32_t chr )` |
| [`text\utf8len`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L166) | `utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8len ( const utf8_int8_t * str )` |
| [`text\utf8lwr`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L284) | `utf8_nonnull utf8_weak void utf8lwr ( utf8_int8_t * utf8_restrict str )` |
| [`text\utf8lwrcodepoint`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L290) | `utf8_constexpr14 utf8_int32_t utf8lwrcodepoint ( utf8_int32_t cp )` |
| [`text\utf8makevalid`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L254) | `utf8_nonnull utf8_weak int utf8makevalid ( utf8_int8_t * str , const utf8_int32_t replacement )` |
| [`text\utf8ncasecmp`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L176) | `utf8_constexpr14 utf8_nonnull utf8_pure int utf8ncasecmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 , size_t n )` |
| [`text\utf8ncat`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L182) | `utf8_nonnull utf8_weak utf8_int8_t * utf8ncat ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src , size_t n )` |
| [`text\utf8ncmp`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L189) | `utf8_constexpr14 utf8_nonnull utf8_pure int utf8ncmp ( const utf8_int8_t * src1 , const utf8_int8_t * src2 , size_t n )` |
| [`text\utf8ncpy`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L198) | `utf8_nonnull utf8_weak utf8_int8_t * utf8ncpy ( utf8_int8_t * utf8_restrict dst , const utf8_int8_t * utf8_restrict src , size_t n )` |
| [`text\utf8ndup`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L205) | `utf8_weak utf8_int8_t * utf8ndup ( const utf8_int8_t * src , size_t n )` |
| [`text\utf8ndup_ex`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L313) | `utf8_weak utf8_int8_t * utf8ndup_ex ( const utf8_int8_t * src , size_t n , utf8_int8_t * ( * alloc_func_ptr ) ( utf8_int8_t * , size_t ) , utf8_int8_t * user_data )` |
| [`text\utf8nlen`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L169) | `utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8nlen ( const utf8_int8_t * str , size_t n )` |
| [`text\utf8nsize_lazy`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L227) | `utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8nsize_lazy ( const utf8_int8_t * str , size_t n )` |
| [`text\utf8nvalid`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L250) | `utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8nvalid ( const utf8_int8_t * str , size_t n )` |
| [`text\utf8pbrk`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L210) | `utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8pbrk ( const utf8_int8_t * str , const utf8_int8_t * accept )` |
| [`text\utf8rchr`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L214) | `utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8rchr ( const utf8_int8_t * src , int chr )` |
| [`text\utf8rcodepoint`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L298) | `utf8_constexpr14 utf8_nonnull utf8_int8_t * utf8rcodepoint ( const utf8_int8_t * utf8_restrict str , utf8_int32_t * utf8_restrict out_codepoint )` |
| [`text\utf8size`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L218) | `utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8size ( const utf8_int8_t * str )` |
| [`text\utf8size_lazy`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L222) | `utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8size_lazy ( const utf8_int8_t * str )` |
| [`text\utf8spn`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L232) | `utf8_constexpr14 utf8_nonnull utf8_pure size_t utf8spn ( const utf8_int8_t * src , const utf8_int8_t * accept )` |
| [`text\utf8str`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L236) | `utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8str ( const utf8_int8_t * haystack , const utf8_int8_t * needle )` |
| [`text\utf8upr`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L287) | `utf8_nonnull utf8_weak void utf8upr ( utf8_int8_t * utf8_restrict str )` |
| [`text\utf8uprcodepoint`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L293) | `utf8_constexpr14 utf8_int32_t utf8uprcodepoint ( utf8_int32_t cp )` |
| [`text\utf8valid`](../../third_party/lmx_c99_compact/vendor/utf8/utf8.h#L246) | `utf8_constexpr14 utf8_nonnull utf8_pure utf8_int8_t * utf8valid ( const utf8_int8_t * str )` |

[Все группы операторов](../operators.ru.md)
