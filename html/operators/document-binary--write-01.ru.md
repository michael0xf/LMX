# Кодирование и запись — 1

Кодирование и запись — библиотеки Apache APR, Apache APR-util, CMP, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L644) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L38) | Преобразование двоичных данных в Base64 и другие текстовые представления. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L547) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L8297) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L15115) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

<a id="purpose-write"></a>
## Кодирование и запись

Кодер последовательно записывает значения и границы контейнеров. После массива или map закрывают его вложенность, затем завершают кодирование и получают фактический диапазон выходных байтов.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `szLabel`, `nLabel` | Метка поля map: szLabel задаёт строковую метку, nLabel — целочисленную. Варианты FromMap/InMap/ToMap используют её вместо последовательного выбора поля. |
| `Bytes`, `dNum`, `fNum`, `nNum`, `uNum`, `b`, `Text`, `szString` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `uAmount` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uTagRequirement`, `uMajorType` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |
| `parentEncoder`, `containerEncoder` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L11263)

  Вместо этого используйте QCBOREncode_AddTB64TextToMapSZ().

  **Форма вызова [`QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L11263):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64TextToMap(input_pCtx input_szLabel input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3756)

  Источник: [qcbor_encode.h:2426](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2426) · [qcbor_encode.h:2428](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2428)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7ba1112261d1cc6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddB64TextToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2428)

- [`document\binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12172)

  Вместо этого используйте QCBOREncode_AddTB64TextToMapN().

  **Форма вызова [`QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12172):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64TextToMapN(input_pCtx input_nLabel input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3764)

  Источник: [qcbor_encode.h:2430](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2430) · [qcbor_encode.h:2432](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2432)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3b823661a0dadfe3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddB64TextToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2432)

- [`document\binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11271)

  Вместо этого используйте QCBOREncode_AddTB64URLTextToMapSZ().

  **Форма вызова [`QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11271):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64URLTextToMap(input_pCtx input_szLabel input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3811)

  Источник: [qcbor_encode.h:2438](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2438) · [qcbor_encode.h:2440](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2440)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_121a34921b0888d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddB64URLTextToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2440)

- [`document\binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12180)

  Вместо этого используйте QCBOREncode_AddTB64URLTextToMapN().

  **Форма вызова [`QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12180):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64URLTextToMapN(input_pCtx input_nLabel input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3822)

  Источник: [qcbor_encode.h:2444](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2444) · [qcbor_encode.h:2446](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2446)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1c1b9df43a2c9bf8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddB64URLTextToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2446)

- [`document\binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L11441)

  Вместо этого используйте QCBOREncode_AddTBigFloatBigNumToMapSZ().

  **Форма вызова [`QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L11441):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatBigNumToMap(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3632)

  Источник: [qcbor_encode.h:2393](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2393) · [qcbor_encode.h:2395](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2395)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_37ca9dadc56ab263).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBigFloatBigNumToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2395)

- [`document\binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12326)

  Вместо этого используйте QCBOREncode_AddTBigFloatBigNumToMapN().

  **Форма вызова [`QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12326):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3647)

  Источник: [qcbor_encode.h:2401](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2401) · [qcbor_encode.h:2403](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2403)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8cc94a0cb03f6ac6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBigFloatBigNumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2403)

- [`document\binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11633)

  Вместо этого используйте QCBOREncode_AddTBigFloatToMapSZ().

  **Форма вызова [`QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11633):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatToMap(input_pCtx input_szLabel input_nMantissa input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3538)

  Источник: [qcbor_encode.h:2372](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2372) · [qcbor_encode.h:2374](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2374)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_27d3ed680c38701d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBigFloatToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2374)

- [`document\binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12480)

  Вместо этого используйте QCBOREncode_AddTBigFloatToMapN().

  **Форма вызова [`QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12480):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatToMapN(input_pCtx input_nLabel input_nMantissa input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3551)

  Источник: [qcbor_encode.h:2379](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2379) · [qcbor_encode.h:2381](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2381)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2ddc351002304c94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBigFloatToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2381)

- [`document\binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L11305)

  Вместо этого используйте QCBOREncode_AddTBinaryUUIDToMapSZ().

  **Форма вызова [`QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L11305):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBinaryUUIDToMap(input_pCtx input_szLabel input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3155)

  Источник: [qcbor_encode.h:2284](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2284) · [qcbor_encode.h:2286](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2286)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f96b159b6b25f8b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBinaryUUIDToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2286)

- [`document\binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12214)

  Вместо этого используйте QCBOREncode_AddTBinaryUUIDToMapN().

  **Форма вызова [`QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12214):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBinaryUUIDToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3163)

  Источник: [qcbor_encode.h:2288](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2288) · [qcbor_encode.h:2290](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2290)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fdfa761053be03b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBinaryUUIDToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2290)

- [`document\binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L11647)

  Вместо этого используйте QCBOREncode_AddBoolToMapSZ().

  **Форма вызова [`QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L11647):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBoolToMap(input_pCtx input_szLabel input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4085)

  Источник: [qcbor_encode.h:2498](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2498) · [qcbor_encode.h:2500](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2500)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0ed7036221e72333).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBoolToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2500)

- [`document\binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L12493)

  **Форма вызова [`QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L12493):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBoolToMapN(input_pCtx input_nLabel input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4091)

  Источник: [qcbor_encode.h:1557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1557)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5a9877ad6416b160).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBoolToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1557)

- [`document\binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11654)

  **Форма вызова [`QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11654):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBoolToMapSZ(input_pCtx input_szLabel input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4078)

  Источник: [qcbor_encode.h:1554](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1554)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0053932039d23dda).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBoolToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1554)

- [`document\binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L11312)

  **Форма вызова [`QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L11312):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesLenOnlyToMap(input_pCtx input_szLabel input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3099)

  Источник: [qcbor_encode.h:2666](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2666)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8da220cfb562480a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBytesLenOnlyToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2666)

- [`document\binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L12221)

  **Форма вызова [`QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L12221):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesLenOnlyToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3108)

  Источник: [qcbor_encode.h:2671](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2671)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b2b48ccfc2b1282e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBytesLenOnlyToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2671)

- [`document\binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L11320)

  Вместо этого используйте QCBOREncode_AddBytesToMapSZ().

  **Форма вызова [`QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L11320):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesToMap(input_pCtx input_szLabel input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3058)

  Источник: [qcbor_encode.h:2276](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2276) · [qcbor_encode.h:2278](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2278)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b183e9e1084f0b3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBytesToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2278)

- [`document\binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L12228)

  **Форма вызова [`QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L12228):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3064)

  Источник: [qcbor_encode.h:888](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L888)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_719be8c075a64963).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBytesToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L888)

- [`document\binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11327)

  **Форма вызова [`QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11327):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesToMapSZ(input_pCtx input_szLabel input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3049)

  Источник: [qcbor_encode.h:885](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L885)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f436095f1c2aca57).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBytesToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L885)

- [`document\binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L11582)

  Вместо этого используйте QCBOREncode_AddTDateEpochToMapSZ().

  **Форма вызова [`QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L11582):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateEpochToMap(input_pCtx input_szLabel input_nDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2991)

  Источник: [qcbor_encode.h:2268](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2268) · [qcbor_encode.h:2270](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2270)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_16382eae73da181b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDateEpochToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2270)

- [`document\binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12411)

  Вместо этого используйте QCBOREncode_AddTDateEpochToMapN().

  **Форма вызова [`QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12411):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateEpochToMapN(input_pCtx input_nLabel input_nDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3000)

  Источник: [qcbor_encode.h:2272](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2272) · [qcbor_encode.h:2274](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2274)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_035901e701535699).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDateEpochToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2274)

- [`document\binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11455)

  Вместо этого используйте QCBOREncode_AddTDateStringToMapSZ().

  **Форма вызова [`QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11455):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateStringToMap(input_pCtx input_szLabel input_szDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3978)

  Источник: [qcbor_encode.h:2486](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2486) · [qcbor_encode.h:2488](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2488)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3fc331892ef1abe2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDateStringToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2488)

- [`document\binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12340)

  Вместо этого используйте QCBOREncode_AddTDateStringToMapN.

  **Форма вызова [`QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12340):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateStringToMapN(input_pCtx input_nLabel input_szDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3986)

  Источник: [qcbor_encode.h:2492](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2492) · [qcbor_encode.h:2494](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2494)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0344642129de2da8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDateStringToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2494)

- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12309)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNumToMapN().

  **Форма вызова [`QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12309):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3466)

  Источник: [qcbor_encode.h:2358](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2358) · [qcbor_encode.h:2360](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2360)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3ce5209b9d31312a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDecimalFractionBigNumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2360)

- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11424)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNumToMapSZ().

  **Форма вызова [`QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11424):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3451)

  Источник: [qcbor_encode.h:2350](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2350) · [qcbor_encode.h:2352](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2352)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_44f8bfbd2287a318).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDecimalFractionBigNumToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2352)

- [`document\binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L11618)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionToMapSZ().

  **Форма вызова [`QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L11618):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionToMap(input_pCtx input_szLabel input_nMantissa input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3357)

  Источник: [qcbor_encode.h:2329](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2329) · [qcbor_encode.h:2331](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2331)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7a7cb70cfd82e704).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDecimalFractionToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2331)

- [`document\binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12465)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionToMapN().

  **Форма вызова [`QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12465):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionToMapN(input_pCtx input_nLabel input_nMantissa input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3370)

  Источник: [qcbor_encode.h:2336](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2336) · [qcbor_encode.h:2338](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2338)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b0ed83355d8a7fbf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDecimalFractionToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2338)

- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11510)

  Вместо этого используйте QCBOREncode_AddDoubleNoPreferredToMapSZ().

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11510):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMap(input_pCtx input_szLabel input_dNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2909)

  Источник: [qcbor_encode.h:2255](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2255) · [qcbor_encode.h:2257](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2257)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a50fb9c72b6b14b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDoubleNoPreferredToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2257)

- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12365)

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12365):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapN(input_pCtx input_nLabel input_dNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2915)

  Источник: [qcbor_encode.h:720](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L720)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e7c6824ddc443109).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDoubleNoPreferredToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L720)

- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11517)

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11517):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapSZ(input_pCtx input_szLabel input_dNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2900)

  Источник: [qcbor_encode.h:717](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L717)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_01747b87feefaf81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDoubleNoPreferredToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L717)

- [`document\binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L11525)

  Вместо этого используйте QCBOREncode_AddDoubleToMapSZ().

  **Форма вызова [`QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L11525):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleToMap(input_pCtx input_szLabel input_dNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2850)

  Источник: [qcbor_encode.h:2247](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2247) · [qcbor_encode.h:2249](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ad97eb14f1dd8dfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDoubleToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2249)

- [`document\binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12372)

  **Форма вызова [`QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12372):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleToMapN(input_pCtx input_nLabel input_dNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2856)

  Источник: [qcbor_encode.h:673](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L673)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_df866b18f70bbfd8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDoubleToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L673)

- [`document\binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11532)

  **Форма вызова [`QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11532):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleToMapSZ(input_pCtx input_szLabel input_dNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2841)

  Источник: [qcbor_encode.h:670](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L670)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_de62b74a3fea9251).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDoubleToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L670)

- [`document\binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L11340)

  Вместо этого используйте QCBOREncode_AddEncodedToMapSZ().

  **Форма вызова [`QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L11340):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncodedToMap(input_pCtx input_szLabel input_Encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4334)

  Источник: [qcbor_encode.h:2538](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2538) · [qcbor_encode.h:2540](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2540)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2a8f5b6a50d16cbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddEncodedToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2540)

- [`document\binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L12240)

  **Форма вызова [`QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L12240):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncodedToMapN(input_pCtx input_nLabel input_Encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4340)

  Источник: [qcbor_encode.h:1973](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1973)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_90cfce567cc18a69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddEncodedToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1973)

- [`document\binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11347)

  **Форма вызова [`QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11347):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncodedToMapSZ(input_pCtx input_szLabel input_Encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4325)

  Источник: [qcbor_encode.h:1970](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1970)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_164ad9d8effa5cb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddEncodedToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1970)

- [`document\binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11546)

  Вместо этого используйте QCBOREncode_AddFloatNoPreferredToMapSZ().

  **Форма вызова [`QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11546):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMap(input_pCtx input_szLabel input_fNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2933)

  Источник: [qcbor_encode.h:2259](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2259) · [qcbor_encode.h:2261](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2261)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_93aa7cc12143f2de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddFloatNoPreferredToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2261)

- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12397)

  **Форма вызова [`QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12397):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapN(input_pCtx input_nLabel input_fNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2939)

  Источник: [qcbor_encode.h:744](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L744)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51e6c154aa3ab369).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddFloatNoPreferredToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L744)

- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11553)

  **Форма вызова [`QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11553):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapSZ(input_pCtx input_szLabel input_fNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2924)

  Источник: [qcbor_encode.h:741](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a95d01768ccc2e78).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddFloatNoPreferredToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L741)

- [`document\binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11561)

  Вместо этого используйте QCBOREncode_AddFloatToMapSZ().

  **Форма вызова [`QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11561):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatToMap(input_pCtx input_szLabel input_fNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2885)

  Источник: [qcbor_encode.h:2251](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2251) · [qcbor_encode.h:2253](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2253)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_19607bfd5af0e6f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddFloatToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2253)

- [`document\binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12385)

  **Форма вызова [`QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12385):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatToMapN(input_pCtx input_nLabel input_dNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2891)

  Источник: [qcbor_encode.h:696](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L696)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3502ecff52828ed9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddFloatToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L696)

- [`document\binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11568)

  **Форма вызова [`QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11568):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatToMapSZ(input_pCtx input_szLabel input_fNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2876)

  Источник: [qcbor_encode.h:693](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L693)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_344730ac5fbda747).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddFloatToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L693)

- [`document\binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11595)

  Вместо этого используйте QCBOREncode_AddInt64ToMapSZ().

  **Форма вызова [`QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11595):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64ToMap(input_pCtx input_szLabel input_nNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2693)

  Источник: [qcbor_encode.h:2230](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2230) · [qcbor_encode.h:2232](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2232)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_780cfb63070e7bf0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddInt64ToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2232)

- [`document\binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12423)

  **Форма вызова [`QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12423):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64ToMapN(input_pCtx input_nLabel input_nNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2699)

  Источник: [qcbor_encode.h:536](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_13ef46b2b70f4cf4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddInt64ToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L536)

- [`document\binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11602)

  **Форма вызова [`QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11602):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64ToMapSZ(input_pCtx input_szLabel input_nNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2684)

  Источник: [qcbor_encode.h:533](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1557746cbd4a3ba4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddInt64ToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L533)

- [`document\binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L11360)

  Вместо этого используйте QCBOREncode_AddTMIMEDataToMapSZ().

  **Форма вызова [`QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L11360):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddMIMEDataToMap(input_pCtx input_szLabel input_MIMEData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3924)

  Источник: [qcbor_encode.h:2470](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2470) · [qcbor_encode.h:2472](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2472)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6f8cc28fcd3defb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddMIMEDataToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2472)

- [`document\binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12253)

  Вместо этого используйте QCBOREncode_AddTMIMEDataToMapN().

  **Форма вызова [`QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12253):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddMIMEDataToMapN(input_pCtx input_nLabel input_MIMEData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3932)

  Источник: [qcbor_encode.h:2476](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2476) · [qcbor_encode.h:2478](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2478)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fb5a5f99edd33a09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddMIMEDataToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2478)

- [`document\binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L11154)

  Вместо этого используйте QCBOREncode_AddNULLToMapSZ().

  **Форма вызова [`QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L11154):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULLToMap(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4112)

  Источник: [qcbor_encode.h:2502](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2502) · [qcbor_encode.h:2504](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2504)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7b0023d2366f2dfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddNULLToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2504)

- [`document\binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L12095)

  **Форма вызова [`QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L12095):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULLToMapN(input_pCtx input_nLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4118)

  Источник: [qcbor_encode.h:1579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1579)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c981bce2b549e8e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddNULLToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1579)

- [`document\binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11160)

  **Форма вызова [`QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11160):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULLToMapSZ(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4105)

  Источник: [qcbor_encode.h:1576](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1576)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2899ce3d63222ee0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddNULLToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1576)

- [`document\binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11284)

  Вместо этого используйте QCBOREncode_AddTNegativeBignumToMapSZ().

  **Форма вызова [`QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11284):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNegativeBignumToMap(input_pCtx input_szLabel input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3272)

  Источник: [qcbor_encode.h:2312](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2312) · [qcbor_encode.h:2314](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2314)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4b2b1b01655d335a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddNegativeBignumToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2314)

- [`document\binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12193)

  Вместо этого используйте QCBOREncode_AddTNegativeBignumToMapN().

  **Форма вызова [`QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12193):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNegativeBignumToMapN(input_pCtx input_nLabel input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3283)

  Источник: [qcbor_encode.h:2316](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2316) · [qcbor_encode.h:2318](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2318)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e11bb083eaaca0cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddNegativeBignumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2318)

- [`document\binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11292)

  QCBOREncode_AddTPositiveBignumToMapSZ() вместо этого

  **Форма вызова [`QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11292):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddPositiveBignumToMap(input_pCtx input_szLabel input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3212)

  Источник: [qcbor_encode.h:2296](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2296) · [qcbor_encode.h:2298](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2298)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_56f5c3d79d6014ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddPositiveBignumToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2298)

- [`document\binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12201)

  Вместо этого используйте QCBOREncode_AddTPositiveBignumToMapN().

  **Форма вызова [`QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12201):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddPositiveBignumToMapN(input_pCtx input_nLabel input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3223)

  Источник: [qcbor_encode.h:2302](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2302) · [qcbor_encode.h:2304](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2304)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ec2badffec5df847).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddPositiveBignumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2304)

- [`document\binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L11373)

  Вместо этого используйте QCBOREncode_AddTRegexToMapSZ().

  **Форма вызова [`QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L11373):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddRegexToMap(input_pCtx input_szLabel input_Regex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3869)

  Источник: [qcbor_encode.h:2454](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2454) · [qcbor_encode.h:2456](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2456)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_327e3989f317dfc0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddRegexToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2456)

- [`document\binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12266)

  Вместо этого используйте QCBOREncode_AddTRegexToMapN().

  **Форма вызова [`QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12266):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddRegexToMapN(input_pCtx input_nLabel input_Regex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3877)

  Источник: [qcbor_encode.h:2460](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2460) · [qcbor_encode.h:2462](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2462)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a71ba1905f96956f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddRegexToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2462)

- [`document\binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11468)

  Вместо этого используйте QCBOREncode_AddSZStringToMapSZ().

  **Форма вызова [`QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11468):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZStringToMap(input_pCtx input_szLabel input_szString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2787)

  Источник: [qcbor_encode.h:2242](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2242) · [qcbor_encode.h:2244](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2244)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_054857e7d082c95e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddSZStringToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2244)

- [`document\binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12352)

  **Форма вызова [`QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12352):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZStringToMapN(input_pCtx input_nLabel input_szString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2793)

  Источник: [qcbor_encode.h:626](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L626)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2e8210011507e0c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddSZStringToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L626)

- [`document\binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11475)

  **Форма вызова [`QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11475):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZStringToMapSZ(input_pCtx input_szLabel input_szString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2778)

  Источник: [qcbor_encode.h:623](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L623)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_65fc61bb01abb08c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddSZStringToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L623)

- [`document\binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L11489)

  Вместо этого используйте QCBOREncode_AddSimpleToMapSZ.

  **Форма вызова [`QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L11489):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimpleToMap(input_pCtx input_szLabel input_uSimple)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4050)

  Источник: [qcbor_encode.h:2510](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2510) · [qcbor_encode.h:2512](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2512)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_32bcf6e5b214ea13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddSimpleToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2512)

- [`document\binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L11950)

  **Форма вызова [`QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L11950):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimpleToMapN(input_pCtx input_nLabel input_uSimple)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4058)

  Источник: [qcbor_encode.h:1633](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1633)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bc99b056ae0b42f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddSimpleToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1633)

- [`document\binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11496)

  **Форма вызова [`QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11496):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimpleToMapSZ(input_pCtx input_szLabel input_uSimple)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4041)

  Источник: [qcbor_encode.h:1628](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1628)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_251619d97d4d44b1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddSimpleToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1628)

- [`document\binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12534)

  **Форма вызова [`QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12534):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64TextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3740)

  Источник: [qcbor_encode.h:1339](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1339)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_12c5ac79b6ced970).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTB64TextToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1339)

- [`document\binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11703)

  **Форма вызова [`QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11703):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64TextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3730)

  Источник: [qcbor_encode.h:1333](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1333)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_04a385c5d41c0474).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTB64TextToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1333)

- [`document\binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12542)

  **Форма вызова [`QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12542):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64URLTextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3795)

  Источник: [qcbor_encode.h:1372](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1372)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f688b0cdb69025f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTB64URLTextToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1372)

- [`document\binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11711)

  **Форма вызова [`QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11711):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64URLTextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3785)

  Источник: [qcbor_encode.h:1366](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1366)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4a268222c72eb58e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTB64URLTextToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1366)

- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12657)

  **Форма вызова [`QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12657):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3603)

  Источник: [qcbor_encode.h:1266](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1266)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9a72ba79a2b5f37e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTBigFloatBigNumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1266)

- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11826)

  **Форма вызова [`QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11826):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3587)

  Источник: [qcbor_encode.h:1258](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1258)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_eb006b3997d8ea59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTBigFloatBigNumToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1258)

- [`document\binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12742)

  **Форма вызова [`QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12742):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3516)

  Источник: [qcbor_encode.h:1222](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1222)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5e8829f96465394a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTBigFloatToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1222)

- [`document\binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11911)

  **Форма вызова [`QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11911):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3505)

  Источник: [qcbor_encode.h:1215](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1215)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_631048c2ebae9c9b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTBigFloatToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1215)

- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12578)

  **Форма вызова [`QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12578):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapN(input_pCtx input_nLabel input_uTagRequirement input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3139)

  Источник: [qcbor_encode.h:981](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L981)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aa0be28e832b35a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTBinaryUUIDToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L981)

- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11747)

  **Форма вызова [`QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11747):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3129)

  Источник: [qcbor_encode.h:975](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L975)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0fd299e8e665ce3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTBinaryUUIDToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L975)

- [`document\binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12695)

  **Форма вызова [`QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12695):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2974)

  Источник: [qcbor_encode.h:821](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L821)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fc5cf2b1b9973869).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDateEpochToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L821)

- [`document\binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11864)

  **Форма вызова [`QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11864):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2964)

  Источник: [qcbor_encode.h:815](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L815)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8e2d4a933906cc86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDateEpochToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L815)

- [`document\binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12672)

  **Форма вызова [`QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12672):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3962)

  Источник: [qcbor_encode.h:1491](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1491)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_53f42ccb6e963166).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDateStringToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1491)

- [`document\binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11841)

  **Форма вызова [`QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11841):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3952)

  Источник: [qcbor_encode.h:1485](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1485)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6f25c1a7900b4275).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDateStringToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1485)

- [`document\binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12709)

  **Форма вызова [`QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12709):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDays)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3031)

  Источник: [qcbor_encode.h:860](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L860)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ba5fa92b55736a95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDaysEpochToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L860)

- [`document\binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11878)

  **Форма вызова [`QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11878):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDays)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3021)

  Источник: [qcbor_encode.h:854](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L854)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9e8a656d658d3f65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDaysEpochToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L854)

- [`document\binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12680)

  **Форма вызова [`QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12680):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4016)

  Источник: [qcbor_encode.h:1534](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1534)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2c5c1eb91c14e6ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDaysStringToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1534)

- [`document\binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11849)

  **Форма вызова [`QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11849):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4006)

  Источник: [qcbor_encode.h:1528](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1528)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0544e969399f74e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDaysStringToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1528)

- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12639)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12639):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3422)

  Источник: [qcbor_encode.h:1164](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1164)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0932281b956ed610).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDecimalFractionBigNumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1164)

- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11808)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11808):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3406)

  Источник: [qcbor_encode.h:1156](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1156)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d48f6656486f4ed6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDecimalFractionBigNumToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1156)

- [`document\binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12726)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12726):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3332)

  Источник: [qcbor_encode.h:1121](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1121)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bd3164b3a6d4b966).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDecimalFractionToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1121)

- [`document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11895)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11895):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3318)

  Источник: [qcbor_encode.h:1114](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1114)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_00bb7e43f37c89d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDecimalFractionToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1114)

- [`document\binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12592)

  **Форма вызова [`QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12592):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTMIMEDataToMapN(input_pCtx input_nLabel input_uTagRequirement input_MIMEData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3908)

  Источник: [qcbor_encode.h:1450](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1450)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b9eb0d9d2734316d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTMIMEDataToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1450)

