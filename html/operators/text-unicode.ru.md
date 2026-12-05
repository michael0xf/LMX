# Текст Unicode

Текст Unicode — библиотеки Apache APR-util, Embedded Artistry libc, gb, LibParserUtils, libunibreak и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `source`, `dest`, `codec`, `ucs4`, `codepoint` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `sourcelen`, `destlen` | Входной/выходной диапазон и оставшееся число байтов. Iconv обновляет адреса и остатки по мере преобразования; cd сохраняет состояние между порциями. |

- [`text\unicode\gb_utf8_decode`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6253)
- [`text\unicode\gb_utf8_encode_rune`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6267)
- [`text\unicode\gb_utf8_to_ucs2`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6305)
- [`text\unicode\gb_utf8_to_ucs2_buf`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6319)
- [`text\unicode\parserutils_charset_codec_decode`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L622)
- [`text\unicode\parserutils_charset_codec_encode`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L650)
- [`text\unicode\parserutils_charset_utf16_to_ucs4`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L814)
- [`text\unicode\parserutils_charset_utf8_to_ucs4`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L914)
- [`text\unicode\parserutils_vector_iterate`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1207)

<a id="purpose-normalization"></a>
## Регистр и сравнение

Сравнение без учёта регистра и изменение регистра применяются к широким символам и строкам. Предикаты iswlower и iswupper определяют регистр символа, towlower и towupper преобразуют его.

| Аргументы | Назначение и использование |
| --- | --- |
| `codepoint` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `codepoint`, `str1`, `str2`, `maxlen` | Две широкие строки с пределом сравнения либо один широкий символ для проверки/изменения регистра. |

- [`text\unicode\SDL_wcscasecmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58666) — Сравнить две строки широких символов с завершающим нулём без учёта регистра.
- [`text\unicode\SDL_wcsncasecmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58744) — Сравнить две строки широких символов без учёта регистра в пределах указанного числа `wchar_t`.
- [`text\unicode\lmx_ea_iswlower`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L901)
- [`text\unicode\lmx_ea_iswupper`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L949)
- [`text\unicode\lmx_ea_towlower`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1415)
- [`text\unicode\lmx_ea_towupper`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1427)

<a id="purpose-properties"></a>
## Свойства символов

Свойства кодовых точек и границы графем, слов и строк отвечают на разные вопросы. Алгоритмы переноса возвращают классы границ, а средства кодировок определяют, как читать исходные байты.

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `codepoint`, `codec`, `source`, `ucs4`, `inchar`, `outchar` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `off`, `codepoint`, `nextoff`, `lang`, `brks`, `prevoff`, `max` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |

- [`text\unicode\apr_xlate_conv_char`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7002) — Преобразовать кодировку одного символа.
- [`text\unicode\init_graphemebreak`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L156)
- [`text\unicode\lmx_ea_iswalpha`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L841)
- [`text\unicode\lmx_ea_iswdigit`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L877)
- [`text\unicode\lmx_ea_iswspace`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L937)
- [`text\unicode\lmx_ea_iswxdigit`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L961)
- [`text\unicode\lmx_ea_wcswidth`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1439)
- [`text\unicode\lmx_ea_wcwidth`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1452)
- [`text\unicode\parserutils_charset_codec_create`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L609)
- [`text\unicode\parserutils_charset_codec_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L638)
- [`text\unicode\parserutils_charset_codec_reset`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L666)
- [`text\unicode\parserutils_charset_codec_setopt`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L678)
- [`text\unicode\parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L692)
- [`text\unicode\parserutils_charset_mibenum_is_unicode`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L705)
- [`text\unicode\parserutils_charset_mibenum_to_name`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L717)
- [`text\unicode\parserutils_charset_utf16_char_byte_length`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L729)
- [`text\unicode\parserutils_charset_utf16_from_ucs4`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L742)
- [`text\unicode\parserutils_charset_utf16_length`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L756)
- [`text\unicode\parserutils_charset_utf16_next`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L770)
- [`text\unicode\parserutils_charset_utf16_next_paranoid`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L785)
- [`text\unicode\parserutils_charset_utf16_prev`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L800)
- [`text\unicode\parserutils_charset_utf8_char_byte_length`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L829)
- [`text\unicode\parserutils_charset_utf8_from_ucs4`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L842)
- [`text\unicode\parserutils_charset_utf8_length`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L856)
- [`text\unicode\parserutils_charset_utf8_next`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L870)
- [`text\unicode\parserutils_charset_utf8_next_paranoid`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L885)
- [`text\unicode\parserutils_charset_utf8_prev`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L900)
- [`text\unicode\parserutils_inputstream_change_charset`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L981)
- [`text\unicode\parserutils_inputstream_read_charset`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1066)
- [`text\unicode\set_graphemebreaks_utf16`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L187)
- [`text\unicode\set_graphemebreaks_utf32`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L202)
- [`text\unicode\set_graphemebreaks_utf8`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L217)
- [`text\unicode\ub_get_next_char_utf16`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L367)
- [`text\unicode\ub_get_next_char_utf32`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L381)
- [`text\unicode\ub_get_next_char_utf8`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L395)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `dst`, `codepoint`, `inchar` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `inbuf`, `outbuf`, `inbytesleft`, `cd`, `tocode`, `fromcode`, `outbytesleft`, `inbytes_left` | Входной/выходной диапазон и оставшееся число байтов. Iconv обновляет адреса и остатки по мере преобразования; cd сохраняет состояние между порциями. |
| `tocode`, `fromcode`, `convset`, `dst`, `codepoint` | Имена целевой/исходной кодировки или набор преобразователей; dst принимает кодирование одной кодовой точки в соответствующих помощниках. |

