# Текст Unicode

Текст Unicode — библиотеки Apache APR-util, Embedded Artistry libc, gb, LibParserUtils, libunibreak и SDL 3.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `text.unicode`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9540) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9698) | Память, строки, контейнеры, файлы и системные службы. |
| LibParserUtils | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9838) | Кодировки, потоковые преобразования и буферы для обработки текста. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9387) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L11034) | Обход UTF-8, преобразование кодировок и операции широких строк. |
| libunibreak | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L10736) | Определение Unicode-границ строк, слов и графем. |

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

- [`text.unicode\utf8_decode`](../../docs/core_catalog/bindings/text.lm2#L9759)

  **Форма вызова [`gb_utf8_decode`](../../docs/core_catalog/bindings/text.lm2#L9759):**

  ```lm2
  text.unicode\gb\utf8_decode(input_str input_str_len input_codepoint)
  ```

  **Реализация в заголовке:** [gb.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6894) · [LMX adapter: text.lm2:9750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9750)

  Источник: [gb.h:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1413) · [LMX adapter: text.lm2:9750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9750)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9b8bf49592e22b60).

  <a id="reading-method-capi_9b8bf49592e22b60"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\utf8_encode_rune`](../../docs/core_catalog/bindings/text.lm2#L9771)

  **Форма вызова [`gb_utf8_encode_rune`](../../docs/core_catalog/bindings/text.lm2#L9771):**

  ```lm2
  text.unicode\gb\utf8_encode_rune(input_buf input_r)
  ```

  **Реализация в заголовке:** [gb.h:6967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6967) · [LMX adapter: text.lm2:9764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9764)

  Источник: [gb.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1415) · [LMX adapter: text.lm2:9764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9764)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8527b4eb59ec7881).

  <a id="reading-method-capi_8527b4eb59ec7881"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\utf8_to_ucs2`](../../docs/core_catalog/bindings/text.lm2#L9722)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_utf8_to_ucs2`](../../docs/core_catalog/bindings/text.lm2#L9722):**

  ```lm2
  text.unicode\gb\utf8_to_ucs2(input_buffer input_len input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Windows UTF-8 Обработка

  </details>

  **Реализация в заголовке:** [gb.h:6746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6746) · [LMX adapter: text.lm2:9712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9712)

  Источник: [gb.h:6739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6739) · [LMX adapter: text.lm2:9712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9712) · [gb.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1407) · [LMX adapter: text.lm2:9712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9712)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_06ef0a0dbb1f479c).

  <a id="reading-method-capi_06ef0a0dbb1f479c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\utf8_to_ucs2_buf`](../../docs/core_catalog/bindings/text.lm2#L9791)

  **Форма вызова [`gb_utf8_to_ucs2_buf`](../../docs/core_catalog/bindings/text.lm2#L9791):**

  ```lm2
  text.unicode\gb\utf8_to_ucs2_buf(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6849) · [LMX adapter: text.lm2:9786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9786)

  Источник: [gb.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1409) · [LMX adapter: text.lm2:9786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9786)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e69b748cc1d51c04).

  <a id="reading-method-capi_e69b748cc1d51c04"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_codec_decode`](../../docs/core_catalog/bindings/text.lm2#L10145)

  Декодируйте фрагмент данных в кодировке кодека в UCS-4.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  source, sourcelen, dest и destlen будут соответствующим образом обновлены при выходе

  Вызовите это с исходной длиной 0, чтобы очистить все buffer.

  **Форма вызова [`parserutils_charset_codec_decode`](../../docs/core_catalog/bindings/text.lm2#L10145):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_codec_decode(input_codec input_source input_sourcelen input_dest input_destlen)
  ```

  **Реализация C:** [codec.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-163)

  Источник: [codec.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-149) · [codec.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-110) · [LMX adapter: text.lm2:10129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10129)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_c049d180df59dd7c).

  <a id="reading-method-capi_c049d180df59dd7c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_codec_encode`](../../docs/core_catalog/bindings/text.lm2#L10157)

  Закодируйте фрагмент данных UCS-4  в кодировку кодека.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  source, sourcelen, dest и destlen будут соответствующим образом обновлены при выходе

  **Форма вызова [`parserutils_charset_codec_encode`](../../docs/core_catalog/bindings/text.lm2#L10157):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_codec_encode(input_codec input_source input_sourcelen input_dest input_destlen)
  ```

  **Реализация C:** [codec.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-136)

  Источник: [codec.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-124) · [codec.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-104) · [LMX adapter: text.lm2:10129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10129)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_7bd8f79ee87a27f5).

  <a id="reading-method-capi_7bd8f79ee87a27f5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf16_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L9965)

  Преобразование последовательности UTF-16  в один символ UCS-4 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L9965):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf16_to_ucs4(input_s input_len input_ucs4 input_clen)
  ```

  **Реализация C:** [utf16.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-27)

  Источник: [utf16.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-18) · [utf16.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-24) · [LMX adapter: text.lm2:9952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9952)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_f463b7e3aae915c8).

  <a id="reading-method-capi_f463b7e3aae915c8"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf8_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L9975)

  Преобразование многобайтовой последовательности UTF-8  в один символ UCS-4 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_to_ucs4`](../../docs/core_catalog/bindings/text.lm2#L9975):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf8_to_ucs4(input_s input_len input_ucs4 input_clen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Кодирование значений UCS вне плоскости UTF-16  было удалено из RFC3629. Однако эта function соответствует RFC2279.

  </details>

  **Реализация C:** [utf8.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-51)

  Источник: [utf8.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-39) · [utf8.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-24) · [LMX adapter: text.lm2:9952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9952)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_cd9cb5717e85bcd9).

  <a id="reading-method-capi_cd9cb5717e85bcd9"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

  <a id="scenario-more_data_parserutils_utf8"></a>
  **Преобразовать кодовую точку UTF-8**

  Декодируем двухбайтовую букву λ в номер кодовой точки Unicode U+03BB и запишем её обратно в UTF-8. Длина в байтах здесь отличается от числа букв.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libparserutils.lm2"

  ParserutilsUtf8:
      return: int
      run:
          input :[2]uint8_t [0xce, 0xbb]
          output :[4]uint8_t
          codepoint :uint32_t 0
          length :size_t 0
          standard.assert(text.unicode\parserutils_charset_utf8_to_ucs4(@input[0], 2, @codepoint, @length) = netsurf_extra_libparserutils.PARSERUTILS_OK())
          standard.assert(codepoint = 0x03bb && length = 2)
          cursor :@uint8_t @output[0]
          length := 4
          standard.assert(text.unicode\parserutils_charset_utf8_from_ucs4(codepoint, @cursor, @length) = netsurf_extra_libparserutils.PARSERUTILS_OK())
          standard.assert(cursor = @output[2])
          standard.assert(length = 2 && standard.memcmp(@input[0], @output[0], 2) = 0)
          standard.assert(text.unicode\parserutils_charset_utf8_to_ucs4(@input[0], 1, @codepoint, @length) = netsurf_extra_libparserutils.PARSERUTILS_NEEDDATA())
          standard.puts("UTF-8 lambda: U+03BB, 2 bytes; truncation detected")
          return: 0
  ```

  Оба направления используют два байта. Усечённая однобайтовая последовательность возвращает NEEDDATA: парсеру нужен оставшийся байт.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_parserutils_utf8.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_parserutils_utf8.lm3&lang=ru&ref=main#line-1)

- [`text.unicode\parserutils_vector_iterate`](../../docs/core_catalog/bindings/text.lm2#L10075)

  Перебрать вектор

  **Результат:** pointer на текущий элемент или NULL, если его больше нет.

  **Форма вызова [`parserutils_vector_iterate`](../../docs/core_catalog/bindings/text.lm2#L10075):**

  ```lm2
  text.unicode\libparserutils\parserutils_vector_iterate(input_vector input_ctx)
  ```

  <a id="worked-capi_0682add936719ca5"></a>
  **Пример на LMX · `parserutils_vector_iterate`**

  Сохраним адрес, возвращённый `parserutils_vector_iterate`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@ text.unicode\libparserutils\parserutils_vector_iterate(vector ctx)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Чтобы начать итерацию, значение, указанное `ctx`, должно быть равно нулю.

  </details>

  **Реализация C:** [vector.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-198)

  Источник: [vector.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-189) · [vector.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-34) · [LMX adapter: text.lm2:10066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10066)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_0682add936719ca5).

  <a id="reading-method-capi_0682add936719ca5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

<a id="purpose-normalization"></a>
## Регистр и сравнение

Сравнение без учёта регистра и изменение регистра применяются к широким символам и строкам. Предикаты iswlower и iswupper определяют регистр символа, towlower и towupper преобразуют его.

| Аргументы | Назначение и использование |
| --- | --- |
| `codepoint` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `codepoint`, `str1`, `str2`, `maxlen` | Две широкие строки с пределом сравнения либо один широкий символ для проверки/изменения регистра. |

- [`text.unicode\wcscasecmp`](../../docs/core_catalog/bindings/text.lm2#L11115)

  Сравните две широкие string с нулевым завершением, без учета регистра.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_wcscasecmp`](../../docs/core_catalog/bindings/text.lm2#L11115):**

  ```lm2
  text.unicode\sdl\wcscasecmp(input_str1 input_str2)
  ```

  <a id="worked-capi_616a127f38ad2fd3"></a>
  **Пример на LMX · `SDL_wcscasecmp`**

  Сравним две широкие строки с названиями команды, Open и OPEN, без учёта регистра.

  ```lm2
  int:
      order := text.unicode\sdl\wcscasecmp(typed command), recognized := order = 0
  ```

  Строки равны по этому правилу. Команда будет распознана.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет работать со string Unicode, используя метод "case-folding" для обработки подавляющего большинства человеческих языков с учетом регистра независимо от языкового стандарта системы. Он может иметь дело с расширением значений: например, немецкий символ Eszett может сравниваться с двумя символами ASCII 's'  и считаться совпадающим. Заметное исключение: он не обрабатывает турецкий символ 'i'; человеческий язык сложен!

  В зависимости от вашей платформы "wchar_t" может быть byte 2 и, как ожидается, будет закодирован UTF-16  (как в Windows) или byte 4 в format UTF-32 . Поскольку этот метод обрабатывает Unicode, он ожидает, что string будет правильно сформированной, а не string произвольных byte с нулевым завершением. Недопустимые символы UTF-16 ( или UTF-32)  рассматриваются как символ Юникода U+FFFD (REPLACEMENT
  CHARACTER), , то есть две string случайных bit могут оказаться совпадающими, если они преобразуются в одинаковое количество замещающих символов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-877)

  Источник: [SDL_stdinc.h:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2920) · [LMX adapter: text.lm2:11106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11106) · [SDL_stdinc.h:2948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2948) · [LMX adapter: text.lm2:11106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_616a127f38ad2fd3).

  <a id="reading-method-capi_616a127f38ad2fd3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\wcsncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11268)

  Сравните две широкие string без учета регистра до числа wchar_t.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_wcsncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11268):**

  ```lm2
  text.unicode\sdl\wcsncasecmp(input_str1 input_str2 input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет работать со string Unicode, используя метод "case-folding" для обработки подавляющего большинства человеческих языков с учетом регистра независимо от языкового стандарта системы. Он может работать с расширением значений: например, немецкий символ Eszett может сравниваться с двумя символами ASCII 's'  и считаться совпадающим. Заметное исключение: он не обрабатывает турецкий символ 'i'; человеческий язык сложен!

  В зависимости от вашей платформы "wchar_t" может быть byte 2 и, как ожидается, будет закодирован UTF-16  (как в Windows) или byte 4 в format UTF-32 . Поскольку этот метод обрабатывает Unicode, он ожидает, что string будет правильно сформированной, а не string произвольных byte с нулевым завершением. Недопустимые символы UTF-16 ( или UTF-32)  обрабатываются как символ Юникода U+FFFD (REPLACEMENT
  CHARACTER), , то есть две string случайных bit могут оказаться совпадающими, если они преобразуются в одинаковое количество замещающих символов.

  Обратите внимание: хотя эта function может работать с символами переменного размера, `maxlen` задает ограничение _wchar_! Если предел попадает в середину многобайтовой последовательности UTF-16 , он может преобразовать часть последнего символа в один или несколько символов Юникода U+FFFD (REPLACEMENT CHARACTER) , чтобы не переполнять buffer.

  `maxlen` указывает максимальное количество значений wchar_t для сравнения; если string соответствуют этому числу wchar_t (или обе string соответствуют null terminator-терминатору до этого количества byte), они будут считаться равными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-893)

  Источник: [SDL_stdinc.h:2950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2950) · [LMX adapter: text.lm2:11257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11257) · [SDL_stdinc.h:2990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2990) · [LMX adapter: text.lm2:11257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11257)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a7acf6bc2849aae).

  <a id="reading-method-capi_3a7acf6bc2849aae"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswlower`](../../docs/core_catalog/bindings/text.lm2#L9613)

  **Форма вызова [`lmx_ea_iswlower`](../../docs/core_catalog/bindings/text.lm2#L9613):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswlower(input_codepoint)
  ```

  **Реализация C:** [iswlower.c:3 (iswlower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswlower.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-88) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6d928da308b2070e).

  <a id="reading-method-capi_6d928da308b2070e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswupper`](../../docs/core_catalog/bindings/text.lm2#L9637)

  **Форма вызова [`lmx_ea_iswupper`](../../docs/core_catalog/bindings/text.lm2#L9637):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswupper(input_codepoint)
  ```

  **Реализация C:** [iswupper.c:3 (iswupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswupper.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-92) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_882686ad9b257eb6).

  <a id="reading-method-capi_882686ad9b257eb6"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_towlower`](../../docs/core_catalog/bindings/text.lm2#L9561)

  **Форма вызова [`lmx_ea_towlower`](../../docs/core_catalog/bindings/text.lm2#L9561):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_towlower(input_codepoint)
  ```

  **Реализация C:** [towlower.c:4 (towlower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowlower.c&lang=ru#line-4)

  Источник: [lmx_ea_libc.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-94) · [LMX adapter: text.lm2:9555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9555)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6802a02e168f542e).

  <a id="reading-method-capi_6802a02e168f542e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_towupper`](../../docs/core_catalog/bindings/text.lm2#L9567)

  **Форма вызова [`lmx_ea_towupper`](../../docs/core_catalog/bindings/text.lm2#L9567):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_towupper(input_codepoint)
  ```

  **Реализация C:** [towupper.c:4 (towupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowupper.c&lang=ru#line-4)

  Источник: [lmx_ea_libc.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-95) · [LMX adapter: text.lm2:9555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9555)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4f3011b6e5f53d8c).

  <a id="reading-method-capi_4f3011b6e5f53d8c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

<a id="purpose-properties"></a>
## Свойства символов

Свойства кодовых точек и границы графем, слов и строк отвечают на разные вопросы. Алгоритмы переноса возвращают классы границ, а средства кодировок определяют, как читать исходные байты.

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `codepoint`, `codec`, `source`, `ucs4`, `inchar`, `outchar` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `off`, `codepoint`, `nextoff`, `lang`, `brks`, `prevoff`, `max` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |

- [`text.unicode\xlate_conv_char`](../../docs/core_catalog/bindings/text.lm2#L9451)

  Целью apr_xlate_conv_char является перевод одного символа за раз. Это необходимо написать осторожно, чтобы оно работало с наборами символов double-byte.

  **Форма вызова [`apr_xlate_conv_char`](../../docs/core_catalog/bindings/text.lm2#L9451):**

  ```lm2
  text.unicode\apr_util\xlate_conv_char(input_convset input_inchar input_outchar)
  ```

  Источник: [apr_xlate.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-125) · [LMX adapter: text.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9441) · [apr_xlate.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-134) · [LMX adapter: text.lm2:9441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9441)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9932eefd88a9c5ec).

  <a id="reading-method-capi_9932eefd88a9c5ec"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\init_graphemebreak`](../../docs/core_catalog/bindings/text.lm2#L10961)

  Инициализирует внутренние компоненты wordbreak. В настоящее время он ничего не делает, но может это сделать в будущем.

  **Форма вызова [`init_graphemebreak`](../../docs/core_catalog/bindings/text.lm2#L10961):**

  ```lm2
  text.unicode\libunibreak\init_graphemebreak()
  ```

  **Реализация C:** [graphemebreak.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-77)

  Источник: [graphemebreak.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-73) · [graphemebreak.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=ru#line-61) · [LMX adapter: text.lm2:10956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10956)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_b48deb2d01ed6ab5).

  <a id="reading-method-capi_b48deb2d01ed6ab5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswalpha`](../../docs/core_catalog/bindings/text.lm2#L9583)

  **Форма вызова [`lmx_ea_iswalpha`](../../docs/core_catalog/bindings/text.lm2#L9583):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswalpha(input_codepoint)
  ```

  **Реализация C:** [iswalpha.c:7 (iswalpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalpha.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-83) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_948646d5de508299).

  <a id="reading-method-capi_948646d5de508299"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswdigit`](../../docs/core_catalog/bindings/text.lm2#L9601)

  **Форма вызова [`lmx_ea_iswdigit`](../../docs/core_catalog/bindings/text.lm2#L9601):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswdigit(input_codepoint)
  ```

  **Реализация C:** [iswdigit.c:3 (iswdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswdigit.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-86) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_925fe7e90e803d0c).

  <a id="reading-method-capi_925fe7e90e803d0c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswspace`](../../docs/core_catalog/bindings/text.lm2#L9631)

  **Форма вызова [`lmx_ea_iswspace`](../../docs/core_catalog/bindings/text.lm2#L9631):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswspace(input_codepoint)
  ```

  **Реализация C:** [iswspace.c:8 (iswspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswspace.c&lang=ru#line-8)

  Источник: [lmx_ea_libc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-91) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c343c25b57e928b5).

  <a id="reading-method-capi_c343c25b57e928b5"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswxdigit`](../../docs/core_catalog/bindings/text.lm2#L9643)

  **Форма вызова [`lmx_ea_iswxdigit`](../../docs/core_catalog/bindings/text.lm2#L9643):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswxdigit(input_codepoint)
  ```

  **Реализация C:** [iswxdigit.c:3 (iswxdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswxdigit.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-93) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_ba7b1015a91ce359).

  <a id="reading-method-capi_ba7b1015a91ce359"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_wcswidth`](../../docs/core_catalog/bindings/text.lm2#L9655)

  **Форма вызова [`lmx_ea_wcswidth`](../../docs/core_catalog/bindings/text.lm2#L9655):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_wcswidth(input_text input_count)
  ```

  **Реализация C:** [wcswidth.c:3 (wcswidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcswidth.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-97) · [LMX adapter: text.lm2:9648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9648)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6afd8f3ab868a826).

  <a id="reading-method-capi_6afd8f3ab868a826"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_wcwidth`](../../docs/core_catalog/bindings/text.lm2#L9550)

  **Форма вызова [`lmx_ea_wcwidth`](../../docs/core_catalog/bindings/text.lm2#L9550):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_wcwidth(input_codepoint)
  ```

  **Реализация C:** [wcwidth.c:14 (wcwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcwidth.c&lang=ru#line-14)

  Источник: [lmx_ea_libc.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-96) · [LMX adapter: text.lm2:9544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9544)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b60b4a06924be000).

  <a id="reading-method-capi_b60b4a06924be000"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_codec_create`](../../docs/core_catalog/bindings/text.lm2#L9852)

  Создайте кодек кодировки

  **Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory, PARSERUTILS_BADENCODING при неподдерживаемой кодировке

  **Форма вызова [`parserutils_charset_codec_create`](../../docs/core_catalog/bindings/text.lm2#L9852):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_codec_create(input_charset input_codec)
  ```

  **Реализация C:** [codec.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-38)

  Источник: [codec.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-28) · [codec.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-91) · [LMX adapter: text.lm2:9842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9842)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_04c781057d8334f5).

  <a id="reading-method-capi_04c781057d8334f5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_codec_destroy`](../../docs/core_catalog/bindings/text.lm2#L10447)

  Уничтожить кодек кодировки

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_codec_destroy`](../../docs/core_catalog/bindings/text.lm2#L10447):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_codec_destroy(input_codec)
  ```

  **Реализация C:** [codec.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-86)

  Источник: [codec.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-80) · [codec.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-94) · [LMX adapter: text.lm2:10440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10440)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_debcb3d5f7419d5a).

  <a id="reading-method-capi_debcb3d5f7419d5a"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_codec_reset`](../../docs/core_catalog/bindings/text.lm2#L10454)

  Сбросить кодек кодировки

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_codec_reset`](../../docs/core_catalog/bindings/text.lm2#L10454):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_codec_reset(input_codec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Очистить состояние кодировки кодека кодировки

  </details>

  **Реализация C:** [codec.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-182)

  Источник: [codec.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-176) · [codec.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-116) · [LMX adapter: text.lm2:10440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10440)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_4ddda6200d64308c).

  <a id="reading-method-capi_4ddda6200d64308c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_codec_setopt`](../../docs/core_catalog/bindings/text.lm2#L10173)

  Настройте кодек кодировки

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_codec_setopt`](../../docs/core_catalog/bindings/text.lm2#L10173):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_codec_setopt(input_codec input_type input_params)
  ```

  **Реализация C:** [codec.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-107)

  Источник: [codec.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-99) · [codec.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-98) · [LMX adapter: text.lm2:10162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10162)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_ef302159dd710cef).

  <a id="reading-method-capi_ef302159dd710cef"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/text.lm2#L9866)

  Преобразование псевдонима кодировки в значение перечисления MIB.

  **Результат:** Значение перечисления MIB или 0, если не найдено.

  **Форма вызова [`parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/text.lm2#L9866):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_mibenum_from_name(input_alias input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите значение перечисления MIB, присвоенное имени кодировки.

  </details>

  **Реализация C:** [aliases.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-107)

  Источник: [aliases.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-100) · [mibenum.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=ru#line-22) · [LMX adapter: text.lm2:9857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9857)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_3cad491b1a01facf).

  <a id="reading-method-capi_3cad491b1a01facf"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_mibenum_is_unicode`](../../docs/core_catalog/bindings/text.lm2#L10550)

  Определите, представляет ли значение перечисления MIB вариант Юникода.

  **Результат:** true, если вариант Unicode, и false в противном случае

  **Форма вызова [`parserutils_charset_mibenum_is_unicode`](../../docs/core_catalog/bindings/text.lm2#L10550):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_mibenum_is_unicode(input_mibenum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определить, является ли parserutils_charset Unicode

  </details>

  **Реализация C:** [aliases.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-147)

  Источник: [aliases.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-141) · [mibenum.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=ru#line-26) · [LMX adapter: text.lm2:10543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10543)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_cdf1f7738e4412c0).

  <a id="reading-method-capi_cdf1f7738e4412c0"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_mibenum_to_name`](../../docs/core_catalog/bindings/text.lm2#L10539)

  Преобразование значения перечисления MIB в псевдоним кодировки.

  **Результат:** pointer на каноническое имя или NULL, если не найден.

  **Форма вызова [`parserutils_charset_mibenum_to_name`](../../docs/core_catalog/bindings/text.lm2#L10539):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_mibenum_to_name(input_mibenum)
  ```

  <a id="worked-capi_6840abf2d887854c"></a>
  **Пример на LMX · `parserutils_charset_mibenum_to_name`**

  Сохраним адрес, возвращённый `parserutils_charset_mibenum_to_name`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char text.unicode\libparserutils\parserutils_charset_mibenum_to_name(mibenum)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите каноническое имя кодировки из перечисления MIB.

  </details>

  **Реализация C:** [aliases.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-127)

  Источник: [aliases.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-121) · [mibenum.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=ru#line-24) · [LMX adapter: text.lm2:10532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10532)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_6840abf2d887854c).

  <a id="reading-method-capi_6840abf2d887854c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf16_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L9914)

  Вычислить длину (в byte) символа UTF-16 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L9914):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf16_char_byte_length(input_s input_len)
  ```

  **Реализация C:** [utf16.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-133)

  Источник: [utf16.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-126) · [utf16.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-31) · [LMX adapter: text.lm2:9905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9905)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_93f153b163b8b053).

  <a id="reading-method-capi_93f153b163b8b053"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf16_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10398)

  Преобразование одного символа UCS-4  в последовательность UTF-16 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10398):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf16_from_ucs4(input_ucs4 input_s input_len)
  ```

  **Реализация C:** [utf16.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-70)

  Источник: [utf16.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-62) · [utf16.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-26) · [LMX adapter: text.lm2:10387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10387)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_26c262fad9d07c2d).

  <a id="reading-method-capi_26c262fad9d07c2d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf16_length`](../../docs/core_catalog/bindings/text.lm2#L9938)

  Вычислить длину (в символах) ограниченной string UTF-16

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_length`](../../docs/core_catalog/bindings/text.lm2#L9938):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf16_length(input_s input_max input_len)
  ```

  **Реализация C:** [utf16.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-102)

  Источник: [utf16.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-94) · [utf16.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-29) · [LMX adapter: text.lm2:9927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9927)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_4dea5386af0e80ae).

  <a id="reading-method-capi_4dea5386af0e80ae"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf16_next`](../../docs/core_catalog/bindings/text.lm2#L10017)

  Найти следующую легальную string UTF-16 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_next`](../../docs/core_catalog/bindings/text.lm2#L10017):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf16_next(input_s input_len input_off input_nextoff)
  ```

  **Реализация C:** [utf16.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-186)

  Источник: [utf16.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-176) · [utf16.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-36) · [LMX adapter: text.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10005)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_160b021ed14ce03c).

  <a id="reading-method-capi_160b021ed14ce03c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf16_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10027)

  Найти следующую легальную string UTF-16 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10027):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf16_next_paranoid(input_s input_len input_off input_nextoff)
  ```

  **Реализация C:** [utf16.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-214)

  Источник: [utf16.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-204) · [utf16.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-39) · [LMX adapter: text.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10005)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_0452c044155478b6).

  <a id="reading-method-capi_0452c044155478b6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf16_prev`](../../docs/core_catalog/bindings/text.lm2#L9991)

  Найти предыдущую легальную string UTF-16 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf16_prev`](../../docs/core_catalog/bindings/text.lm2#L9991):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf16_prev(input_s input_off input_prevoff)
  ```

  **Реализация C:** [utf16.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-158)

  Источник: [utf16.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-149) · [utf16.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-34) · [LMX adapter: text.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9980)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_d47d8579e47d8dd3).

  <a id="reading-method-capi_d47d8579e47d8dd3"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf8_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L9922)

  Вычислить длину (в byte) символа UTF-8 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_char_byte_length`](../../docs/core_catalog/bindings/text.lm2#L9922):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf8_char_byte_length(input_s input_len)
  ```

  **Реализация C:** [utf8.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-107)

  Источник: [utf8.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-100) · [utf8.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-31) · [LMX adapter: text.lm2:9905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9905)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_1463e704c4b4154e).

  <a id="reading-method-capi_1463e704c4b4154e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf8_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10382)

  Преобразование одного символа UCS-4  в многобайтовую последовательность UTF-8 .

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_from_ucs4`](../../docs/core_catalog/bindings/text.lm2#L10382):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf8_from_ucs4(input_ucs4 input_s input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Кодирование значений UCS вне плоскости UTF-16  было удалено из RFC3629. Однако эта function соответствует RFC2279.

  </details>

  **Реализация C:** [utf8.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-72)

  Источник: [utf8.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-61) · [utf8.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-26) · [LMX adapter: text.lm2:10371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10371)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_adc30cec288227d4).

  <a id="reading-method-capi_adc30cec288227d4"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf8_length`](../../docs/core_catalog/bindings/text.lm2#L9947)

  Вычислить длину (в символах) ограниченной string UTF-8

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_length`](../../docs/core_catalog/bindings/text.lm2#L9947):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf8_length(input_s input_max input_len)
  ```

  **Реализация C:** [utf8.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-90)

  Источник: [utf8.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-82) · [utf8.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-29) · [LMX adapter: text.lm2:9927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9927)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_2dff577fc7fcdab5).

  <a id="reading-method-capi_2dff577fc7fcdab5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf8_next`](../../docs/core_catalog/bindings/text.lm2#L10037)

  Найти следующую легальную string UTF-8 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_next`](../../docs/core_catalog/bindings/text.lm2#L10037):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf8_next(input_s input_len input_off input_nextoff)
  ```

  **Реализация C:** [utf8.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-146)

  Источник: [utf8.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-136) · [utf8.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-36) · [LMX adapter: text.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10005)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_2ae203aaf4047d5e).

  <a id="reading-method-capi_2ae203aaf4047d5e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf8_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10047)

  Найти следующую легальную string UTF-8 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_next_paranoid`](../../docs/core_catalog/bindings/text.lm2#L10047):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf8_next_paranoid(input_s input_len input_off input_nextoff)
  ```

  **Реализация C:** [utf8.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-166)

  Источник: [utf8.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-156) · [utf8.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-39) · [LMX adapter: text.lm2:10005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10005)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_8dd06372deeb00e9).

  <a id="reading-method-capi_8dd06372deeb00e9"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_charset_utf8_prev`](../../docs/core_catalog/bindings/text.lm2#L10000)

  Найти предыдущую легальную string UTF-8 char in.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_charset_utf8_prev`](../../docs/core_catalog/bindings/text.lm2#L10000):**

  ```lm2
  text.unicode\libparserutils\parserutils_charset_utf8_prev(input_s input_off input_prevoff)
  ```

  **Реализация C:** [utf8.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-126)

  Источник: [utf8.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-117) · [utf8.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-34) · [LMX adapter: text.lm2:9980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9980)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_a13930b2a05273c6).

  <a id="reading-method-capi_a13930b2a05273c6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_inputstream_change_charset`](../../docs/core_catalog/bindings/text.lm2#L10191)

  Изменить кодировку документа

  **Результат:** PARSERUTILS_OK в случае успеха, PARSERUTILS_BADPARM в случае неверных parameter, PARSERUTILS_INVALID, если вызывается после чтения данных из stream, PARSERUTILS_BADENCODING, если кодировка не поддерживается, PARSERUTILS_NOMEM в случае исчерпания memory.

  **Форма вызова [`parserutils_inputstream_change_charset`](../../docs/core_catalog/bindings/text.lm2#L10191):**

  ```lm2
  text.unicode\libparserutils\parserutils_inputstream_change_charset(input_stream input_enc input_source)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Измените исходную кодировку input stream

  </details>

  **Реализация C:** [inputstream.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-321)

  Источник: [inputstream.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-309) · [inputstream.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-174) · [LMX adapter: text.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10178)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_b0ea4f7728cf491e).

  <a id="reading-method-capi_b0ea4f7728cf491e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_inputstream_read_charset`](../../docs/core_catalog/bindings/text.lm2#L10230)

  Прочитать кодировку документа

  **Результат:** pointer на имя кодировки (постоянный; не освобождать)

  **Форма вызова [`parserutils_inputstream_read_charset`](../../docs/core_catalog/bindings/text.lm2#L10230):**

  ```lm2
  text.unicode\libparserutils\parserutils_inputstream_read_charset(input_stream input_source)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочитайте исходную кодировку input stream.

  </details>

  **Реализация C:** [inputstream.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-292)

  Источник: [inputstream.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-285) · [inputstream.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-171) · [LMX adapter: text.lm2:10221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10221)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_b4999d551a756095).

  <a id="reading-method-capi_b4999d551a756095"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_graphemebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L10806)

  Устанавливает информацию о разрыве графемы для входной string UTF-16 .

  **Форма вызова [`set_graphemebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L10806):**

  ```lm2
  text.unicode\libunibreak\set_graphemebreaks_utf16(input_s input_len input_lang input_brks)
  ```

  **Реализация C:** [graphemebreak.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-348)

  Источник: [graphemebreak.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-335) · [graphemebreak.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=ru#line-64) · [LMX adapter: text.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10793)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_bb669dd7d9c42054).

  <a id="reading-method-capi_bb669dd7d9c42054"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_graphemebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L10844)

  Устанавливает информацию о разрыве графемы для входной string UTF-32 .

  **Форма вызова [`set_graphemebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L10844):**

  ```lm2
  text.unicode\libunibreak\set_graphemebreaks_utf32(input_s input_len input_lang input_brks)
  ```

  **Реализация C:** [graphemebreak.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-369)

  Источник: [graphemebreak.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-356) · [graphemebreak.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=ru#line-66) · [LMX adapter: text.lm2:10831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10831)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_984d1a666f433106).

  <a id="reading-method-capi_984d1a666f433106"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_graphemebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L10900)

  Устанавливает информацию о разрыве графемы для входной string UTF-8 .

  **Форма вызова [`set_graphemebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L10900):**

  ```lm2
  text.unicode\libunibreak\set_graphemebreaks_utf8(input_s input_len input_lang input_brks)
  ```

  **Реализация C:** [graphemebreak.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-327)

  Источник: [graphemebreak.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.c&lang=ru#line-314) · [graphemebreak.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fgraphemebreak.h&lang=ru#line-62) · [LMX adapter: text.lm2:10887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10887)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_b891eef88b9d3255).

  <a id="reading-method-capi_b891eef88b9d3255"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

  <a id="scenario-more_data_unibreak_graphemes"></a>
  **Найти границы видимых символов**

  Буква a с отдельным комбинируемым ударением занимает три байта UTF-8, но образует один видимый символ — графемный кластер. Добавим букву b и найдём границы таких кластеров.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/text_hash_extra_libunibreak.lm2"

  UnibreakGraphemes:
      return: int
      run:
          characters :[4]uint8_t ['a', 0xcc, 0x81, 'b']
          marks :[4]char
          text.unicode\init_graphemebreak()
          text.unicode\set_graphemebreaks_utf8(@characters[0], 4, 0, @marks[0])
          standard.assert(marks[0] = text_hash_extra_libunibreak.GRAPHEMEBREAK_NOBREAK() && marks[1] = text_hash_extra_libunibreak.GRAPHEMEBREAK_INSIDEACHAR())
          standard.assert(marks[2] = text_hash_extra_libunibreak.GRAPHEMEBREAK_BREAK() && marks[3] = text_hash_extra_libunibreak.GRAPHEMEBREAK_BREAK())
          standard.puts("4 UTF-8 bytes: 2 grapheme clusters")
          return: 0
  ```

  Граница появляется после ударения и после b; внутри двухбайтового ударения отмечается продолжение символа. Получаем два кластера, не разрывая букву и её ударение.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_unibreak_graphemes.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_unibreak_graphemes.lm3&lang=ru&ref=main#line-1)

- [`text.unicode\ub_get_next_char_utf16`](../../docs/core_catalog/bindings/text.lm2#L10752)

  Получает следующий символ Юникода в последовательности UTF-16 . index будет увеличен до следующего полного символа, если только конец string не будет достигнут в середине суррогатной пары UTF-16 .

  **Результат:** символ Юникода, начинающийся с index; или
  #EOS, если обнаружен конец ввода

  **Форма вызова [`ub_get_next_char_utf16`](../../docs/core_catalog/bindings/text.lm2#L10752):**

  ```lm2
  text.unicode\libunibreak\ub_get_next_char_utf16(input_sv input_len input_ip)
  ```

  **Реализация C:** [unibreakdef.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-119)

  Источник: [unibreakdef.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-108) · [unibreakdef.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-62) · [LMX adapter: text.lm2:10740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10740)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_2853df539df9a409).

  <a id="reading-method-capi_2853df539df9a409"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\ub_get_next_char_utf32`](../../docs/core_catalog/bindings/text.lm2#L10761)

  Получает следующий символ Юникода в последовательности UTF-32 . index будет повышен до следующего символа.

  **Результат:** символ Юникода, начинающийся с index; или
  #EOS, если обнаружен конец ввода

  **Форма вызова [`ub_get_next_char_utf32`](../../docs/core_catalog/bindings/text.lm2#L10761):**

  ```lm2
  text.unicode\libunibreak\ub_get_next_char_utf32(input_sv input_len input_ip)
  ```

  **Реализация C:** [unibreakdef.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-161)

  Источник: [unibreakdef.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-151) · [unibreakdef.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-63) · [LMX adapter: text.lm2:10740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10740)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_72611734c5fad56d).

  <a id="reading-method-capi_72611734c5fad56d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\ub_get_next_char_utf8`](../../docs/core_catalog/bindings/text.lm2#L10770)

  Прототип function

  **Результат:** символ Юникода, начинающийся с index; или
  #EOS, если обнаружен конец ввода

  **Форма вызова [`ub_get_next_char_utf8`](../../docs/core_catalog/bindings/text.lm2#L10770):**

  ```lm2
  text.unicode\libunibreak\ub_get_next_char_utf8(input_sv input_len input_ip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получает следующий символ Юникода в последовательности UTF-8 .  index будет увеличен до следующего полного символа, если только конец string не будет достигнут в середине последовательности UTF-8 .

  </details>

  **Реализация C:** [unibreakdef.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-50)

  Источник: [unibreakdef.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.c&lang=ru#line-39) · [unibreakdef.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-60) · [LMX adapter: text.lm2:10740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10740)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_32e149b3ccd1c48f).

  <a id="reading-method-capi_32e149b3ccd1c48f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

<a id="example-capi_3cad491b1a01facf"></a>
### Пример на LMX · `parserutils_charset_mibenum_from_name`

Нужно сопоставить написание `UTF-8` с числовым идентификатором кодировки. Передадим пять байтов имени.

```lm2
CharsetNumber:
    const: alias :@char
    return: uint16_t
    run:
        length :size_t 5
        return: text.unicode\libparserutils\parserutils_charset_mibenum_from_name(alias length)
```

Результат 106 обозначает UTF-8 в реестре кодировок. Программа может сравнивать номера вместо вариантов написания имён.

[`parserutils_charset_mibenum_from_name`](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_3cad491b1a01facf) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libparserutils.help.lm2#L65)

**Практические примеры**

- [Преобразовать кодовую точку UTF-8](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#scenario-more_data_parserutils_utf8)

<a id="purpose-strings"></a>
## Строковые операции

Обход UTF-8 перемещается по кодовым точкам, сохраняя позиции в байтах. iconv преобразует между кодировками, а потоковые буферы и векторы хранят промежуточные данные обработки текста.

### Преобразование кодировок

| Аргументы | Назначение и использование |
| --- | --- |
| `dst`, `codepoint`, `inchar` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `inbuf`, `outbuf`, `inbytesleft`, `cd`, `tocode`, `fromcode`, `outbytesleft`, `inbytes_left` | Входной/выходной диапазон и оставшееся число байтов. Iconv обновляет адреса и остатки по мере преобразования; cd сохраняет состояние между порциями. |
| `tocode`, `fromcode`, `convset`, `dst`, `codepoint` | Имена целевой/исходной кодировки или набор преобразователей; dst принимает кодирование одной кодовой точки в соответствующих помощниках. |

- [`text.unicode\UCS4ToUTF8`](../../docs/core_catalog/bindings/text.lm2#L11180)

  Преобразование одного кода Unicode в UTF-8.

  **Результат:** первый byte после недавно записанной последовательности UTF-8 .

  **Форма вызова [`SDL_UCS4ToUTF8`](../../docs/core_catalog/bindings/text.lm2#L11180):**

  ```lm2
  text.unicode\sdl\UCS4ToUTF8(input_codepoint input_dst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer, на который указывает `dst`, должен иметь длину не менее 4 byte, поскольку эта function может генерировать выходные данные между 1 и 4 byte.

  Эта function возвращает первый byte _after_ недавно написанной последовательности UTF-8
  , что полезно для кодирования нескольких кодовых точек в цикле или для определения того, где записать символ-терминатор NULL для завершения string (в любом случае планируйте иметь buffer размером _more_, а не 4 byte!).

  Если `codepoint` является недопустимым значением (вне диапазона Юникода или суррогатного значения UTF-16
   и т. д.), вместо этого для кодовой точки будет использоваться U+FFFD (REPLACEMENT CHARACTER) , а не будет установлена ​​ошибка.

  Если `dst` равен NULL, это возвращает NULL немедленно, без записи в pointer и без установки ошибки.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-47)

  Источник: [SDL_stdinc.h:4063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4063) · [LMX adapter: text.lm2:11171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11171) · [SDL_stdinc.h:4090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4090) · [LMX adapter: text.lm2:11171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_172dc0a169832184).

  <a id="reading-method-capi_172dc0a169832184"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\iconv`](../../docs/core_catalog/bindings/text.lm2#L11166)

  Эта function преобразует текст между кодировками, считывает и записывает в buffer.

  **Результат:** количество успешных конверсий или отрицательный error code.

  **Форма вызова [`SDL_iconv`](../../docs/core_catalog/bindings/text.lm2#L11166):**

  ```lm2
  text.unicode\sdl\iconv(input_cd input_inbuf input_inbytesleft input_outbuf input_outbytesleft)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает количество успешных конверсий в случае успеха. В случае ошибки возвращается SDL_ICONV_E2BIG, если output buffer слишком мал, или SDL_ICONV_EILSEQ возвращается, когда встречается недопустимая входная последовательность, или SDL_ICONV_EINVAL возвращается, когда встречается неполная входная последовательность.

  На выходе:

  - inbuf укажет на начало следующей многобайтовой последовательности. В случае ошибки это расположение проблемной входной последовательности. В случае успеха это конец входной последовательности.
  - inbytesleft будет установлено на количество byte, оставшихся для преобразования, которое в случае успеха будет равно 0.
  — outbuf укажет место, где будет храниться следующий выходной byte.
  - outbytesleft будет установлен на количество byte, оставшихся в output buffer.

  потокобезопасность: не используйте один и тот же SDL_iconv_t из двух thread одновременно.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_iconv_open
  са: SDL_iconv_close
  са: SDL_iconv_string

  </details>

  **Реализация C — варианты исходников:** [SDL_iconv.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-48) · [SDL_iconv.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-234)

  Источник: [SDL_stdinc.h:5853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5853) · [LMX adapter: text.lm2:11151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11151) · [SDL_stdinc.h:5891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5891) · [LMX adapter: text.lm2:11151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9511f82395c650da).

  <a id="reading-method-capi_9511f82395c650da"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\iconv_close`](../../docs/core_catalog/bindings/text.lm2#L11065)

  Эта function освобождает context, используемый для преобразования набора символов.

  **Результат:** 0 в случае успеха или -1 в случае неудачи.

  **Форма вызова [`SDL_iconv_close`](../../docs/core_catalog/bindings/text.lm2#L11065):**

  ```lm2
  text.unicode\sdl\iconv_close(input_cd)
  ```

  <a id="worked-capi_994f5ea02e503ed1"></a>
  **Пример на LMX · `SDL_iconv_close`**

  Проверим, успешно ли завершился вызов `iconv_close`.

  ```lm2
  int:
      status := text.unicode\sdl\iconv_close(cd), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_iconv
  са: SDL_iconv_open
  са: SDL_iconv_string

  </details>

  **Реализация C — варианты исходников:** [SDL_iconv.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-40) · [SDL_iconv.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-779)

  Источник: [SDL_stdinc.h:5837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5837) · [LMX adapter: text.lm2:11058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11058) · [SDL_stdinc.h:5851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5851) · [LMX adapter: text.lm2:11058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11058)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_994f5ea02e503ed1).

  <a id="reading-method-capi_994f5ea02e503ed1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\iconv_open`](../../docs/core_catalog/bindings/text.lm2#L11089)

  Эта function выделяет context для указанного преобразования набора символов.

  **Результат:** handle, который должен быть освобожден с помощью SDL_iconv_close или SDL_ICONV_ERROR в случае сбоя.

  **Форма вызова [`SDL_iconv_open`](../../docs/core_catalog/bindings/text.lm2#L11089):**

  ```lm2
  text.unicode\sdl\iconv_open(input_tocode input_fromcode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_iconv
  са: SDL_iconv_close
  са: SDL_iconv_string

  </details>

  **Реализация C — варианты исходников:** [SDL_iconv.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-35) · [SDL_iconv.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-195)

  Источник: [SDL_stdinc.h:5817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5817) · [LMX adapter: text.lm2:11081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11081) · [SDL_stdinc.h:5834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5834) · [LMX adapter: text.lm2:11081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af0ca4df868b57ca).

  <a id="reading-method-capi_af0ca4df868b57ca"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\iconv_string`](../../docs/core_catalog/bindings/text.lm2#L11196)

  Вспомогательная function для преобразования кодировки string за один вызов.

  **Результат:** новая string, преобразованная в новую кодировку, или NULL в случае ошибки.

  **Форма вызова [`SDL_iconv_string`](../../docs/core_catalog/bindings/text.lm2#L11196):**

  ```lm2
  text.unicode\sdl\iconv_string(input_tocode input_fromcode input_inbuf input_inbytesleft)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function преобразует buffer или string между кодировками за один проход.

  string не обязательно должна заканчиваться символом NULL; эта function работает с количеством byte, указанным в `inbytesleft`, независимо от того, есть ли где-нибудь в buffer символ NULL.

  Возвращенная string принадлежит вызывающей стороне и должна быть передана SDL_free, когда она больше не нужна.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_iconv_open
  са: SDL_iconv_close
  са: SDL_iconv

  </details>

  **Реализация C:** [SDL_iconv.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_iconv.c&lang=ru#line-790)

  Источник: [SDL_stdinc.h:5901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5901) · [LMX adapter: text.lm2:11185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11185) · [SDL_stdinc.h:5928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-5928) · [LMX adapter: text.lm2:11185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c30d16424e8c326c).

  <a id="reading-method-capi_c30d16424e8c326c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\xlate_conv_buffer`](../../docs/core_catalog/bindings/text.lm2#L9472)

  Преобразование buffer текста из одной кодовой страницы в другую.

  **Форма вызова [`apr_xlate_conv_buffer`](../../docs/core_catalog/bindings/text.lm2#L9472):**

  ```lm2
  text.unicode\apr_util\xlate_conv_buffer(input_convset input_inbuf input_inbytes_left input_outbuf input_outbytes_left)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).
  Возвращает APR_INCOMPLETE, если input buffer заканчивается неполным многобайтовым символом.

  Чтобы правильно завершить output buffer для некоторых кодировок многобайтового набора символов, необходимо выполнить окончательный вызов этой function после преобразования всей входной string, передав parameter inbuf и inbytes_left как NULL.  (Обратите внимание, что этот режим работает только начиная с версии 1.1.0 onward)

  </details>

  **Реализация C — варианты исходников:** [xlate.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-283) · [xlate.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-446)

  Источник: [apr_xlate.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-95) · [LMX adapter: text.lm2:9456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9456) · [apr_xlate.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-117) · [LMX adapter: text.lm2:9456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9456)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_da7b3914d672e787).

  <a id="reading-method-capi_da7b3914d672e787"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\xlate_conv_byte`](../../docs/core_catalog/bindings/text.lm2#L9498)

  Преобразование однобайтового символа из одной кодировки в другую.

  **Форма вызова [`apr_xlate_conv_byte`](../../docs/core_catalog/bindings/text.lm2#L9498):**

  ```lm2
  text.unicode\apr_util\xlate_conv_byte(input_convset input_inchar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: это работает только при преобразовании однобайтовых наборов символов.
  -1 будет возвращен, если преобразование невозможно выполнить.

  </details>

  **Реализация C — варианты исходников:** [xlate.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-409) · [xlate.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-440)

  Источник: [apr_xlate.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-138) · [LMX adapter: text.lm2:9490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9490) · [apr_xlate.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-146) · [LMX adapter: text.lm2:9490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9490)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6b72ba506e5089df).

  <a id="reading-method-capi_6b72ba506e5089df"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

### Обход UTF-8 и длины

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `src`, `dst` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `lang`, `brks`, `maxlen` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |
| `pstr`, `wstr`, `pslen`, `start`, `dst_bytes`, `bytes`, `str_len`, `max_len` | Текущий адрес/остаток строки, начальная позиция или ёмкость назначения. Имена с bytes явно считают байты; wstr задаёт широкую строку. |

- [`text.unicode\StepBackUTF8`](../../docs/core_catalog/bindings/text.lm2#L11210)

  Декодируйте string UTF-8  в обратном порядке, по одному коду Unicode за раз.

  **Результат:** предыдущий код Unicode в string.

  **Форма вызова [`SDL_StepBackUTF8`](../../docs/core_catalog/bindings/text.lm2#L11210):**

  ```lm2
  text.unicode\sdl\StepBackUTF8(input_start input_pstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это приведет к началу предыдущего кодового знака Юникода в string, переместит `*pstr` в это место и вернет этот кодовый знак.

  Если `*pstr` уже находится в начале string), он вообще не будет продвигать `*pstr`.

  Обычно эта function вызывается в цикле до тех пор, пока не вернет ноль, корректируя свой parameter на каждой итерации.

  Если встречается недопустимая последовательность UTF-8 , эта function возвращает SDL_INVALID_UNICODE_CODEPOINT.

  Некоторые вещи могут генерировать недопустимые последовательности UTF-8 , включая слишком длинные кодировки, использование суррогатных значений UTF-16  и усеченные данные. Подробности см. в [RFC3629](https://www.ietf.org/rfc/rfc3629.txt)
  ].

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-270)

  Источник: [SDL_stdinc.h:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4032) · [LMX adapter: text.lm2:11201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11201) · [SDL_stdinc.h:4061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4061) · [LMX adapter: text.lm2:11201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11201)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8dce1d7a320a0bbf).

  <a id="reading-method-capi_8dce1d7a320a0bbf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\StepUTF8`](../../docs/core_catalog/bindings/text.lm2#L11224)

  Декодируйте string UTF-8 , по одному коду Unicode за раз.

  **Результат:** первый код Unicode в string.

  **Форма вызова [`SDL_StepUTF8`](../../docs/core_catalog/bindings/text.lm2#L11224):**

  ```lm2
  text.unicode\sdl\StepUTF8(input_pstr input_pslen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вернет первый код Unicode в закодированной string UTF-8  в `*pstr`, а затем продвинет `*pstr` за все использованные byte перед возвратом.

  Он не сможет получить доступ к более чем `*pslen` byte из string. `*pslen` также будет скорректирован за вычетом количества использованных byte.

  `pslen` может быть NULL, и в этом случае string _must_ завершается NULL, поскольку function будет читать вслепую, пока не увидит NULL
  char.

  . Если `*pslen` равен нулю, она предполагает, что конец string достигнут, и возвращает нулевую кодовую точку независимо от содержимого строковый buffer.

  Если результирующий код равен нулю (терминатор NULL) или `*pslen` равен нулю, он вообще не будет продвигать `*pstr` или `*pslen`.

  Обычно эта function вызывается в цикле до тех пор, пока не вернет ноль, корректируя свои parameter на каждой итерации.

  Если встречается недопустимая последовательность UTF-8 , эта function возвращает SDL_INVALID_UNICODE_CODEPOINT и увеличивает string/длину на один byte (то есть, многобайтовая последовательность может выдать несколько возвратов SDL_INVALID_UNICODE_CODEPOINT, прежде чем она синхронизируется со следующей допустимой последовательностью UTF-8 ).

  Недопустимые последовательности UTF-8  могут генерироваться несколькими причинами, включая слишком длинные кодировки, использование суррогатных значений UTF-16  и усеченные данные. Подробную информацию см. в [RFC3629](https://www.ietf.org/rfc/rfc3629.txt)
  ].

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-259)

  Источник: [SDL_stdinc.h:3987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3987) · [LMX adapter: text.lm2:11215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11215) · [SDL_stdinc.h:4030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4030) · [LMX adapter: text.lm2:11215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11215)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6c7268f3de5929d).

  <a id="reading-method-capi_a6c7268f3de5929d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\utf8strlcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f71fbcd8b02164bf)

  Скопируйте string UTF-8 .

  **Результат:** количество записанных byte, исключая нулевой терминатор.

  **Форма вызова `SDL_utf8strlcpy`:** Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function копирует до `dst_bytes` - 1 byte из `src` в `dst`, а также гарантирует, что string, записанная в `dst`, не заканчивается усеченной многобайтовой последовательностью. Наконец, он добавляет нулевой терминатор.

  `src` и `dst` не должны перекрываться.

  Обратите внимание, что в отличие от SDL_strlcpy(), эта function возвращает количество записанных byte, а не длину `src`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strlcpy

  </details>

  **Реализация C:** [SDL_string.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-941)

  Источник: [SDL_stdinc.h:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3092) · [Описание LMX: platform_extra_sdl3.lmx:6388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6388) · [SDL_stdinc.h:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3118) · [Описание LMX: platform_extra_sdl3.lmx:6388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6388)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f71fbcd8b02164bf).

  <a id="reading-method-capi_f71fbcd8b02164bf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\utf8strlen`](../../docs/core_catalog/bindings/text.lm2#L11077)

  Подсчитайте количество кодовых точек в string UTF-8 .

  **Результат:** Длина (в кодовых точках, исключая нулевой терминатор) `src`.

  **Форма вызова [`SDL_utf8strlen`](../../docs/core_catalog/bindings/text.lm2#L11077):**

  ```lm2
  text.unicode\sdl\utf8strlen(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считает _codepoints_, а не _bytes_, в `str`, исключая нулевой терминатор.

  Если вместо этого вам нужно подсчитать byte в string, рассмотрите возможность использования SDL_strlen().

  Поскольку он обрабатывает Unicode, он ожидает, что string будут правильно сформированы UTF-8
  , а не string произвольных byte с нулевым завершением. Недопустимые byte UTF-8 a обрабатываются как символ Юникода U+FFFD (REPLACEMENT
  CHARACTER), , поэтому неправильно сформированная или неполная последовательность UTF-8  может увеличить счетчик на несколько символов замены.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_utf8strnlen
  са: SDL_strlen

  </details>

  **Реализация C:** [SDL_string.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-976)

  Источник: [SDL_stdinc.h:3393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3393) · [LMX adapter: text.lm2:11070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11070) · [SDL_stdinc.h:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3419) · [LMX adapter: text.lm2:11070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f6833a187aa35088).

  <a id="reading-method-capi_f6833a187aa35088"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\utf8strnlen`](../../docs/core_catalog/bindings/text.lm2#L11238)

  Подсчитайте количество кодовых точек в string UTF-8  до n byte.

  **Результат:** Длина (в кодовых точках, исключая нулевой терминатор) `src`, но не более `maxlen`.

  **Форма вызова [`SDL_utf8strnlen`](../../docs/core_catalog/bindings/text.lm2#L11238):**

  ```lm2
  text.unicode\sdl\utf8strnlen(input_str input_bytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считает _codepoints_, а не _bytes_, в `str`, исключая нулевой терминатор.

  Если вместо этого вам нужно подсчитать byte в string, рассмотрите возможность использования SDL_strnlen().

  Счет останавливается на byte `bytes` (не кодовых точках!). Это кажется нелогичным, но позволяет легко выразить общий размер buffer string.

  Поскольку он обрабатывает Unicode, он ожидает, что string будут правильно сформированы UTF-8
  , а не string произвольных byte с нулевым завершением. Недопустимые byte UTF-8 a обрабатываются как символ Юникода U+FFFD (REPLACEMENT
  CHARACTER), , поэтому неправильно сформированная или неполная последовательность UTF-8  может увеличить счетчик на несколько символов замены.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_utf8strlen
  са: SDL_strnlen

  </details>

  **Реализация C:** [SDL_string.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-985)

  Источник: [SDL_stdinc.h:3421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3421) · [LMX adapter: text.lm2:11229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11229) · [SDL_stdinc.h:3452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3452) · [LMX adapter: text.lm2:11229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11229)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04c99759c8a1ec7c).

  <a id="reading-method-capi_04c99759c8a1ec7c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\wcslen`](../../docs/core_catalog/bindings/text.lm2#L11146)

  Это работает точно так же, как wcslen(), но не требует доступа к среде выполнения C.

  **Результат:** длина (в значениях wchar_t, исключая нулевой терминатор) `wstr`.

  **Форма вызова [`SDL_wcslen`](../../docs/core_catalog/bindings/text.lm2#L11146):**

  ```lm2
  text.unicode\sdl\wcslen(input_wstr)
  ```

  <a id="worked-capi_f96eeef53aa2484b"></a>
  **Пример на LMX · `SDL_wcslen`**

  Сравним результат `wcslen` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t text.unicode\sdl\wcslen(wstr)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подсчитывает количество значений wchar_t в `wstr`, исключая нулевой терминатор.

  Подобно SDL_strlen, учитываются только byte, а не кодовые точки в string UTF-8 , при этом учитываются значения wchar_t в string, даже если кодировка string имеет переменную ширину, например UTF-16.

  . Также имейте в виду, что wchar_t имеет разные размеры на разных платформах (4 byte). в Linux, 2 в Windows и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_wcsnlen
  са: SDL_utf8strlen
  са: SDL_utf8strnlen

  </details>

  **Реализация C:** [SDL_string.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-750)

  Источник: [SDL_stdinc.h:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2693) · [LMX adapter: text.lm2:11139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11139) · [SDL_stdinc.h:2718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2718) · [LMX adapter: text.lm2:11139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11139)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f96eeef53aa2484b).

  <a id="reading-method-capi_f96eeef53aa2484b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\wcsnlen`](../../docs/core_catalog/bindings/text.lm2#L11310)

  Это работает точно так же, как wcsnlen(), но не требует доступа к среде выполнения C.

  **Результат:** длина (широкими символами, исключая нулевой терминатор) `wstr`, но не более `maxlen`.

  **Форма вызова [`SDL_wcsnlen`](../../docs/core_catalog/bindings/text.lm2#L11310):**

  ```lm2
  text.unicode\sdl\wcsnlen(input_wstr input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считает максимум до значений `maxlen` wchar_t  в `wstr`, исключая нулевой терминатор.

  Подобно SDL_strnlen, учитываются только byte, а не кодовые точки в string UTF-8 , при этом учитываются значения wchar_t в string, даже если кодировка string имеет переменную ширину, например UTF-16.

  . Также имейте в виду, что wchar_t имеет разные размеры на разных платформах (4 byte). в Linux, 2 в Windows и т. д.).

  Кроме того, `maxlen` — это количество широких символов, а не byte!

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_wcslen
  са: SDL_utf8strlen
  са: SDL_utf8strnlen

  </details>

  **Реализация C:** [SDL_string.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-763)

  Источник: [SDL_stdinc.h:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2720) · [LMX adapter: text.lm2:11301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11301) · [SDL_stdinc.h:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2749) · [LMX adapter: text.lm2:11301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91eb041f35d1f136).

  <a id="reading-method-capi_91eb041f35d1f136"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\utf8_codepoint_size`](../../docs/core_catalog/bindings/text.lm2#L9745)

  **Форма вызова [`gb_utf8_codepoint_size`](../../docs/core_catalog/bindings/text.lm2#L9745):**

  ```lm2
  text.unicode\gb\utf8_codepoint_size(input_str input_str_len)
  ```

  **Реализация в заголовке:** [gb.h:6958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6958) · [LMX adapter: text.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9738)

  Источник: [gb.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1414) · [LMX adapter: text.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9738)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b6b84074b4d9a383).

  <a id="reading-method-capi_b6b84074b4d9a383"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\utf8_strlen`](../../docs/core_catalog/bindings/text.lm2#L9782)

  /////////////////////////////////////////////////////////////

  **Форма вызова [`gb_utf8_strlen`](../../docs/core_catalog/bindings/text.lm2#L9782):**

  ```lm2
  text.unicode\gb\utf8_strlen(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UTF-8 Обработка

  примечание (счет): не проверяет, действительна ли string utf-8.

  </details>

  **Реализация в заголовке:** [gb.h:6115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6115) · [LMX adapter: text.lm2:9776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9776)

  Источник: [gb.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1396) · [LMX adapter: text.lm2:9776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9776) · [gb.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1403) · [LMX adapter: text.lm2:9776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9776)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_842915c2c0b900ee).

  <a id="reading-method-capi_842915c2c0b900ee"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\utf8_strnlen`](../../docs/core_catalog/bindings/text.lm2#L9734)

  **Форма вызова [`gb_utf8_strnlen`](../../docs/core_catalog/bindings/text.lm2#L9734):**

  ```lm2
  text.unicode\gb\utf8_strnlen(input_str input_max_len)
  ```

  **Реализация в заголовке:** [gb.h:6131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6131) · [LMX adapter: text.lm2:9727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9727)

  Источник: [gb.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1404) · [LMX adapter: text.lm2:9727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9727)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_9ca4fb80693dddb9).

  <a id="reading-method-capi_9ca4fb80693dddb9"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_linebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L10910)

  Устанавливает информацию о разрыве строки для входной строки UTF-8 .

  **Форма вызова [`set_linebreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L10910):**

  ```lm2
  text.unicode\libunibreak\set_linebreaks_utf8(input_s input_len input_lang input_brks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: #set_linebreaks для примечания о `lang.`.

  </details>

  **Реализация C:** [linebreak.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1545)

  Источник: [linebreak.c:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1534) · [linebreak.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-66) · [LMX adapter: text.lm2:10887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10887)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_ca52386c878ed1f0).

  <a id="reading-method-capi_ca52386c878ed1f0"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_linebreaks_utf8_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L10883)

  Устанавливает информацию о разрыве строки для входной строки UTF-8 .

  **Результат:** Количество заполненных записей в brks. Это равно количеству кодовых точек в исходной string.

  **Форма вызова [`set_linebreaks_utf8_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L10883):**

  ```lm2
  text.unicode\libunibreak\set_linebreaks_utf8_per_code_point(input_s input_len input_lang input_brks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: #set_linebreaks для примечания о `lang.`.

  </details>

  **Реализация C:** [linebreak.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1568)

  Источник: [linebreak.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1555) · [linebreak.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-72) · [LMX adapter: text.lm2:10869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10869)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_db82fc500e67e2c2).

  <a id="reading-method-capi_db82fc500e67e2c2"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_wordbreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L10920)

  Устанавливает информацию о разбиении на слова для входной string UTF-8 .

  **Форма вызова [`set_wordbreaks_utf8`](../../docs/core_catalog/bindings/text.lm2#L10920):**

  ```lm2
  text.unicode\libunibreak\set_wordbreaks_utf8(input_s input_len input_lang input_brks)
  ```

  **Реализация C:** [wordbreak.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-477)

  Источник: [wordbreak.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-467) · [wordbreak.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-65) · [LMX adapter: text.lm2:10887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10887)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_970608ec0995ecb6).

  <a id="reading-method-capi_970608ec0995ecb6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

### Потоковые буферы и векторы

| Аргументы | Назначение и использование |
| --- | --- |
| `buffer`, `stream`, `vector`, `len`, `data`, `offset`, `length`, `ptr` | Потоковый буфер/вектор и добавляемые данные с длиной. Item_size задаёт размер элемента, chunk_size — рост хранения; enc/csdetect настраивает определение кодировки. |

- [`text.unicode\parserutils_buffer_append`](../../docs/core_catalog/bindings/text.lm2#L10091)

  Добавить данные в buffer memory

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_buffer_append`](../../docs/core_catalog/bindings/text.lm2#L10091):**

  ```lm2
  text.unicode\libparserutils\parserutils_buffer_append(input_buffer input_data input_len)
  ```

  **Реализация C:** [buffer.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-120)

  Источник: [buffer.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-112) · [buffer.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-31) · [LMX adapter: text.lm2:10080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10080)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_d21de8e81c08d6f6).

  <a id="reading-method-capi_d21de8e81c08d6f6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_buffer_appendv`](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.md#method-capi_1e156a884096905a)

  **Форма вызова `parserutils_buffer_appendv`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [buffer.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-144)

  Источник: [buffer.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-33) · [Описание LMX: netsurf_extra_libparserutils.lmx:46](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetsurf_extra_libparserutils.lmx&lang=ru#line-46) · [buffer.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_1e156a884096905a).

  <a id="reading-method-capi_1e156a884096905a"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_buffer_create`](../../docs/core_catalog/bindings/text.lm2#L10527)

  Создать buffer memory

  **Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неправильных parameter, PARSERUTILS_NOMEM при нехватке memory.

  **Форма вызова [`parserutils_buffer_create`](../../docs/core_catalog/bindings/text.lm2#L10527):**

  ```lm2
  text.unicode\libparserutils\parserutils_buffer_create(input_buffer)
  ```

  **Реализация C:** [buffer.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-23)

  Источник: [buffer.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-15) · [buffer.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-28) · [LMX adapter: text.lm2:10520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10520)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_a69a57eb940bae13).

  <a id="reading-method-capi_a69a57eb940bae13"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_buffer_destroy`](../../docs/core_catalog/bindings/text.lm2#L10422)

  Уничтожить buffer memory

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_buffer_destroy`](../../docs/core_catalog/bindings/text.lm2#L10422):**

  ```lm2
  text.unicode\libparserutils\parserutils_buffer_destroy(input_buffer)
  ```

  **Реализация C:** [buffer.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-55)

  Источник: [buffer.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-49) · [buffer.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-29) · [LMX adapter: text.lm2:10415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10415)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_b619cbe29f2671f5).

  <a id="reading-method-capi_b619cbe29f2671f5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_buffer_discard`](../../docs/core_catalog/bindings/text.lm2#L10124)

  Отбросить раздел buffer memory

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_buffer_discard`](../../docs/core_catalog/bindings/text.lm2#L10124):**

  ```lm2
  text.unicode\libparserutils\parserutils_buffer_discard(input_buffer input_offset input_len)
  ```

  **Реализация C:** [buffer.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-208)

  Источник: [buffer.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-200) · [buffer.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-37) · [LMX adapter: text.lm2:10114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10114)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_10d0a5d1797e2861).

  <a id="reading-method-capi_10d0a5d1797e2861"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_buffer_grow`](../../docs/core_catalog/bindings/text.lm2#L10429)

  Расширить объем пространства, выделенного для buffer memory.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_buffer_grow`](../../docs/core_catalog/bindings/text.lm2#L10429):**

  ```lm2
  text.unicode\libparserutils\parserutils_buffer_grow(input_buffer)
  ```

  **Реализация C:** [buffer.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-235)

  Источник: [buffer.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-229) · [buffer.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-40) · [LMX adapter: text.lm2:10415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10415)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_cb8a4a9f70641602).

  <a id="reading-method-capi_cb8a4a9f70641602"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_buffer_insert`](../../docs/core_catalog/bindings/text.lm2#L10109)

  Вставка данных в buffer memory

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_buffer_insert`](../../docs/core_catalog/bindings/text.lm2#L10109):**

  ```lm2
  text.unicode\libparserutils\parserutils_buffer_insert(input_buffer input_offset input_data input_len)
  ```

  **Реализация C:** [buffer.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-175)

  Источник: [buffer.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-166) · [buffer.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-35) · [LMX adapter: text.lm2:10096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10096)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_acf24a41f17c67d9).

  <a id="reading-method-capi_acf24a41f17c67d9"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_buffer_randomise`](../../docs/core_catalog/bindings/text.lm2#L10435)

  **Форма вызова [`parserutils_buffer_randomise`](../../docs/core_catalog/bindings/text.lm2#L10435):**

  ```lm2
  text.unicode\libparserutils\parserutils_buffer_randomise(input_buffer)
  ```

  **Реализация C:** [buffer.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-249)

  Источник: [buffer.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-42) · [LMX adapter: text.lm2:10415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10415)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_93d408d1105e17fa).

  <a id="reading-method-capi_93d408d1105e17fa"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_inputstream_advance`](../../docs/core_catalog/bindings/text.lm2#L10242)

  Переместить текущую позицию stream

  **Форма вызова [`parserutils_inputstream_advance`](../../docs/core_catalog/bindings/text.lm2#L10242):**

  ```lm2
  text.unicode\libparserutils\parserutils_inputstream_advance(input_stream input_bytes)
  ```

  **Реализация в заголовке:** [inputstream.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-151) · [LMX adapter: text.lm2:10235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10235)

  Источник: [inputstream.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-145) · [LMX adapter: text.lm2:10235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10235) · [inputstream.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-151) · [LMX adapter: text.lm2:10235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10235)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_2c34957c0bb6eecd).

  <a id="reading-method-capi_2c34957c0bb6eecd"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_inputstream_append`](../../docs/core_catalog/bindings/text.lm2#L10207)

  Добавить данные во input stream

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_inputstream_append`](../../docs/core_catalog/bindings/text.lm2#L10207):**

  ```lm2
  text.unicode\libparserutils\parserutils_inputstream_append(input_stream input_data input_len)
  ```

  **Реализация C:** [inputstream.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-169)

  Источник: [inputstream.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-161) · [inputstream.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-56) · [LMX adapter: text.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10196)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_7942889af8a252d3).

  <a id="reading-method-capi_7942889af8a252d3"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_inputstream_create`](../../docs/core_catalog/bindings/text.lm2#L9900)

  Создать input stream

  **Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory, PARSERUTILS_BADENCODING при неподдерживаемой кодировке

  Значение 0 определяется как источник кодирования с самым низким приоритетом (т. е. резервная кодировка по умолчанию). Помимо этого, никакая дальнейшая интерпретация источника кодирования не производится.

  **Форма вызова [`parserutils_inputstream_create`](../../docs/core_catalog/bindings/text.lm2#L9900):**

  ```lm2
  text.unicode\libparserutils\parserutils_inputstream_create(input_enc input_encsrc input_csdetect input_stream)
  ```

  **Реализация C:** [inputstream.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-59)

  Источник: [inputstream.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-43) · [inputstream.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-48) · [LMX adapter: text.lm2:9884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9884)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_4df13508fa7c1813).

  <a id="reading-method-capi_4df13508fa7c1813"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_inputstream_destroy`](../../docs/core_catalog/bindings/text.lm2#L10466)

  Уничтожить input stream

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_inputstream_destroy`](../../docs/core_catalog/bindings/text.lm2#L10466):**

  ```lm2
  text.unicode\libparserutils\parserutils_inputstream_destroy(input_stream)
  ```

  **Реализация C:** [inputstream.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-144)

  Источник: [inputstream.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-138) · [inputstream.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-52) · [LMX adapter: text.lm2:10459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10459)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_9cf443765e870cef).

  <a id="reading-method-capi_9cf443765e870cef"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_inputstream_insert`](../../docs/core_catalog/bindings/text.lm2#L10216)

  Вставить данные в stream в текущем местоположении

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_inputstream_insert`](../../docs/core_catalog/bindings/text.lm2#L10216):**

  ```lm2
  text.unicode\libparserutils\parserutils_inputstream_insert(input_stream input_data input_len)
  ```

  **Реализация C:** [inputstream.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-195)

  Источник: [inputstream.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-187) · [inputstream.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-60) · [LMX adapter: text.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10196)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_935aadb691a208c5).

  <a id="reading-method-capi_935aadb691a208c5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_inputstream_peek`](../../docs/core_catalog/bindings/text.lm2#L10265)

  Посмотрите на символ в stream, который начинается со offset byte от курсора.

  **Результат:** PARSERUTILS_OK — при успехе,
  _NEEDDATA — при достижении конца доступных входных данных,
  _EOF — при достижении конца всех входных данных,
  _BADENCODING — если входные данные невозможно декодировать,
  _NOMEM — при нехватке memory,
  _BADPARM — при неверных parameter.

  После того как курсор stream пройдёт символ, на который указывает результат этого вызова (то есть parserutils_inputstream_advance передвинет курсор за этот символ), действительность данных по возвращённому pointer больше не гарантируется. Поэтому разыменовывать pointer после того, как курсор прошёл соответствующие данные, — ошибка.

  **Форма вызова [`parserutils_inputstream_peek`](../../docs/core_catalog/bindings/text.lm2#L10265):**

  ```lm2
  text.unicode\libparserutils\parserutils_inputstream_peek(input_stream input_offset input_ptr input_length)
  ```

  **Реализация в заголовке:** [inputstream.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-91) · [LMX adapter: text.lm2:10247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10247)

  Источник: [inputstream.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-70) · [LMX adapter: text.lm2:10247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10247) · [inputstream.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-91) · [LMX adapter: text.lm2:10247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10247)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_4a25dca357aa3913).

  <a id="reading-method-capi_4a25dca357aa3913"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_inputstream_peek_slow`](../../docs/core_catalog/bindings/text.lm2#L10280)

  Медленная форма css_inputstream_peek.

  **Результат:** PARSERUTILS_OK — при успехе,
  _NEEDDATA — при достижении конца доступных входных данных,
  _EOF — при достижении конца всех входных данных,
  _BADENCODING — если входные данные невозможно декодировать,
  _NOMEM — при нехватке memory,
  _BADPARM — при неверных parameter.

  После того как курсор stream пройдёт символ, на который указывает результат этого вызова (то есть parserutils_inputstream_advance передвинет курсор за этот символ), действительность данных по возвращённому pointer больше не гарантируется. Поэтому разыменовывать pointer после того, как курсор прошёл соответствующие данные, — ошибка.

  **Форма вызова [`parserutils_inputstream_peek_slow`](../../docs/core_catalog/bindings/text.lm2#L10280):**

  ```lm2
  text.unicode\libparserutils\parserutils_inputstream_peek_slow(input_stream input_offset input_ptr input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Посмотрите на символ в stream, который начинается со offset byte от курсора (медленная версия).

  </details>

  **Реализация C:** [inputstream.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-232)

  Источник: [inputstream.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-211) · [inputstream.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-65) · [LMX adapter: text.lm2:10247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10247)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_b79a2aa160f8aa4c).

  <a id="reading-method-capi_b79a2aa160f8aa4c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_vector_append`](../../docs/core_catalog/bindings/text.lm2#L10322)

  Добавить элемент в вектор

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_vector_append`](../../docs/core_catalog/bindings/text.lm2#L10322):**

  ```lm2
  text.unicode\libparserutils\parserutils_vector_append(input_vector input_item)
  ```

  **Реализация C:** [vector.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-87)

  Источник: [vector.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-80) · [vector.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-28) · [LMX adapter: text.lm2:10313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10313)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_711ead8bf76592cd).

  <a id="reading-method-capi_711ead8bf76592cd"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_vector_clear`](../../docs/core_catalog/bindings/text.lm2#L10501)

  Очистить вектор

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_vector_clear`](../../docs/core_catalog/bindings/text.lm2#L10501):**

  ```lm2
  text.unicode\libparserutils\parserutils_vector_clear(input_vector)
  ```

  **Реализация C:** [vector.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-136)

  Источник: [vector.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-130) · [vector.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-30) · [LMX adapter: text.lm2:10494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10494)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_184c390952db5836).

  <a id="reading-method-capi_184c390952db5836"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_vector_create`](../../docs/core_catalog/bindings/text.lm2#L10366)

  Создать вектор

  **Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory

  **Форма вызова [`parserutils_vector_create`](../../docs/core_catalog/bindings/text.lm2#L10366):**

  ```lm2
  text.unicode\libparserutils\parserutils_vector_create(input_item_size input_chunk_size input_vector)
  ```

  **Реализация C:** [vector.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-35)

  Источник: [vector.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-25) · [vector.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-24) · [LMX adapter: text.lm2:10356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10356)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_08a182e582fef122).

  <a id="reading-method-capi_08a182e582fef122"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_vector_destroy`](../../docs/core_catalog/bindings/text.lm2#L10508)

  Уничтожить instance вектора

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_vector_destroy`](../../docs/core_catalog/bindings/text.lm2#L10508):**

  ```lm2
  text.unicode\libparserutils\parserutils_vector_destroy(input_vector)
  ```

  **Реализация C:** [vector.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-69)

  Источник: [vector.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-63) · [vector.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-26) · [LMX adapter: text.lm2:10494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10494)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_74e0c63baae83f74).

  <a id="reading-method-capi_74e0c63baae83f74"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_vector_get_length`](../../docs/core_catalog/bindings/text.lm2#L10336)

  Получите длину (в элементах) вектора.

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_vector_get_length`](../../docs/core_catalog/bindings/text.lm2#L10336):**

  ```lm2
  text.unicode\libparserutils\parserutils_vector_get_length(input_vector input_length)
  ```

  <a id="worked-capi_8c0aae38811a975b"></a>
  **Пример на LMX · `parserutils_vector_get_length`**

  Соберём входные данные для `parserutils_vector_get_length` в одном описании метода.

  ```lm2
  ReadParserutilsVectorGetLength:
      vector :@text.unicode\libparserutils\parserutils_vector
      length :@size_t
      return: text.unicode\libparserutils\parserutils_error
      run:
          return: text.unicode\libparserutils\parserutils_vector_get_length(vector length)
  ```

  При вызове `run` получим значение типа `parserutils_error`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [vector.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-175)

  Источник: [vector.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-168) · [vector.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-32) · [LMX adapter: text.lm2:10327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10327)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_8c0aae38811a975b).

  <a id="reading-method-capi_8c0aae38811a975b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_vector_peek`](../../docs/core_catalog/bindings/text.lm2#L10061)

  Просмотр элемента в векторе

  **Результат:** pointer на элемент или NULL, если его больше нет.

  **Форма вызова [`parserutils_vector_peek`](../../docs/core_catalog/bindings/text.lm2#L10061):**

  ```lm2
  text.unicode\libparserutils\parserutils_vector_peek(input_vector input_ctx)
  ```

  **Реализация C:** [vector.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-223)

  Источник: [vector.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-216) · [vector.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-36) · [LMX adapter: text.lm2:10052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10052)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_ab370ec5422c0da5).

  <a id="reading-method-capi_ab370ec5422c0da5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_vector_remove_last`](../../docs/core_catalog/bindings/text.lm2#L10515)

  Удалить последний элемент из вектора

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_vector_remove_last`](../../docs/core_catalog/bindings/text.lm2#L10515):**

  ```lm2
  text.unicode\libparserutils\parserutils_vector_remove_last(input_vector)
  ```

  **Реализация C:** [vector.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-155)

  Источник: [vector.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-149) · [vector.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-31) · [LMX adapter: text.lm2:10494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10494)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_185e653fa767d1be).

  <a id="reading-method-capi_185e653fa767d1be"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

### Широкие строки и вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `codepoint`, `s`, `str`, `src`, `dst` | Текст, кодовая точка или контекст codec. Encoding/decoding преобразует между кодовыми точками и байтами выбранной кодировки. |
| `len`, `lang`, `codepoint`, `brks`, `maxlen`, `count` | Длина текста и язык для определения границ; brks принимает классы разрывов. Off/nextoff/prevoff задают позиции обхода UTF-8; codepoint — отдельный символ. |
| `stack`, `maxlen`, `item`, `str1`, `str2`, `haystack`, `needle`, `wstr` | Стек элементов, широкие строки для сравнения/поиска или параметры численного разбора. Endp получает конец числа, topage/frompage выбирают кодовые страницы. |

- [`text.unicode\wcscmp`](../../docs/core_catalog/bindings/text.lm2#L11124)

  Сравните две широкие string с нулевым завершением.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_wcscmp`](../../docs/core_catalog/bindings/text.lm2#L11124):**

  ```lm2
  text.unicode\sdl\wcscmp(input_str1 input_str2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом значения wchar_t сравниваются только до тех пор, пока не встретится нулевой завершающий символ; его не волнует, имеет ли string правильный формат UTF-16 ( или UTF-32,
   в зависимости от размера wchar_t вашей платформы) или использует ли допустимые значения Unicode.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-840)

  Источник: [SDL_stdinc.h:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2870) · [LMX adapter: text.lm2:11106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11106) · [SDL_stdinc.h:2887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2887) · [LMX adapter: text.lm2:11106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f4a78867c528b5a7).

  <a id="reading-method-capi_f4a78867c528b5a7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\wcsdup`](../../docs/core_catalog/bindings/text.lm2#L11135)

  Выделить копию широкой string.

  **Результат:** pointer на вновь выделенную широкую string.

  **Форма вызова [`SDL_wcsdup`](../../docs/core_catalog/bindings/text.lm2#L11135):**

  ```lm2
  text.unicode\sdl\wcsdup(input_wstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом выделяется достаточно места для копии `wstr` с нулевым символом в конце, используя SDL_malloc, а затем копируется string в это пространство.

  Возвращенная string принадлежит вызывающей стороне и должна быть передана SDL_free, когда она больше не нужна.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-805)

  Источник: [SDL_stdinc.h:2807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2807) · [LMX adapter: text.lm2:11128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11128) · [SDL_stdinc.h:2823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2823) · [LMX adapter: text.lm2:11128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11128)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00adf299d92645d6).

  <a id="reading-method-capi_00adf299d92645d6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\wcslcat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b6bdd411022220bd)

  Объединение широких string.

  **Результат:** длина (в широких символах, без null terminator-терминатора) string в `dst` плюс длина `src`.

  **Форма вызова `SDL_wcslcat`:** Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function добавляет до `maxlen` - SDL_wcslen(dst) — широкие символы 1 от `src` до конца широкой string в `dst`, затем добавляет нулевой знак завершения.

  `src` и `dst` не должны перекрываться.

  Если `maxlen` - SDL_wcslen(dst) - 1 меньше или равно 0, то `dst` не изменяется.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_wcslcpy

  </details>

  **Реализация C:** [SDL_string.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-791)

  Источник: [SDL_stdinc.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2778) · [Описание LMX: platform_extra_sdl3.lmx:6399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6399) · [SDL_stdinc.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2805) · [Описание LMX: platform_extra_sdl3.lmx:6399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b6bdd411022220bd).

  <a id="reading-method-capi_b6bdd411022220bd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\wcslcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5a93a0f7c9fda842)

  Скопируйте широкую string.

  **Результат:** длина (широкими символами, исключая нулевой терминатор) `src`.

  **Форма вызова `SDL_wcslcpy`:** Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function копирует широкие символы `maxlen` - 1  из `src` в `dst`, а затем добавляет нулевой знак завершения.

  `src` и `dst` не должны перекрываться.

  Если `maxlen` равен 0, широкие символы не копируются и нулевой знак завершения не записывается.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_wcslcat

  </details>

  **Реализация C:** [SDL_string.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-776)

  Источник: [SDL_stdinc.h:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2751) · [Описание LMX: platform_extra_sdl3.lmx:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6401) · [SDL_stdinc.h:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2776) · [Описание LMX: platform_extra_sdl3.lmx:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a93a0f7c9fda842).

  <a id="reading-method-capi_5a93a0f7c9fda842"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\wcsncmp`](../../docs/core_catalog/bindings/text.lm2#L11278)

  Сравните две широкие string до числа значений wchar_t.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_wcsncmp`](../../docs/core_catalog/bindings/text.lm2#L11278):**

  ```lm2
  text.unicode\sdl\wcsncmp(input_str1 input_str2 input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом сравниваются только значения wchar_t; его не волнует, имеет ли string правильный формат UTF-16 ( или UTF-32,  в зависимости от размера wchar_t вашей платформы) или использует ли допустимые значения Unicode.

  Обратите внимание: хотя эта function предназначена для использования с UTF-16 ( или UTF-32, , в зависимости от определения wchar_t вашей платформы), она сравнивает необработанные значения wchar_t, а не кодовые точки Unicode: `maxlen` задает ограничение wchar_t! Если предел оказывается в середине последовательности UTF-16
  , состоящей из нескольких символов, сравнивается только часть последнего символа.

  `maxlen` указывает максимальное количество wchar_t для сравнения; если string соответствуют этому количеству широких символов (или оба соответствуют null terminator-терминатору до этого счетчика), они будут считаться равными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-856)

  Источник: [SDL_stdinc.h:2889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2889) · [LMX adapter: text.lm2:11257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11257) · [SDL_stdinc.h:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2918) · [LMX adapter: text.lm2:11257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11257)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_147056fcd3402bff).

  <a id="reading-method-capi_147056fcd3402bff"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\wcsnstr`](../../docs/core_catalog/bindings/text.lm2#L11253)

  Найдите в широкой string, содержащей до n символов, первый instance определенной подстроки.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_wcsnstr`](../../docs/core_catalog/bindings/text.lm2#L11253):**

  ```lm2
  text.unicode\sdl\wcsnstr(input_haystack input_needle input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск заканчивается, как только будет найдена запрошенная подстрока или нулевое значение признака конца string, или будет проверен широкий символ `maxlen`. Эту function можно использовать для широкой string без нулевого терминатора.

  Обратите внимание, что при этом ищутся string _wide characters_, а не _codepoints_, поэтому поиск неверных и неполных последовательностей UTF-16  разрешен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-815)

  Источник: [SDL_stdinc.h:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2845) · [LMX adapter: text.lm2:11243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11243) · [SDL_stdinc.h:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2868) · [LMX adapter: text.lm2:11243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11243)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97897331e4104cd3).

  <a id="reading-method-capi_97897331e4104cd3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\wcsstr`](../../docs/core_catalog/bindings/text.lm2#L11102)

  Найдите в широкой string первый instance определенной подстроки.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_wcsstr`](../../docs/core_catalog/bindings/text.lm2#L11102):**

  ```lm2
  text.unicode\sdl\wcsstr(input_haystack input_needle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск заканчивается, как только будет найдена запрошенная подстрока или null terminator-терминатор, завершающий string.

  Обратите внимание, что при этом ищутся string _wide characters_, а не _codepoints_, поэтому поиск неверных и неполных последовательностей UTF-16  разрешен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-831)

  Источник: [SDL_stdinc.h:2825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2825) · [LMX adapter: text.lm2:11094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11094) · [SDL_stdinc.h:2843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2843) · [LMX adapter: text.lm2:11094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11094)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef21f7e5b5e7854a).

  <a id="reading-method-capi_ef21f7e5b5e7854a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\wcstol`](../../docs/core_catalog/bindings/text.lm2#L11296)

  Разберите `long` по широкой string.

  **Результат:** проанализированный `long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_wcstol`](../../docs/core_catalog/bindings/text.lm2#L11296):**

  ```lm2
  text.unicode\sdl\wcstol(input_str input_endp input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `str` начинается с пробелов, то эти пробельные символы пропускаются перед попыткой анализа числа.

  Если проанализированное число не помещается в `long`, результат ограничивается минимальным и максимальным представимыми значениями `long`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strtol

  </details>

  **Реализация C:** [SDL_string.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-912)

  Источник: [SDL_stdinc.h:2992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2992) · [LMX adapter: text.lm2:11283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11283) · [SDL_stdinc.h:3017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3017) · [LMX adapter: text.lm2:11283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbfe64c20694616d).

  <a id="reading-method-capi_dbfe64c20694616d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.unicode\xlate_close`](../../docs/core_catalog/bindings/text.lm2#L9525)

  Закройте handle перевода кодовой страницы.

  **Форма вызова [`apr_xlate_close`](../../docs/core_catalog/bindings/text.lm2#L9525):**

  ```lm2
  text.unicode\apr_util\xlate_close(input_convset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Верните APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

  </details>

  **Реализация C — варианты исходников:** [xlate.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-420) · [xlate.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-455)

  Источник: [apr_xlate.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-149) · [LMX adapter: text.lm2:9519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9519) · [apr_xlate.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-156) · [LMX adapter: text.lm2:9519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9519)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9754210f03d3130e).

  <a id="reading-method-capi_9754210f03d3130e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\xlate_open`](../../docs/core_catalog/bindings/text.lm2#L9514)

  Настройте преобразование текста из одной кодировки в другую.

  **Форма вызова [`apr_xlate_open`](../../docs/core_catalog/bindings/text.lm2#L9514):**

  ```lm2
  text.unicode\apr_util\xlate_open(input_convset input_topage input_frompage input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Укажите APR_DEFAULT_CHARSET для одного из имен кодировки, чтобы указать кодировку исходного кода во время компиляции.  Это полезно, если в исходном коде есть литеральные string, которые необходимо перевести в соответствии с кодировкой исходного кода.
  APR_DEFAULT_CHARSET бесполезен, если исходный код вызывающего объекта не был закодирован в той же кодировке, что и APR во время компиляции.

  Укажите APR_LOCALE_CHARSET для одного из имен кодировки, чтобы указать кодировку текущей локали.

  Возвращайте APR_EINVAL, если не удается получить конверт, или APR_ENOTIMPL, если перекодирование кодировки вообще недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

  </details>

  **Реализация C — варианты исходников:** [xlate.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-198) · [xlate.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-427)

  Источник: [apr_xlate.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-41) · [LMX adapter: text.lm2:9503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9503) · [apr_xlate.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-66) · [LMX adapter: text.lm2:9503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9503)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3adafe90012d66e6).

  <a id="reading-method-capi_3adafe90012d66e6"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\xlate_sb_get`](../../docs/core_catalog/bindings/text.lm2#L9485)

  Узнайте, является ли указанное преобразование однобайтовым.

  **Форма вызова [`apr_xlate_sb_get`](../../docs/core_catalog/bindings/text.lm2#L9485):**

  ```lm2
  text.unicode\apr_util\xlate_sb_get(input_convset input_onoff)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Верните APR_ENOTIMPL, если перекодирование кодировки недоступно в этом instance apr-util (т. е. APR_HAS_XLATE не определено).

  </details>

  **Реализация C — варианты исходников:** [xlate.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-277) · [xlate.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=ru#line-435)

  Источник: [apr_xlate.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-84) · [LMX adapter: text.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9477) · [apr_xlate.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=ru#line-93) · [LMX adapter: text.lm2:9477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9477)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_26558b64b2b7c8b6).

  <a id="reading-method-capi_26558b64b2b7c8b6"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\init_linebreak`](../../docs/core_catalog/bindings/text.lm2#L10967)

  Ничего не делает. Это сохранено для двоичной совместимости.

  **Форма вызова [`init_linebreak`](../../docs/core_catalog/bindings/text.lm2#L10967):**

  ```lm2
  text.unicode\libunibreak\init_linebreak()
  ```

  **Реализация C:** [linebreak.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-548)

  Источник: [linebreak.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-545) · [linebreak.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-65) · [LMX adapter: text.lm2:10956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10956)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_d24606064a58768e).

  <a id="reading-method-capi_d24606064a58768e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\init_wordbreak`](../../docs/core_catalog/bindings/text.lm2#L10973)

  Инициализирует внутренние компоненты wordbreak. В настоящее время он ничего не делает, но может это сделать в будущем.

  **Форма вызова [`init_wordbreak`](../../docs/core_catalog/bindings/text.lm2#L10973):**

  ```lm2
  text.unicode\libunibreak\init_wordbreak()
  ```

  **Реализация C:** [wordbreak.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-63)

  Источник: [wordbreak.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-59) · [wordbreak.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-64) · [LMX adapter: text.lm2:10956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10956)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_4de5968266451706).

  <a id="reading-method-capi_4de5968266451706"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\is_line_breakable`](../../docs/core_catalog/bindings/text.lm2#L10952)

  Сообщает, может ли произойти разрыв строки между двумя символами Юникода. Это function-оболочка, предоставляющая простой интерфейс. Вообще говоря, вместо этого лучше использовать #set_linebreaks_utf32, поскольку сложные случаи совмещения знаков, пробелов и т. д. не могут быть корректно обработаны.

  **Результат:** один из #LINEBREAK_MUSTBREAK, #LINEBREAK_ALLOWBREAK,
  #LINEBREAK_NOBREAK или #LINEBREAK_INSIDEACHAR

  **Форма вызова [`is_line_breakable`](../../docs/core_catalog/bindings/text.lm2#L10952):**

  ```lm2
  text.unicode\libunibreak\is_line_breakable(input_char1 input_char2 input_lang)
  ```

  **Реализация C:** [linebreak.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1656)

  Источник: [linebreak.c:1643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1643) · [linebreak.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-76) · [LMX adapter: text.lm2:10940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10940)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_2478e5bc67112c89).

  <a id="reading-method-capi_2478e5bc67112c89"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswalnum`](../../docs/core_catalog/bindings/text.lm2#L9577)

  **Форма вызова [`lmx_ea_iswalnum`](../../docs/core_catalog/bindings/text.lm2#L9577):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswalnum(input_codepoint)
  ```

  <a id="worked-capi_6eeefe0602ba068d"></a>
  **Пример на LMX · `lmx_ea_iswalnum`**

  Проверим, допустима ли цифра «7» в поле, которое принимает только буквы и цифры. Её кодовая точка равна 55.

  ```lm2
  point :text.unicode\ea_libc\lmx_ea_wint_t 55
  int:
      classification := text.unicode\ea_libc\lmx_ea_iswalnum(point)
      allowed := classification != 0
  ```

  Для «7» результат проверки ненулевой, поэтому `allowed` равно 1. Точное ненулевое значение сравнивать с единицей не требуется.

  **Реализация C:** [iswalnum.c:3 (iswalnum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalnum.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-82) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6eeefe0602ba068d).

  <a id="reading-method-capi_6eeefe0602ba068d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswblank`](../../docs/core_catalog/bindings/text.lm2#L9589)

  **Форма вызова [`lmx_ea_iswblank`](../../docs/core_catalog/bindings/text.lm2#L9589):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswblank(input_codepoint)
  ```

  **Реализация C:** [iswblank.c:4 (iswblank)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswblank.c&lang=ru#line-4)

  Источник: [lmx_ea_libc.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-84) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6962c9adda983a8a).

  <a id="reading-method-capi_6962c9adda983a8a"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswcntrl`](../../docs/core_catalog/bindings/text.lm2#L9595)

  **Форма вызова [`lmx_ea_iswcntrl`](../../docs/core_catalog/bindings/text.lm2#L9595):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswcntrl(input_codepoint)
  ```

  **Реализация C:** [iswcntrl.c:3 (iswcntrl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswcntrl.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-85) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4c4d278fdc6084fe).

  <a id="reading-method-capi_4c4d278fdc6084fe"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswgraph`](../../docs/core_catalog/bindings/text.lm2#L9607)

  **Форма вызова [`lmx_ea_iswgraph`](../../docs/core_catalog/bindings/text.lm2#L9607):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswgraph(input_codepoint)
  ```

  **Реализация C:** [iswgraph.c:3 (iswgraph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswgraph.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-87) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_2807173db2507c60).

  <a id="reading-method-capi_2807173db2507c60"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswprint`](../../docs/core_catalog/bindings/text.lm2#L9619)

  **Форма вызова [`lmx_ea_iswprint`](../../docs/core_catalog/bindings/text.lm2#L9619):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswprint(input_codepoint)
  ```

  **Реализация C:** [iswprint.c:10 (iswprint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswprint.c&lang=ru#line-10)

  Источник: [lmx_ea_libc.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-89) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_1829053fbb0edc07).

  <a id="reading-method-capi_1829053fbb0edc07"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\lmx_ea_iswpunct`](../../docs/core_catalog/bindings/text.lm2#L9625)

  **Форма вызова [`lmx_ea_iswpunct`](../../docs/core_catalog/bindings/text.lm2#L9625):**

  ```lm2
  text.unicode\ea_libc\lmx_ea_iswpunct(input_codepoint)
  ```

  **Реализация C:** [iswpunct.c:7 (iswpunct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswpunct.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-90) · [LMX adapter: text.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_324696f2076e537b).

  <a id="reading-method-capi_324696f2076e537b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unicode\parserutils_error_from_string`](../../docs/core_catalog/bindings/text.lm2#L9879)

  Преобразование string в значение ошибки parserutils

  **Результат:** error code или PARSERUTILS_OK, если неизвестен.

  **Форма вызова [`parserutils_error_from_string`](../../docs/core_catalog/bindings/text.lm2#L9879):**

  ```lm2
  text.unicode\libparserutils\parserutils_error_from_string(input_str input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование строкового представления имени ошибки в error code parserutils.

  </details>

  **Реализация C:** [errors.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-59)

  Источник: [errors.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-52) · [errors.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Ferrors.h&lang=ru#line-32) · [LMX adapter: text.lm2:9870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9870)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_99e3cf4a3252993f).

  <a id="reading-method-capi_99e3cf4a3252993f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_error_to_string`](../../docs/core_catalog/bindings/text.lm2#L10410)

  Преобразование значения ошибки parserutils в string

  **Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

  **Форма вызова [`parserutils_error_to_string`](../../docs/core_catalog/bindings/text.lm2#L10410):**

  ```lm2
  text.unicode\libparserutils\parserutils_error_to_string(input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование error code parserutils в string

  </details>

  **Реализация C:** [errors.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

  Источник: [errors.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-12) · [errors.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Ferrors.h&lang=ru#line-30) · [LMX adapter: text.lm2:10403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10403)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_63e55d793af8587b).

  <a id="reading-method-capi_63e55d793af8587b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_stack_create`](../../docs/core_catalog/bindings/text.lm2#L10351)

  Создать stack

  **Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неправильных parameter PARSERUTILS_NOMEM при нехватке memory

  **Форма вызова [`parserutils_stack_create`](../../docs/core_catalog/bindings/text.lm2#L10351):**

  ```lm2
  text.unicode\libparserutils\parserutils_stack_create(input_item_size input_chunk_size input_stack)
  ```

  **Реализация C:** [stack.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-35)

  Источник: [stack.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-25) · [stack.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=ru#line-24) · [LMX adapter: text.lm2:10341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10341)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_9ff3080f9aa1aa5d).

  <a id="reading-method-capi_9ff3080f9aa1aa5d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_stack_destroy`](../../docs/core_catalog/bindings/text.lm2#L10478)

  Уничтожить instance stack

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_stack_destroy`](../../docs/core_catalog/bindings/text.lm2#L10478):**

  ```lm2
  text.unicode\libparserutils\parserutils_stack_destroy(input_stack)
  ```

  **Реализация C:** [stack.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-69)

  Источник: [stack.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-63) · [stack.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=ru#line-26) · [LMX adapter: text.lm2:10471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10471)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_ef8677069caf987b).

  <a id="reading-method-capi_ef8677069caf987b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_stack_get_current`](../../docs/core_catalog/bindings/text.lm2#L10489)

  Получить pointer на текущий элемент в stack

  **Результат:** pointer на элемент в stack или NULL, если его нет.

  **Форма вызова [`parserutils_stack_get_current`](../../docs/core_catalog/bindings/text.lm2#L10489):**

  ```lm2
  text.unicode\libparserutils\parserutils_stack_get_current(input_stack)
  ```

  **Реализация C:** [stack.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-151)

  Источник: [stack.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-145) · [stack.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=ru#line-32) · [LMX adapter: text.lm2:10482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10482)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_911edf4d67cb15ec).

  <a id="reading-method-capi_911edf4d67cb15ec"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_stack_pop`](../../docs/core_catalog/bindings/text.lm2#L10308)

  Вытащить элемент из stack

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_stack_pop`](../../docs/core_catalog/bindings/text.lm2#L10308):**

  ```lm2
  text.unicode\libparserutils\parserutils_stack_pop(input_stack input_item)
  ```

  **Реализация C:** [stack.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-126)

  Источник: [stack.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-119) · [stack.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=ru#line-30) · [LMX adapter: text.lm2:10299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10299)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_62acb99751c38669).

  <a id="reading-method-capi_62acb99751c38669"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\parserutils_stack_push`](../../docs/core_catalog/bindings/text.lm2#L10294)

  Поместите элемент в stack

  **Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

  **Форма вызова [`parserutils_stack_push`](../../docs/core_catalog/bindings/text.lm2#L10294):**

  ```lm2
  text.unicode\libparserutils\parserutils_stack_push(input_stack input_item)
  ```

  **Реализация C:** [stack.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-87)

  Источник: [stack.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-80) · [stack.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=ru#line-28) · [LMX adapter: text.lm2:10285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10285)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#method-capi_8ab6e302a470f631).

  <a id="reading-method-capi_8ab6e302a470f631"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_linebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L10816)

  Устанавливает информацию о разрыве строки для входной строки UTF-16 .

  **Форма вызова [`set_linebreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L10816):**

  ```lm2
  text.unicode\libunibreak\set_linebreaks_utf16(input_s input_len input_lang input_brks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: #set_linebreaks для примечания о `lang.`.

  </details>

  **Реализация C:** [linebreak.c:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1589)

  Источник: [linebreak.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1578) · [linebreak.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-68) · [LMX adapter: text.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10793)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_f06785d5966c5853).

  <a id="reading-method-capi_f06785d5966c5853"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_linebreaks_utf16_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L10789)

  Устанавливает информацию о разрыве строки для входной строки UTF-16 .

  **Результат:** Количество заполненных записей в brks. Это равно количеству кодовых точек в исходной string.

  **Форма вызова [`set_linebreaks_utf16_per_code_point`](../../docs/core_catalog/bindings/text.lm2#L10789):**

  ```lm2
  text.unicode\libunibreak\set_linebreaks_utf16_per_code_point(input_s input_len input_lang input_brks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: #set_linebreaks для примечания о `lang.`.

  </details>

  **Реализация C:** [linebreak.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1612)

  Источник: [linebreak.c:1599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1599) · [linebreak.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-74) · [LMX adapter: text.lm2:10775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10775)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_f8eac6bcfe9283d7).

  <a id="reading-method-capi_f8eac6bcfe9283d7"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_linebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L10854)

  Устанавливает информацию о разрыве строки для входной строки UTF-32 .

  **Форма вызова [`set_linebreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L10854):**

  ```lm2
  text.unicode\libunibreak\set_linebreaks_utf32(input_s input_len input_lang input_brks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: #set_linebreaks для примечания о `lang.`.

  </details>

  **Реализация C:** [linebreak.c:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1633)

  Источник: [linebreak.c:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.c&lang=ru#line-1622) · [linebreak.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Flinebreak.h&lang=ru#line-70) · [LMX adapter: text.lm2:10831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10831)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_064a12979df5095d).

  <a id="reading-method-capi_064a12979df5095d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_wordbreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L10826)

  Устанавливает информацию о разбиении на слова для входной string UTF-16 .

  **Форма вызова [`set_wordbreaks_utf16`](../../docs/core_catalog/bindings/text.lm2#L10826):**

  ```lm2
  text.unicode\libunibreak\set_wordbreaks_utf16(input_s input_len input_lang input_brks)
  ```

  **Реализация C:** [wordbreak.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-497)

  Источник: [wordbreak.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-487) · [wordbreak.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-67) · [LMX adapter: text.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10793)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_cb2d23e092c29375).

  <a id="reading-method-capi_cb2d23e092c29375"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\set_wordbreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L10864)

  Устанавливает информацию о разбиении на слова для входной string UTF-32 .

  **Форма вызова [`set_wordbreaks_utf32`](../../docs/core_catalog/bindings/text.lm2#L10864):**

  ```lm2
  text.unicode\libunibreak\set_wordbreaks_utf32(input_s input_len input_lang input_brks)
  ```

  **Реализация C:** [wordbreak.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-517)

  Источник: [wordbreak.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.c&lang=ru#line-507) · [wordbreak.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Fwordbreak.h&lang=ru#line-69) · [LMX adapter: text.lm2:10831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10831)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_7f28fbd1caf64b93).

  <a id="reading-method-capi_7f28fbd1caf64b93"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.unicode\ub_bsearch`](../../docs/core_catalog/bindings/text.lm2#L10935)

  **Форма вызова [`ub_bsearch`](../../docs/core_catalog/bindings/text.lm2#L10935):**

  ```lm2
  text.unicode\libunibreak\ub_bsearch(input_ch input_ptr input_count input_size)
  ```

  **Реализация в заголовке:** [unibreakdef.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-65) · [LMX adapter: text.lm2:10925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10925)

  Источник: [unibreakdef.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibunibreak%2Fsrc%2Funibreakdef.h&lang=ru#line-65) · [LMX adapter: text.lm2:10925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10925)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_1e391efbb488d9ac).

  <a id="reading-method-capi_1e391efbb488d9ac"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

<a id="example-capi_2478e5bc67112c89"></a>
#### Пример на LMX · `is_line_breakable`

Разрешён ли перенос строки между буквами a и b? Передадим их коды Unicode 97 и 98. Пустой указатель языка задаёт общие правила.

```lm2
BetweenLetters:
    const: language :@char
    return: int
    run:
        left :text.unicode\libunibreak\utf32_t 97
        right :text.unicode\libunibreak\utf32_t 98
        return: text.unicode\libunibreak\is_line_breakable(left right language)
```

Код 2 запрещает перенос. При обычной вёрстке эти буквы останутся на одной строке.

[`is_line_breakable`](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#method-capi_2478e5bc67112c89) · [Исходные данные](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lm2#L56) · [Проверка вызова](../../docs/core_catalog/bindings/text_hash_extra_libunibreak.help.lm2#L70)

**Практические примеры**

- [Найти границы видимых символов](../../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#scenario-more_data_unibreak_graphemes)