- [`document\binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11761)

  **Форма вызова [`QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11761):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTMIMEDataToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MIMEData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3898)

  Источник: [qcbor_encode.h:1444](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1444)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cc7195ca69a186e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTMIMEDataToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1444)

- [`document\binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12556)

  **Форма вызова [`QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12556):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTNegativeBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3256)

  Источник: [qcbor_encode.h:1060](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1060)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_830f5bc244fe9a88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTNegativeBignumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1060)

- [`document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11725)

  **Форма вызова [`QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11725):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTNegativeBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3246)

  Источник: [qcbor_encode.h:1054](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ea6b018e598b18a9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTNegativeBignumToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1054)

- [`document\binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12564)

  **Форма вызова [`QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12564):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTPositiveBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3196)

  Источник: [qcbor_encode.h:1020](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1020)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9798afdfb6834e41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTPositiveBignumToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1020)

- [`document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11733)

  **Форма вызова [`QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11733):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTPositiveBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3186)

  Источник: [qcbor_encode.h:1014](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1014)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_acf9068428c074a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTPositiveBignumToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1014)

- [`document\binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12606)

  **Форма вызова [`QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12606):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTRegexToMapN(input_pCtx input_nLabel input_uTagRequirement input_Regex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3853)

  Источник: [qcbor_encode.h:1404](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1404)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_61a5a3fc23665851).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTRegexToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1404)

- [`document\binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11775)

  **Форма вызова [`QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11775):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTRegexToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Regex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3843)

  Источник: [qcbor_encode.h:1398](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1398)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5460369e61ce1a73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTRegexToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1398)

- [`document\binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12620)

  **Форма вызова [`QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12620):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTURIToMapN(input_pCtx input_nLabel input_uTagRequirement input_URI)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3685)

  Источник: [qcbor_encode.h:1307](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1307)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cf888e74f3f54918).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTURIToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1307)

- [`document\binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11789)

  **Форма вызова [`QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11789):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTURIToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_URI)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3675)

  Источник: [qcbor_encode.h:1301](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1301)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9d8366878588873).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTURIToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1301)

- [`document\binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11386)

  Вместо этого используйте QCBOREncode_AddTextToMapSZ().

  **Форма вызова [`QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11386):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTextToMap(input_pCtx input_szLabel input_Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2756)

  Источник: [qcbor_encode.h:2238](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2238) · [qcbor_encode.h:2240](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2240)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c0e5a0811fc63ad3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTextToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2240)

- [`document\binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12278)

  **Форма вызова [`QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12278):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTextToMapN(input_pCtx input_nLabel input_Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2762)

  Источник: [qcbor_encode.h:608](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L608)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e0d69865a7ced0e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTextToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L608)

- [`document\binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11393)

  **Форма вызова [`QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11393):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTextToMapSZ(input_pCtx input_szLabel input_Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2747)

  Источник: [qcbor_encode.h:605](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4e8ea98c25ae7037).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTextToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L605)

- [`document\binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11681)

  Вместо этого используйте QCBOREncode_AddUInt64ToMapSZ().

  **Форма вызова [`QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11681):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64ToMap(input_pCtx input_szLabel input_uNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2725)

  Источник: [qcbor_encode.h:2234](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2234) · [qcbor_encode.h:2236](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2236)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2a7477cfbf939be3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddUInt64ToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2236)

- [`document\binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12519)

  **Форма вызова [`QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12519):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64ToMapN(input_pCtx input_nLabel input_uNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2731)

  Источник: [qcbor_encode.h:560](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c53bdad16b9fc2a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddUInt64ToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L560)

- [`document\binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11688)

  **Форма вызова [`QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11688):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64ToMapSZ(input_pCtx input_szLabel input_uNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2716)

  Источник: [qcbor_encode.h:557](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b096d533959ae064).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddUInt64ToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L557)

- [`document\binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L11406)

  Вместо этого используйте QCBOREncode_AddTURIToMapSZ().

  **Форма вызова [`QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L11406):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddURIToMap(input_pCtx input_szLabel input_URI)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3701)

  Источник: [qcbor_encode.h:2414](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2414) · [qcbor_encode.h:2416](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2416)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_12547a8e4ecf438f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddURIToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2416)

- [`document\binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12291)

  Вместо этого используйте QCBOREncode_AddTURIToMapN().

  **Форма вызова [`QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12291):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddURIToMapN(input_pCtx input_nLabel input_URI)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3709)

  Источник: [qcbor_encode.h:2418](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2418) · [qcbor_encode.h:2420](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2420)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_dd9b9a85a45f2216).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddURIToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2420)

- [`document\binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L11167)

  Вместо этого используйте QCBOREncode_AddUndefToMapSZ().

  **Форма вызова [`QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L11167):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndefToMap(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4139)

  Источник: [qcbor_encode.h:2506](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2506) · [qcbor_encode.h:2508](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2508)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_85a1eb30673ab3bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddUndefToMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2508)

- [`document\binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L12101)

  **Форма вызова [`QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L12101):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndefToMapN(input_pCtx input_nLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4145)

  Источник: [qcbor_encode.h:1603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ac918d3a4ad4e8a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddUndefToMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1603)

- [`document\binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11173)

  **Форма вызова [`QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11173):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndefToMapSZ(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4132)

  Источник: [qcbor_encode.h:1600](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1600)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_084b8200a1c96fcd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddUndefToMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1600)

- [`document\binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L11180)

  Вместо этого используйте QCBOREncode_BstrWrapInMapSZ().

  **Форма вызова [`QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L11180):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrapInMap(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4304)

  Источник: [qcbor_encode.h:2534](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2534) · [qcbor_encode.h:2536](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2536)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_900b5474c33caa54).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_BstrWrapInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2536)

- [`document\binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12107)

  **Форма вызова [`QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12107):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrapInMapN(input_pCtx input_nLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4310)

  Источник: [qcbor_encode.h:1883](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1883)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f4d41619faf0b2ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_BstrWrapInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1883)

- [`document\binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11186)

  **Форма вызова [`QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11186):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrapInMapSZ(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4297)

  Источник: [qcbor_encode.h:1880](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1880)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_256893b4f4da49a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_BstrWrapInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1880)

- [`document\binary\QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L13964)

  Закройте открытый array.

  **Форма вызова [`QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L13964):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseArray(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4180)

  Источник: [qcbor_encode.h:1681](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1681) · [qcbor_encode.h:1703](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1703)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d33c3a9638e20e49).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_CloseArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1703)

- [`document\binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13971)

  Закройте открытый array неопределенной длины.

  **Форма вызова [`QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13971):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseArrayIndefiniteLength(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4248)

  Источник: [qcbor_encode.h:1795](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1795) · [qcbor_encode.h:1804](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1804)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7211e07611f448e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_CloseArrayIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1804)

- [`document\binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L12842)

  **Форма вызова [`QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L12842):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseBstrWrap(input_pCtx input_pWrappedCBOR)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4317)

  Источник: [qcbor_encode.h:1925](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1925)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c615c401475ca0bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_CloseBstrWrap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1925)

- [`document\binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L12781)

  Закройте обертку bstr.

  **Форма вызова [`QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L12781):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseBstrWrap2(input_pCtx input_bIncludeCBORHead input_pWrappedCBOR)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-926)

  Источник: [qcbor_encode.h:1886](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1886) · [qcbor_encode.h:1922](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1922)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0ae4a9b3b9e4e298).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_CloseBstrWrap2](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1922)

- [`document\binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L12872)

  Закройте string byte, записанную непосредственно в закодированный вывод.

  **Форма вызова [`QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L12872):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseBytes(input_pCtx input_uAmount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1019)

  Источник: [qcbor_encode.h:936](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L936) · [qcbor_encode.h:951](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L951)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_260e624667ba42cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_CloseBytes](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L951)

- [`document\binary\QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L13980)

  Закройте открытую карту.

  **Форма вызова [`QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L13980):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseMap(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4213)

  Источник: [qcbor_encode.h:1749](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1749) · [qcbor_encode.h:1770](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1770)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_87056016a159aa6f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_CloseMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1770)

- [`document\binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13987)

  Закройте открытую карту неопределенной длины.

  **Форма вызова [`QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13987):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseMapIndefiniteLength(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4284)

  Источник: [qcbor_encode.h:1831](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1831) · [qcbor_encode.h:1840](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1840)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f75c89fbe4b39e21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_CloseMapIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1840)

- [`document\binary\QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L13994)

  Указывает, что следующие добавленные элементы находятся в array.

  **Форма вызова [`QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L13994):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArray(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4153)

  Источник: [qcbor_encode.h:1638](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1638) · [qcbor_encode.h:1672](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1672)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b0e45de2f7f5a22f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1672)

- [`document\binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L11193)

  Вместо этого используйте QCBOREncode_OpenArrayInMapSZ().

  **Форма вызова [`QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L11193):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayInMap(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4166)

  Источник: [qcbor_encode.h:2516](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2516) · [qcbor_encode.h:2518](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2518)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2e086e284890ef6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenArrayInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2518)

- [`document\binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L12113)

  **Форма вызова [`QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L12113):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayInMapN(input_pCtx input_nLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4173)

  Источник: [qcbor_encode.h:1678](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1678)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_23e24a24707fa930).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenArrayInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1678)

- [`document\binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11199)

  **Форма вызова [`QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11199):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayInMapSZ(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4159)

  Источник: [qcbor_encode.h:1675](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1675)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_228fb5fe1e89db6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenArrayInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1675)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14002)

  Указывает, что следующие добавленные элементы находятся в array неопределенной длины.

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14002):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLength(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4219)

  Источник: [qcbor_encode.h:1773](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1773) · [qcbor_encode.h:1784](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1784)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0c95333196e102bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenArrayIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1784)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11206)

  Вместо этого используйте QCBOREncode_OpenArrayIndefiniteLengthInMapSZ().

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11206):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMap(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4233)

  Источник: [qcbor_encode.h:2524](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2524) · [qcbor_encode.h:2526](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2526)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_15d20460473dbe26).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2526)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12119)

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12119):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapN(input_pCtx input_nLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4240)

  Источник: [qcbor_encode.h:1791](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1791)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_608b0c7f1bef3437).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1791)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11212)

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11212):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4225)

  Источник: [qcbor_encode.h:1787](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1787)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1f07b21e5bb87a3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1787)

- [`document\binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L12804)

  Настройте запись значения байтовой string непосредственно в закодированный вывод.

  **Форма вызова [`QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L12804):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenBytes(input_pCtx input_pPlace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-998)

  Источник: [qcbor_encode.c:994](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L994) · [qcbor_encode.h:891](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0b32c8334303ff3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenBytes](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L923)

- [`document\binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L12506)

  **Форма вызова [`QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L12506):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenBytesInMapN(input_pCtx input_nLabel input_pPlace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3082)

  Источник: [qcbor_encode.h:931](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d3d3fc87c4e65db8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenBytesInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L931)

- [`document\binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11667)

  **Форма вызова [`QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11667):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenBytesInMapSZ(input_pCtx input_szLabel input_pPlace)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3073)

  Источник: [qcbor_encode.h:926](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L926)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8a360af2297c9be3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenBytesInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L926)

- [`document\binary\QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L14013)

  Указывает, что следующие добавленные элементы находятся на карте.

  **Форма вызова [`QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L14013):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMap(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4187)

  Источник: [qcbor_encode.h:1708](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1708) · [qcbor_encode.h:1740](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1740)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51161fbcc30cd078).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1740)

- [`document\binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L11219)

  Вместо этого используйте QCBOREncode_OpenMapInMapSZ().

  **Форма вызова [`QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L11219):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapInMap(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4200)

  Источник: [qcbor_encode.h:2520](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2520) · [qcbor_encode.h:2522](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2522)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_869021cfab6248c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenMapInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2522)

- [`document\binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12125)

  **Форма вызова [`QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12125):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapInMapN(input_pCtx input_nLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4206)

  Источник: [qcbor_encode.h:1746](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1746)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_57fefece97acf1b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenMapInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1746)

