# Текст Unicode

Текст Unicode — библиотеки Apache APR-util, Embedded Artistry libc, gb, LibParserUtils, libunibreak и SDL 3.

[Все группы операторов](../operators.ru.md)

Группа: `text\unicode`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| LibParserUtils | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3) | Кодировки, потоковые преобразования и буферы для обработки текста. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Обход UTF-8, преобразование кодировок и операции широких строк. |
| libunibreak | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3) | Определение Unicode-границ строк, слов и графем. |

## Содержание

- [Кодирование и декодирование](#purpose-conversion)
- [Регистр и сравнение](#purpose-normalization)
- [Свойства символов](#purpose-properties)
- [Строковые операции](#purpose-strings)

<a id="purpose-conversion"></a>
## Кодирование и декодирование

Декодирование получает кодовую точку из байтов, кодирование выполняет обратное преобразование. Потоковый codec хранит состояние между порциями; размер входа и выхода измеряют в единицах соответствующего интерфейса.

- `text\unicode\gb_utf8_decode`
- `text\unicode\gb_utf8_encode_rune`
- `text\unicode\gb_utf8_to_ucs2`
- `text\unicode\gb_utf8_to_ucs2_buf`
- `text\unicode\parserutils_charset_codec_decode`
- `text\unicode\parserutils_charset_codec_encode`
- `text\unicode\parserutils_charset_utf16_to_ucs4`
- `text\unicode\parserutils_charset_utf8_to_ucs4`
- `text\unicode\parserutils_vector_iterate`

<a id="purpose-normalization"></a>
## Регистр и сравнение

Сравнение без учёта регистра и изменение регистра применяются к широким символам и строкам. Предикаты iswlower и iswupper определяют регистр символа, towlower и towupper преобразуют его.

- `text\unicode\SDL_wcscasecmp` — Сравнить две строки широких символов с завершающим нулём без учёта регистра.
- `text\unicode\SDL_wcsncasecmp` — Сравнить две строки широких символов без учёта регистра в пределах указанного числа `wchar_t`.
- `text\unicode\lmx_ea_iswlower`
- `text\unicode\lmx_ea_iswupper`
- `text\unicode\lmx_ea_towlower`
- `text\unicode\lmx_ea_towupper`

<a id="purpose-properties"></a>
## Свойства символов

Свойства кодовых точек и границы графем, слов и строк отвечают на разные вопросы. Алгоритмы переноса возвращают классы границ, а средства кодировок определяют, как читать исходные байты.

- `text\unicode\apr_xlate_conv_char` — Преобразовать кодировку одного символа.
- `text\unicode\init_graphemebreak`
- `text\unicode\lmx_ea_iswalpha`
- `text\unicode\lmx_ea_iswdigit`
- `text\unicode\lmx_ea_iswspace`
- `text\unicode\lmx_ea_iswxdigit`
- `text\unicode\lmx_ea_wcswidth`
- `text\unicode\lmx_ea_wcwidth`
- `text\unicode\parserutils_charset_codec_create`
- `text\unicode\parserutils_charset_codec_destroy`
- `text\unicode\parserutils_charset_codec_reset`
- `text\unicode\parserutils_charset_codec_setopt`
- `text\unicode\parserutils_charset_mibenum_from_name`
- `text\unicode\parserutils_charset_mibenum_is_unicode`
- `text\unicode\parserutils_charset_mibenum_to_name`
- `text\unicode\parserutils_charset_utf16_char_byte_length`
- `text\unicode\parserutils_charset_utf16_from_ucs4`
- `text\unicode\parserutils_charset_utf16_length`
- `text\unicode\parserutils_charset_utf16_next`
- `text\unicode\parserutils_charset_utf16_next_paranoid`
- `text\unicode\parserutils_charset_utf16_prev`
- `text\unicode\parserutils_charset_utf8_char_byte_length`
- `text\unicode\parserutils_charset_utf8_from_ucs4`
- `text\unicode\parserutils_charset_utf8_length`
- `text\unicode\parserutils_charset_utf8_next`
- `text\unicode\parserutils_charset_utf8_next_paranoid`
- `text\unicode\parserutils_charset_utf8_prev`
- `text\unicode\parserutils_inputstream_change_charset`
- `text\unicode\parserutils_inputstream_read_charset`
- `text\unicode\set_graphemebreaks_utf16`
- `text\unicode\set_graphemebreaks_utf32`
- `text\unicode\set_graphemebreaks_utf8`
- `text\unicode\ub_get_next_char_utf16`
- `text\unicode\ub_get_next_char_utf32`
- `text\unicode\ub_get_next_char_utf8`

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

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx#L64)

<a id="purpose-strings"></a>
## Строковые операции

Обход UTF-8 перемещается по кодовым точкам, сохраняя позиции в байтах. iconv преобразует между кодировками, а потоковые буферы и векторы хранят промежуточные данные обработки текста.

### Преобразование кодировок

- `text\unicode\SDL_UCS4ToUTF8` — Закодировать одну кодовую точку Unicode в UTF-8.
- `text\unicode\SDL_iconv` — Преобразовать кодировку текста, читая из входного буфера и записывая в выходной.
- `text\unicode\SDL_iconv_close` — Освободить контекст преобразования кодировки.
- `text\unicode\SDL_iconv_open` — Выделить контекст для заданного преобразования кодировки.
- `text\unicode\SDL_iconv_string` — Преобразовать кодировку строки одним вызовом.
- `text\unicode\apr_xlate_conv_buffer` — Преобразовать текстовый буфер из одной кодовой страницы в другую.
- `text\unicode\apr_xlate_conv_byte` — Преобразовать однобайтовый символ из одной кодировки в другую.

### Обход UTF-8 и длины

- `text\unicode\SDL_StepBackUTF8` — Декодировать строку UTF-8 в обратном направлении по одной кодовой точке Unicode.
- `text\unicode\SDL_StepUTF8` — Декодировать строку UTF-8 по одной кодовой точке Unicode.
- `text\unicode\SDL_utf8strlcpy` — Скопировать строку UTF-8.
- `text\unicode\SDL_utf8strlen` — Подсчитать кодовые точки в строке UTF-8.
- `text\unicode\SDL_utf8strnlen` — Подсчитать кодовые точки в строке UTF-8 в пределах `n` байтов.
- `text\unicode\SDL_wcslen` — Получить длину строки широких символов как `wcslen()` без зависимости от стандартного runtime C.
- `text\unicode\SDL_wcsnlen` — Получить ограниченную длину строки широких символов как `wcsnlen()` без зависимости от стандартного runtime C.
- `text\unicode\gb_utf8_codepoint_size`
- `text\unicode\gb_utf8_strlen`
- `text\unicode\gb_utf8_strnlen`
- `text\unicode\set_linebreaks_utf8`
- `text\unicode\set_linebreaks_utf8_per_code_point`
- `text\unicode\set_wordbreaks_utf8`

### Потоковые буферы и векторы

- `text\unicode\parserutils_buffer_append`
- `text\unicode\parserutils_buffer_appendv`
- `text\unicode\parserutils_buffer_create`
- `text\unicode\parserutils_buffer_destroy`
- `text\unicode\parserutils_buffer_discard`
- `text\unicode\parserutils_buffer_grow`
- `text\unicode\parserutils_buffer_insert`
- `text\unicode\parserutils_buffer_randomise`
- `text\unicode\parserutils_inputstream_advance` — Продвинуть текущую позицию потока.
- `text\unicode\parserutils_inputstream_append`
- `text\unicode\parserutils_inputstream_create`
- `text\unicode\parserutils_inputstream_destroy`
- `text\unicode\parserutils_inputstream_insert`
- `text\unicode\parserutils_inputstream_peek` — Прочитать символ потока на расстоянии `offset` байтов от курсора.
- `text\unicode\parserutils_inputstream_peek_slow`
- `text\unicode\parserutils_vector_append`
- `text\unicode\parserutils_vector_clear`
- `text\unicode\parserutils_vector_create`
- `text\unicode\parserutils_vector_destroy`
- `text\unicode\parserutils_vector_get_length`
- `text\unicode\parserutils_vector_peek`
- `text\unicode\parserutils_vector_remove_last`

### Широкие строки и вспомогательные операции

- `text\unicode\SDL_wcscmp` — Сравнить две строки широких символов с завершающим нулём.
- `text\unicode\SDL_wcsdup` — Выделить копию строки широких символов.
- `text\unicode\SDL_wcslcat`
- `text\unicode\SDL_wcslcpy` — Скопировать строку широких символов.
- `text\unicode\SDL_wcsncmp` — Сравнить две строки широких символов в пределах указанного числа значений `wchar_t`.
- `text\unicode\SDL_wcsnstr` — Найти первое вхождение подстроки, проверяя не более `n` широких символов.
- `text\unicode\SDL_wcsstr` — Найти первое вхождение подстроки в строке широких символов.
- `text\unicode\SDL_wcstol` — Прочитать `long` из строки широких символов.
- `text\unicode\apr_xlate_close` — Закрыть дескриптор преобразования кодовых страниц.
- `text\unicode\apr_xlate_open` — Подготовить преобразование текста из одной кодировки в другую.
- `text\unicode\apr_xlate_sb_get` — Проверить, работает ли указанное преобразование только с однобайтовыми кодировками.
- `text\unicode\init_linebreak`
- `text\unicode\init_wordbreak`
- `text\unicode\is_line_breakable`
- `text\unicode\lmx_ea_iswalnum`
- `text\unicode\lmx_ea_iswblank`
- `text\unicode\lmx_ea_iswcntrl`
- `text\unicode\lmx_ea_iswgraph`
- `text\unicode\lmx_ea_iswprint`
- `text\unicode\lmx_ea_iswpunct`
- `text\unicode\parserutils_error_from_string`
- `text\unicode\parserutils_error_to_string`
- `text\unicode\parserutils_stack_create`
- `text\unicode\parserutils_stack_destroy`
- `text\unicode\parserutils_stack_get_current`
- `text\unicode\parserutils_stack_pop`
- `text\unicode\parserutils_stack_push`
- `text\unicode\set_linebreaks_utf16`
- `text\unicode\set_linebreaks_utf16_per_code_point`
- `text\unicode\set_linebreaks_utf32`
- `text\unicode\set_wordbreaks_utf16`
- `text\unicode\set_wordbreaks_utf32`
- `text\unicode\ub_bsearch`

<a id="example-capi_2478e5bc67112c89"></a>
#### Пример: `text\unicode\is_line_breakable`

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

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx#L69)

[Все группы операторов](../operators.ru.md)