- [`text\unicode\SDL_UCS4ToUTF8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56370) — Закодировать одну кодовую точку Unicode в UTF-8.
- [`text\unicode\SDL_iconv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57698) — Преобразовать кодировку текста, читая из входного буфера и записывая в выходной.
- [`text\unicode\SDL_iconv_close`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57714) — Освободить контекст преобразования кодировки.
- [`text\unicode\SDL_iconv_open`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57726) — Выделить контекст для заданного преобразования кодировки.
- [`text\unicode\SDL_iconv_string`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57739) — Преобразовать кодировку строки одним вызовом.
- [`text\unicode\apr_xlate_conv_buffer`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6973) — Преобразовать текстовый буфер из одной кодовой страницы в другую.
- [`text\unicode\apr_xlate_conv_byte`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6989) — Преобразовать однобайтовый символ из одной кодировки в другую.

### Обход UTF-8 и длины

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `src`, `dst` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `lang`, `brks`, `maxlen` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |
| `pstr`, `wstr`, `pslen`, `start`, `dst_bytes`, `bytes`, `str_len`, `max_len` | Текущий адрес/остаток строки, начальная позиция или ёмкость назначения. Имена с bytes явно считают байты; wstr задаёт широкую строку. |

- [`text\unicode\SDL_StepBackUTF8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56022) — Декодировать строку UTF-8 в обратном направлении по одной кодовой точке Unicode.
- [`text\unicode\SDL_StepUTF8`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56035) — Декодировать строку UTF-8 по одной кодовой точке Unicode.
- [`text\unicode\SDL_utf8strlcpy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58569) — Скопировать строку UTF-8.
- [`text\unicode\SDL_utf8strlen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58583) — Подсчитать кодовые точки в строке UTF-8.
- [`text\unicode\SDL_utf8strnlen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58595) — Подсчитать кодовые точки в строке UTF-8 в пределах `n` байтов.
- [`text\unicode\SDL_wcslen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58732) — Получить длину строки широких символов как `wcslen()` без зависимости от стандартного runtime C.
- [`text\unicode\SDL_wcsnlen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58772) — Получить ограниченную длину строки широких символов как `wcsnlen()` без зависимости от стандартного runtime C.
- [`text\unicode\gb_utf8_codepoint_size`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6240)
- [`text\unicode\gb_utf8_strlen`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6280)
- [`text\unicode\gb_utf8_strnlen`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6292)
- [`text\unicode\set_linebreaks_utf8`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L277)
- [`text\unicode\set_linebreaks_utf8_per_code_point`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L292)
- [`text\unicode\set_wordbreaks_utf8`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L337)

### Потоковые буферы и векторы

| Аргументы | Назначение и использование |
| --- | --- |
| `buffer`, `stream`, `vector`, `len`, `data`, `offset`, `length`, `ptr` | Потоковый буфер/вектор и добавляемые данные с длиной. Item_size задаёт размер элемента, chunk_size — рост хранения; enc/csdetect настраивает определение кодировки. |