- [`document\binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11225)

  **Форма вызова [`QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11225):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapInMapSZ(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4193)

  Источник: [qcbor_encode.h:1743](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1743)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fca7b389d6e51444).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenMapInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1743)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14021)

  Указывает, что следующие добавленные элементы находятся на карте неопределенной длины.

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14021):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4255)

  Источник: [qcbor_encode.h:1807](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1807) · [qcbor_encode.h:1818](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1818)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f5c16c4e87434922).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenMapIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1818)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11232)

  Вместо этого используйте QCBOREncode_OpenMapIndefiniteLengthInMapSZ().

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11232):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMap(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4269)

  Источник: [qcbor_encode.h:2529](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2529) · [qcbor_encode.h:2531](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2531)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_85f142e38ab6e7cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenMapIndefiniteLengthInMap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2531)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12131)

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12131):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapN(input_pCtx input_nLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4276)

  Источник: [qcbor_encode.h:1825](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1825)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6e90be68541a1f51).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenMapIndefiniteLengthInMapN](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1825)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11238)

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11238):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4261)

  Источник: [qcbor_encode.h:1821](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1821)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aaadf5865a951636).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_OpenMapIndefiniteLengthInMapSZ](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1821)

- [`document\binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L12935)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L12935):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_CloseMapOrArray(input_pCtx input_uMajorType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-915)

  Источник: [qcbor_encode.h:2591](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2591) · [qcbor_encode.h:2593](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2593)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6f3c03d3c34312da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Private_CloseMapOrArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2593)

- [`document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L12942)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L12942):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1042)

  Источник: [qcbor_encode.h:2597](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2597) · [qcbor_encode.h:2599](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2599)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_406f978d99005a8f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Private_CloseMapOrArrayIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2599)

- [`document\binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L12949)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L12949):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_OpenMapOrArray(input_pCtx input_uMajorType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-752)

  Источник: [qcbor_encode.h:2579](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2579) · [qcbor_encode.h:2581](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2581)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fd49c6f2eb2ab14c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Private_OpenMapOrArray](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2581)

- [`document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L12956)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L12956):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-797)

  Источник: [qcbor_encode.h:2585](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2585) · [qcbor_encode.h:2587](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2587)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_44627be16f57cc3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Private_OpenMapOrArrayIndefiniteLength](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2587)

- [`document\binary\cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L15492)

  Закрывает контейнер CBOR (array or map), предоставленный `containerEncoder`, и обновляет stream CBOR, предоставленный `encoder.`. Оба parameter должны быть такими же, как были переданы в cbor_encoder_create_array() или cbor_encoder_create_map().

  **Форма вызова [`cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L15492):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_close_container(input_parentEncoder input_containerEncoder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-580)

  Источник: [cborencoder.c:568](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L568) · [cbor.h:272](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_ff38cfdaaceea25a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_close_container](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L272)

- [`document\binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L15498)

  **Форма вызова [`cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L15498):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_close_container_checked(input_parentEncoder input_containerEncoder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder_close_container_checked.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=ru#line-48)

  Источник: [cborencoder_close_container_checked.c:34](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder_close_container_checked.c#L34) · [cbor.h:273](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_3be371876f420812).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_close_container_checked](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L273)

- [`document\binary\cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L1808)

  Записывает array на серверную часть.

  **Форма вызова [`cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L1808):**

  ```lm2
  document\binary\cmp\cmp_write_array(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1292)

  Источник: [cmp.h:220](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L220) · [cmp.h:221](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_798f82f9d92ebb39).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_array](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L221)

- [`document\binary\cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L1766)

  **Форма вызова [`cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L1766):**

  ```lm2
  document\binary\cmp\cmp_write_array16(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1266)

  Источник: [cmp.h:439](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_aa08e38259e058c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_array16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L439)

- [`document\binary\cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L1814)

  **Форма вызова [`cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L1814):**

  ```lm2
  document\binary\cmp\cmp_write_array32(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1279)

  Источник: [cmp.h:440](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c7c04a6f37dcd583).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_array32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L440)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `dNum`, `fNum`, `b`, `nNum`, `uNum` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `uPos` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uTagRequirement` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |

- [`document\binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L12449)

  Вместо этого используйте QCBOREncode_AddTBigFloat().

  **Форма вызова [`QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L12449):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloat(input_pCtx input_nMantissa input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3527)

  Источник: [qcbor_encode.h:2366](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2366) · [qcbor_encode.h:2368](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2368)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8c3310b3d1c98fb6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBigFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2368)

- [`document\binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L11131)

  Вместо этого используйте QCBOREncode_AddTBigFloatBigNum().

  **Форма вызова [`QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L11131):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3620)

  Источник: [qcbor_encode.h:2386](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2386) · [qcbor_encode.h:2388](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2388)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8db36298ed9b31f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBigFloatBigNum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2388)

- [`document\binary\QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L12755)

  Добавьте стандартное boolean значение.

  **Форма вызова [`QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L12755):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBool(input_pCtx input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4068)

  Источник: [qcbor_encode.h:1540](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1540) · [qcbor_encode.h:1551](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1551)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8163573b9a7410f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBool](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1551)

- [`document\binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L12436)

  Вместо этого используйте QCBOREncode_AddTDecimalFraction().

  **Форма вызова [`QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L12436):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFraction(input_pCtx input_nMantissa input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3346)

  Источник: [qcbor_encode.h:2323](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2323) · [qcbor_encode.h:2325](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2325)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_de03b68b2e90f32d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDecimalFraction](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2325)

- [`document\binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L11116)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNum().

  **Форма вызова [`QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L11116):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3438)

  Источник: [qcbor_encode.h:2343](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2343) · [qcbor_encode.h:2345](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2345)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_67abd936248ab31a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDecimalFractionBigNum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2345)

- [`document\binary\QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L12040)

  Добавьте число с плавающей запятой точностью double к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L12040):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDouble(input_pCtx input_dNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2831)

  Источник: [qcbor_encode.h:630](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L630) · [qcbor_encode.h:667](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L667)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_22e9f0f1c56f8760).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L667)

- [`document\binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12049)

  Добавьте число с плавающей запятой точностью double без предпочтительной кодировки.

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12049):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferred(input_pCtx input_dNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2814)

  Источник: [qcbor_encode.h:699](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L699) · [qcbor_encode.h:714](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_44f541a9cdb257ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDoubleNoPreferred](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L714)

- [`document\binary\QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L12064)

  Добавьте число single precision с плавающей запятой к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L12064):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloat(input_pCtx input_fNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2866)

  Источник: [qcbor_encode.h:676](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L676) · [qcbor_encode.h:690](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_599b14a0d22fed9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L690)

- [`document\binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12073)

  Добавьте число с плавающей запятой single precision без предпочтительной кодировки.

  **Форма вызова [`QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12073):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferred(input_pCtx input_fNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2822)

  Источник: [qcbor_encode.h:723](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L723) · [qcbor_encode.h:738](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L738)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f8379f8076741be0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddFloatNoPreferred](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L738)

- [`document\binary\QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L12158)

  Добавьте битовое integer 64 со знаком в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L12158):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64(input_pCtx input_nNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-585)

  Источник: [qcbor_encode.h:489](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L489) · [qcbor_encode.h:530](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7d4a38de93f55aba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddInt64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L530)

- [`document\binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L10986)

  Вместо этого используйте QCBOREncode_AddTNegativeBignum().

  **Форма вызова [`QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L10986):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNegativeBignum(input_pCtx input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3266)

  Источник: [qcbor_encode.h:2308](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2308) · [qcbor_encode.h:2310](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2310)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3ae51b14838e83af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddNegativeBignum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2310)

- [`document\binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L10993)

  Вместо этого используйте QCBOREncode_AddTPositiveBignum().

  **Форма вызова [`QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L10993):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddPositiveBignum(input_pCtx input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3206)

  Источник: [qcbor_encode.h:2292](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2292) · [qcbor_encode.h:2294](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2294)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e9d11a8d13690ba7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddPositiveBignum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2294)

- [`document\binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13236)

  Добавьте большое число с плавающей запятой к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13236):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloat(input_pCtx input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3485)

  Источник: [qcbor_encode.h:1171](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1171) · [qcbor_encode.h:1209](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1209)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b7ba66835d6933f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTBigFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1209)

- [`document\binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L13119)

  Добавьте в закодированный вывод большое число с плавающей запятой и большой мантиссой.

  **Форма вызова [`QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L13119):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3566)

  Источник: [qcbor_encode.h:1229](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1229) · [qcbor_encode.h:1251](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1251)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6ed93b9ce87ba9bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTBigFloatBigNum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1251)

- [`document\binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13215)

  Добавьте десятичную дробь к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13215):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFraction(input_pCtx input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3298)

  Источник: [qcbor_encode.h:1067](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1067) · [qcbor_encode.h:1108](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1108)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5541db1b82b5e91a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDecimalFraction](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1108)

- [`document\binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L13099)

  Добавьте десятичную дробь с большой мантиссой к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L13099):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3385)

  Источник: [qcbor_encode.h:1128](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1128) · [qcbor_encode.h:1149](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_36cba87e48d12ce3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDecimalFractionBigNum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1149)

- [`document\binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L13008)

  Добавьте отрицательное большое число к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L13008):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTNegativeBignum(input_pCtx input_uTagRequirement input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3235)

  Источник: [qcbor_encode.h:1026](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1026) · [qcbor_encode.h:1049](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1049)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_469a5eb2fc0558ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTNegativeBignum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1049)

- [`document\binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L13016)

  Добавьте положительное большое число к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L13016):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTPositiveBignum(input_pCtx input_uTagRequirement input_BigNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3175)

  Источник: [qcbor_encode.h:987](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L987) · [qcbor_encode.h:1009](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1009)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5c76516daae9f2c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTPositiveBignum](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1009)

- [`document\binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L12885)

  Добавьте unsigned 64-битное integer к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L12885):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64(input_pCtx input_uNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2709)

  Источник: [qcbor_encode.h:539](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L539) · [qcbor_encode.h:554](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bfb5b767ddb4cd21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddUInt64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L554)

- [`document\binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L11924)

  Полуприватная function для добавления double с предпочтительной кодировкой. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L11924):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddPreferredDouble(input_pMe input_dNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-653)

  Источник: [qcbor_encode.c:643](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L643) · [qcbor_encode.h:2569](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2569)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a8b3ab26eaa1c3a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Private_AddPreferredDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2571)

- [`document\binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L11937)

  Полуприватная function для добавления float с предпочтительной кодировкой. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L11937):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddPreferredFloat(input_pMe input_fNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-670)

  Источник: [qcbor_encode.c:660](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L660) · [qcbor_encode.h:2574](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2574)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_26edc01e051e9057).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Private_AddPreferredFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2576)

- [`document\binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L13492)

  Добавьте `double` к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L13492):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendDouble(input_pUOutBuf input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2234)

  Источник: [UsefulBuf.h:1235](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1235) · [UsefulBuf.h:1246](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1246)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_43b50ed29bf0b49d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_AppendDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1246)

- [`document\binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L13521)

  Добавьте `float` к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L13521):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendFloat(input_pUOutBuf input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2227)

  Источник: [UsefulBuf.h:1220](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1220) · [UsefulBuf.h:1231](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1231)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_92ff907c5b7ee3e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_AppendFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1231)

- [`document\binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L13579)

  Добавьте integer к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L13579):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUint16(input_pUOutBuf input_uInteger16)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2206)

  Источник: [UsefulBuf.h:1174](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1174) · [UsefulBuf.h:1185](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1185)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_020a5200f25c469d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_AppendUint16](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1185)

- [`document\binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L13609)

  Добавьте integer к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L13609):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUint32(input_pUOutBuf input_uInteger32)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2212)

  Источник: [UsefulBuf.h:1189](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1189) · [UsefulBuf.h:1200](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1200)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a5e96707dee58d99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_AppendUint32](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1200)

- [`document\binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L13639)

  Добавьте integer к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L13639):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUint64(input_pUOutBuf input_uInteger64)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2219)

  Источник: [UsefulBuf.h:1204](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1204) · [UsefulBuf.h:1215](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1215)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_43f3c6950eea39d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_AppendUint64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1215)

- [`document\binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L13508)

  Вставьте `double` в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L13508):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertDouble(input_pUOutBuf input_d input_uPos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2162)

  Источник: [UsefulBuf.h:1105](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1105) · [UsefulBuf.h:1117](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1117)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a9bb2aaad58365c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_InsertDouble](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1117)

- [`document\binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L13537)

  Вставьте `float` в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L13537):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertFloat(input_pUOutBuf input_f input_uPos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2154)

  Источник: [UsefulBuf.h:1088](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1088) · [UsefulBuf.h:1100](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1100)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6c88abef91a03ab9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_InsertFloat](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1100)

- [`document\binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L13595)

  Вставьте битовое integer 16 в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L13595):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUint16(input_pUOutBuf input_uInteger16 input_uPos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2027)

  Источник: [UsefulBuf.h:1036](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1036) · [UsefulBuf.h:1048](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1048)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_623b83dc39a1f833).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_InsertUint16](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1048)

