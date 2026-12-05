# Текст Unicode

Текст Unicode — библиотеки Apache APR-util, Embedded Artistry libc, gb, LibParserUtils, libunibreak и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\unicode`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L10969) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L11236) | Память, строки, контейнеры, файлы и системные службы. |
| LibParserUtils | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L11393) | Кодировки, потоковые преобразования и буферы для обработки текста. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L10824) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L12802) | Обход UTF-8, преобразование кодировок и операции широких строк. |
| libunibreak | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L12503) | Определение Unicode-границ строк, слов и графем. |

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

- [`text\unicode\utf8_decode`](../../docs/core_catalog/bindings/text.lm2#L13377)
- [`text\unicode\utf8_encode_rune`](../../docs/core_catalog/bindings/text.lm2#L13378)
- [`text\unicode\utf8_to_ucs2`](../../docs/core_catalog/bindings/text.lm2#L13381)
- [`text\unicode\utf8_to_ucs2_buf`](../../docs/core_catalog/bindings/text.lm2#L13382)
- [`text\unicode\parserutils_charset_codec_decode`](../../docs/core_catalog/bindings/text.lm2#L13315)
- [`text\unicode\parserutils_charset_codec_encode`](../../docs/core_catalog/bindings/text.lm2#L13317)
- [`text\unicode\parserutils_charset_utf16_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L13329)
- [`text\unicode\parserutils_charset_utf8_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L13336)
- [`text\unicode\parserutils_vector_iterate`](../../docs/core_catalog/bindings/text.lm2#L13358)

<a id="purpose-normalization"></a>
## Регистр и сравнение

Сравнение без учёта регистра и изменение регистра применяются к широким символам и строкам. Предикаты iswlower и iswupper определяют регистр символа, towlower и towupper преобразуют его.

| Аргументы | Назначение и использование |
| --- | --- |
| `codepoint` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `codepoint`, `str1`, `str2`, `maxlen` | Две широкие строки с пределом сравнения либо один широкий символ для проверки/изменения регистра. |

- [`text\unicode\wcscasecmp`](../../docs/core_catalog/bindings/text.lm2#L13386) — Сравнить две строки широких символов с завершающим нулём без учёта регистра.
- [`text\unicode\wcsncasecmp`](../../docs/core_catalog/bindings/text.lm2#L13392) — Сравнить две строки широких символов без учёта регистра в пределах указанного числа `wchar_t`.
- [`text\unicode\lmx_ea_iswlower`](../../docs/core_catalog/bindings/text.lm2#L13296)
- [`text\unicode\lmx_ea_iswupper`](../../docs/core_catalog/bindings/text.lm2#L13300)
- [`text\unicode\lmx_ea_towlower`](../../docs/core_catalog/bindings/text.lm2#L13302)
- [`text\unicode\lmx_ea_towupper`](../../docs/core_catalog/bindings/text.lm2#L13303)

<a id="purpose-properties"></a>
## Свойства символов

Свойства кодовых точек и границы графем, слов и строк отвечают на разные вопросы. Алгоритмы переноса возвращают классы границ, а средства кодировок определяют, как читать исходные байты.

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `codepoint`, `codec`, `source`, `ucs4`, `inchar`, `outchar` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `off`, `codepoint`, `nextoff`, `lang`, `brks`, `prevoff`, `max` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |

- [`text\unicode\xlate_conv_char`](../../docs/core_catalog/bindings/text.lm2#L13401) — Преобразовать кодировку одного символа.
- [`text\unicode\init_graphemebreak`](../../docs/core_catalog/bindings/text.lm2#L13286)
- [`text\unicode\lmx_ea_iswalpha`](../../docs/core_catalog/bindings/text.lm2#L13291)
- [`text\unicode\lmx_ea_iswdigit`](../../docs/core_catalog/bindings/text.lm2#L13294)
- [`text\unicode\lmx_ea_iswspace`](../../docs/core_catalog/bindings/text.lm2#L13299)
- [`text\unicode\lmx_ea_iswxdigit`](../../docs/core_catalog/bindings/text.lm2#L13301)
- [`text\unicode\lmx_ea_wcswidth`](../../docs/core_catalog/bindings/text.lm2#L13304)
- [`text\unicode\lmx_ea_wcwidth`](../../docs/core_catalog/bindings/text.lm2#L13305)
- [`text\unicode\parserutils_charset_codec_create`](../../docs/core_catalog/bindings/text.lm2#L13314)
- [`text\unicode\parserutils_charset_codec_destroy`](../../docs/core_catalog/bindings/text.lm2#L13316)
- [`text\unicode\parserutils_charset_codec_reset`](../../docs/core_catalog/bindings/text.lm2#L13318)
- [`text\unicode\parserutils_charset_codec_setopt`](../../docs/core_catalog/bindings/text.lm2#L13319)
- [`text\unicode\parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/text.lm2#L13320)
- [`text\unicode\parserutils_charset_mibenum_is_unicode`](../../docs/core_catalog/bindings/text.lm2#L13321)
- [`text\unicode\parserutils_charset_mibenum_to_name`](../../docs/core_catalog/bindings/text.lm2#L13322)
- [`text\unicode\parserutils_charset_utf16_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L13323)
- [`text\unicode\parserutils_charset_utf16_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L13324)
- [`text\unicode\parserutils_charset_utf16_length`](../../docs/core_catalog/bindings/text.lm2#L13325)
- [`text\unicode\parserutils_charset_utf16_next`](../../docs/core_catalog/bindings/text.lm2#L13326)
- [`text\unicode\parserutils_charset_utf16_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L13327)
- [`text\unicode\parserutils_charset_utf16_prev`](../../docs/core_catalog/bindings/text.lm2#L13328)
- [`text\unicode\parserutils_charset_utf8_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L13330)
- [`text\unicode\parserutils_charset_utf8_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L13331)
- [`text\unicode\parserutils_charset_utf8_length`](../../docs/core_catalog/bindings/text.lm2#L13332)
- [`text\unicode\parserutils_charset_utf8_next`](../../docs/core_catalog/bindings/text.lm2#L13333)
- [`text\unicode\parserutils_charset_utf8_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L13334)
- [`text\unicode\parserutils_charset_utf8_prev`](../../docs/core_catalog/bindings/text.lm2#L13335)
- [`text\unicode\parserutils_inputstream_change_charset`](../../docs/core_catalog/bindings/text.lm2#L13341)
- [`text\unicode\parserutils_inputstream_read_charset`](../../docs/core_catalog/bindings/text.lm2#L13347)
- [`text\unicode\set_graphemebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L13361)
- [`text\unicode\set_graphemebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L13362)
- [`text\unicode\set_graphemebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L13363)
- [`text\unicode\ub_get_next_char_utf16`](../../docs/core_catalog/bindings/text.lm2#L13373)
- [`text\unicode\ub_get_next_char_utf32`](../../docs/core_catalog/bindings/text.lm2#L13374)
- [`text\unicode\ub_get_next_char_utf8`](../../docs/core_catalog/bindings/text.lm2#L13375)

<a id="example-capi_3cad491b1a01facf"></a>
### Пример: `text\unicode\parserutils_charset_mibenum_from_name`

Определение идентификатора MIB 106 для UTF-8.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\unicode\libparserutils\prepared\parserutils_charset_mibenum_from_name(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `alias` | Пять доступных для чтения ASCII-байтов `UTF-8`. |
| `len` | `5` — Длина псевдонима в байтах без NUL. |

В проверке примера ожидается: `106`.

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lmx#L65)

<a id="purpose-strings"></a>
## Строковые операции

Обход UTF-8 перемещается по кодовым точкам, сохраняя позиции в байтах. iconv преобразует между кодировками, а потоковые буферы и векторы хранят промежуточные данные обработки текста.

### Преобразование кодировок

| Аргументы | Назначение и использование |
| --- | --- |
| `dst`, `codepoint`, `inchar` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `inbuf`, `outbuf`, `inbytesleft`, `cd`, `tocode`, `fromcode`, `outbytesleft`, `inbytes_left` | Входной/выходной диапазон и оставшееся число байтов. Iconv обновляет адреса и остатки по мере преобразования; cd сохраняет состояние между порциями. |
| `tocode`, `fromcode`, `convset`, `dst`, `codepoint` | Имена целевой/исходной кодировки или набор преобразователей; dst принимает кодирование одной кодовой точки в соответствующих помощниках. |

- [`text\unicode\UCS4ToUTF8`](../../docs/core_catalog/bindings/text.lm2#L13281) — Закодировать одну кодовую точку Unicode в UTF-8.
- [`text\unicode\iconv`](../../docs/core_catalog/bindings/text.lm2#L13282) — Преобразовать кодировку текста, читая из входного буфера и записывая в выходной.
- [`text\unicode\iconv_close`](../../docs/core_catalog/bindings/text.lm2#L13283) — Освободить контекст преобразования кодировки.
- [`text\unicode\iconv_open`](../../docs/core_catalog/bindings/text.lm2#L13284) — Выделить контекст для заданного преобразования кодировки.
- [`text\unicode\iconv_string`](../../docs/core_catalog/bindings/text.lm2#L13285) — Преобразовать кодировку строки одним вызовом.
- [`text\unicode\xlate_conv_buffer`](../../docs/core_catalog/bindings/text.lm2#L13399) — Преобразовать текстовый буфер из одной кодовой страницы в другую.
- [`text\unicode\xlate_conv_byte`](../../docs/core_catalog/bindings/text.lm2#L13400) — Преобразовать однобайтовый символ из одной кодировки в другую.

### Обход UTF-8 и длины

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `src`, `dst` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `lang`, `brks`, `maxlen` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |
| `pstr`, `wstr`, `pslen`, `start`, `dst_bytes`, `bytes`, `str_len`, `max_len` | Текущий адрес/остаток строки, начальная позиция или ёмкость назначения. Имена с bytes явно считают байты; wstr задаёт широкую строку. |

- [`text\unicode\StepBackUTF8`](../../docs/core_catalog/bindings/text.lm2#L13279) — Декодировать строку UTF-8 в обратном направлении по одной кодовой точке Unicode.
- [`text\unicode\StepUTF8`](../../docs/core_catalog/bindings/text.lm2#L13280) — Декодировать строку UTF-8 по одной кодовой точке Unicode.
- [`text\unicode\utf8strlcpy`](../../docs/core_catalog/bindings/text.lm2#L13383) — Скопировать строку UTF-8.
- [`text\unicode\utf8strlen`](../../docs/core_catalog/bindings/text.lm2#L13384) — Подсчитать кодовые точки в строке UTF-8.
- [`text\unicode\utf8strnlen`](../../docs/core_catalog/bindings/text.lm2#L13385) — Подсчитать кодовые точки в строке UTF-8 в пределах `n` байтов.
- [`text\unicode\wcslen`](../../docs/core_catalog/bindings/text.lm2#L13391) — Получить длину строки широких символов как `wcslen()` без зависимости от стандартного runtime C.
- [`text\unicode\wcsnlen`](../../docs/core_catalog/bindings/text.lm2#L13394) — Получить ограниченную длину строки широких символов как `wcsnlen()` без зависимости от стандартного runtime C.
- [`text\unicode\utf8_codepoint_size`](../../docs/core_catalog/bindings/text.lm2#L13376)
- [`text\unicode\utf8_strlen`](../../docs/core_catalog/bindings/text.lm2#L13379)
- [`text\unicode\utf8_strnlen`](../../docs/core_catalog/bindings/text.lm2#L13380)
- [`text\unicode\set_linebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L13367)
- [`text\unicode\set_linebreaks_utf8_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L13368)
- [`text\unicode\set_wordbreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L13371)

### Потоковые буферы и векторы

| Аргументы | Назначение и использование |
| --- | --- |
| `buffer`, `stream`, `vector`, `len`, `data`, `offset`, `length`, `ptr` | Потоковый буфер/вектор и добавляемые данные с длиной. Item_size задаёт размер элемента, chunk_size — рост хранения; enc/csdetect настраивает определение кодировки. |

- [`text\unicode\parserutils_buffer_append`](../../docs/core_catalog/bindings/text.lm2#L13306)
- [`text\unicode\parserutils_buffer_appendv`](../../docs/core_catalog/bindings/text.lm2#L13307)
- [`text\unicode\parserutils_buffer_create`](../../docs/core_catalog/bindings/text.lm2#L13308)
- [`text\unicode\parserutils_buffer_destroy`](../../docs/core_catalog/bindings/text.lm2#L13309)
- [`text\unicode\parserutils_buffer_discard`](../../docs/core_catalog/bindings/text.lm2#L13310)
- [`text\unicode\parserutils_buffer_grow`](../../docs/core_catalog/bindings/text.lm2#L13311)
- [`text\unicode\parserutils_buffer_insert`](../../docs/core_catalog/bindings/text.lm2#L13312)
- [`text\unicode\parserutils_buffer_randomise`](../../docs/core_catalog/bindings/text.lm2#L13313)
- [`text\unicode\parserutils_inputstream_advance`](../../docs/core_catalog/bindings/text.lm2#L13339) — Продвинуть текущую позицию потока.
- [`text\unicode\parserutils_inputstream_append`](../../docs/core_catalog/bindings/text.lm2#L13340)
- [`text\unicode\parserutils_inputstream_create`](../../docs/core_catalog/bindings/text.lm2#L13342)
- [`text\unicode\parserutils_inputstream_destroy`](../../docs/core_catalog/bindings/text.lm2#L13343)
- [`text\unicode\parserutils_inputstream_insert`](../../docs/core_catalog/bindings/text.lm2#L13344)
- [`text\unicode\parserutils_inputstream_peek`](../../docs/core_catalog/bindings/text.lm2#L13345) — Прочитать символ потока на расстоянии `offset` байтов от курсора.
- [`text\unicode\parserutils_inputstream_peek_slow`](../../docs/core_catalog/bindings/text.lm2#L13346)
- [`text\unicode\parserutils_vector_append`](../../docs/core_catalog/bindings/text.lm2#L13353)
- [`text\unicode\parserutils_vector_clear`](../../docs/core_catalog/bindings/text.lm2#L13354)
- [`text\unicode\parserutils_vector_create`](../../docs/core_catalog/bindings/text.lm2#L13355)
- [`text\unicode\parserutils_vector_destroy`](../../docs/core_catalog/bindings/text.lm2#L13356)
- [`text\unicode\parserutils_vector_get_length`](../../docs/core_catalog/bindings/text.lm2#L13357)
- [`text\unicode\parserutils_vector_peek`](../../docs/core_catalog/bindings/text.lm2#L13359)
- [`text\unicode\parserutils_vector_remove_last`](../../docs/core_catalog/bindings/text.lm2#L13360)

### Широкие строки и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `codepoint`, `s`, `str`, `src`, `dst` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `lang`, `codepoint`, `brks`, `maxlen`, `count` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |
| `stack`, `maxlen`, `item`, `str1`, `str2`, `haystack`, `needle`, `wstr` | Стек элементов, широкие строки для сравнения/поиска или параметры численного разбора. Endp получает конец числа, topage/frompage выбирают кодовые страницы. |

- [`text\unicode\wcscmp`](../../docs/core_catalog/bindings/text.lm2#L13387) — Сравнить две строки широких символов с завершающим нулём.
- [`text\unicode\wcsdup`](../../docs/core_catalog/bindings/text.lm2#L13388) — Выделить копию строки широких символов.
- [`text\unicode\wcslcat`](../../docs/core_catalog/bindings/text.lm2#L13389)
- [`text\unicode\wcslcpy`](../../docs/core_catalog/bindings/text.lm2#L13390) — Скопировать строку широких символов.
- [`text\unicode\wcsncmp`](../../docs/core_catalog/bindings/text.lm2#L13393) — Сравнить две строки широких символов в пределах указанного числа значений `wchar_t`.
- [`text\unicode\wcsnstr`](../../docs/core_catalog/bindings/text.lm2#L13395) — Найти первое вхождение подстроки, проверяя не более `n` широких символов.
- [`text\unicode\wcsstr`](../../docs/core_catalog/bindings/text.lm2#L13396) — Найти первое вхождение подстроки в строке широких символов.
- [`text\unicode\wcstol`](../../docs/core_catalog/bindings/text.lm2#L13397) — Прочитать `long` из строки широких символов.
- [`text\unicode\xlate_close`](../../docs/core_catalog/bindings/text.lm2#L13398) — Закрыть дескриптор преобразования кодовых страниц.
- [`text\unicode\xlate_open`](../../docs/core_catalog/bindings/text.lm2#L13402) — Подготовить преобразование текста из одной кодировки в другую.
- [`text\unicode\xlate_sb_get`](../../docs/core_catalog/bindings/text.lm2#L13403) — Проверить, работает ли указанное преобразование только с однобайтовыми кодировками.
- [`text\unicode\init_linebreak`](../../docs/core_catalog/bindings/text.lm2#L13287)
- [`text\unicode\init_wordbreak`](../../docs/core_catalog/bindings/text.lm2#L13288)
- [`text\unicode\is_line_breakable`](../../docs/core_catalog/bindings/text.lm2#L13289)
- [`text\unicode\lmx_ea_iswalnum`](../../docs/core_catalog/bindings/text.lm2#L13290)
- [`text\unicode\lmx_ea_iswblank`](../../docs/core_catalog/bindings/text.lm2#L13292)
- [`text\unicode\lmx_ea_iswcntrl`](../../docs/core_catalog/bindings/text.lm2#L13293)
- [`text\unicode\lmx_ea_iswgraph`](../../docs/core_catalog/bindings/text.lm2#L13295)
- [`text\unicode\lmx_ea_iswprint`](../../docs/core_catalog/bindings/text.lm2#L13297)
- [`text\unicode\lmx_ea_iswpunct`](../../docs/core_catalog/bindings/text.lm2#L13298)
- [`text\unicode\parserutils_error_from_string`](../../docs/core_catalog/bindings/text.lm2#L13337)
- [`text\unicode\parserutils_error_to_string`](../../docs/core_catalog/bindings/text.lm2#L13338)
- [`text\unicode\parserutils_stack_create`](../../docs/core_catalog/bindings/text.lm2#L13348)
- [`text\unicode\parserutils_stack_destroy`](../../docs/core_catalog/bindings/text.lm2#L13349)
- [`text\unicode\parserutils_stack_get_current`](../../docs/core_catalog/bindings/text.lm2#L13350)
- [`text\unicode\parserutils_stack_pop`](../../docs/core_catalog/bindings/text.lm2#L13351)
- [`text\unicode\parserutils_stack_push`](../../docs/core_catalog/bindings/text.lm2#L13352)
- [`text\unicode\set_linebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L13364)
- [`text\unicode\set_linebreaks_utf16_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L13365)
- [`text\unicode\set_linebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L13366)
- [`text\unicode\set_wordbreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L13369)
- [`text\unicode\set_wordbreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L13370)
- [`text\unicode\ub_bsearch`](../../docs/core_catalog/bindings/text.lm2#L13372)

<a id="example-capi_2478e5bc67112c89"></a>
#### Пример: `text\unicode\is_line_breakable`

Проверка запрета переноса между обычными латинскими буквами a и b.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\unicode\libunibreak\prepared\is_line_breakable(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lmx#L70)

[Все группы операторов](../operators.ru.md)