- [`text\unicode\parserutils_buffer_append`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L504)
- [`text\unicode\parserutils_buffer_appendv`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L518)
- [`text\unicode\parserutils_buffer_create`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L532)
- [`text\unicode\parserutils_buffer_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L544)
- [`text\unicode\parserutils_buffer_discard`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L556)
- [`text\unicode\parserutils_buffer_grow`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L570)
- [`text\unicode\parserutils_buffer_insert`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L582)
- [`text\unicode\parserutils_buffer_randomise`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L597)
- [`text\unicode\parserutils_inputstream_advance`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L954) — Продвинуть текущую позицию потока.
- [`text\unicode\parserutils_inputstream_append`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L967)
- [`text\unicode\parserutils_inputstream_create`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L995)
- [`text\unicode\parserutils_inputstream_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1010)
- [`text\unicode\parserutils_inputstream_insert`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1022)
- [`text\unicode\parserutils_inputstream_peek`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1036) — Прочитать символ потока на расстоянии `offset` байтов от курсора.
- [`text\unicode\parserutils_inputstream_peek_slow`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1051)
- [`text\unicode\parserutils_vector_append`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1143)
- [`text\unicode\parserutils_vector_clear`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1156)
- [`text\unicode\parserutils_vector_create`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1168)
- [`text\unicode\parserutils_vector_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1182)
- [`text\unicode\parserutils_vector_get_length`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1194)
- [`text\unicode\parserutils_vector_peek`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1220)
- [`text\unicode\parserutils_vector_remove_last`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1233)

### Широкие строки и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `codepoint`, `s`, `str`, `src`, `dst` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `lang`, `codepoint`, `brks`, `maxlen`, `count` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |
| `stack`, `maxlen`, `item`, `str1`, `str2`, `haystack`, `needle`, `wstr` | Стек элементов, широкие строки для сравнения/поиска или параметры численного разбора. Endp получает конец числа, topage/frompage выбирают кодовые страницы. |

- [`text\unicode\SDL_wcscmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58679) — Сравнить две строки широких символов с завершающим нулём.
- [`text\unicode\SDL_wcsdup`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58692) — Выделить копию строки широких символов.
- [`text\unicode\SDL_wcslcat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58704)
- [`text\unicode\SDL_wcslcpy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58718) — Скопировать строку широких символов.
- [`text\unicode\SDL_wcsncmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58758) — Сравнить две строки широких символов в пределах указанного числа значений `wchar_t`.
- [`text\unicode\SDL_wcsnstr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58785) — Найти первое вхождение подстроки, проверяя не более `n` широких символов.
- [`text\unicode\SDL_wcsstr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58799) — Найти первое вхождение подстроки в строке широких символов.
- [`text\unicode\SDL_wcstol`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58812) — Прочитать `long` из строки широких символов.
- [`text\unicode\apr_xlate_close`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6961) — Закрыть дескриптор преобразования кодовых страниц.
- [`text\unicode\apr_xlate_open`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7016) — Подготовить преобразование текста из одной кодировки в другую.
- [`text\unicode\apr_xlate_sb_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7031) — Проверить, работает ли указанное преобразование только с однобайтовыми кодировками.
- [`text\unicode\init_linebreak`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L161)
- [`text\unicode\init_wordbreak`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L166)
- [`text\unicode\is_line_breakable`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L173)
- [`text\unicode\lmx_ea_iswalnum`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L829)
- [`text\unicode\lmx_ea_iswblank`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L853)
- [`text\unicode\lmx_ea_iswcntrl`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L865)
- [`text\unicode\lmx_ea_iswgraph`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L889)
- [`text\unicode\lmx_ea_iswprint`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L913)
- [`text\unicode\lmx_ea_iswpunct`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L925)
- [`text\unicode\parserutils_error_from_string`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L929)
- [`text\unicode\parserutils_error_to_string`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L942)
- [`text\unicode\parserutils_stack_create`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1079)
- [`text\unicode\parserutils_stack_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1093)
- [`text\unicode\parserutils_stack_get_current`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1105)
- [`text\unicode\parserutils_stack_pop`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1117)
- [`text\unicode\parserutils_stack_push`](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.lm3#L1130)
- [`text\unicode\set_linebreaks_utf16`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L232)
- [`text\unicode\set_linebreaks_utf16_per_code_point`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L247)
- [`text\unicode\set_linebreaks_utf32`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L262)
- [`text\unicode\set_wordbreaks_utf16`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L307)
- [`text\unicode\set_wordbreaks_utf32`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L322)
- [`text\unicode\ub_bsearch`](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.lm3#L352)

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