- [`document\binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L13625)

  Вставьте битовое integer 32 в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L13625):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUint32(input_pUOutBuf input_uInteger32 input_uPos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2059)

  Источник: [UsefulBuf.h:1053](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1053) · [UsefulBuf.h:1065](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1065)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b33894a3c4c3c0b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_InsertUint32](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1065)

- [`document\binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L13655)

  Вставьте битовое integer 64 в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L13655):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUint64(input_pUOutBuf input_uInteger64 input_uPos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2093)

  Источник: [UsefulBuf.h:1070](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1070) · [UsefulBuf.h:1082](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1082)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_931f2cbf7894f92a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_InsertUint64](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1082)

- [`document\binary\cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L15442)

  **Форма вызова [`cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L15442):**

  ```lm2
  document\binary\tinycbor\cbor_encode_boolean(input_encoder input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbor.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-255)

  Источник: [cbor.h:255](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_fd9b235559a8a400).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_boolean](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L255)

- [`document\binary\cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L15399)

  **Форма вызова [`cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L15399):**

  ```lm2
  document\binary\tinycbor\cbor_encode_double(input_encoder input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbor.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-267)

  Источник: [cbor.h:267](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2ec45fef08afa3c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_double](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L267)

- [`document\binary\cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L15411)

  **Форма вызова [`cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L15411):**

  ```lm2
  document\binary\tinycbor\cbor_encode_float(input_encoder input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbor.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-265)

  Источник: [cbor.h:265](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_667e2f5d3be5a8fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L265)

- [`document\binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L15417)

  **Форма вызова [`cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L15417):**

  ```lm2
  document\binary\tinycbor\cbor_encode_float_as_half_float(input_encoder input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder_float.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_float.c&lang=ru#line-32)

  Источник: [cbor.h:264](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_5ad9e83294d022bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_float_as_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L264)

- [`document\binary\cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L15314)

  Добавляет значение с плавающей запятой type `fpType`, на которое указывает значение \a, к stream CBOR, предоставленному `encoder.`. Значение `fpType` должно быть одним из CborHalfFloatType, CborFloatType или CborDoubleType, в противном случае поведение этой function не определено.

  **Форма вызова [`cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L15314):**

  ```lm2
  document\binary\tinycbor\cbor_encode_floating_point(input_encoder input_fpType input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-409)

  Источник: [cborencoder.c:398](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L398) · [cbor.h:252](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_7a72603aae96a3cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_floating_point](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L252)

- [`document\binary\cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L15387)

  **Форма вызова [`cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L15387):**

  ```lm2
  document\binary\tinycbor\cbor_encode_half_float(input_encoder input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbor.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-262)

  Источник: [cbor.h:262](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_516d0e40f68be172).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_half_float](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L262)

- [`document\binary\cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L15430)

  Добавляет подписанное битовое integer 64 `value` к stream CBOR, предоставленному кодировщиком.

  **Форма вызова [`cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L15430):**

  ```lm2
  document\binary\tinycbor\cbor_encode_int(input_encoder input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-372)

  Источник: [cborencoder.c:366](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L366) · [cbor.h:244](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_870a3e6cf75adef5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_int](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L244)

- [`document\binary\cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L15529)

  Добавляет отрицательное integer 64, абсолютное значение которого равно \a absolute_value, к stream CBOR, предоставленному `encoder.`.

  **Форма вызова [`cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L15529):**

  ```lm2
  document\binary\tinycbor\cbor_encode_negative_int(input_encoder input_absolute_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-361)

  Источник: [cborencoder.c:353](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L353) · [cbor.h:245](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_804ef0db8e4520bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_negative_int](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L245)

- [`document\binary\cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L15541)

  Добавляет unsigned битовое integer 64 `value` к stream CBOR, предоставленному кодировщиком.

  **Форма вызова [`cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L15541):**

  ```lm2
  document\binary\tinycbor\cbor_encode_uint(input_encoder input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-348)

  Источник: [cborencoder.c:342](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L342) · [cbor.h:243](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0b001572144f2387).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_uint](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L243)

- [`document\binary\cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L1121)

  Записывает boolean значение в серверную часть

  **Форма вызова [`cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L1121):**

  ```lm2
  document\binary\cmp\cmp_write_bool(input_ctx input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1006)

  Источник: [cmp.h:173](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L173) · [cmp.h:174](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b784a2e284b05fc3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bool](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L174)

- [`document\binary\cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L833)

  Записывает значение с плавающей запятой (одинарной точности или точности double) на серверную часть.

  **Форма вызова [`cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L833):**

  ```lm2
  document\binary\cmp\cmp_write_decimal(input_ctx input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-983)

  Источник: [cmp.h:156](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L156) · [cmp.h:161](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_28824b8a4487b1d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_decimal](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L161)

- [`document\binary\cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L839)

  **Форма вызова [`cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L839):**

  ```lm2
  document\binary\cmp\cmp_write_double(input_ctx input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-964)

  Источник: [cmp.h:419](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_bcd5e61b1a8445df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_double](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L419)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `encoder`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `data`, `Bytes`, `szString`, `string`, `value`, `uNum`, `Text` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `len`, `slen`, `length`, `uPos`, `uStart` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type`, `uTagRequirement`, `uTag`, `tag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |

- [`document\binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L10968)

  Вместо этого используйте QCBOREncode_AddTB64Text().

  **Форма вызова [`QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L10968):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64Text(input_pCtx input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3750)

  Источник: [qcbor_encode.h:2422](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2422) · [qcbor_encode.h:2424](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2424)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a616d2201b55f6ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddB64Text](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2424)

- [`document\binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L10975)

  Вместо этого используйте QCBOREncode_AddTB64URLText().

  **Форма вызова [`QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L10975):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64URLText(input_pCtx input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3805)

  Источник: [qcbor_encode.h:2434](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2434) · [qcbor_encode.h:2436](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2436)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_64240c88dd3bdd07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddB64URLText](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2436)

- [`document\binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11004)

  Вместо этого используйте QCBOREncode_AddTBinaryUUID().

  **Форма вызова [`QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11004):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBinaryUUID(input_pCtx input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3149)

  Источник: [qcbor_encode.h:2280](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2280) · [qcbor_encode.h:2282](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2282)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b3c4a47ced47db59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBinaryUUID](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2282)

- [`document\binary\QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L11013)

  Добавьте string byte в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L11013):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytes(input_pCtx input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3042)

  Источник: [qcbor_encode.h:868](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L868) · [qcbor_encode.h:882](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L882)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_123eb2a2fe9749e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBytes](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L882)

- [`document\binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L11028)

  Полуприватный method, позволяющий добавить только type и длину байтовой string.

  **Форма вызова [`QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L11028):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesLenOnly(input_pCtx input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3092)

  Источник: [qcbor_encode.h:2637](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2637) · [qcbor_encode.h:2662](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2662)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_da18987150e50bfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddBytesLenOnly](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2662)

- [`document\binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L12085)

  Вместо этого используйте QCBOREncode_AddTDateEpoch().

  **Форма вызова [`QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L12085):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateEpoch(input_pCtx input_nDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2984)

  Источник: [qcbor_encode.h:2264](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2264) · [qcbor_encode.h:2266](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2266)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e7c7fa8af9fc6ed3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDateEpoch](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2266)

- [`document\binary\QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L11143)

  Вместо этого используйте QCBOREncode_AddTDateString().

  **Форма вызова [`QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L11143):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateString(input_pCtx input_szDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3972)

  Источник: [qcbor_encode.h:2482](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2482) · [qcbor_encode.h:2484](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2484)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_552b731ae8681f2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddDateString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2484)

- [`document\binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L11055)

  Вместо этого используйте QCBOREncode_AddTMIMEData().

  **Форма вызова [`QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L11055):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddMIMEData(input_pCtx input_MIMEData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3918)

  Источник: [qcbor_encode.h:2466](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2466) · [qcbor_encode.h:2468](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2468)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2825120695121111).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddMIMEData](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2468)

- [`document\binary\QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L13917)

  Добавьте NULL к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L13917):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULL(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4099)

  Источник: [qcbor_encode.h:1560](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1560) · [qcbor_encode.h:1573](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1573)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_50773885ba193c4d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddNULL](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1573)

- [`document\binary\QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L11249)

  Добавьте текстовую string UTF-8  к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L11249):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZString(input_pCtx input_szString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2772)

  Источник: [qcbor_encode.h:611](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L611) · [qcbor_encode.h:620](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L620)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ae049ff88c80597f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddSZString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L620)

- [`document\binary\QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L11981)

  Добавьте простое значение.

  **Форма вызова [`QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L11981):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimple(input_pCtx input_uNum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4027)

  Источник: [qcbor_encode.h:1606](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1606) · [qcbor_encode.h:1625](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1625)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_11786bd6aa0f684a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddSimple](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1625)

- [`document\binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L12985)

  Добавьте текст в кодировке Base64 в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L12985):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64Text(input_pCtx input_uTagRequirement input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3719)

  Источник: [qcbor_encode.h:1313](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1313) · [qcbor_encode.h:1328](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1328)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9c53e670c0032226).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTB64Text](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1328)

- [`document\binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L12995)

  Добавьте данные в кодировке base64url в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L12995):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64URLText(input_pCtx input_uTagRequirement input_B64Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3774)

  Источник: [qcbor_encode.h:1345](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1345) · [qcbor_encode.h:1361](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1361)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b4d69e1d64986e22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTB64URLText](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1361)

- [`document\binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13031)

  Добавьте двоичный код UUID к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13031):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBinaryUUID(input_pCtx input_uTagRequirement input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3118)

  Источник: [qcbor_encode.h:954](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L954) · [qcbor_encode.h:970](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L970)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3553f495834444ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTBinaryUUID](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L970)

- [`document\binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L13177)

  Добавьте дату на основе эпохи.

  **Форма вызова [`QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L13177):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateEpoch(input_pCtx input_uTagRequirement input_nDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2953)

  Источник: [qcbor_encode.h:775](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L775) · [qcbor_encode.h:810](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L810)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_65e617a5631f727e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDateEpoch](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L810)

- [`document\binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L13139)

  Добавьте string RFC 3339 date.

  **Форма вызова [`QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L13139):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateString(input_pCtx input_uTagRequirement input_szDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3941)

  Источник: [qcbor_encode.h:1456](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1456) · [qcbor_encode.h:1480](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1480)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ee6cb086fff05157).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDateString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1480)

- [`document\binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L13194)

  Добавьте дату отсчета дней на основе эпохи.

  **Форма вызова [`QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L13194):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysEpoch(input_pCtx input_uTagRequirement input_nDays)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3010)

  Источник: [qcbor_encode.h:830](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L830) · [qcbor_encode.h:849](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L849)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ebd59f7fcb0761ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDaysEpoch](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L849)

- [`document\binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L13153)

  Добавьте string только с датой.

  **Форма вызова [`QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L13153):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysString(input_pCtx input_uTagRequirement input_szDate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3995)

  Источник: [qcbor_encode.h:1497](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1497) · [qcbor_encode.h:1523](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1523)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f0a3b53923ac2f85).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTDaysString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1523)

- [`document\binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L13046)

  MIME закодированные данные на закодированный вывод.

  **Форма вызова [`QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L13046):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTMIMEData(input_pCtx input_uTagRequirement input_MIMEData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3887)

  Источник: [qcbor_encode.h:1410](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1410) · [qcbor_encode.h:1439](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1439)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f776ee8e2d65153d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTMIMEData](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1439)

- [`document\binary\QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L13077)

  Добавьте текст URI к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L13077):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTURI(input_pCtx input_uTagRequirement input_URI)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3664)

  Источник: [qcbor_encode.h:1276](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1276) · [qcbor_encode.h:1296](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1296)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cdd691ed25ea22df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTURI](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1296)

- [`document\binary\QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L12903)

  Добавьте номер тега.

  **Форма вызова [`QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L12903):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTag(input_pCtx input_uTag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2803)

  Источник: [qcbor_encode.h:748](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L748) · [qcbor_encode.h:772](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L772)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9c30bd0346293e21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTag](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L772)

- [`document\binary\QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L11089)

  Добавьте текстовую string UTF-8  к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L11089):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddText(input_pCtx input_Text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2741)

  Источник: [qcbor_encode.h:563](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L563) · [qcbor_encode.h:602](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_03cbea4c681446d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddText](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L602)

