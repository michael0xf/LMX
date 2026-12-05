# Текст Unicode

Текст Unicode — библиотеки Apache APR-util, Embedded Artistry libc, gb, LibParserUtils, libunibreak и SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `text\unicode`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx) |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| LibParserUtils | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3) | [Каталог](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| libunibreak | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3) | [Каталог](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx) |

## Содержание

- [Кодирование и декодирование](#purpose-conversion)
- [Нормализация и регистр](#purpose-normalization)
- [Свойства символов](#purpose-properties)
- [Строковые операции](#purpose-strings)

<a id="purpose-conversion"></a>
## Кодирование и декодирование

- [`text\unicode\gb_utf8_decode`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L684)
- [`text\unicode\gb_utf8_encode_rune`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L685)
- [`text\unicode\gb_utf8_to_ucs2`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L688)
- [`text\unicode\gb_utf8_to_ucs2_buf`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L689)
- [`text\unicode\parserutils_charset_codec_decode`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L54)
- [`text\unicode\parserutils_charset_codec_encode`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L56)
- [`text\unicode\parserutils_charset_utf16_to_ucs4`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L69)
- [`text\unicode\parserutils_charset_utf8_to_ucs4`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L76)
- [`text\unicode\parserutils_vector_iterate`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L98)

<a id="purpose-normalization"></a>
## Нормализация и регистр

- [`text\unicode\SDL_wcscasecmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6395) — Сравнить две строки широких символов с завершающим нулём без учёта регистра.
- [`text\unicode\SDL_wcsncasecmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6403) — Сравнить две строки широких символов без учёта регистра в пределах указанного числа `wchar_t`.
- [`text\unicode\lmx_ea_iswlower`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L75)
- [`text\unicode\lmx_ea_iswupper`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L79)
- [`text\unicode\lmx_ea_towlower`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L120)
- [`text\unicode\lmx_ea_towupper`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L121)

<a id="purpose-properties"></a>
## Свойства символов

- [`text\unicode\apr_xlate_conv_char`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L460) — Преобразовать кодировку одного символа.
- [`text\unicode\init_graphemebreak`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L43)
- [`text\unicode\lmx_ea_iswalpha`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L70)
- [`text\unicode\lmx_ea_iswdigit`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L73)
- [`text\unicode\lmx_ea_iswspace`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L78)
- [`text\unicode\lmx_ea_iswxdigit`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L80)
- [`text\unicode\lmx_ea_wcswidth`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L122)
- [`text\unicode\lmx_ea_wcwidth`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L123)
- [`text\unicode\parserutils_charset_codec_create`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L53)
- [`text\unicode\parserutils_charset_codec_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L55)
- [`text\unicode\parserutils_charset_codec_reset`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L57)
- [`text\unicode\parserutils_charset_codec_setopt`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L58)
- [`text\unicode\parserutils_charset_mibenum_from_name`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L60)
- [`text\unicode\parserutils_charset_mibenum_is_unicode`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L61)
- [`text\unicode\parserutils_charset_mibenum_to_name`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L62)
- [`text\unicode\parserutils_charset_utf16_char_byte_length`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L63)
- [`text\unicode\parserutils_charset_utf16_from_ucs4`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L64)
- [`text\unicode\parserutils_charset_utf16_length`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L65)
- [`text\unicode\parserutils_charset_utf16_next`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L66)
- [`text\unicode\parserutils_charset_utf16_next_paranoid`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L67)
- [`text\unicode\parserutils_charset_utf16_prev`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L68)
- [`text\unicode\parserutils_charset_utf8_char_byte_length`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L70)
- [`text\unicode\parserutils_charset_utf8_from_ucs4`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L71)
- [`text\unicode\parserutils_charset_utf8_length`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L72)
- [`text\unicode\parserutils_charset_utf8_next`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L73)
- [`text\unicode\parserutils_charset_utf8_next_paranoid`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L74)
- [`text\unicode\parserutils_charset_utf8_prev`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L75)
- [`text\unicode\parserutils_inputstream_change_charset`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L81)
- [`text\unicode\parserutils_inputstream_read_charset`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L87)
- [`text\unicode\set_graphemebreaks_utf16`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L47)
- [`text\unicode\set_graphemebreaks_utf32`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L48)
- [`text\unicode\set_graphemebreaks_utf8`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L49)
- [`text\unicode\ub_get_next_char_utf16`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L59)
- [`text\unicode\ub_get_next_char_utf32`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L60)
- [`text\unicode\ub_get_next_char_utf8`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L61)

<a id="example-capi_3cad491b1a01facf"></a>
### Пример: `text\unicode\parserutils_charset_mibenum_from_name`

Определение идентификатора MIB 106 для UTF-8.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libparserutils\capi_3cad491b1a01facf(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `alias` | Пять доступных для чтения ASCII-байтов `UTF-8`. |
| `len` | `5` — Длина псевдонима в байтах без NUL. |

В проверке примера ожидается: `106`.

[Пример и проверка результата](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx)

<a id="purpose-strings"></a>
## Строковые операции

- [`text\unicode\SDL_StepBackUTF8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6038) — Декодировать строку UTF-8 в обратном направлении по одной кодовой точке Unicode.
- [`text\unicode\SDL_StepUTF8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6039) — Декодировать строку UTF-8 по одной кодовой точке Unicode.
- [`text\unicode\SDL_UCS4ToUTF8`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6090) — Закодировать одну кодовую точку Unicode в UTF-8.
- [`text\unicode\SDL_iconv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6264) — Преобразовать кодировку текста, читая из входного буфера и записывая в выходной.
- [`text\unicode\SDL_iconv_close`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6265) — Освободить контекст преобразования кодировки.
- [`text\unicode\SDL_iconv_open`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6266) — Выделить контекст для заданного преобразования кодировки.
- [`text\unicode\SDL_iconv_string`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6267) — Преобразовать кодировку строки одним вызовом.
- [`text\unicode\SDL_utf8strlcpy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6388) — Скопировать строку UTF-8.
- [`text\unicode\SDL_utf8strlen`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6389) — Подсчитать кодовые точки в строке UTF-8.
- [`text\unicode\SDL_utf8strnlen`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6390) — Подсчитать кодовые точки в строке UTF-8 в пределах `n` байтов.
- [`text\unicode\SDL_wcscmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6396) — Сравнить две строки широких символов с завершающим нулём.
- [`text\unicode\SDL_wcsdup`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6397) — Выделить копию строки широких символов.
- [`text\unicode\SDL_wcslcat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6399)
- [`text\unicode\SDL_wcslcpy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6401) — Скопировать строку широких символов.
- [`text\unicode\SDL_wcslen`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6402) — Получить длину строки широких символов как `wcslen()` без зависимости от стандартного runtime C.
- [`text\unicode\SDL_wcsncmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6404) — Сравнить две строки широких символов в пределах указанного числа значений `wchar_t`.
- [`text\unicode\SDL_wcsnlen`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6405) — Получить ограниченную длину строки широких символов как `wcsnlen()` без зависимости от стандартного runtime C.
- [`text\unicode\SDL_wcsnstr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6406) — Найти первое вхождение подстроки, проверяя не более `n` широких символов.
- [`text\unicode\SDL_wcsstr`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6407) — Найти первое вхождение подстроки в строке широких символов.
- [`text\unicode\SDL_wcstol`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6408) — Прочитать `long` из строки широких символов.
- [`text\unicode\apr_xlate_close`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L457) — Закрыть дескриптор преобразования кодовых страниц.
- [`text\unicode\apr_xlate_conv_buffer`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L458) — Преобразовать текстовый буфер из одной кодовой страницы в другую.
- [`text\unicode\apr_xlate_conv_byte`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L459) — Преобразовать однобайтовый символ из одной кодировки в другую.
- [`text\unicode\apr_xlate_open`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L461) — Подготовить преобразование текста из одной кодировки в другую.
- [`text\unicode\apr_xlate_sb_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L462) — Проверить, работает ли указанное преобразование только с однобайтовыми кодировками.
- [`text\unicode\gb_utf8_codepoint_size`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L683)
- [`text\unicode\gb_utf8_strlen`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L686)
- [`text\unicode\gb_utf8_strnlen`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L687)
- [`text\unicode\init_linebreak`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L44)
- [`text\unicode\init_wordbreak`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L45)
- [`text\unicode\is_line_breakable`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L46)
- [`text\unicode\lmx_ea_iswalnum`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L69)
- [`text\unicode\lmx_ea_iswblank`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L71)
- [`text\unicode\lmx_ea_iswcntrl`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L72)
- [`text\unicode\lmx_ea_iswgraph`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L74)
- [`text\unicode\lmx_ea_iswprint`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L76)
- [`text\unicode\lmx_ea_iswpunct`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L77)
- [`text\unicode\parserutils_buffer_append`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L45)
- [`text\unicode\parserutils_buffer_appendv`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L46)
- [`text\unicode\parserutils_buffer_create`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L47)
- [`text\unicode\parserutils_buffer_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L48)
- [`text\unicode\parserutils_buffer_discard`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L49)
- [`text\unicode\parserutils_buffer_grow`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L50)
- [`text\unicode\parserutils_buffer_insert`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L51)
- [`text\unicode\parserutils_buffer_randomise`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L52)
- [`text\unicode\parserutils_error_from_string`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L77)
- [`text\unicode\parserutils_error_to_string`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L78)
- [`text\unicode\parserutils_inputstream_advance`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L79) — Продвинуть текущую позицию потока.
- [`text\unicode\parserutils_inputstream_append`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L80)
- [`text\unicode\parserutils_inputstream_create`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L82)
- [`text\unicode\parserutils_inputstream_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L83)
- [`text\unicode\parserutils_inputstream_insert`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L84)
- [`text\unicode\parserutils_inputstream_peek`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L85) — Прочитать символ потока на расстоянии `offset` байтов от курсора.
- [`text\unicode\parserutils_inputstream_peek_slow`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L86)
- [`text\unicode\parserutils_stack_create`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L88)
- [`text\unicode\parserutils_stack_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L89)
- [`text\unicode\parserutils_stack_get_current`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L90)
- [`text\unicode\parserutils_stack_pop`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L91)
- [`text\unicode\parserutils_stack_push`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L92)
- [`text\unicode\parserutils_vector_append`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L93)
- [`text\unicode\parserutils_vector_clear`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L94)
- [`text\unicode\parserutils_vector_create`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L95)
- [`text\unicode\parserutils_vector_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L96)
- [`text\unicode\parserutils_vector_get_length`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L97)
- [`text\unicode\parserutils_vector_peek`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L99)
- [`text\unicode\parserutils_vector_remove_last`](../../docs/core_catalog/catalog/netsurf_extra_libparserutils.lmx#L100)
- [`text\unicode\set_linebreaks_utf16`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L50)
- [`text\unicode\set_linebreaks_utf16_per_code_point`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L51)
- [`text\unicode\set_linebreaks_utf32`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L52)
- [`text\unicode\set_linebreaks_utf8`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L53)
- [`text\unicode\set_linebreaks_utf8_per_code_point`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L54)
- [`text\unicode\set_wordbreaks_utf16`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L55)
- [`text\unicode\set_wordbreaks_utf32`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L56)
- [`text\unicode\set_wordbreaks_utf8`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L57)
- [`text\unicode\ub_bsearch`](../../docs/core_catalog/catalog/text_hash_extra_libunibreak.lmx#L58)

<a id="example-capi_2478e5bc67112c89"></a>
### Пример: `text\unicode\is_line_breakable`

Проверка запрета переноса между обычными латинскими буквами a и b.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_libunibreak\capi_2478e5bc67112c89(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_char1` | `97` — Первое скалярное значение Unicode: `U+0061`. |
| `arg_char2` | `98` — Второе скалярное значение Unicode: `U+0062`. |
| `arg_lang` | Допустимый нулевой указатель языка выбирает поведение Unicode по умолчанию. |

Условия примера:

- Используйте попарную функцию только для простого случая двух букв. Для контекстно зависимых последовательностей применяйте `set_linebreaks_utf8/utf16/utf32` ко всему тексту.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx)

[Все группы операторов](../operators.ru.md)
