# Текст Unicode

Текст Unicode — библиотеки Apache APR-util, Embedded Artistry libc, gb, LibParserUtils, libunibreak и SDL 3.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\unicode`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L9778) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L9930) | Память, строки, контейнеры, файлы и системные службы. |
| LibParserUtils | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L10079) | Кодировки, потоковые преобразования и буферы для обработки текста. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L9624) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L11298) | Обход UTF-8, преобразование кодировок и операции широких строк. |
| libunibreak | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L10989) | Определение Unicode-границ строк, слов и графем. |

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

- [`text\unicode\utf8_decode`](../../docs/core_catalog/bindings/text.lm2#L10000)

  **Форма вызова [`gb_utf8_decode`](../../docs/core_catalog/bindings/text.lm2#L10000):**

  ```lm2
  text\unicode\gb\utf8_decode(input_str input_str_len input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6894)

  Источник: [gb.h:1413](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1413)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9b8bf49592e22b60).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_decode](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1413)

- [`text\unicode\utf8_encode_rune`](../../docs/core_catalog/bindings/text.lm2#L10012)

  **Форма вызова [`gb_utf8_encode_rune`](../../docs/core_catalog/bindings/text.lm2#L10012):**

  ```lm2
  text\unicode\gb\utf8_encode_rune(input_buf input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:6967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6967)

  Источник: [gb.h:1415](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1415)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8527b4eb59ec7881).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_encode_rune](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1415)

- [`text\unicode\utf8_to_ucs2`](../../docs/core_catalog/bindings/text.lm2#L9963)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_utf8_to_ucs2`](../../docs/core_catalog/bindings/text.lm2#L9963):**

  ```lm2
  text\unicode\gb\utf8_to_ucs2(input_buffer input_len input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:6746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6746)

  Источник: [gb.h:6739](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6739) · [gb.h:1407](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1407)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_06ef0a0dbb1f479c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_to_ucs2](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1407)

- [`text\unicode\utf8_to_ucs2_buf`](../../docs/core_catalog/bindings/text.lm2#L10032)

  **Форма вызова [`gb_utf8_to_ucs2_buf`](../../docs/core_catalog/bindings/text.lm2#L10032):**

  ```lm2
  text\unicode\gb\utf8_to_ucs2_buf(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:6849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6849)

  Источник: [gb.h:1409](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e69b748cc1d51c04).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_to_ucs2_buf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1409)

- [`text\unicode\parserutils_charset_codec_decode`](../../docs/core_catalog/bindings/text.lm2#L10397)

  Декодируйте фрагмент данных в кодировке кодека в UCS-4.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  source, sourcelen, dest и destlen будут соответствующим образом обновлены при выходе

  Вызовите это с исходной длиной 0, чтобы очистить все buffer.

  **Форма вызова [`parserutils_charset_codec_decode`](../../docs/core_catalog/bindings/text.lm2#L10397):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_decode(input_codec input_source input_sourcelen input_dest input_destlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codec.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-163)

  Источник: [codec.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L149) · [codec.h:110](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_c049d180df59dd7c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_codec_encode`](../../docs/core_catalog/bindings/text.lm2#L10409)

  Закодируйте фрагмент данных UCS-4  в кодировку кодека.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  source, sourcelen, dest и destlen будут соответствующим образом обновлены при выходе

  **Форма вызова [`parserutils_charset_codec_encode`](../../docs/core_catalog/bindings/text.lm2#L10409):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_encode(input_codec input_source input_sourcelen input_dest input_destlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codec.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-136)

  Источник: [codec.c:124](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L124) · [codec.h:104](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_7bd8f79ee87a27f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10215)

  Преобразование последовательности UTF-16  в один символ UCS-4 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10215):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_to_ucs4(input_s input_len input_ucs4 input_clen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf16.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-27)

  Источник: [utf16.c:18](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L18) · [utf16.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_f463b7e3aae915c8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10225)

  Преобразование многобайтовой последовательности UTF-8  в один символ UCS-4 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10225):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_to_ucs4(input_s input_len input_ucs4 input_clen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-51)

  Источник: [utf8.c:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L39) · [utf8.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_cd9cb5717e85bcd9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_vector_iterate`](../../docs/core_catalog/bindings/text.lm2#L10326)

  Перебрать вектор

  **Результат:** pointer на текущий элемент или NULL, если его больше нет.

  **Форма вызова [`parserutils_vector_iterate`](../../docs/core_catalog/bindings/text.lm2#L10326):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_iterate(input_vector input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vector.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-198)

  Источник: [vector.c:189](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L189) · [vector.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_0682add936719ca5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_vector_iterate](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L34)

<a id="purpose-normalization"></a>
## Регистр и сравнение

Сравнение без учёта регистра и изменение регистра применяются к широким символам и строкам. Предикаты iswlower и iswupper определяют регистр символа, towlower и towupper преобразуют его.

| Аргументы | Назначение и использование |
| --- | --- |
| `codepoint` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `codepoint`, `str1`, `str2`, `maxlen` | Две широкие строки с пределом сравнения либо один широкий символ для проверки/изменения регистра. |

- [`text\unicode\wcscasecmp`](../../docs/core_catalog/bindings/text.lm2#L11381)

  Сравните две широкие string с нулевым завершением, без учета регистра.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_wcscasecmp`](../../docs/core_catalog/bindings/text.lm2#L11381):**

  ```lm2
  text\unicode\sdl\wcscasecmp(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-877)

  Источник: [SDL_stdinc.h:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2920) · [SDL_stdinc.h:2948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2948)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_616a127f38ad2fd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcscasecmp](https://wiki.libsdl.org/SDL3/SDL_wcscasecmp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11538)

  Сравните две широкие string без учета регистра до числа wchar_t.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_wcsncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11538):**

  ```lm2
  text\unicode\sdl\wcsncasecmp(input_str1 input_str2 input_maxlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-893)

  Источник: [SDL_stdinc.h:2950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2950) · [SDL_stdinc.h:2990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2990)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a7acf6bc2849aae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcsncasecmp](https://wiki.libsdl.org/SDL3/SDL_wcsncasecmp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\lmx_ea_iswlower`](../../docs/core_catalog/bindings/text.lm2#L9870)

  **Форма вызова [`lmx_ea_iswlower`](../../docs/core_catalog/bindings/text.lm2#L9870):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswlower(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswlower.c:3 (iswlower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswlower.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6d928da308b2070e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswupper`](../../docs/core_catalog/bindings/text.lm2#L9890)

  **Форма вызова [`lmx_ea_iswupper`](../../docs/core_catalog/bindings/text.lm2#L9890):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswupper(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswupper.c:3 (iswupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswupper.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_882686ad9b257eb6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_towlower`](../../docs/core_catalog/bindings/text.lm2#L9826)

  **Форма вызова [`lmx_ea_towlower`](../../docs/core_catalog/bindings/text.lm2#L9826):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_towlower(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [towlower.c:4 (towlower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowlower.c&lang=ru#line-4)

  Источник: [lmx_ea_libc.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6802a02e168f542e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_towupper`](../../docs/core_catalog/bindings/text.lm2#L9831)

  **Форма вызова [`lmx_ea_towupper`](../../docs/core_catalog/bindings/text.lm2#L9831):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_towupper(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [towupper.c:4 (towupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowupper.c&lang=ru#line-4)

  Источник: [lmx_ea_libc.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4f3011b6e5f53d8c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

<a id="purpose-properties"></a>
## Свойства символов

Свойства кодовых точек и границы графем, слов и строк отвечают на разные вопросы. Алгоритмы переноса возвращают классы границ, а средства кодировок определяют, как читать исходные байты.

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `codepoint`, `codec`, `source`, `ucs4`, `inchar`, `outchar` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `off`, `codepoint`, `nextoff`, `lang`, `brks`, `prevoff`, `max` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |

- [`text\unicode\xlate_conv_char`](../../docs/core_catalog/bindings/text.lm2#L9688)

  Целью apr_xlate_conv_char является перевод одного символа за раз. Это необходимо написать осторожно, чтобы оно работало с наборами символов double-byte.

  **Форма вызова [`apr_xlate_conv_char`](../../docs/core_catalog/bindings/text.lm2#L9688):**

  ```lm2
  text\unicode\apr_util\xlate_conv_char(input_convset input_inchar input_outchar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [apr_xlate.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L125) · [apr_xlate.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9932eefd88a9c5ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\unicode\init_graphemebreak`](../../docs/core_catalog/bindings/text.lm2#L11245)

  Инициализирует внутренние компоненты wordbreak. В настоящее время он ничего не делает, но может это сделать в будущем.

  **Форма вызова [`init_graphemebreak`](../../docs/core_catalog/bindings/text.lm2#L11245):**

  ```lm2
  text\unicode\libunibreak\init_graphemebreak()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [graphemebreak.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-77)

  Источник: [graphemebreak.c:73](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L73) · [graphemebreak.h:61](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_b48deb2d01ed6ab5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)

- [`text\unicode\lmx_ea_iswalpha`](../../docs/core_catalog/bindings/text.lm2#L9845)

  **Форма вызова [`lmx_ea_iswalpha`](../../docs/core_catalog/bindings/text.lm2#L9845):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswalpha(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswalpha.c:7 (iswalpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalpha.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_948646d5de508299).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswdigit`](../../docs/core_catalog/bindings/text.lm2#L9860)

  **Форма вызова [`lmx_ea_iswdigit`](../../docs/core_catalog/bindings/text.lm2#L9860):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswdigit(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswdigit.c:3 (iswdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswdigit.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_925fe7e90e803d0c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswspace`](../../docs/core_catalog/bindings/text.lm2#L9885)

  **Форма вызова [`lmx_ea_iswspace`](../../docs/core_catalog/bindings/text.lm2#L9885):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswspace(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswspace.c:8 (iswspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswspace.c&lang=ru#line-8)

  Источник: [lmx_ea_libc.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c343c25b57e928b5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswxdigit`](../../docs/core_catalog/bindings/text.lm2#L9895)

  **Форма вызова [`lmx_ea_iswxdigit`](../../docs/core_catalog/bindings/text.lm2#L9895):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswxdigit(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswxdigit.c:3 (iswxdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswxdigit.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_ba7b1015a91ce359).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_wcswidth`](../../docs/core_catalog/bindings/text.lm2#L9907)

  **Форма вызова [`lmx_ea_wcswidth`](../../docs/core_catalog/bindings/text.lm2#L9907):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_wcswidth(input_text input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wcswidth.c:3 (wcswidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcswidth.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6afd8f3ab868a826).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_wcwidth`](../../docs/core_catalog/bindings/text.lm2#L9806)

  **Форма вызова [`lmx_ea_wcwidth`](../../docs/core_catalog/bindings/text.lm2#L9806):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_wcwidth(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wcwidth.c:14 (wcwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcwidth.c&lang=ru#line-14)

  Источник: [lmx_ea_libc.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b60b4a06924be000).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\parserutils_charset_codec_create`](../../docs/core_catalog/bindings/text.lm2#L10102)

  Создайте кодек кодировки

  **Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory, PARSERUTILS_BADENCODING при неподдерживаемой кодировке

  **Форма вызова [`parserutils_charset_codec_create`](../../docs/core_catalog/bindings/text.lm2#L10102):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_create(input_charset input_codec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codec.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-38)

  Источник: [codec.c:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L28) · [codec.h:91](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_04c781057d8334f5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_codec_destroy`](../../docs/core_catalog/bindings/text.lm2#L10790)

  Уничтожить кодек кодировки

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_codec_destroy`](../../docs/core_catalog/bindings/text.lm2#L10790):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_destroy(input_codec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codec.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-86)

  Источник: [codec.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L80) · [codec.h:94](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_debcb3d5f7419d5a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_codec_reset`](../../docs/core_catalog/bindings/text.lm2#L10797)

  Сбросить кодек кодировки

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_codec_reset`](../../docs/core_catalog/bindings/text.lm2#L10797):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_reset(input_codec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codec.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-182)

  Источник: [codec.c:176](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L176) · [codec.h:116](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_4ddda6200d64308c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_codec_setopt`](../../docs/core_catalog/bindings/text.lm2#L10425)

  Настройте кодек кодировки

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_codec_setopt`](../../docs/core_catalog/bindings/text.lm2#L10425):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_codec_setopt(input_codec input_type input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codec.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-107)

  Источник: [codec.c:99](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/codec.c#L99) · [codec.h:98](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/codec.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_ef302159dd710cef).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/text.lm2#L10116)

  Преобразование псевдонима кодировки в значение перечисления MIB.

  **Результат:** Значение перечисления MIB или 0, если не найдено.

  **Форма вызова [`parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/text.lm2#L10116):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_mibenum_from_name(input_alias input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aliases.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-107)

  Источник: [aliases.c:100](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L100) · [mibenum.h:22](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_3cad491b1a01facf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_mibenum_is_unicode`](../../docs/core_catalog/bindings/text.lm2#L10893)

  Определите, представляет ли значение перечисления MIB вариант Юникода.

  **Результат:** true, если вариант Unicode, и false в противном случае

  **Форма вызова [`parserutils_charset_mibenum_is_unicode`](../../docs/core_catalog/bindings/text.lm2#L10893):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_mibenum_is_unicode(input_mibenum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aliases.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-147)

  Источник: [aliases.c:141](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L141) · [mibenum.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_cdf1f7738e4412c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_mibenum_to_name`](../../docs/core_catalog/bindings/text.lm2#L10882)

  Преобразование значения перечисления MIB в псевдоним кодировки.

  **Результат:** pointer на каноническое имя или NULL, если не найден.

  **Форма вызова [`parserutils_charset_mibenum_to_name`](../../docs/core_catalog/bindings/text.lm2#L10882):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_mibenum_to_name(input_mibenum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [aliases.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-127)

  Источник: [aliases.c:121](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/aliases.c#L121) · [mibenum.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/mibenum.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_6840abf2d887854c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L10164)

  Вычислить длину (в byte) символа UTF-16 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L10164):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_char_byte_length(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf16.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-133)

  Источник: [utf16.c:126](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L126) · [utf16.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_93f153b163b8b053).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10652)

  Преобразование одного символа UCS-4  в последовательность UTF-16 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10652):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_from_ucs4(input_ucs4 input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf16.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-70)

  Источник: [utf16.c:62](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L62) · [utf16.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_26c262fad9d07c2d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_length`](../../docs/core_catalog/bindings/text.lm2#L10188)

  Вычислить длину (в символах) ограниченной string UTF-16

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_length`](../../docs/core_catalog/bindings/text.lm2#L10188):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_length(input_s input_max input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf16.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-102)

  Источник: [utf16.c:94](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L94) · [utf16.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_4dea5386af0e80ae).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_next`](../../docs/core_catalog/bindings/text.lm2#L10268)

  Найти следующую легальную string UTF-16 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_next`](../../docs/core_catalog/bindings/text.lm2#L10268):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_next(input_s input_len input_off input_nextoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf16.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-186)

  Источник: [utf16.c:176](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L176) · [utf16.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_160b021ed14ce03c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10278)

  Найти следующую легальную string UTF-16 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10278):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_next_paranoid(input_s input_len input_off input_nextoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf16.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-214)

  Источник: [utf16.c:204](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L204) · [utf16.h:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_0452c044155478b6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf16_prev`](../../docs/core_catalog/bindings/text.lm2#L10241)

  Найти предыдущую легальную string UTF-16 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_prev`](../../docs/core_catalog/bindings/text.lm2#L10241):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf16_prev(input_s input_off input_prevoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf16.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-158)

  Источник: [utf16.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf16.c#L149) · [utf16.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf16.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_d47d8579e47d8dd3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L10172)

  Вычислить длину (в byte) символа UTF-8 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L10172):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_char_byte_length(input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-107)

  Источник: [utf8.c:100](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L100) · [utf8.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_1463e704c4b4154e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10636)

  Преобразование одного символа UCS-4  в многобайтовую последовательность UTF-8 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10636):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_from_ucs4(input_ucs4 input_s input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-72)

  Источник: [utf8.c:61](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L61) · [utf8.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_adc30cec288227d4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_length`](../../docs/core_catalog/bindings/text.lm2#L10197)

  Вычислить длину (в символах) ограниченной string UTF-8

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_length`](../../docs/core_catalog/bindings/text.lm2#L10197):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_length(input_s input_max input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-90)

  Источник: [utf8.c:82](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L82) · [utf8.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_2dff577fc7fcdab5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_next`](../../docs/core_catalog/bindings/text.lm2#L10288)

  Найти следующую легальную string UTF-8 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_next`](../../docs/core_catalog/bindings/text.lm2#L10288):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_next(input_s input_len input_off input_nextoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-146)

  Источник: [utf8.c:136](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L136) · [utf8.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_2ae203aaf4047d5e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10298)

  Найти следующую легальную string UTF-8 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10298):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_next_paranoid(input_s input_len input_off input_nextoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-166)

  Источник: [utf8.c:156](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L156) · [utf8.h:39](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_8dd06372deeb00e9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_charset_utf8_prev`](../../docs/core_catalog/bindings/text.lm2#L10250)

  Найти предыдущую легальную string UTF-8 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_prev`](../../docs/core_catalog/bindings/text.lm2#L10250):**

  ```lm2
  text\unicode\libparserutils\parserutils_charset_utf8_prev(input_s input_off input_prevoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-126)

  Источник: [utf8.c:117](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/charset/encodings/utf8.c#L117) · [utf8.h:34](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/charset/utf8.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_a13930b2a05273c6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_inputstream_change_charset`](../../docs/core_catalog/bindings/text.lm2#L10443)

  Изменить кодировку документа

  **Результат:** PARSERUTILS_OK в случае успеха, PARSERUTILS_BADPARM в случае неверных parameter, PARSERUTILS_INVALID, если вызывается после чтения данных из stream, PARSERUTILS_BADENCODING, если кодировка не поддерживается, PARSERUTILS_NOMEM в случае исчерпания memory.

  **Форма вызова [`parserutils_inputstream_change_charset`](../../docs/core_catalog/bindings/text.lm2#L10443):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_change_charset(input_stream input_enc input_source)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [inputstream.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-321)

  Источник: [inputstream.c:309](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L309) · [inputstream.h:174](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_b0ea4f7728cf491e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_inputstream_change_charset](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L175)

- [`text\unicode\parserutils_inputstream_read_charset`](../../docs/core_catalog/bindings/text.lm2#L10482)

  Прочитать кодировку документа

  **Результат:** pointer на имя кодировки (постоянный; не освобождать)

  **Форма вызова [`parserutils_inputstream_read_charset`](../../docs/core_catalog/bindings/text.lm2#L10482):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_read_charset(input_stream input_source)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [inputstream.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-292)

  Источник: [inputstream.c:285](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L285) · [inputstream.h:171](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_b4999d551a756095).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_inputstream_read_charset](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L172)

- [`text\unicode\set_graphemebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11088)

  Устанавливает информацию о разрыве графемы для входной string UTF-16 .

  **Форма вызова [`set_graphemebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11088):**

  ```lm2
  text\unicode\libunibreak\set_graphemebreaks_utf16(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [graphemebreak.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-348)

  Источник: [graphemebreak.c:335](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L335) · [graphemebreak.h:64](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_bb669dd7d9c42054).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)

- [`text\unicode\set_graphemebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11126)

  Устанавливает информацию о разрыве графемы для входной string UTF-32 .

  **Форма вызова [`set_graphemebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11126):**

  ```lm2
  text\unicode\libunibreak\set_graphemebreaks_utf32(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [graphemebreak.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-369)

  Источник: [graphemebreak.c:356](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L356) · [graphemebreak.h:66](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_984d1a666f433106).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)

- [`text\unicode\set_graphemebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11182)

  Устанавливает информацию о разрыве графемы для входной string UTF-8 .

  **Форма вызова [`set_graphemebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11182):**

  ```lm2
  text\unicode\libunibreak\set_graphemebreaks_utf8(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [graphemebreak.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-327)

  Источник: [graphemebreak.c:314](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.c#L314) · [graphemebreak.h:62](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/graphemebreak.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_b891eef88b9d3255).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Графема](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B5%D0%BC%D0%B0) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak](https://github.com/adah1972/libunibreak)

- [`text\unicode\ub_get_next_char_utf16`](../../docs/core_catalog/bindings/text.lm2#L11034)

  Получает следующий символ Юникода в последовательности UTF-16 . index будет увеличен до следующего полного символа, если только конец string не будет достигнут в середине суррогатной пары UTF-16 .

  **Результат:** символ Юникода, начинающийся с index; или
  #EOS, если обнаружен конец ввода

  **Форма вызова [`ub_get_next_char_utf16`](../../docs/core_catalog/bindings/text.lm2#L11034):**

  ```lm2
  text\unicode\libunibreak\ub_get_next_char_utf16(input_sv input_len input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [unibreakdef.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-119)

  Источник: [unibreakdef.c:108](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L108) · [unibreakdef.h:62](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_2853df539df9a409).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: ub_get_next_char_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L62)

- [`text\unicode\ub_get_next_char_utf32`](../../docs/core_catalog/bindings/text.lm2#L11043)

  Получает следующий символ Юникода в последовательности UTF-32 . index будет повышен до следующего символа.

  **Результат:** символ Юникода, начинающийся с index; или
  #EOS, если обнаружен конец ввода

  **Форма вызова [`ub_get_next_char_utf32`](../../docs/core_catalog/bindings/text.lm2#L11043):**

  ```lm2
  text\unicode\libunibreak\ub_get_next_char_utf32(input_sv input_len input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [unibreakdef.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-161)

  Источник: [unibreakdef.c:151](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L151) · [unibreakdef.h:63](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_72611734c5fad56d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: ub_get_next_char_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L63)

- [`text\unicode\ub_get_next_char_utf8`](../../docs/core_catalog/bindings/text.lm2#L11052)

  Прототип function

  **Результат:** символ Юникода, начинающийся с index; или
  #EOS, если обнаружен конец ввода

  **Форма вызова [`ub_get_next_char_utf8`](../../docs/core_catalog/bindings/text.lm2#L11052):**

  ```lm2
  text\unicode\libunibreak\ub_get_next_char_utf8(input_sv input_len input_ip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [unibreakdef.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-50)

  Источник: [unibreakdef.c:39](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.c#L39) · [unibreakdef.h:60](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_32e149b3ccd1c48f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: ub_get_next_char_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L61)

<a id="example-capi_3cad491b1a01facf"></a>
### Шаблон вызова: `text\unicode\parserutils_charset_mibenum_from_name`

Определение идентификатора MIB 106 для UTF-8.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_char_ptr: alias
        size_t: len
        return: uint16_t
        run:
            return: text\unicode\parserutils_charset_mibenum_from_name(alias len)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `alias` | Five readable ASCII bytes UTF-8. |
| `len` | `5` — Alias byte count, excluding any NUL. |

Проверка ожидает нативный результат: `106`.

[Пример LMX](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lm2#L65)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-strings"></a>
## Строковые операции

Обход UTF-8 перемещается по кодовым точкам, сохраняя позиции в байтах. iconv преобразует между кодировками, а потоковые буферы и векторы хранят промежуточные данные обработки текста.

### Преобразование кодировок

| Аргументы | Назначение и использование |
| --- | --- |
| `dst`, `codepoint`, `inchar` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `inbuf`, `outbuf`, `inbytesleft`, `cd`, `tocode`, `fromcode`, `outbytesleft`, `inbytes_left` | Входной/выходной диапазон и оставшееся число байтов. Iconv обновляет адреса и остатки по мере преобразования; cd сохраняет состояние между порциями. |
| `tocode`, `fromcode`, `convset`, `dst`, `codepoint` | Имена целевой/исходной кодировки или набор преобразователей; dst принимает кодирование одной кодовой точки в соответствующих помощниках. |

- [`text\unicode\UCS4ToUTF8`](../../docs/core_catalog/bindings/text.lm2#L11446)

  Преобразование одного кода Unicode в UTF-8.

  **Результат:** первый byte после недавно записанной последовательности UTF-8 .

  **Форма вызова [`SDL_UCS4ToUTF8`](../../docs/core_catalog/bindings/text.lm2#L11446):**

  ```lm2
  text\unicode\sdl\UCS4ToUTF8(input_codepoint input_dst)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-47)

  Источник: [SDL_stdinc.h:4063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4063) · [SDL_stdinc.h:4090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4090)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_172dc0a169832184).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UCS4ToUTF8](https://wiki.libsdl.org/SDL3/SDL_UCS4ToUTF8) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\iconv`](../../docs/core_catalog/bindings/text.lm2#L11432)

  Эта function преобразует текст между кодировками, считывает и записывает в buffer.

  **Результат:** количество успешных конверсий или отрицательный error code.

  **Форма вызова [`SDL_iconv`](../../docs/core_catalog/bindings/text.lm2#L11432):**

  ```lm2
  text\unicode\sdl\iconv(input_cd input_inbuf input_inbytesleft input_outbuf input_outbytesleft)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [SDL_iconv.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-48) · [SDL_iconv.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-234)

  Источник: [SDL_stdinc.h:5853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5853) · [SDL_stdinc.h:5891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9511f82395c650da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_iconv](https://wiki.libsdl.org/SDL3/SDL_iconv) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\iconv_close`](../../docs/core_catalog/bindings/text.lm2#L11318)

  Эта function освобождает context, используемый для преобразования набора символов.

  **Результат:** 0 в случае успеха или -1 в случае неудачи.

  **Форма вызова [`SDL_iconv_close`](../../docs/core_catalog/bindings/text.lm2#L11318):**

  ```lm2
  text\unicode\sdl\iconv_close(input_cd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [SDL_iconv.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-40) · [SDL_iconv.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-779)

  Источник: [SDL_stdinc.h:5837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5837) · [SDL_stdinc.h:5851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5851)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_994f5ea02e503ed1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_iconv_close](https://wiki.libsdl.org/SDL3/SDL_iconv_close) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\iconv_open`](../../docs/core_catalog/bindings/text.lm2#L11353)

  Эта function выделяет context для указанного преобразования набора символов.

  **Результат:** handle, который должен быть освобожден с помощью SDL_iconv_close или SDL_ICONV_ERROR в случае сбоя.

  **Форма вызова [`SDL_iconv_open`](../../docs/core_catalog/bindings/text.lm2#L11353):**

  ```lm2
  text\unicode\sdl\iconv_open(input_tocode input_fromcode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [SDL_iconv.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-35) · [SDL_iconv.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-195)

  Источник: [SDL_stdinc.h:5817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5817) · [SDL_stdinc.h:5834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5834)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af0ca4df868b57ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_iconv_open](https://wiki.libsdl.org/SDL3/SDL_iconv_open) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\iconv_string`](../../docs/core_catalog/bindings/text.lm2#L11464)

  Вспомогательная function для преобразования кодировки string за один вызов.

  **Результат:** новая string, преобразованная в новую кодировку, или NULL в случае ошибки.

  **Форма вызова [`SDL_iconv_string`](../../docs/core_catalog/bindings/text.lm2#L11464):**

  ```lm2
  text\unicode\sdl\iconv_string(input_tocode input_fromcode input_inbuf input_inbytesleft)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_iconv.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-790)

  Источник: [SDL_stdinc.h:5901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5901) · [SDL_stdinc.h:5928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L5928)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c30d16424e8c326c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_iconv_string](https://wiki.libsdl.org/SDL3/SDL_iconv_string) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\xlate_conv_buffer`](../../docs/core_catalog/bindings/text.lm2#L9709)

  Преобразование buffer текста из одной кодовой страницы в другую.

  **Форма вызова [`apr_xlate_conv_buffer`](../../docs/core_catalog/bindings/text.lm2#L9709):**

  ```lm2
  text\unicode\apr_util\xlate_conv_buffer(input_convset input_inbuf input_inbytes_left input_outbuf input_outbytes_left)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [xlate.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-283) · [xlate.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-446)

  Источник: [apr_xlate.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L95) · [apr_xlate.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_da7b3914d672e787).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\unicode\xlate_conv_byte`](../../docs/core_catalog/bindings/text.lm2#L9735)

  Преобразование однобайтового символа из одной кодировки в другую.

  **Форма вызова [`apr_xlate_conv_byte`](../../docs/core_catalog/bindings/text.lm2#L9735):**

  ```lm2
  text\unicode\apr_util\xlate_conv_byte(input_convset input_inchar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [xlate.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-409) · [xlate.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-440)

  Источник: [apr_xlate.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L138) · [apr_xlate.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6b72ba506e5089df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Обход UTF-8 и длины

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `src`, `dst` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `lang`, `brks`, `maxlen` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |
| `pstr`, `wstr`, `pslen`, `start`, `dst_bytes`, `bytes`, `str_len`, `max_len` | Текущий адрес/остаток строки, начальная позиция или ёмкость назначения. Имена с bytes явно считают байты; wstr задаёт широкую строку. |

- [`text\unicode\StepBackUTF8`](../../docs/core_catalog/bindings/text.lm2#L11478)

  Декодируйте string UTF-8  в обратном порядке, по одному коду Unicode за раз.

  **Результат:** предыдущий код Unicode в string.

  **Форма вызова [`SDL_StepBackUTF8`](../../docs/core_catalog/bindings/text.lm2#L11478):**

  ```lm2
  text\unicode\sdl\StepBackUTF8(input_start input_pstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-270)

  Источник: [SDL_stdinc.h:4032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4032) · [SDL_stdinc.h:4061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8dce1d7a320a0bbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StepBackUTF8](https://wiki.libsdl.org/SDL3/SDL_StepBackUTF8) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\StepUTF8`](../../docs/core_catalog/bindings/text.lm2#L11492)

  Декодируйте string UTF-8 , по одному коду Unicode за раз.

  **Результат:** первый код Unicode в string.

  **Форма вызова [`SDL_StepUTF8`](../../docs/core_catalog/bindings/text.lm2#L11492):**

  ```lm2
  text\unicode\sdl\StepUTF8(input_pstr input_pslen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-259)

  Источник: [SDL_stdinc.h:3987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3987) · [SDL_stdinc.h:4030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6c7268f3de5929d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_StepUTF8](https://wiki.libsdl.org/SDL3/SDL_StepUTF8) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\utf8strlcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f71fbcd8b02164bf)

  Скопируйте string UTF-8 .

  **Результат:** количество записанных byte, исключая нулевой терминатор.

  **Форма вызова `SDL_utf8strlcpy`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  **Реализация C:** [SDL_string.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-941)

  Источник: [SDL_stdinc.h:3092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3092) · [SDL_stdinc.h:3118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3118)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f71fbcd8b02164bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_utf8strlcpy](https://wiki.libsdl.org/SDL3/SDL_utf8strlcpy) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\utf8strlen`](../../docs/core_catalog/bindings/text.lm2#L11340)

  Подсчитайте количество кодовых точек в string UTF-8 .

  **Результат:** Длина (в кодовых точках, исключая нулевой терминатор) `src`.

  **Форма вызова [`SDL_utf8strlen`](../../docs/core_catalog/bindings/text.lm2#L11340):**

  ```lm2
  text\unicode\sdl\utf8strlen(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-976)

  Источник: [SDL_stdinc.h:3393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3393) · [SDL_stdinc.h:3419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3419)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f6833a187aa35088).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_utf8strlen](https://wiki.libsdl.org/SDL3/SDL_utf8strlen) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\utf8strnlen`](../../docs/core_catalog/bindings/text.lm2#L11506)

  Подсчитайте количество кодовых точек в string UTF-8  до n byte.

  **Результат:** Длина (в кодовых точках, исключая нулевой терминатор) `src`, но не более `maxlen`.

  **Форма вызова [`SDL_utf8strnlen`](../../docs/core_catalog/bindings/text.lm2#L11506):**

  ```lm2
  text\unicode\sdl\utf8strnlen(input_str input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-985)

  Источник: [SDL_stdinc.h:3421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3421) · [SDL_stdinc.h:3452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3452)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04c99759c8a1ec7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_utf8strnlen](https://wiki.libsdl.org/SDL3/SDL_utf8strnlen) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcslen`](../../docs/core_catalog/bindings/text.lm2#L11412)

  Это работает точно так же, как wcslen(), но не требует доступа к среде выполнения C.

  **Результат:** длина (в значениях wchar_t, исключая нулевой терминатор) `wstr`.

  **Форма вызова [`SDL_wcslen`](../../docs/core_catalog/bindings/text.lm2#L11412):**

  ```lm2
  text\unicode\sdl\wcslen(input_wstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-750)

  Источник: [SDL_stdinc.h:2693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2693) · [SDL_stdinc.h:2718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2718)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f96eeef53aa2484b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcslen](https://wiki.libsdl.org/SDL3/SDL_wcslen) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsnlen`](../../docs/core_catalog/bindings/text.lm2#L11580)

  Это работает точно так же, как wcsnlen(), но не требует доступа к среде выполнения C.

  **Результат:** длина (широкими символами, исключая нулевой терминатор) `wstr`, но не более `maxlen`.

  **Форма вызова [`SDL_wcsnlen`](../../docs/core_catalog/bindings/text.lm2#L11580):**

  ```lm2
  text\unicode\sdl\wcsnlen(input_wstr input_maxlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-763)

  Источник: [SDL_stdinc.h:2720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2720) · [SDL_stdinc.h:2749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91eb041f35d1f136).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcsnlen](https://wiki.libsdl.org/SDL3/SDL_wcsnlen) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\utf8_codepoint_size`](../../docs/core_catalog/bindings/text.lm2#L9986)

  **Форма вызова [`gb_utf8_codepoint_size`](../../docs/core_catalog/bindings/text.lm2#L9986):**

  ```lm2
  text\unicode\gb\utf8_codepoint_size(input_str input_str_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:6958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6958)

  Источник: [gb.h:1414](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b6b84074b4d9a383).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_codepoint_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1414)

- [`text\unicode\utf8_strlen`](../../docs/core_catalog/bindings/text.lm2#L10023)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_utf8_strlen`](../../docs/core_catalog/bindings/text.lm2#L10023):**

  ```lm2
  text\unicode\gb\utf8_strlen(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:6115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6115)

  Источник: [gb.h:1396](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1396) · [gb.h:1403](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1403)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_842915c2c0b900ee).

  **По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_strlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1403)

- [`text\unicode\utf8_strnlen`](../../docs/core_catalog/bindings/text.lm2#L9975)

  **Форма вызова [`gb_utf8_strnlen`](../../docs/core_catalog/bindings/text.lm2#L9975):**

  ```lm2
  text\unicode\gb\utf8_strnlen(input_str input_max_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [gb.h:6131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6131)

  Источник: [gb.h:1404](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1404)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9ca4fb80693dddb9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: gb: gb_utf8_strnlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1404)

- [`text\unicode\set_linebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11192)

  Устанавливает информацию о разрыве строки для входной строки UTF-8 .

  **Форма вызова [`set_linebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11192):**

  ```lm2
  text\unicode\libunibreak\set_linebreaks_utf8(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [linebreak.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1545)

  Источник: [linebreak.c:1534](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1534) · [linebreak.h:66](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_ca52386c878ed1f0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_linebreaks_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L66)

- [`text\unicode\set_linebreaks_utf8_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L11165)

  Устанавливает информацию о разрыве строки для входной строки UTF-8 .

  **Результат:** Количество заполненных записей в brks. Это равно количеству кодовых точек в исходной string.

  **Форма вызова [`set_linebreaks_utf8_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L11165):**

  ```lm2
  text\unicode\libunibreak\set_linebreaks_utf8_per_code_point(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [linebreak.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1568)

  Источник: [linebreak.c:1555](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1555) · [linebreak.h:72](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_db82fc500e67e2c2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_linebreaks_utf8_per_code_point](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L72)

- [`text\unicode\set_wordbreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11202)

  Устанавливает информацию о разбиении на слова для входной string UTF-8 .

  **Форма вызова [`set_wordbreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L11202):**

  ```lm2
  text\unicode\libunibreak\set_wordbreaks_utf8(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wordbreak.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-477)

  Источник: [wordbreak.c:467](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L467) · [wordbreak.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_970608ec0995ecb6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_wordbreaks_utf8](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L65)

### Потоковые буферы и векторы

| Аргументы | Назначение и использование |
| --- | --- |
| `buffer`, `stream`, `vector`, `len`, `data`, `offset`, `length`, `ptr` | Потоковый буфер/вектор и добавляемые данные с длиной. Item_size задаёт размер элемента, chunk_size — рост хранения; enc/csdetect настраивает определение кодировки. |

- [`text\unicode\parserutils_buffer_append`](../../docs/core_catalog/bindings/text.lm2#L10342)

  Добавить данные в buffer memory

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_buffer_append`](../../docs/core_catalog/bindings/text.lm2#L10342):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_append(input_buffer input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [buffer.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-120)

  Источник: [buffer.c:112](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L112) · [buffer.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_d21de8e81c08d6f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_buffer_append](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L31)

- [`text\unicode\parserutils_buffer_appendv`](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_1e156a884096905a)

  **Форма вызова `parserutils_buffer_appendv`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [buffer.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-144)

  Источник: [buffer.h:33](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L33) · [buffer.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libparserutils/src/utils/buffer.c#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_1e156a884096905a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_buffer_appendv](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L33)

- [`text\unicode\parserutils_buffer_create`](../../docs/core_catalog/bindings/text.lm2#L10870)

  Создать buffer memory

  **Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неправильных parameter, PARSERUTILS_NOMEM при нехватке memory.

  **Форма вызова [`parserutils_buffer_create`](../../docs/core_catalog/bindings/text.lm2#L10870):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_create(input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [buffer.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-23)

  Источник: [buffer.c:15](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L15) · [buffer.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_a69a57eb940bae13).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_buffer_create](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L28)

- [`text\unicode\parserutils_buffer_destroy`](../../docs/core_catalog/bindings/text.lm2#L10766)

  Уничтожить buffer memory

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_buffer_destroy`](../../docs/core_catalog/bindings/text.lm2#L10766):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_destroy(input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [buffer.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-55)

  Источник: [buffer.c:49](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L49) · [buffer.h:29](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_b619cbe29f2671f5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_buffer_destroy](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L29)

- [`text\unicode\parserutils_buffer_discard`](../../docs/core_catalog/bindings/text.lm2#L10376)

  Отбросить раздел buffer memory

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_buffer_discard`](../../docs/core_catalog/bindings/text.lm2#L10376):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_discard(input_buffer input_offset input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [buffer.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-208)

  Источник: [buffer.c:200](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L200) · [buffer.h:37](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_10d0a5d1797e2861).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_buffer_discard](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L37)

- [`text\unicode\parserutils_buffer_grow`](../../docs/core_catalog/bindings/text.lm2#L10773)

  Расширить объем пространства, выделенного для buffer memory.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_buffer_grow`](../../docs/core_catalog/bindings/text.lm2#L10773):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_grow(input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [buffer.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-235)

  Источник: [buffer.c:229](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L229) · [buffer.h:40](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_cb8a4a9f70641602).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_buffer_grow](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L40)

- [`text\unicode\parserutils_buffer_insert`](../../docs/core_catalog/bindings/text.lm2#L10360)

  Вставка данных в buffer memory

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_buffer_insert`](../../docs/core_catalog/bindings/text.lm2#L10360):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_insert(input_buffer input_offset input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [buffer.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-175)

  Источник: [buffer.c:166](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/buffer.c#L166) · [buffer.h:35](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_acf24a41f17c67d9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_buffer_insert](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L35)

- [`text\unicode\parserutils_buffer_randomise`](../../docs/core_catalog/bindings/text.lm2#L10778)

  **Форма вызова [`parserutils_buffer_randomise`](../../docs/core_catalog/bindings/text.lm2#L10778):**

  ```lm2
  text\unicode\libparserutils\parserutils_buffer_randomise(input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [buffer.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-249)

  Источник: [buffer.h:42](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_93d408d1105e17fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_buffer_randomise](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/buffer.h#L42)

- [`text\unicode\parserutils_inputstream_advance`](../../docs/core_catalog/bindings/text.lm2#L10494)

  Переместить текущую позицию stream

  **Форма вызова [`parserutils_inputstream_advance`](../../docs/core_catalog/bindings/text.lm2#L10494):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_advance(input_stream input_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [inputstream.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-151)

  Источник: [inputstream.h:145](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L145) · [inputstream.h:151](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_2c34957c0bb6eecd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_inputstream_advance](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L151)

- [`text\unicode\parserutils_inputstream_append`](../../docs/core_catalog/bindings/text.lm2#L10459)

  Добавить данные во input stream

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_inputstream_append`](../../docs/core_catalog/bindings/text.lm2#L10459):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_append(input_stream input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [inputstream.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-169)

  Источник: [inputstream.c:161](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L161) · [inputstream.h:56](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_7942889af8a252d3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_inputstream_append](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L57)

- [`text\unicode\parserutils_inputstream_create`](../../docs/core_catalog/bindings/text.lm2#L10150)

  Создать input stream

  **Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory, PARSERUTILS_BADENCODING при неподдерживаемой кодировке

  Значение 0 определяется как источник кодирования с самым низким приоритетом (т. е. резервная кодировка по умолчанию). Помимо этого, никакая дальнейшая интерпретация источника кодирования не производится.

  **Форма вызова [`parserutils_inputstream_create`](../../docs/core_catalog/bindings/text.lm2#L10150):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_create(input_enc input_encsrc input_csdetect input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [inputstream.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-59)

  Источник: [inputstream.c:43](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L43) · [inputstream.h:48](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_4df13508fa7c1813).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_inputstream_create](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L49)

- [`text\unicode\parserutils_inputstream_destroy`](../../docs/core_catalog/bindings/text.lm2#L10809)

  Уничтожить input stream

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_inputstream_destroy`](../../docs/core_catalog/bindings/text.lm2#L10809):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_destroy(input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [inputstream.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-144)

  Источник: [inputstream.c:138](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L138) · [inputstream.h:52](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_9cf443765e870cef).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_inputstream_destroy](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L53)

- [`text\unicode\parserutils_inputstream_insert`](../../docs/core_catalog/bindings/text.lm2#L10468)

  Вставить данные в stream в текущем местоположении

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_inputstream_insert`](../../docs/core_catalog/bindings/text.lm2#L10468):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_insert(input_stream input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [inputstream.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-195)

  Источник: [inputstream.c:187](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L187) · [inputstream.h:60](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_935aadb691a208c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_inputstream_insert](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L61)

- [`text\unicode\parserutils_inputstream_peek`](../../docs/core_catalog/bindings/text.lm2#L10517)

  Посмотрите на символ в stream, который начинается со offset byte от курсора.

  **Результат:** PARSERUTILS_OK — при успехе,
  _NEEDDATA — при достижении конца доступных входных данных,
  _EOF — при достижении конца всех входных данных,
  _BADENCODING — если входные данные невозможно декодировать,
  _NOMEM — при нехватке memory,
  _BADPARM — при неверных parameter.

  После того как курсор stream пройдёт символ, на который указывает результат этого вызова (то есть parserutils_inputstream_advance передвинет курсор за этот символ), действительность данных по возвращённому pointer больше не гарантируется. Поэтому разыменовывать pointer после того, как курсор прошёл соответствующие данные, — ошибка.

  **Форма вызова [`parserutils_inputstream_peek`](../../docs/core_catalog/bindings/text.lm2#L10517):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_peek(input_stream input_offset input_ptr input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [inputstream.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-91)

  Источник: [inputstream.h:70](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L70) · [inputstream.h:91](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_4a25dca357aa3913).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_inputstream_peek](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L91)

- [`text\unicode\parserutils_inputstream_peek_slow`](../../docs/core_catalog/bindings/text.lm2#L10532)

  Медленная форма css_inputstream_peek.

  **Результат:** PARSERUTILS_OK — при успехе,
  _NEEDDATA — при достижении конца доступных входных данных,
  _EOF — при достижении конца всех входных данных,
  _BADENCODING — если входные данные невозможно декодировать,
  _NOMEM — при нехватке memory,
  _BADPARM — при неверных parameter.

  После того как курсор stream пройдёт символ, на который указывает результат этого вызова (то есть parserutils_inputstream_advance передвинет курсор за этот символ), действительность данных по возвращённому pointer больше не гарантируется. Поэтому разыменовывать pointer после того, как курсор прошёл соответствующие данные, — ошибка.

  **Форма вызова [`parserutils_inputstream_peek_slow`](../../docs/core_catalog/bindings/text.lm2#L10532):**

  ```lm2
  text\unicode\libparserutils\parserutils_inputstream_peek_slow(input_stream input_offset input_ptr input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [inputstream.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-232)

  Источник: [inputstream.c:211](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/input/inputstream.c#L211) · [inputstream.h:65](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_b79a2aa160f8aa4c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_inputstream_peek_slow](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/input/inputstream.h#L66)

- [`text\unicode\parserutils_vector_append`](../../docs/core_catalog/bindings/text.lm2#L10574)

  Добавить элемент в вектор

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_vector_append`](../../docs/core_catalog/bindings/text.lm2#L10574):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_append(input_vector input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vector.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-87)

  Источник: [vector.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L80) · [vector.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_711ead8bf76592cd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_vector_append](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L28)

- [`text\unicode\parserutils_vector_clear`](../../docs/core_catalog/bindings/text.lm2#L10844)

  Очистить вектор

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_vector_clear`](../../docs/core_catalog/bindings/text.lm2#L10844):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_clear(input_vector)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vector.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-136)

  Источник: [vector.c:130](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L130) · [vector.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_184c390952db5836).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_vector_clear](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L30)

- [`text\unicode\parserutils_vector_create`](../../docs/core_catalog/bindings/text.lm2#L10620)

  Создать вектор

  **Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory

  **Форма вызова [`parserutils_vector_create`](../../docs/core_catalog/bindings/text.lm2#L10620):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_create(input_item_size input_chunk_size input_vector)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vector.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-35)

  Источник: [vector.c:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L25) · [vector.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_08a182e582fef122).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_vector_create](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L24)

- [`text\unicode\parserutils_vector_destroy`](../../docs/core_catalog/bindings/text.lm2#L10851)

  Уничтожить instance вектора

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_vector_destroy`](../../docs/core_catalog/bindings/text.lm2#L10851):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_destroy(input_vector)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vector.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-69)

  Источник: [vector.c:63](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L63) · [vector.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_74e0c63baae83f74).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_vector_destroy](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L26)

- [`text\unicode\parserutils_vector_get_length`](../../docs/core_catalog/bindings/text.lm2#L10588)

  Получите длину (в элементах) вектора.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_vector_get_length`](../../docs/core_catalog/bindings/text.lm2#L10588):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_get_length(input_vector input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vector.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-175)

  Источник: [vector.c:168](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L168) · [vector.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_8c0aae38811a975b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_vector_get_length](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L32)

- [`text\unicode\parserutils_vector_peek`](../../docs/core_catalog/bindings/text.lm2#L10312)

  Просмотр элемента в векторе

  **Результат:** pointer на элемент или NULL, если его больше нет.

  **Форма вызова [`parserutils_vector_peek`](../../docs/core_catalog/bindings/text.lm2#L10312):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_peek(input_vector input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vector.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-223)

  Источник: [vector.c:216](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L216) · [vector.h:36](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_ab370ec5422c0da5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_vector_peek](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L36)

- [`text\unicode\parserutils_vector_remove_last`](../../docs/core_catalog/bindings/text.lm2#L10858)

  Удалить последний элемент из вектора

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_vector_remove_last`](../../docs/core_catalog/bindings/text.lm2#L10858):**

  ```lm2
  text\unicode\libparserutils\parserutils_vector_remove_last(input_vector)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [vector.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-155)

  Источник: [vector.c:149](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/vector.c#L149) · [vector.h:31](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_185e653fa767d1be).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils: parserutils_vector_remove_last](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/vector.h#L31)

### Широкие строки и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `codepoint`, `s`, `str`, `src`, `dst` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `lang`, `codepoint`, `brks`, `maxlen`, `count` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |
| `stack`, `maxlen`, `item`, `str1`, `str2`, `haystack`, `needle`, `wstr` | Стек элементов, широкие строки для сравнения/поиска или параметры численного разбора. Endp получает конец числа, topage/frompage выбирают кодовые страницы. |

- [`text\unicode\wcscmp`](../../docs/core_catalog/bindings/text.lm2#L11390)

  Сравните две широкие string с нулевым завершением.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_wcscmp`](../../docs/core_catalog/bindings/text.lm2#L11390):**

  ```lm2
  text\unicode\sdl\wcscmp(input_str1 input_str2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-840)

  Источник: [SDL_stdinc.h:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2870) · [SDL_stdinc.h:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2887)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f4a78867c528b5a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcscmp](https://wiki.libsdl.org/SDL3/SDL_wcscmp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsdup`](../../docs/core_catalog/bindings/text.lm2#L11401)

  Выделить копию широкой string.

  **Результат:** pointer на вновь выделенную широкую string.

  **Форма вызова [`SDL_wcsdup`](../../docs/core_catalog/bindings/text.lm2#L11401):**

  ```lm2
  text\unicode\sdl\wcsdup(input_wstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-805)

  Источник: [SDL_stdinc.h:2807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2807) · [SDL_stdinc.h:2823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2823)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00adf299d92645d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcsdup](https://wiki.libsdl.org/SDL3/SDL_wcsdup) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcslcat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b6bdd411022220bd)

  Объединение широких string.

  **Результат:** длина (в широких символах, без null terminator-терминатора) string в `dst` плюс длина `src`.

  **Форма вызова `SDL_wcslcat`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  **Реализация C:** [SDL_string.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-791)

  Источник: [SDL_stdinc.h:2778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2778) · [SDL_stdinc.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b6bdd411022220bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcslcat](https://wiki.libsdl.org/SDL3/SDL_wcslcat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcslcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a93a0f7c9fda842)

  Скопируйте широкую string.

  **Результат:** длина (широкими символами, исключая нулевой терминатор) `src`.

  **Форма вызова `SDL_wcslcpy`:** Типы исходного объявления определены; тело нативного адаптера и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  **Реализация C:** [SDL_string.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-776)

  Источник: [SDL_stdinc.h:2751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2751) · [SDL_stdinc.h:2776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2776)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a93a0f7c9fda842).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcslcpy](https://wiki.libsdl.org/SDL3/SDL_wcslcpy) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsncmp`](../../docs/core_catalog/bindings/text.lm2#L11548)

  Сравните две широкие string до числа значений wchar_t.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_wcsncmp`](../../docs/core_catalog/bindings/text.lm2#L11548):**

  ```lm2
  text\unicode\sdl\wcsncmp(input_str1 input_str2 input_maxlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-856)

  Источник: [SDL_stdinc.h:2889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2889) · [SDL_stdinc.h:2918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2918)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_147056fcd3402bff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcsncmp](https://wiki.libsdl.org/SDL3/SDL_wcsncmp) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsnstr`](../../docs/core_catalog/bindings/text.lm2#L11522)

  Найдите в широкой string, содержащей до n символов, первый instance определенной подстроки.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_wcsnstr`](../../docs/core_catalog/bindings/text.lm2#L11522):**

  ```lm2
  text\unicode\sdl\wcsnstr(input_haystack input_needle input_maxlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-815)

  Источник: [SDL_stdinc.h:2845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2845) · [SDL_stdinc.h:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2868)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97897331e4104cd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcsnstr](https://wiki.libsdl.org/SDL3/SDL_wcsnstr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcsstr`](../../docs/core_catalog/bindings/text.lm2#L11367)

  Найдите в широкой string первый instance определенной подстроки.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_wcsstr`](../../docs/core_catalog/bindings/text.lm2#L11367):**

  ```lm2
  text\unicode\sdl\wcsstr(input_haystack input_needle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-831)

  Источник: [SDL_stdinc.h:2825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2825) · [SDL_stdinc.h:2843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef21f7e5b5e7854a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcsstr](https://wiki.libsdl.org/SDL3/SDL_wcsstr) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\wcstol`](../../docs/core_catalog/bindings/text.lm2#L11566)

  Разберите `long` по широкой string.

  **Результат:** проанализированный `long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_wcstol`](../../docs/core_catalog/bindings/text.lm2#L11566):**

  ```lm2
  text\unicode\sdl\wcstol(input_str input_endp input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SDL_string.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-912)

  Источник: [SDL_stdinc.h:2992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2992) · [SDL_stdinc.h:3017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L3017)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbfe64c20694616d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_wcstol](https://wiki.libsdl.org/SDL3/SDL_wcstol) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`text\unicode\xlate_close`](../../docs/core_catalog/bindings/text.lm2#L9763)

  Закройте handle перевода кодовой страницы.

  **Форма вызова [`apr_xlate_close`](../../docs/core_catalog/bindings/text.lm2#L9763):**

  ```lm2
  text\unicode\apr_util\xlate_close(input_convset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [xlate.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-420) · [xlate.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-455)

  Источник: [apr_xlate.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L149) · [apr_xlate.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9754210f03d3130e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\unicode\xlate_open`](../../docs/core_catalog/bindings/text.lm2#L9752)

  Настройте преобразование текста из одной кодировки в другую.

  **Форма вызова [`apr_xlate_open`](../../docs/core_catalog/bindings/text.lm2#L9752):**

  ```lm2
  text\unicode\apr_util\xlate_open(input_convset input_topage input_frompage input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [xlate.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-198) · [xlate.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-427)

  Источник: [apr_xlate.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L41) · [apr_xlate.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3adafe90012d66e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\unicode\xlate_sb_get`](../../docs/core_catalog/bindings/text.lm2#L9722)

  Узнайте, является ли указанное преобразование однобайтовым.

  **Форма вызова [`apr_xlate_sb_get`](../../docs/core_catalog/bindings/text.lm2#L9722):**

  ```lm2
  text\unicode\apr_util\xlate_sb_get(input_convset input_onoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [xlate.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-277) · [xlate.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-435)

  Источник: [apr_xlate.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L84) · [apr_xlate.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_26558b64b2b7c8b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`text\unicode\init_linebreak`](../../docs/core_catalog/bindings/text.lm2#L11251)

  Ничего не делает. Это сохранено для двоичной совместимости.

  **Форма вызова [`init_linebreak`](../../docs/core_catalog/bindings/text.lm2#L11251):**

  ```lm2
  text\unicode\libunibreak\init_linebreak()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [linebreak.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-548)

  Источник: [linebreak.c:545](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L545) · [linebreak.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_d24606064a58768e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: init_linebreak](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L65)

- [`text\unicode\init_wordbreak`](../../docs/core_catalog/bindings/text.lm2#L11257)

  Инициализирует внутренние компоненты wordbreak. В настоящее время он ничего не делает, но может это сделать в будущем.

  **Форма вызова [`init_wordbreak`](../../docs/core_catalog/bindings/text.lm2#L11257):**

  ```lm2
  text\unicode\libunibreak\init_wordbreak()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [wordbreak.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-63)

  Источник: [wordbreak.c:59](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L59) · [wordbreak.h:64](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_4de5968266451706).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: init_wordbreak](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L64)

- [`text\unicode\is_line_breakable`](../../docs/core_catalog/bindings/text.lm2#L11236)

  Сообщает, может ли произойти разрыв строки между двумя символами Юникода. Это function-оболочка, предоставляющая простой интерфейс. Вообще говоря, вместо этого лучше использовать #set_linebreaks_utf32, поскольку сложные случаи совмещения знаков, пробелов и т. д. не могут быть корректно обработаны.

  **Результат:** один из #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK,
  #LINEBREAK_NOBREAK или #LINEBREAK_INSIDEACHAR

  **Форма вызова [`is_line_breakable`](../../docs/core_catalog/bindings/text.lm2#L11236):**

  ```lm2
  text\unicode\libunibreak\is_line_breakable(input_char1 input_char2 input_lang)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [linebreak.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1656)

  Источник: [linebreak.c:1643](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1643) · [linebreak.h:76](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_2478e5bc67112c89).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: is_line_breakable](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L76)

- [`text\unicode\lmx_ea_iswalnum`](../../docs/core_catalog/bindings/text.lm2#L9840)

  **Форма вызова [`lmx_ea_iswalnum`](../../docs/core_catalog/bindings/text.lm2#L9840):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswalnum(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswalnum.c:3 (iswalnum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalnum.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6eeefe0602ba068d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswblank`](../../docs/core_catalog/bindings/text.lm2#L9850)

  **Форма вызова [`lmx_ea_iswblank`](../../docs/core_catalog/bindings/text.lm2#L9850):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswblank(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswblank.c:4 (iswblank)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswblank.c&lang=ru#line-4)

  Источник: [lmx_ea_libc.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6962c9adda983a8a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswcntrl`](../../docs/core_catalog/bindings/text.lm2#L9855)

  **Форма вызова [`lmx_ea_iswcntrl`](../../docs/core_catalog/bindings/text.lm2#L9855):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswcntrl(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswcntrl.c:3 (iswcntrl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswcntrl.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4c4d278fdc6084fe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswgraph`](../../docs/core_catalog/bindings/text.lm2#L9865)

  **Форма вызова [`lmx_ea_iswgraph`](../../docs/core_catalog/bindings/text.lm2#L9865):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswgraph(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswgraph.c:3 (iswgraph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswgraph.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_2807173db2507c60).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswprint`](../../docs/core_catalog/bindings/text.lm2#L9875)

  **Форма вызова [`lmx_ea_iswprint`](../../docs/core_catalog/bindings/text.lm2#L9875):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswprint(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswprint.c:10 (iswprint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswprint.c&lang=ru#line-10)

  Источник: [lmx_ea_libc.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_1829053fbb0edc07).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\lmx_ea_iswpunct`](../../docs/core_catalog/bindings/text.lm2#L9880)

  **Форма вызова [`lmx_ea_iswpunct`](../../docs/core_catalog/bindings/text.lm2#L9880):**

  ```lm2
  text\unicode\ea_libc\lmx_ea_iswpunct(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [iswpunct.c:7 (iswpunct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswpunct.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_324696f2076e537b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

- [`text\unicode\parserutils_error_from_string`](../../docs/core_catalog/bindings/text.lm2#L10129)

  Преобразование string в значение ошибки parserutils

  **Результат:** error code или PARSERUTILS_OK, если неизвестен.

  **Форма вызова [`parserutils_error_from_string`](../../docs/core_catalog/bindings/text.lm2#L10129):**

  ```lm2
  text\unicode\libparserutils\parserutils_error_from_string(input_str input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [errors.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-59)

  Источник: [errors.c:52](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/errors.c#L52) · [errors.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_99e3cf4a3252993f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_error_to_string`](../../docs/core_catalog/bindings/text.lm2#L10724)

  Преобразование значения ошибки parserutils в string

  **Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

  **Форма вызова [`parserutils_error_to_string`](../../docs/core_catalog/bindings/text.lm2#L10724):**

  ```lm2
  text\unicode\libparserutils\parserutils_error_to_string(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

  Источник: [errors.c:12](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/errors.c#L12) · [errors.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/errors.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_63e55d793af8587b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_stack_create`](../../docs/core_catalog/bindings/text.lm2#L10604)

  Создать stack

  **Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неправильных parameter PARSERUTILS_NOMEM при нехватке memory

  **Форма вызова [`parserutils_stack_create`](../../docs/core_catalog/bindings/text.lm2#L10604):**

  ```lm2
  text\unicode\libparserutils\parserutils_stack_create(input_item_size input_chunk_size input_stack)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stack.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-35)

  Источник: [stack.c:25](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L25) · [stack.h:24](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_9ff3080f9aa1aa5d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_stack_destroy`](../../docs/core_catalog/bindings/text.lm2#L10821)

  Уничтожить instance stack

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_stack_destroy`](../../docs/core_catalog/bindings/text.lm2#L10821):**

  ```lm2
  text\unicode\libparserutils\parserutils_stack_destroy(input_stack)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stack.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-69)

  Источник: [stack.c:63](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L63) · [stack.h:26](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_ef8677069caf987b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_stack_get_current`](../../docs/core_catalog/bindings/text.lm2#L10832)

  Получить pointer на текущий элемент в stack

  **Результат:** pointer на элемент в stack или NULL, если его нет.

  **Форма вызова [`parserutils_stack_get_current`](../../docs/core_catalog/bindings/text.lm2#L10832):**

  ```lm2
  text\unicode\libparserutils\parserutils_stack_get_current(input_stack)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stack.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-151)

  Источник: [stack.c:145](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L145) · [stack.h:32](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_911edf4d67cb15ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_stack_pop`](../../docs/core_catalog/bindings/text.lm2#L10560)

  Вытащить элемент из stack

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_stack_pop`](../../docs/core_catalog/bindings/text.lm2#L10560):**

  ```lm2
  text\unicode\libparserutils\parserutils_stack_pop(input_stack input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stack.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-126)

  Источник: [stack.c:119](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L119) · [stack.h:30](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_62acb99751c38669).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\parserutils_stack_push`](../../docs/core_catalog/bindings/text.lm2#L10546)

  Поместите элемент в stack

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_stack_push`](../../docs/core_catalog/bindings/text.lm2#L10546):**

  ```lm2
  text\unicode\libparserutils\parserutils_stack_push(input_stack input_item)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stack.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-87)

  Источник: [stack.c:80](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/src/utils/stack.c#L80) · [stack.h:28](https://github.com/netsurf-browser/libparserutils/blob/c9971265064b194505c6cd398dbdef8788725de7/include/parserutils/utils/stack.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_8ab6e302a470f631).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

- [`text\unicode\set_linebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11098)

  Устанавливает информацию о разрыве строки для входной строки UTF-16 .

  **Форма вызова [`set_linebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11098):**

  ```lm2
  text\unicode\libunibreak\set_linebreaks_utf16(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [linebreak.c:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1589)

  Источник: [linebreak.c:1578](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1578) · [linebreak.h:68](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_f06785d5966c5853).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_linebreaks_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L68)

- [`text\unicode\set_linebreaks_utf16_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L11071)

  Устанавливает информацию о разрыве строки для входной строки UTF-16 .

  **Результат:** Количество заполненных записей в brks. Это равно количеству кодовых точек в исходной string.

  **Форма вызова [`set_linebreaks_utf16_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L11071):**

  ```lm2
  text\unicode\libunibreak\set_linebreaks_utf16_per_code_point(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [linebreak.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1612)

  Источник: [linebreak.c:1599](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1599) · [linebreak.h:74](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_f8eac6bcfe9283d7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_linebreaks_utf16_per_code_point](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L74)

- [`text\unicode\set_linebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11136)

  Устанавливает информацию о разрыве строки для входной строки UTF-32 .

  **Форма вызова [`set_linebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11136):**

  ```lm2
  text\unicode\libunibreak\set_linebreaks_utf32(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [linebreak.c:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1633)

  Источник: [linebreak.c:1622](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.c#L1622) · [linebreak.h:70](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_064a12979df5095d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_linebreaks_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/linebreak.h#L70)

- [`text\unicode\set_wordbreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11108)

  Устанавливает информацию о разбиении на слова для входной string UTF-16 .

  **Форма вызова [`set_wordbreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L11108):**

  ```lm2
  text\unicode\libunibreak\set_wordbreaks_utf16(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wordbreak.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-497)

  Источник: [wordbreak.c:487](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L487) · [wordbreak.h:67](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_cb2d23e092c29375).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_wordbreaks_utf16](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L67)

- [`text\unicode\set_wordbreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11146)

  Устанавливает информацию о разбиении на слова для входной string UTF-32 .

  **Форма вызова [`set_wordbreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L11146):**

  ```lm2
  text\unicode\libunibreak\set_wordbreaks_utf32(input_s input_len input_lang input_brks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [wordbreak.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-517)

  Источник: [wordbreak.c:507](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.c#L507) · [wordbreak.h:69](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_7f28fbd1caf64b93).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: set_wordbreaks_utf32](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/wordbreak.h#L69)

- [`text\unicode\ub_bsearch`](../../docs/core_catalog/bindings/text.lm2#L11218)

  **Форма вызова [`ub_bsearch`](../../docs/core_catalog/bindings/text.lm2#L11218):**

  ```lm2
  text\unicode\libunibreak\ub_bsearch(input_ch input_ptr input_count input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [unibreakdef.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-65)

  Источник: [unibreakdef.h:65](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_1e391efbb488d9ac).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Wrapping (text) (англ.)](https://en.wikipedia.org/wiki/Wrapping_%28text%29) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libunibreak: ub_bsearch](https://github.com/adah1972/libunibreak/blob/28a2756b864c343f438cd22537d49d394d4666a5/src/unibreakdef.h#L65)

<a id="example-capi_2478e5bc67112c89"></a>
#### Шаблон вызова: `text\unicode\is_line_breakable`

Проверка запрета переноса между обычными латинскими буквами a и b.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        text\unicode\libunibreak\utf32_t: char1
        text\unicode\libunibreak\utf32_t: char2
        const_char_ptr: lang
        return: int
        run:
            return: text\unicode\is_line_breakable(char1 char2 lang)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `char1` | `97` — First Unicode scalar value, U+0061. |
| `char2` | `98` — Second Unicode scalar value, U+0062. |
| `lang` | An admitted null language pointer for the default Unicode behavior. |

Условия этого примера:

- Use this pairwise helper only for the simple two-letter case. Context-sensitive sequences should use set_linebreaks_utf8/utf16/utf32 over the full text.

Проверка ожидает нативный результат: `2`.

[Пример LMX](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lm2#L57) · [Проверка LMX](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lm2#L72)

Статус исполнения проверок: `NOT_RUN`.