- [`document\binary\QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L11100)

  Вместо этого используйте QCBOREncode_AddTURI().

  **Форма вызова [`QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L11100):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddURI(input_pCtx input_URI)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3695)

  Источник: [qcbor_encode.h:2410](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2410) · [qcbor_encode.h:2412](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2412)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6c9e7ce7c1aacb3c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddURI](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2412)

- [`document\binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L13945)

  Укажите начало закодированного CBOR, которое нужно обернуть в bstr.

  **Форма вызова [`QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L13945):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrap(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4291)

  Источник: [qcbor_encode.h:1845](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1845) · [qcbor_encode.h:1877](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1877)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7c62738cdbecb7e2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_BstrWrap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1877)

- [`document\binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L13954)

  Отменить перенос string byte.

  **Форма вызова [`QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L13954):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CancelBstrWrap(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-967)

  Источник: [qcbor_encode.c:963](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L963) · [qcbor_encode.h:1928](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1928)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1ac16fb0aea0aec7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_CancelBstrWrap](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1945)

- [`document\binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L13884)

  Укажите, является ли выходной buffer хранения NULL.

  **Результат:** 1, если output buffer — `NULL.`.

  Как описано в QCBOREncode_Init(), `Storage.ptr` , для расчета выходного размера можно указать `NULL`. Это возвращает 1, если это правда, и 0, если нет.

  **Форма вызова [`QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L13884):**

  ```lm2
  document\binary\qcbor\QCBOREncode_IsBufferNULL(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4350)

  Источник: [qcbor_encode.h:2066](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2066) · [qcbor_encode.h:2077](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2077)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c6a797e5dae0ace3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_IsBufferNULL](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2077)

- [`document\binary\QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L11964)

  Получите подстроку закодированного CBOR для криптографического хеша.

  **Результат:** pointer и длина подстроки.

  **Форма вызова [`QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L11964):**

  ```lm2
  document\binary\qcbor\QCBOREncode_SubString(input_pCtx input_uStart)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1102)

  Источник: [qcbor_encode.c:1098](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L1098) · [qcbor_encode.h:2148](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2148)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5b5ac1f25193aeb2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_SubString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2175)

- [`document\binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L13668)

  Добавить byte к `UsefulOutBuf`

  **Форма вызова [`UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L13668):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendByte(input_pUOutBuf input_byte)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2199)

  Источник: [UsefulBuf.h:1161](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1161) · [UsefulBuf.h:1170](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1170)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3547bba9b6f8d936).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_AppendByte](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1170)

- [`document\binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L13416)

  Добавьте string, завершающуюся NULL, к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L13416):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendString(input_pUOutBuf input_szString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2188)

  Источник: [UsefulBuf.h:1151](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1151) · [UsefulBuf.h:1157](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1157)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_135389ac075ec40d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_AppendString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1157)

- [`document\binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L13683)

  Вставьте byte в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L13683):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertByte(input_pUOutBuf input_byte input_uPos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2019)

  Источник: [UsefulBuf.h:1021](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1021) · [UsefulBuf.h:1031](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1031)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f169a66743292d86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_InsertByte](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1031)

- [`document\binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L13430)

  Вставьте string, завершающуюся NULL, в UsefulOutBuf.

  **Форма вызова [`UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L13430):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertString(input_pUOutBuf input_szString input_uPos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2007)

  Источник: [UsefulBuf.h:1009](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1009) · [UsefulBuf.h:1016](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1016)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2aaf62a764bd359c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_InsertString](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1016)

- [`document\binary\base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L615)

  Закодируйте string EBCDIC, используя кодировку base64.

  **Результат:** длина закодированной string

  **Форма вызова [`apr_base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L615):**

  ```lm2
  document\binary\apr_util\base64_encode_binary(input_coded_dst input_plain_src input_len_plain_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_base64.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-257)

  Источник: [apr_base64.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L72) · [apr_base64.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fbd6edc84e2fb2f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L474)

  Преобразуйте base16 (шестнадцатеричный) в двоичные данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base16 или APR_BADCH, если присутствует символ, отличный от base16, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L474):**

  ```lm2
  document\binary\apr\decode_base16_binary(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1451)

  Источник: [apr_encode.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L585) · [apr_encode.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4c9205777c369a1b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L494)

  Преобразуйте base32 или base32hex с заполнением или без него в двоичные данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base32 или APR_BADCH, если присутствует символ, отличный от base32, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L494):**

  ```lm2
  document\binary\apr\decode_base32_binary(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1031)

  Источник: [apr_encode.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L421) · [apr_encode.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L442)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_caef99ffcca2ed3c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L514)

  Преобразуйте base64 или base64url с заполнением или без него в двоичные данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base64 или APR_BADCH, если присутствует символ, отличный от base64, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L514):**

  ```lm2
  document\binary\apr\decode_base64_binary(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-488)

  Источник: [apr_encode.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L253) · [apr_encode.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_83e08e9cb4cb5d5d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L412)

  Преобразуйте двоичные данные в base16 (шестнадцатеричный).

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L412):**

  ```lm2
  document\binary\apr\encode_base16_binary(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1269)

  Источник: [apr_encode.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L504) · [apr_encode.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_707f4b5ed133e322).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L428)

  Преобразование двоичных данных в base32.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L428):**

  ```lm2
  document\binary\apr\encode_base32_binary(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-741)

  Источник: [apr_encode.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L340) · [apr_encode.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_05475446fd031b31).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L445)

  Преобразуйте двоичные данные в base64.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L445):**

  ```lm2
  document\binary\apr\encode_base64_binary(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-280)

  Источник: [apr_encode.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L170) · [apr_encode.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4bddd0d97753e159).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L192)

  Преобразуйте base16 (шестнадцатеричный) в двоичные данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base16_binary).

  **Форма вызова [`apr_pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L192):**

  ```lm2
  document\binary\apr\pdecode_base16_binary(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1553)

  Источник: [apr_encode.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L627) · [apr_encode.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cca1eb2b12f2f6c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L206)

  Преобразуйте base32 или base32hex с заполнением или без него в двоичные данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base32_binary).

  **Форма вызова [`apr_pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L206):**

  ```lm2
  document\binary\apr\pdecode_base32_binary(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1187)

  Источник: [apr_encode.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L464) · [apr_encode.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4c71e00d05c83701).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L220)

  Преобразуйте base64 или base64url с заполнением или без него в двоичные данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base64_binary).

  **Форма вызова [`apr_pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L220):**

  ```lm2
  document\binary\apr\pdecode_base64_binary(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-604)

  Источник: [apr_encode.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L298) · [apr_encode.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ce384f583f23f9e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L242)

  Преобразуйте двоичные данные в формат base16 (шестнадцатеричный) и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base16_binary).

  **Форма вызова [`apr_pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L242):**

  ```lm2
  document\binary\apr\pencode_base16_binary(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1347)

  Источник: [apr_encode.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L543) · [apr_encode.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5e8dd1c9282f3be7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L255)

  Преобразуйте двоичные данные в base32 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base32_binary).

  **Форма вызова [`apr_pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L255):**

  ```lm2
  document\binary\apr\pencode_base32_binary(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-874)

  Источник: [apr_encode.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L379) · [apr_encode.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_df90b5125e8ec03f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L269)

  Преобразуйте двоичные данные в base64 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base64_binary).

  **Форма вызова [`apr_pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L269):**

  ```lm2
  document\binary\apr\pencode_base64_binary(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-371)

  Источник: [apr_encode.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L210) · [apr_encode.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8403892f34d54a45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15375)

  Добавляет string byte `string` длиной `length` к stream CBOR, предоставленному `encoder.` CBOR . string byte представляют собой произвольные необработанные данные.

  **Форма вызова [`cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15375):**

  ```lm2
  document\binary\tinycbor\cbor_encode_byte_string(input_encoder input_string input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-463)

  Источник: [cborencoder.c:457](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L457) · [cbor.h:251](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_9897ab74852ae1c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_byte_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L251)

- [`document\binary\cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L15994)

  **Форма вызова [`cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L15994):**

  ```lm2
  document\binary\tinycbor\cbor_encode_null(input_encoder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbor.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-257)

  Источник: [cbor.h:257](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0c319438c6713f6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_null](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L257)

- [`document\binary\cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L15554)

  Добавляет значение CBOR Simple Type `value` к stream CBOR, предоставленному кодировщиком.

  **Форма вызова [`cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L15554):**

  ```lm2
  document\binary\tinycbor\cbor_encode_simple_value(input_encoder input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-388)

  Источник: [cborencoder.c:381](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L381) · [cbor.h:246](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f09bcc52bab29783).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_simple_value](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L246)

- [`document\binary\cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L15297)

  Добавляет тег CBOR `tag` к stream CBOR, предоставленному `encoder.`.

  **Форма вызова [`cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L15297):**

  ```lm2
  document\binary\tinycbor\cbor_encode_tag(input_encoder input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-432)

  Источник: [cborencoder.c:427](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L427) · [cbor.h:247](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_3c731a0a6687cfab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_tag](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L247)

- [`document\binary\cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L15342)

  Добавляет текстовую string `string` длины `length` к stream CBOR, предоставленному `encoder.` CBOR , требуется, чтобы `string` был действительным UTF-8, , но TinyCBOR не выполняет проверку правильности.

  **Форма вызова [`cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L15342):**

  ```lm2
  document\binary\tinycbor\cbor_encode_text_string(input_encoder input_string input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-475)

  Источник: [cborencoder.c:468](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L468) · [cbor.h:248](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0a4e4e1df444fd28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_text_string](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L248)

- [`document\binary\cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L15326)

  **Форма вызова [`cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L15326):**

  ```lm2
  document\binary\tinycbor\cbor_encode_text_stringz(input_encoder input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbor.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-249)

  Источник: [cbor.h:249](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2c514d2518f2afbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_text_stringz](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L249)

- [`document\binary\cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L15999)

  **Форма вызова [`cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L15999):**

  ```lm2
  document\binary\tinycbor\cbor_encode_undefined(input_encoder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbor.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-259)

  Источник: [cbor.h:259](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_e7f2f7406fd20a8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_undefined](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L259)

- [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L16057)

  **Форма вызова [`cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L16057):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(input_encoder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbor.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-285)

  Источник: [cbor.h:285](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_a902960495df5f9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_get_extra_bytes_needed](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L285)

- [`document\binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16047)

  **Форма вызова [`cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16047):**

  ```lm2
  document\binary\tinycbor\cbor_value_finish_string_iteration(input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbor.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-541)

  Источник: [cbor.h:541](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_fe4672b56ff872cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_value_finish_string_iteration](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L541)

- [`document\binary\cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L799)

  Записывает двоичные данные на серверную часть

  **Форма вызова [`cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L799):**

  ```lm2
  document\binary\cmp\cmp_write_bin(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1249)

  Источник: [cmp.h:211](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L211) · [cmp.h:212](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_f7319ee4b9eb8076).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L212)

- [`document\binary\cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L784)

  **Форма вызова [`cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L784):**

  ```lm2
  document\binary\cmp\cmp_write_bin16(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1199)

  Источник: [cmp.h:434](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cd257871b9acd186).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L434)

- [`document\binary\cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L1772)

  **Форма вызова [`cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L1772):**

  ```lm2
  document\binary\cmp\cmp_write_bin16_marker(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1186)

  Источник: [cmp.h:433](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d69dafc0201525dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L433)

- [`document\binary\cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L806)

  **Форма вызова [`cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L806):**

  ```lm2
  document\binary\cmp\cmp_write_bin32(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1226)

  Источник: [cmp.h:436](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cab43d4d75b94f6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L436)

- [`document\binary\cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L1820)

  **Форма вызова [`cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L1820):**

  ```lm2
  document\binary\cmp\cmp_write_bin32_marker(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1213)

  Источник: [cmp.h:435](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_529e6dbe75ce9b71).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L435)

- [`document\binary\cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L820)

  **Форма вызова [`cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L820):**

  ```lm2
  document\binary\cmp\cmp_write_bin8(input_ctx input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1172)

  Источник: [cmp.h:432](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ddb1239a2dd62fc1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L432)

- [`document\binary\cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L1936)

  **Форма вызова [`cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L1936):**

  ```lm2
  document\binary\cmp\cmp_write_bin8_marker(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1161)

  Источник: [cmp.h:431](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c450b79a4cd29f78).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L431)

- [`document\binary\cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L1828)

  Записывает маркер двоичных данных на серверную часть. Это полезно, если вы записываете данные порциями, а не по одному.

  **Форма вызова [`cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L1828):**

  ```lm2
  document\binary\cmp\cmp_write_bin_marker(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1240)

  Источник: [cmp.h:214](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L214) · [cmp.h:218](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_47d19190a37e840b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_bin_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L218)

- [`document\binary\cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L1070)

  Записывает расширенный type в бэкэнд

  **Форма вызова [`cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L1070):**

  ```lm2
  document\binary\cmp\cmp_write_ext(input_ctx input_type input_size input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1558)

  Источник: [cmp.h:226](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L226) · [cmp.h:227](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3831e1bf4c984107).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L227)

- [`document\binary\cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L1030)

  **Форма вызова [`cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L1030):**

  ```lm2
  document\binary\cmp\cmp_write_ext16(input_ctx input_type input_size input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1499)

  Источник: [cmp.h:461](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_7e9e698e49a5f143).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L461)

- [`document\binary\cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1014)

  **Форма вызова [`cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1014):**

  ```lm2
  document\binary\cmp\cmp_write_ext16_marker(input_ctx input_type input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1481)

  Источник: [cmp.h:460](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c06d5d9cbbb366bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext16_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L460)

- [`document\binary\cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L1078)

  **Форма вызова [`cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L1078):**

  ```lm2
  document\binary\cmp\cmp_write_ext32(input_ctx input_type input_size input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1528)

  Источник: [cmp.h:464](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_616527daebee7c3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext32](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L464)

- [`document\binary\cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1044)

  **Форма вызова [`cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1044):**

  ```lm2
  document\binary\cmp\cmp_write_ext32_marker(input_ctx input_type input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1510)

  Источник: [cmp.h:463](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b0ab43f7200f8dfb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext32_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L463)

- [`document\binary\cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L1108)

  **Форма вызова [`cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L1108):**

  ```lm2
  document\binary\cmp\cmp_write_ext8(input_ctx input_type input_size input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1470)

  Источник: [cmp.h:458](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_6bae142263d72eed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext8](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L458)

- [`document\binary\cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1092)

  **Форма вызова [`cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1092):**

  ```lm2
  document\binary\cmp\cmp_write_ext8_marker(input_ctx input_type input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1454)

  Источник: [cmp.h:457](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2e618ed425a6381b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext8_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L457)

- [`document\binary\cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1053)

  Записывает маркер расширенного type в серверную часть. Это полезно, если вы хотите записывать данные type порциями, а не по одному.

  **Форма вызова [`cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1053):**

  ```lm2
  document\binary\cmp\cmp_write_ext_marker(input_ctx input_type input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1539)

  Источник: [cmp.h:230](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L230) · [cmp.h:234](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_abf4f14fe8d5eb9b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_ext_marker](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L234)

- [`document\binary\cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L972)

  **Форма вызова [`cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L972):**

  ```lm2
  document\binary\cmp\cmp_write_fixext1(input_ctx input_type input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1355)

  Источник: [cmp.h:447](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8a2bfaef832b60d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext1](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L447)

- [`document\binary\cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L979)

  **Форма вызова [`cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L979):**

  ```lm2
  document\binary\cmp\cmp_write_fixext16(input_ctx input_type input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1443)

  Источник: [cmp.h:455](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b1b62887f7b19663).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixext16](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L455)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx`, `writer` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `Bytes` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `len`, `slen`, `length`, `uMinLen`, `size`, `uPos`, `uLen` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uMajorType`, `uTagRequirement`, `uTag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `nExponent`, `BigNumMantissa`, `bBigNumIsNegative` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |
| `parentEncoder`, `buffer`, `pBytes`, `Storage`, `pEncodedCBOR`, `uEncodedLen` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L11044)

  Добавьте несколько уже закодированных byte CBOR.

  **Форма вызова [`QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L11044):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncoded(input_pCtx input_Encoded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-635)

  Источник: [qcbor_encode.h:1948](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1948) · [qcbor_encode.h:1967](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1967)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_975fb575b95f18af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddEncoded](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1967)

- [`document\binary\QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L11066)

  Вместо этого используйте QCBOREncode_AddTRegex().

  **Форма вызова [`QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L11066):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddRegex(input_pCtx input_Regex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3863)

  Источник: [qcbor_encode.h:2450](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2450) · [qcbor_encode.h:2452](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2452)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2f82fea169b5d45a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddRegex](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2452)

- [`document\binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L13061)

  Добавьте регулярное выражение, совместимое с Perl.

  **Форма вызова [`QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L13061):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTRegex(input_pCtx input_uTagRequirement input_Regex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:3832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3832)

  Источник: [qcbor_encode.h:1378](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1378) · [qcbor_encode.h:1393](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1393)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aaa8ed91f7428828).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddTRegex](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1393)

- [`document\binary\QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L13926)

  Добавьте "undef" к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L13926):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndef(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4126)

  Источник: [qcbor_encode.h:1582](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1582) · [qcbor_encode.h:1597](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1597)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8cb5ac618d0d2da8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_AddUndef](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1597)

- [`document\binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L8810)

  Закодируйте заголовок элемента данных CBOR.

  **Результат:** pointer и длина закодированной головки или

  **Форма вызова [`QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L8810):**

  ```lm2
  document\binary\qcbor\QCBOREncode_EncodeHead(input_Buffer input_uMajorType input_uMinLen input_uNumber)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-269)

  Источник: [qcbor_encode.c:265](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L265) · [qcbor_encode.h:2178](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2178)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ef6f1f9a89cb86b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_EncodeHead](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2215)

- [`document\binary\QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L12832)

  Получите закодированный результат.

  **Результат:** QCBOR_SUCCESS Возвращается кодированный CBOR.

  QCBOR_ERR_TOO_MANY_CLOSES Ошибка вложения

  QCBOR_ERR_CLOSE_MISMATCH Ошибка вложения

  QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN Ошибка вложения

  QCBOR_ERR_BUFFER_TOO_LARGE Размер закодированного output buffer

  QCBOR_ERR_BUFFER_TOO_SMALL Размер закодированного output buffer

  QCBOR_ERR_ARRAY_NESTING_TOO_DEEP Предел реализации

  QCBOR_ERR_ARRAY_TOO_LONG Предел реализации

  В случае успеха pointer и длина закодированного CBOR возвращаются в `*pEncodedCBOR.`. pointer — это тот же pointer, который был передан в QCBOREncode_Init(). Обратите внимание, что он не является константным при передаче в QCBOREncode_Init(), но является константным при возврате сюда.  Длина будет меньше или равна длине, переданной при вызове QCBOREncode_Init(), поскольку это длина фактического результата, а не размера buffer, в который он был записан.

  Если `NULL` был передан для `Storage.ptr` при вызове QCBOREncode_Init(), здесь будет возвращен `NULL`, но длина будет такой же, как у CBOR, который должен был быть закодирован.

  Ошибки кодирования в первую очередь проявляются здесь, поскольку большинство других function кодирования не возвращают ошибки. Они просто устанавливают состояние ошибки в context кодирования, после чего никакая function кодирования ничего не делает.

  Здесь проявляются три type ошибок. Первый type — это ошибки вложения, когда количество вызовов `QCBOREncode_OpenXxx`() не соответствует количеству вызовов `QCBOREncode_CloseXxx`(). Решение — исправить вызывающий код.

  Второй type ошибки связан с тем, что указанный buffer либо слишком мал, либо слишком велик. Решение состоит в том, чтобы предоставить buffer правильного размера.

  Третий type связан с ограничениями в этой реализации.

  **Форма вызова [`QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L12832):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Finish(input_pCtx input_pEncodedCBOR)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1060)

  Источник: [qcbor_encode.c:1056](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L1056) · [qcbor_encode.h:1976](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L1976)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e6647c020fd84248).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Finish](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2047)

- [`document\binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L12857)

  Получите закодированный CBOR и статус ошибки.

  **Результат:** Те же ошибки, что и у QCBOREncode_Finish().

  Эта function аналогична QCBOREncode_Finish(), но возвращает только размер закодированного вывода.

  **Форма вызова [`QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L12857):**

  ```lm2
  document\binary\qcbor\QCBOREncode_FinishGetSize(input_pCtx input_uEncodedLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1084)

  Источник: [qcbor_encode.c:1080](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L1080) · [qcbor_encode.h:2050](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2050)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a540d99b5d4e2cfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_FinishGetSize](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2063)

- [`document\binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L13860)

  Получите состояние ошибки кодирования.

  **Результат:** Один из `QCBORError`. См. return value из QCBOREncode_Finish().

  Обычно ошибки кодирования необходимо обрабатывать только в конце кодирования, когда вызывается QCBOREncode_Finish(). Это можно вызвать, чтобы получить результат ошибки до завершения, если возникнет необходимость остановить кодирование перед вызовом QCBOREncode_Finish().

  **Форма вызова [`QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L13860):**

  ```lm2
  document\binary\qcbor\QCBOREncode_GetErrorState(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4364)

  Источник: [qcbor_encode.h:2095](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2095) · [qcbor_encode.h:2109](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2109)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_70693b5c57065d9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_GetErrorState](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2109)

- [`document\binary\QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L10956)

  Инициализируйте кодировщик.

  **Форма вызова [`QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L10956):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Init(input_pCtx input_Storage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-257)

  Источник: [qcbor_encode.c:253](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L253) · [qcbor_encode.h:430](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_408f897c03725f99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Init](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L486)

- [`document\binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L12970)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L12970):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddBuffer(input_pCtx input_uMajorType input_Bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-622)

  Источник: [qcbor_encode.h:2562](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2562) · [qcbor_encode.h:2564](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2564)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_af3d981c95ba879b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Private_AddBuffer](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2564)

- [`document\binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L12923)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L12923):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddExpMantissa(input_pCtx input_uTag input_BigNumMantissa input_bBigNumIsNegative input_nMantissa input_nExponent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-710)

  Источник: [qcbor_encode.h:2603](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2603) · [qcbor_encode.h:2605](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2605)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c5414ce7ed5ad81c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Private_AddExpMantissa](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2605)

- [`document\binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L11998)

  Полуприватный method для добавления простых элементов и чисел с плавающей запятой.

  **Форма вызова [`QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L11998):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddType7(input_pMe input_uMinLen input_uArgument)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2629)

  Источник: [qcbor_encode.h:2613](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2613) · [qcbor_encode.h:2629](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2629)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1f0027d9b27dfd0a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Private_AddType7](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2629)

- [`document\binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L12015)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L12015):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AppendCBORHead(input_pMe input_uMajorType input_uArgument input_uMinLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [qcbor_encode.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-548)

  Источник: [qcbor_encode.c:535](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/qcbor_encode.c#L535) · [qcbor_encode.h:2555](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2555)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ba0daeeb620d8333).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Private_AppendCBORHead](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2556)

- [`document\binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L13872)

  Получите buffer хранения, переданный в QCBOREncode_Init().

  **Результат:** buffer хранения вывода передается в QCBOREncode_Init().

  Это не дает никакой информации о том, сколько было закодировано или о состоянии ошибки. Он просто возвращает точный `UsefulOutBuf`, указанный в QCBOREncode_Init().

  **Форма вызова [`QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L13872):**

  ```lm2
  document\binary\qcbor\QCBOREncode_RetrieveOutputStorage(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4357)

  Источник: [qcbor_encode.h:2080](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2080) · [qcbor_encode.h:2092](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2092)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0c14e08a600a8956).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_RetrieveOutputStorage](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2092)

- [`document\binary\QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L13906)

  Возвращает текущий конец закодированных данных.

  **Результат:** Байтовое offset конца закодированных данных.

  Целью этого является обеспечение возможности криптографического хеширования части уже закодированных данных CBOR. Тогда, возможно, к закодированному выводу добавляется подпись поверх хешированного CBOR. В этом нет ничего особенного для хеширования или подписи, поэтому это можно использовать и для других целей.

  Вызовите это, чтобы получить offset начала закодированных элементов CBOR, подлежащих хэшированию, затем вызов QCBOREncode_SubString().
  QCBOREncode_Tell()  также может быть вызван дважды, сначала для получения
  offset начала и второе для offset конца. Эти offset могут быть применены к выходному buffer хранения.

  Это вернет успешно, даже если кодер находится в состоянии ошибки.

  предупреждение: все array и карты определенной длины, открытые до первого вызова QCBOREncode_Tell(), не должны закрываться до тех пор, пока подстрока не будет получена и обработана. Аналогично, каждый array или карта определенной длины, открытый после первого вызова QCBOREncode_Tell(), должен быть закрыт до того, как будет получена подстрока.
  и обработано.  То же самое относится и к открытым байтовым string. Эти ошибки не обнаруживаются. Это происходит потому, что QCBOR возвращается и вставляет длины array и карт определенной длины, когда они закрыты. Эта вставка сделает offset неправильными.

  **Форма вызова [`QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L13906):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Tell(input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [qcbor_encode.h:4385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4385)

  Источник: [qcbor_encode.h:2112](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2112) · [qcbor_encode.h:2145](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2145)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2df2ef5f2c86a43a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: QCBOREncode_Tell](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/qcbor_encode.h#L2145)

- [`document\binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L13462)

  Добавьте byte в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L13462):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendData(input_pUOutBuf input_pBytes input_uLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2179)

  Источник: [UsefulBuf.h:1136](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1136) · [UsefulBuf.h:1146](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1146)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_628d1844a1850c99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_AppendData](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1146)

- [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13390)

  Добавьте `UsefulBuf` в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13390):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUsefulBuf(input_pUOutBuf input_NewData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2171)

  Источник: [UsefulBuf.h:1123](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1123) · [UsefulBuf.h:1132](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1132)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_878181554c338cce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_AppendUsefulBuf](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1132)

- [`document\binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L14202)

  Возвращает, были ли добавлены какие-либо данные в `UsefulOutBuf`.

  **Результат:** 1, если выходное положение находится в начале, 0, если нет.

  **Форма вызова [`UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L14202):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AtStart(input_pUOutBuf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1991)

  Источник: [UsefulBuf.h:942](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L942) · [UsefulBuf.h:949](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L949)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9044b9d41ffac7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_AtStart](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L949)

- [`document\binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L13479)

  Вставьте buffer данных в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L13479):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertData(input_pUOutBuf input_pBytes input_uLen input_uPos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [UsefulBuf.h:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1997)

  Источник: [UsefulBuf.h:991](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L991) · [UsefulBuf.h:1003](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1003)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aac6a6d14cfea7cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_InsertData](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L1003)

- [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13404)

  Вставляет byte в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13404):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUsefulBuf(input_pUOutBuf input_NewData input_uPos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [UsefulBuf.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-224)

  Источник: [UsefulBuf.c:187](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/src/UsefulBuf.c#L187) · [UsefulBuf.h:952](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L952)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a6ae11544afc013f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor: UsefulOutBuf_InsertUsefulBuf](https://github.com/laurencelundblade/QCBOR/blob/7a2f7e66b3a61cf62444bf981a2c1efc0f5f6faa/inc/qcbor/UsefulBuf.h#L986)

- [`document\binary\base64_encode`](../../docs/core_catalog/bindings/document.lm2#L599)

  Закодируйте текстовую string, используя кодировку base64.

  **Результат:** длина закодированной string

  **Форма вызова [`apr_base64_encode`](../../docs/core_catalog/bindings/document.lm2#L599):**

  ```lm2
  document\binary\apr_util\base64_encode(input_coded_dst input_plain_src input_len_plain_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_base64.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-216)

  Источник: [apr_base64.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L62) · [apr_base64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_becddb92e2c387dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L569)

  Учитывая длину незакодированной string, получите длину закодированной string.

  **Результат:** длина string после ее кодирования, включая завершающий \0

  **Форма вызова [`apr_base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L569):**

  ```lm2
  document\binary\apr_util\base64_encode_len(input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_base64.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-209)

  Источник: [apr_base64.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L53) · [apr_base64.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4995926417c4fdcd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\decode_base16`](../../docs/core_catalog/bindings/document.lm2#L297)

  Преобразование base16 (шестнадцатеричного) в текстовые данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base16 или APR_BADCH, если присутствует символ, отличный от base16, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base16`](../../docs/core_catalog/bindings/document.lm2#L297):**

  ```lm2
  document\binary\apr\decode_base16(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1373)

  Источник: [apr_encode.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L561) · [apr_encode.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3165a34b7313dd81).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base32`](../../docs/core_catalog/bindings/document.lm2#L316)

  Преобразование base32 или base32hex с заполнением или без него в текстовые данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base32 или APR_BADCH, если присутствует символ, отличный от base32, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base32`](../../docs/core_catalog/bindings/document.lm2#L316):**

  ```lm2
  document\binary\apr\decode_base32(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-899)

  Источник: [apr_encode.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L397) · [apr_encode.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b5c1ce9bec8bffb5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base64`](../../docs/core_catalog/bindings/document.lm2#L335)

  Преобразуйте base64 или base64url с заполнением или без него в текстовые данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base64 или APR_BADCH, если присутствует символ, отличный от base64, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base64`](../../docs/core_catalog/bindings/document.lm2#L335):**

  ```lm2
  document\binary\apr\decode_base64(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-396)

  Источник: [apr_encode.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L228) · [apr_encode.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_688b34c38afc3349).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base16`](../../docs/core_catalog/bindings/document.lm2#L352)

  Преобразование текстовых данных в формат base16 (шестнадцатеричный).

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base16`](../../docs/core_catalog/bindings/document.lm2#L352):**

  ```lm2
  document\binary\apr\encode_base16(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1213)

  Источник: [apr_encode.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L483) · [apr_encode.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9db2edfa2a75cd61).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base32`](../../docs/core_catalog/bindings/document.lm2#L369)

  Преобразование текстовых данных в base32.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base32`](../../docs/core_catalog/bindings/document.lm2#L369):**

  ```lm2
  document\binary\apr\encode_base32(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-630)

  Источник: [apr_encode.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L318) · [apr_encode.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d72d6aac7a7af5e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base64`](../../docs/core_catalog/bindings/document.lm2#L387)

  Преобразование текстовых данных в base64.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base64`](../../docs/core_catalog/bindings/document.lm2#L387):**

  ```lm2
  document\binary\apr\encode_base64(input_dest input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-211)

  Источник: [apr_encode.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L147) · [apr_encode.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c6abc19fc9e0d94b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L99)

  Преобразуйте base16 (шестнадцатеричный) и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base16).

  **Форма вызова [`apr_pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L99):**

  ```lm2
  document\binary\apr\pdecode_base16(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1528)

  Источник: [apr_encode.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L609) · [apr_encode.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_226196d816cff592).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L113)

  Преобразуйте base32 или base32hex с заполнением или без него в текстовые данные и возвращайте результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base32).

  **Форма вызова [`apr_pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L113):**

  ```lm2
  document\binary\apr\pdecode_base32(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1162)

  Источник: [apr_encode.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L445) · [apr_encode.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_297ece0fd111b1f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L127)

  Преобразуйте base64 или base64url с заполнением или без него в текстовые данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base64_binary).

  **Форма вызова [`apr_pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L127):**

  ```lm2
  document\binary\apr\pdecode_base64(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-579)

  Источник: [apr_encode.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L278) · [apr_encode.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d51f3374bdae55f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L141)

  Преобразуйте текстовые данные в формат base16 (шестнадцатеричный) и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base16).

  **Форма вызова [`apr_pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L141):**

  ```lm2
  document\binary\apr\pencode_base16(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1322)

  Источник: [apr_encode.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L524) · [apr_encode.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6faed1cb2468169b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L155)

  Преобразуйте текстовые данные в формат base32 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base32).

  **Форма вызова [`apr_pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L155):**

  ```lm2
  document\binary\apr\pencode_base32(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-849)

  Источник: [apr_encode.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L360) · [apr_encode.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8425c9b9605718ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L170)

  Преобразуйте текстовые данные в формат base64 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base64).

  **Форма вызова [`apr_pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L170):**

  ```lm2
  document\binary\apr\pencode_base64(input_p input_src input_slen input_flags input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_encode.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-346)

  Источник: [apr_encode.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L191) · [apr_encode.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_68b889904b38692e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L15360)

  Помещает данные длиной `length` из `raw` в buffer кодирования \a encoder. Эту function можно использовать, если вы сохранили данные в кодировке CBOR и хотите поместить их в текущий buffer кодирования. Помните, что вы несете ответственность за достоверность данных в `raw` и за то, чтобы достоверность результирующего stream после этой операции оставалась действительной.

  **Форма вызова [`cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L15360):**

  ```lm2
  document\binary\tinycbor\cbor_encode_raw(input_encoder input_raw input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-489)

  Источник: [cborencoder.c:480](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L480) · [cbor.h:253](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_19d3364e050caf23).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encode_raw](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L253)

- [`document\binary\cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L15460)

  Создает array CBOR в stream CBOR, предоставленном `parentEncoder`, и инициализирует `arrayEncoder`, чтобы элементы можно было добавлять в array с помощью function CborEncoder. array необходимо завершить вызовом cbor_encoder_close_container() или cbor_encoder_close_container_checked() с теми же parameter `encoder` и `arrayEncoder`.

  **Форма вызова [`cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L15460):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_create_array(input_parentEncoder input_arrayEncoder input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-537)

  Источник: [cborencoder.c:523](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L523) · [cbor.h:270](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b6416bcee224a875).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_create_array](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L270)

- [`document\binary\cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L15477)

  Создает карту CBOR в stream CBOR, предоставленном `parentEncoder`, и инициализирует `mapEncoder`, чтобы элементы можно было добавлять на карту с помощью function CborEncoder. Сопоставление должно быть завершено путем вызова cbor_encoder_close_container() или cbor_encoder_close_container_checked() с теми же parameter `encoder` и `mapEncoder`.

  **Форма вызова [`cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L15477):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_create_map(input_parentEncoder input_mapEncoder input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-561)

  Источник: [cborencoder.c:542](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L542) · [cbor.h:271](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_51dca7d4afcb8b06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_create_map](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L271)

- [`document\binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L15623)

  **Форма вызова [`cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L15623):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_get_buffer_size(input_encoder input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cbor.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-280)

  Источник: [cbor.h:280](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b4614a8ac8da2f6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_get_buffer_size](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L280)

- [`document\binary\cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L15515)

  Инициализирует structure CborEncoder `encoder`, указывая ее на buffer \a buffer размера `size.`. field `flags` в настоящее время не используется и должно быть равно нулю.

  **Форма вызова [`cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L15515):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_init(input_encoder input_buffer input_size input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-195)

  Источник: [cborencoder.c:190](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cborencoder.c#L190) · [cbor.h:241](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_1cbc8a834cc08c9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_init](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L241)

- [`document\binary\cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L15284)

  **Форма вызова [`cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L15284):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_init_writer(input_encoder input_writer input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cborencoder.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-203)

  Источник: [cbor.h:242](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L242) · [cborencoder.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinycbor/src/cborencoder.c#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0c0b86380a757226).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: tinycbor: cbor_encoder_init_writer](https://github.com/intel/tinycbor/blob/56d325f6ed8f40d2ef136afcdf9183510a524549/src/cbor.h#L242)

- [`document\binary\cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L2196)

  Записывает false на серверную часть

  **Форма вызова [`cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L2196):**

  ```lm2
  document\binary\cmp\cmp_write_false(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1002)

  Источник: [cmp.h:170](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L170) · [cmp.h:171](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a983a6e7bdc377da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_false](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L171)

- [`document\binary\cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L1942)

  **Форма вызова [`cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L1942):**

  ```lm2
  document\binary\cmp\cmp_write_fixarray(input_ctx input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [cmp.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1258)

  Источник: [cmp.h:438](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_5591b46df7cfe23f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: cmp: cmp_write_fixarray](https://github.com/camgunz/cmp/blob/fba1ac1121434ad480d62ebc4e2f9a495e2ed4b3/cmp.h#L438)

<a id="example-capi_4995926417c4fdcd"></a>
#### Шаблон вызова: `document\binary\base64_encode_len`

Вычисление выходной ёмкости для кодирования трёх байтов в Base64.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        int: len
        return: int
        run:
            return: document\binary\base64_encode_len(len)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `len` | `3` — Input byte length, excluding any source NUL terminator. |

Условия этого примера:

- The result includes the destination NUL: three bytes produce four Base64 characters plus one terminator.

Проверка ожидает нативный результат: `5`.

[Пример LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2#L48) · [Проверка LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2#L61)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_b4614a8ac8da2f6c"></a>
#### Шаблон вызова: `document\binary\cbor_encoder_get_buffer_size`

Кодирование беззнакового целого 24 и измерение полученных двух байтов CBOR.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @document\binary\tinycbor\const_CborEncoder: encoder
        const_uint8_t_ptr: buffer
        return: size_t
        run:
            return: document\binary\cbor_encoder_get_buffer_size(encoder buffer)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `encoder` | A CborEncoder initialized with an eight-byte destination and flags=0, after a successful cbor_encode_uint of 24. |
| `buffer` | The same original buffer pointer passed to cbor_encoder_init. |

Условия этого примера:

- Check cbor_encode_uint returned CborNoError before querying the buffer size; the destination must not have overflowed.
- The buffer remains caller-owned. The encoder and original buffer pointer must refer to the same live allocation.

Проверка ожидает нативный результат: `2`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| CBOR additional-information marker 24 followed by the byte value 24. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[24, 24]` |

[Пример LMX](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2#L57) · [Проверка LMX](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2#L77)

Статус исполнения проверок: `NOT_RUN`.
