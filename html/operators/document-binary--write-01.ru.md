# Кодирование и запись — 1

Кодирование и запись — библиотеки Apache APR, Apache APR-util, CMP, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L652) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L38) | Преобразование двоичных данных в Base64 и другие текстовые представления. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L555) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L8649) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L15475) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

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

- [`document\binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L11622)

  Вместо этого используйте QCBOREncode_AddTB64TextToMapSZ().

  **Форма вызова [`QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L11622):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64TextToMap(input_pCtx input_szLabel input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3756) · [Адаптер LMX: document.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11613)

  Источник: [qcbor_encode.h:2426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2426) · [Адаптер LMX: document.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11613) · [qcbor_encode.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2428) · [Адаптер LMX: document.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11613)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7ba1112261d1cc6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2428 (qcbor: QCBOREncode_AddB64TextToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2428) · [Адаптер LMX: document.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11613)

- [`document\binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12525)

  Вместо этого используйте QCBOREncode_AddTB64TextToMapN().

  **Форма вызова [`QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12525):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64TextToMapN(input_pCtx input_nLabel input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3764) · [Адаптер LMX: document.lm2:12516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12516)

  Источник: [qcbor_encode.h:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2430) · [Адаптер LMX: document.lm2:12516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12516) · [qcbor_encode.h:2432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2432) · [Адаптер LMX: document.lm2:12516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12516)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3b823661a0dadfe3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2432 (qcbor: QCBOREncode_AddB64TextToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2432) · [Адаптер LMX: document.lm2:12516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12516)

- [`document\binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11630)

  Вместо этого используйте QCBOREncode_AddTB64URLTextToMapSZ().

  **Форма вызова [`QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11630):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64URLTextToMap(input_pCtx input_szLabel input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3811) · [Адаптер LMX: document.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11613)

  Источник: [qcbor_encode.h:2438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2438) · [Адаптер LMX: document.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11613) · [qcbor_encode.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2440) · [Адаптер LMX: document.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11613)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_121a34921b0888d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2440 (qcbor: QCBOREncode_AddB64URLTextToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2440) · [Адаптер LMX: document.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11613)

- [`document\binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12533)

  Вместо этого используйте QCBOREncode_AddTB64URLTextToMapN().

  **Форма вызова [`QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12533):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64URLTextToMapN(input_pCtx input_nLabel input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3822) · [Адаптер LMX: document.lm2:12516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12516)

  Источник: [qcbor_encode.h:2444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2444) · [Адаптер LMX: document.lm2:12516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12516) · [qcbor_encode.h:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2446) · [Адаптер LMX: document.lm2:12516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12516)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1c1b9df43a2c9bf8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2446 (qcbor: QCBOREncode_AddB64URLTextToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2446) · [Адаптер LMX: document.lm2:12516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12516)

- [`document\binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L11800)

  Вместо этого используйте QCBOREncode_AddTBigFloatBigNumToMapSZ().

  **Форма вызова [`QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L11800):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatBigNumToMap(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3632) · [Адаптер LMX: document.lm2:11787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11787)

  Источник: [qcbor_encode.h:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2393) · [Адаптер LMX: document.lm2:11787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11787) · [qcbor_encode.h:2395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2395) · [Адаптер LMX: document.lm2:11787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11787)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_37ca9dadc56ab263).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2395 (qcbor: QCBOREncode_AddBigFloatBigNumToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2395) · [Адаптер LMX: document.lm2:11787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11787)

- [`document\binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12679)

  Вместо этого используйте QCBOREncode_AddTBigFloatBigNumToMapN().

  **Форма вызова [`QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12679):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3647) · [Адаптер LMX: document.lm2:12666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12666)

  Источник: [qcbor_encode.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2401) · [Адаптер LMX: document.lm2:12666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12666) · [qcbor_encode.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2403) · [Адаптер LMX: document.lm2:12666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12666)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8cc94a0cb03f6ac6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2403 (qcbor: QCBOREncode_AddBigFloatBigNumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2403) · [Адаптер LMX: document.lm2:12666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12666)

- [`document\binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11988)

  Вместо этого используйте QCBOREncode_AddTBigFloatToMapSZ().

  **Форма вызова [`QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11988):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatToMap(input_pCtx input_szLabel input_nMantissa input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3538) · [Адаптер LMX: document.lm2:11978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11978)

  Источник: [qcbor_encode.h:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2372) · [Адаптер LMX: document.lm2:11978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11978) · [qcbor_encode.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2374) · [Адаптер LMX: document.lm2:11978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11978)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_27d3ed680c38701d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2374 (qcbor: QCBOREncode_AddBigFloatToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2374) · [Адаптер LMX: document.lm2:11978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11978)

- [`document\binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12825)

  Вместо этого используйте QCBOREncode_AddTBigFloatToMapN().

  **Форма вызова [`QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12825):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatToMapN(input_pCtx input_nLabel input_nMantissa input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3551) · [Адаптер LMX: document.lm2:12816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12816)

  Источник: [qcbor_encode.h:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2379) · [Адаптер LMX: document.lm2:12816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12816) · [qcbor_encode.h:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2381) · [Адаптер LMX: document.lm2:12816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12816)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2ddc351002304c94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2381 (qcbor: QCBOREncode_AddBigFloatToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2381) · [Адаптер LMX: document.lm2:12816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12816)

- [`document\binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L11664)

  Вместо этого используйте QCBOREncode_AddTBinaryUUIDToMapSZ().

  **Форма вызова [`QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L11664):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBinaryUUIDToMap(input_pCtx input_szLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3155) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

  Источник: [qcbor_encode.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2284) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655) · [qcbor_encode.h:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2286) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f96b159b6b25f8b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2286 (qcbor: QCBOREncode_AddBinaryUUIDToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2286) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

- [`document\binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12567)

  Вместо этого используйте QCBOREncode_AddTBinaryUUIDToMapN().

  **Форма вызова [`QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12567):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBinaryUUIDToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3163) · [Адаптер LMX: document.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12558)

  Источник: [qcbor_encode.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2288) · [Адаптер LMX: document.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12558) · [qcbor_encode.h:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2290) · [Адаптер LMX: document.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12558)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fdfa761053be03b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2290 (qcbor: QCBOREncode_AddBinaryUUIDToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2290) · [Адаптер LMX: document.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12558)

- [`document\binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L12002)

  Вместо этого используйте QCBOREncode_AddBoolToMapSZ().

  **Форма вызова [`QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L12002):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBoolToMap(input_pCtx input_szLabel input_b)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4085) · [Адаптер LMX: document.lm2:11993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11993)

  Источник: [qcbor_encode.h:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2498) · [Адаптер LMX: document.lm2:11993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11993) · [qcbor_encode.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2500) · [Адаптер LMX: document.lm2:11993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11993)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0ed7036221e72333).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2500 (qcbor: QCBOREncode_AddBoolToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2500) · [Адаптер LMX: document.lm2:11993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11993)

- [`document\binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L12838)

  **Форма вызова [`QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L12838):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBoolToMapN(input_pCtx input_nLabel input_b)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4091) · [Адаптер LMX: document.lm2:12830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12830)

  Источник: [qcbor_encode.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1557) · [Адаптер LMX: document.lm2:12830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12830)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5a9877ad6416b160).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1557 (qcbor: QCBOREncode_AddBoolToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1557) · [Адаптер LMX: document.lm2:12830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12830)

- [`document\binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12009)

  **Форма вызова [`QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12009):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBoolToMapSZ(input_pCtx input_szLabel input_b)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4078) · [Адаптер LMX: document.lm2:11993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11993)

  Источник: [qcbor_encode.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1554) · [Адаптер LMX: document.lm2:11993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11993)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0053932039d23dda).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1554 (qcbor: QCBOREncode_AddBoolToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1554) · [Адаптер LMX: document.lm2:11993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11993)

- [`document\binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L11671)

  **Форма вызова [`QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L11671):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesLenOnlyToMap(input_pCtx input_szLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3099) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

  Источник: [qcbor_encode.h:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2666) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8da220cfb562480a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2666 (qcbor: QCBOREncode_AddBytesLenOnlyToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2666) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

- [`document\binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L12574)

  **Форма вызова [`QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L12574):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesLenOnlyToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3108) · [Адаптер LMX: document.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12558)

  Источник: [qcbor_encode.h:2671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2671) · [Адаптер LMX: document.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12558)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b2b48ccfc2b1282e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2671 (qcbor: QCBOREncode_AddBytesLenOnlyToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2671) · [Адаптер LMX: document.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12558)

- [`document\binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L11679)

  Вместо этого используйте QCBOREncode_AddBytesToMapSZ().

  **Форма вызова [`QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L11679):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesToMap(input_pCtx input_szLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3058) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

  Источник: [qcbor_encode.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2276) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655) · [qcbor_encode.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2278) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b183e9e1084f0b3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2278 (qcbor: QCBOREncode_AddBytesToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2278) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

- [`document\binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L12581)

  **Форма вызова [`QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L12581):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3064) · [Адаптер LMX: document.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12558)

  Источник: [qcbor_encode.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-888) · [Адаптер LMX: document.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12558)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_719be8c075a64963).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:888 (qcbor: QCBOREncode_AddBytesToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-888) · [Адаптер LMX: document.lm2:12558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12558)

- [`document\binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11686)

  **Форма вызова [`QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11686):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesToMapSZ(input_pCtx input_szLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3049) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

  Источник: [qcbor_encode.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-885) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f436095f1c2aca57).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:885 (qcbor: QCBOREncode_AddBytesToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-885) · [Адаптер LMX: document.lm2:11655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11655)

- [`document\binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L11939)

  Вместо этого используйте QCBOREncode_AddTDateEpochToMapSZ().

  **Форма вызова [`QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L11939):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateEpochToMap(input_pCtx input_szLabel input_nDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2991) · [Адаптер LMX: document.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11930)

  Источник: [qcbor_encode.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2268) · [Адаптер LMX: document.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11930) · [qcbor_encode.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2270) · [Адаптер LMX: document.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11930)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_16382eae73da181b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2270 (qcbor: QCBOREncode_AddDateEpochToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2270) · [Адаптер LMX: document.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11930)

- [`document\binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12763)

  Вместо этого используйте QCBOREncode_AddTDateEpochToMapN().

  **Форма вызова [`QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12763):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateEpochToMapN(input_pCtx input_nLabel input_nDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3000) · [Адаптер LMX: document.lm2:12755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12755)

  Источник: [qcbor_encode.h:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2272) · [Адаптер LMX: document.lm2:12755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12755) · [qcbor_encode.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2274) · [Адаптер LMX: document.lm2:12755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12755)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_035901e701535699).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2274 (qcbor: QCBOREncode_AddDateEpochToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2274) · [Адаптер LMX: document.lm2:12755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12755)

- [`document\binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11813)

  Вместо этого используйте QCBOREncode_AddTDateStringToMapSZ().

  **Форма вызова [`QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11813):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateStringToMap(input_pCtx input_szLabel input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3978) · [Адаптер LMX: document.lm2:11805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11805)

  Источник: [qcbor_encode.h:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2486) · [Адаптер LMX: document.lm2:11805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11805) · [qcbor_encode.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2488) · [Адаптер LMX: document.lm2:11805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11805)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3fc331892ef1abe2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2488 (qcbor: QCBOREncode_AddDateStringToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2488) · [Адаптер LMX: document.lm2:11805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11805)

- [`document\binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12693)

  Вместо этого используйте QCBOREncode_AddTDateStringToMapN.

  **Форма вызова [`QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12693):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateStringToMapN(input_pCtx input_nLabel input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3986) · [Адаптер LMX: document.lm2:12684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12684)

  Источник: [qcbor_encode.h:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2492) · [Адаптер LMX: document.lm2:12684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12684) · [qcbor_encode.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2494) · [Адаптер LMX: document.lm2:12684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12684)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0344642129de2da8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2494 (qcbor: QCBOREncode_AddDateStringToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2494) · [Адаптер LMX: document.lm2:12684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12684)

- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12662)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNumToMapN().

  **Форма вызова [`QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12662):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3466) · [Адаптер LMX: document.lm2:12649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12649)

  Источник: [qcbor_encode.h:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2358) · [Адаптер LMX: document.lm2:12649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12649) · [qcbor_encode.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2360) · [Адаптер LMX: document.lm2:12649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12649)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3ce5209b9d31312a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2360 (qcbor: QCBOREncode_AddDecimalFractionBigNumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2360) · [Адаптер LMX: document.lm2:12649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12649)

- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11783)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNumToMapSZ().

  **Форма вызова [`QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11783):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3451) · [Адаптер LMX: document.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11770)

  Источник: [qcbor_encode.h:2350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2350) · [Адаптер LMX: document.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11770) · [qcbor_encode.h:2352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2352) · [Адаптер LMX: document.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11770)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_44f8bfbd2287a318).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2352 (qcbor: QCBOREncode_AddDecimalFractionBigNumToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2352) · [Адаптер LMX: document.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11770)

- [`document\binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L11974)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionToMapSZ().

  **Форма вызова [`QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L11974):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionToMap(input_pCtx input_szLabel input_nMantissa input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3357) · [Адаптер LMX: document.lm2:11964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11964)

  Источник: [qcbor_encode.h:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2329) · [Адаптер LMX: document.lm2:11964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11964) · [qcbor_encode.h:2331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2331) · [Адаптер LMX: document.lm2:11964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11964)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7a7cb70cfd82e704).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2331 (qcbor: QCBOREncode_AddDecimalFractionToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2331) · [Адаптер LMX: document.lm2:11964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11964)

- [`document\binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12812)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionToMapN().

  **Форма вызова [`QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12812):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionToMapN(input_pCtx input_nLabel input_nMantissa input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3370) · [Адаптер LMX: document.lm2:12803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12803)

  Источник: [qcbor_encode.h:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2336) · [Адаптер LMX: document.lm2:12803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12803) · [qcbor_encode.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2338) · [Адаптер LMX: document.lm2:12803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12803)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b0ed83355d8a7fbf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2338 (qcbor: QCBOREncode_AddDecimalFractionToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2338) · [Адаптер LMX: document.lm2:12803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12803)

- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11867)

  Вместо этого используйте QCBOREncode_AddDoubleNoPreferredToMapSZ().

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11867):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMap(input_pCtx input_szLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2909) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  Источник: [qcbor_encode.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2255) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858) · [qcbor_encode.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2257) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a50fb9c72b6b14b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2257 (qcbor: QCBOREncode_AddDoubleNoPreferredToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2257) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12718)

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12718):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapN(input_pCtx input_nLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2915) · [Адаптер LMX: document.lm2:12710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12710)

  Источник: [qcbor_encode.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-720) · [Адаптер LMX: document.lm2:12710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12710)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e7c6824ddc443109).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:720 (qcbor: QCBOREncode_AddDoubleNoPreferredToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-720) · [Адаптер LMX: document.lm2:12710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12710)

- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11874)

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11874):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapSZ(input_pCtx input_szLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2900) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  Источник: [qcbor_encode.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-717) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_01747b87feefaf81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:717 (qcbor: QCBOREncode_AddDoubleNoPreferredToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-717) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

- [`document\binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L11882)

  Вместо этого используйте QCBOREncode_AddDoubleToMapSZ().

  **Форма вызова [`QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L11882):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleToMap(input_pCtx input_szLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2850) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  Источник: [qcbor_encode.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2247) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858) · [qcbor_encode.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2249) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ad97eb14f1dd8dfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2249 (qcbor: QCBOREncode_AddDoubleToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2249) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

- [`document\binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12725)

  **Форма вызова [`QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12725):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleToMapN(input_pCtx input_nLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2856) · [Адаптер LMX: document.lm2:12710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12710)

  Источник: [qcbor_encode.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-673) · [Адаптер LMX: document.lm2:12710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12710)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_df866b18f70bbfd8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:673 (qcbor: QCBOREncode_AddDoubleToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-673) · [Адаптер LMX: document.lm2:12710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12710)

- [`document\binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11889)

  **Форма вызова [`QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11889):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleToMapSZ(input_pCtx input_szLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2841) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  Источник: [qcbor_encode.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-670) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_de62b74a3fea9251).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:670 (qcbor: QCBOREncode_AddDoubleToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-670) · [Адаптер LMX: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

- [`document\binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L11699)

  Вместо этого используйте QCBOREncode_AddEncodedToMapSZ().

  **Форма вызова [`QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L11699):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncodedToMap(input_pCtx input_szLabel input_Encoded)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4334) · [Адаптер LMX: document.lm2:11690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11690)

  Источник: [qcbor_encode.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2538) · [Адаптер LMX: document.lm2:11690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11690) · [qcbor_encode.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2540) · [Адаптер LMX: document.lm2:11690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11690)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2a8f5b6a50d16cbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2540 (qcbor: QCBOREncode_AddEncodedToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2540) · [Адаптер LMX: document.lm2:11690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11690)

- [`document\binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L12593)

  **Форма вызова [`QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L12593):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncodedToMapN(input_pCtx input_nLabel input_Encoded)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4340) · [Адаптер LMX: document.lm2:12585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12585)

  Источник: [qcbor_encode.h:1973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1973) · [Адаптер LMX: document.lm2:12585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12585)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_90cfce567cc18a69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1973 (qcbor: QCBOREncode_AddEncodedToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1973) · [Адаптер LMX: document.lm2:12585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12585)

- [`document\binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11706)

  **Форма вызова [`QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11706):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncodedToMapSZ(input_pCtx input_szLabel input_Encoded)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4325) · [Адаптер LMX: document.lm2:11690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11690)

  Источник: [qcbor_encode.h:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1970) · [Адаптер LMX: document.lm2:11690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11690)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_164ad9d8effa5cb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1970 (qcbor: QCBOREncode_AddEncodedToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1970) · [Адаптер LMX: document.lm2:11690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11690)

- [`document\binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11903)

  Вместо этого используйте QCBOREncode_AddFloatNoPreferredToMapSZ().

  **Форма вызова [`QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11903):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMap(input_pCtx input_szLabel input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2933) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

  Источник: [qcbor_encode.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2259) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894) · [qcbor_encode.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2261) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_93aa7cc12143f2de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2261 (qcbor: QCBOREncode_AddFloatNoPreferredToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2261) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12750)

  **Форма вызова [`QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12750):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapN(input_pCtx input_nLabel input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2939) · [Адаптер LMX: document.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12742)

  Источник: [qcbor_encode.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-744) · [Адаптер LMX: document.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12742)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51e6c154aa3ab369).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:744 (qcbor: QCBOREncode_AddFloatNoPreferredToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-744) · [Адаптер LMX: document.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12742)

- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11910)

  **Форма вызова [`QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11910):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapSZ(input_pCtx input_szLabel input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2924) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

  Источник: [qcbor_encode.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-741) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a95d01768ccc2e78).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:741 (qcbor: QCBOREncode_AddFloatNoPreferredToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-741) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

- [`document\binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11918)

  Вместо этого используйте QCBOREncode_AddFloatToMapSZ().

  **Форма вызова [`QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11918):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatToMap(input_pCtx input_szLabel input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2885) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

  Источник: [qcbor_encode.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2251) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894) · [qcbor_encode.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2253) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_19607bfd5af0e6f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2253 (qcbor: QCBOREncode_AddFloatToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2253) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

- [`document\binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12738)

  **Форма вызова [`QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12738):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatToMapN(input_pCtx input_nLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2891) · [Адаптер LMX: document.lm2:12730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12730)

  Источник: [qcbor_encode.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-696) · [Адаптер LMX: document.lm2:12730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12730)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3502ecff52828ed9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:696 (qcbor: QCBOREncode_AddFloatToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-696) · [Адаптер LMX: document.lm2:12730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12730)

- [`document\binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11925)

  **Форма вызова [`QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11925):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatToMapSZ(input_pCtx input_szLabel input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2876) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

  Источник: [qcbor_encode.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-693) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_344730ac5fbda747).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:693 (qcbor: QCBOREncode_AddFloatToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-693) · [Адаптер LMX: document.lm2:11894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11894)

- [`document\binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11952)

  Вместо этого используйте QCBOREncode_AddInt64ToMapSZ().

  **Форма вызова [`QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11952):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64ToMap(input_pCtx input_szLabel input_nNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2693) · [Адаптер LMX: document.lm2:11943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11943)

  Источник: [qcbor_encode.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2230) · [Адаптер LMX: document.lm2:11943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11943) · [qcbor_encode.h:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2232) · [Адаптер LMX: document.lm2:11943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11943)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_780cfb63070e7bf0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2232 (qcbor: QCBOREncode_AddInt64ToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2232) · [Адаптер LMX: document.lm2:11943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11943)

- [`document\binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12774)

  **Форма вызова [`QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12774):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64ToMapN(input_pCtx input_nLabel input_nNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2699) · [Адаптер LMX: document.lm2:12767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12767)

  Источник: [qcbor_encode.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:12767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12767)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_13ef46b2b70f4cf4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:536 (qcbor: QCBOREncode_AddInt64ToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:12767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12767)

- [`document\binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11959)

  **Форма вызова [`QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11959):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64ToMapSZ(input_pCtx input_szLabel input_nNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2684) · [Адаптер LMX: document.lm2:11943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11943)

  Источник: [qcbor_encode.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:11943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11943)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1557746cbd4a3ba4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:533 (qcbor: QCBOREncode_AddInt64ToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:11943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11943)

- [`document\binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L11719)

  Вместо этого используйте QCBOREncode_AddTMIMEDataToMapSZ().

  **Форма вызова [`QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L11719):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddMIMEDataToMap(input_pCtx input_szLabel input_MIMEData)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3924) · [Адаптер LMX: document.lm2:11710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11710)

  Источник: [qcbor_encode.h:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2470) · [Адаптер LMX: document.lm2:11710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11710) · [qcbor_encode.h:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2472) · [Адаптер LMX: document.lm2:11710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11710)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6f8cc28fcd3defb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2472 (qcbor: QCBOREncode_AddMIMEDataToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2472) · [Адаптер LMX: document.lm2:11710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11710)

- [`document\binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12606)

  Вместо этого используйте QCBOREncode_AddTMIMEDataToMapN().

  **Форма вызова [`QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12606):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddMIMEDataToMapN(input_pCtx input_nLabel input_MIMEData)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3932) · [Адаптер LMX: document.lm2:12597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12597)

  Источник: [qcbor_encode.h:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2476) · [Адаптер LMX: document.lm2:12597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12597) · [qcbor_encode.h:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2478) · [Адаптер LMX: document.lm2:12597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12597)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fb5a5f99edd33a09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2478 (qcbor: QCBOREncode_AddMIMEDataToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2478) · [Адаптер LMX: document.lm2:12597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12597)

- [`document\binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L11513)

  Вместо этого используйте QCBOREncode_AddNULLToMapSZ().

  **Форма вызова [`QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L11513):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULLToMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4112) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2502) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506) · [qcbor_encode.h:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2504) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7b0023d2366f2dfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2504 (qcbor: QCBOREncode_AddNULLToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2504) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L12448)

  **Форма вызова [`QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L12448):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULLToMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4118) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  Источник: [qcbor_encode.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1579) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c981bce2b549e8e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1579 (qcbor: QCBOREncode_AddNULLToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1579) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

- [`document\binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11519)

  **Форма вызова [`QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11519):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULLToMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4105) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1576) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2899ce3d63222ee0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1576 (qcbor: QCBOREncode_AddNULLToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1576) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11643)

  Вместо этого используйте QCBOREncode_AddTNegativeBignumToMapSZ().

  **Форма вызова [`QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11643):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNegativeBignumToMap(input_pCtx input_szLabel input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3272) · [Адаптер LMX: document.lm2:11634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11634)

  Источник: [qcbor_encode.h:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2312) · [Адаптер LMX: document.lm2:11634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11634) · [qcbor_encode.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2314) · [Адаптер LMX: document.lm2:11634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11634)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4b2b1b01655d335a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2314 (qcbor: QCBOREncode_AddNegativeBignumToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2314) · [Адаптер LMX: document.lm2:11634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11634)

- [`document\binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12546)

  Вместо этого используйте QCBOREncode_AddTNegativeBignumToMapN().

  **Форма вызова [`QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12546):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNegativeBignumToMapN(input_pCtx input_nLabel input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3283) · [Адаптер LMX: document.lm2:12537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12537)

  Источник: [qcbor_encode.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2316) · [Адаптер LMX: document.lm2:12537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12537) · [qcbor_encode.h:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2318) · [Адаптер LMX: document.lm2:12537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12537)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e11bb083eaaca0cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2318 (qcbor: QCBOREncode_AddNegativeBignumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2318) · [Адаптер LMX: document.lm2:12537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12537)

- [`document\binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11651)

  QCBOREncode_AddTPositiveBignumToMapSZ() вместо этого

  **Форма вызова [`QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11651):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddPositiveBignumToMap(input_pCtx input_szLabel input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3212) · [Адаптер LMX: document.lm2:11634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11634)

  Источник: [qcbor_encode.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2296) · [Адаптер LMX: document.lm2:11634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11634) · [qcbor_encode.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2298) · [Адаптер LMX: document.lm2:11634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11634)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_56f5c3d79d6014ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2298 (qcbor: QCBOREncode_AddPositiveBignumToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2298) · [Адаптер LMX: document.lm2:11634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11634)

- [`document\binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12554)

  Вместо этого используйте QCBOREncode_AddTPositiveBignumToMapN().

  **Форма вызова [`QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12554):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddPositiveBignumToMapN(input_pCtx input_nLabel input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3223) · [Адаптер LMX: document.lm2:12537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12537)

  Источник: [qcbor_encode.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2302) · [Адаптер LMX: document.lm2:12537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12537) · [qcbor_encode.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2304) · [Адаптер LMX: document.lm2:12537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12537)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ec2badffec5df847).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2304 (qcbor: QCBOREncode_AddPositiveBignumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2304) · [Адаптер LMX: document.lm2:12537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12537)

- [`document\binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L11732)

  Вместо этого используйте QCBOREncode_AddTRegexToMapSZ().

  **Форма вызова [`QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L11732):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddRegexToMap(input_pCtx input_szLabel input_Regex)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3869) · [Адаптер LMX: document.lm2:11723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11723)

  Источник: [qcbor_encode.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2454) · [Адаптер LMX: document.lm2:11723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11723) · [qcbor_encode.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2456) · [Адаптер LMX: document.lm2:11723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11723)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_327e3989f317dfc0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2456 (qcbor: QCBOREncode_AddRegexToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2456) · [Адаптер LMX: document.lm2:11723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11723)

- [`document\binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12619)

  Вместо этого используйте QCBOREncode_AddTRegexToMapN().

  **Форма вызова [`QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12619):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddRegexToMapN(input_pCtx input_nLabel input_Regex)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3877) · [Адаптер LMX: document.lm2:12610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12610)

  Источник: [qcbor_encode.h:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2460) · [Адаптер LMX: document.lm2:12610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12610) · [qcbor_encode.h:2462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2462) · [Адаптер LMX: document.lm2:12610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12610)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a71ba1905f96956f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2462 (qcbor: QCBOREncode_AddRegexToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2462) · [Адаптер LMX: document.lm2:12610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12610)

- [`document\binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11825)

  Вместо этого используйте QCBOREncode_AddSZStringToMapSZ().

  **Форма вызова [`QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11825):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZStringToMap(input_pCtx input_szLabel input_szString)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2787) · [Адаптер LMX: document.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11817)

  Источник: [qcbor_encode.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2242) · [Адаптер LMX: document.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11817) · [qcbor_encode.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2244) · [Адаптер LMX: document.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11817)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_054857e7d082c95e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2244 (qcbor: QCBOREncode_AddSZStringToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2244) · [Адаптер LMX: document.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11817)

- [`document\binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12705)

  **Форма вызова [`QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12705):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZStringToMapN(input_pCtx input_nLabel input_szString)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2793) · [Адаптер LMX: document.lm2:12697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12697)

  Источник: [qcbor_encode.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:12697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12697)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2e8210011507e0c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:626 (qcbor: QCBOREncode_AddSZStringToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:12697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12697)

- [`document\binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11832)

  **Форма вызова [`QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11832):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZStringToMapSZ(input_pCtx input_szLabel input_szString)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2778) · [Адаптер LMX: document.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11817)

  Источник: [qcbor_encode.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11817)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_65fc61bb01abb08c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:623 (qcbor: QCBOREncode_AddSZStringToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11817)

- [`document\binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L11846)

  Вместо этого используйте QCBOREncode_AddSimpleToMapSZ.

  **Форма вызова [`QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L11846):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimpleToMap(input_pCtx input_szLabel input_uSimple)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4050) · [Адаптер LMX: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11837)

  Источник: [qcbor_encode.h:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2510) · [Адаптер LMX: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11837) · [qcbor_encode.h:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2512) · [Адаптер LMX: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11837)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_32bcf6e5b214ea13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2512 (qcbor: QCBOREncode_AddSimpleToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2512) · [Адаптер LMX: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11837)

- [`document\binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12303)

  **Форма вызова [`QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12303):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimpleToMapN(input_pCtx input_nLabel input_uSimple)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4058) · [Адаптер LMX: document.lm2:12295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12295)

  Источник: [qcbor_encode.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1633) · [Адаптер LMX: document.lm2:12295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12295)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bc99b056ae0b42f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1633 (qcbor: QCBOREncode_AddSimpleToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1633) · [Адаптер LMX: document.lm2:12295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12295)

- [`document\binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11853)

  **Форма вызова [`QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11853):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimpleToMapSZ(input_pCtx input_szLabel input_uSimple)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4041) · [Адаптер LMX: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11837)

  Источник: [qcbor_encode.h:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1628) · [Адаптер LMX: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11837)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_251619d97d4d44b1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1628 (qcbor: QCBOREncode_AddSimpleToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1628) · [Адаптер LMX: document.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11837)

- [`document\binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12879)

  **Форма вызова [`QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12879):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64TextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3740) · [Адаптер LMX: document.lm2:12869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12869)

  Источник: [qcbor_encode.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1339) · [Адаптер LMX: document.lm2:12869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12869)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_12c5ac79b6ced970).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1339 (qcbor: QCBOREncode_AddTB64TextToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1339) · [Адаптер LMX: document.lm2:12869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12869)

- [`document\binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12058)

  **Форма вызова [`QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12058):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64TextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3730) · [Адаптер LMX: document.lm2:12048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12048)

  Источник: [qcbor_encode.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1333) · [Адаптер LMX: document.lm2:12048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12048)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_04a385c5d41c0474).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1333 (qcbor: QCBOREncode_AddTB64TextToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1333) · [Адаптер LMX: document.lm2:12048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12048)

- [`document\binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12887)

  **Форма вызова [`QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12887):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64URLTextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3795) · [Адаптер LMX: document.lm2:12869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12869)

  Источник: [qcbor_encode.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1372) · [Адаптер LMX: document.lm2:12869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12869)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f688b0cdb69025f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1372 (qcbor: QCBOREncode_AddTB64URLTextToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1372) · [Адаптер LMX: document.lm2:12869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12869)

- [`document\binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12066)

  **Форма вызова [`QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12066):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64URLTextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3785) · [Адаптер LMX: document.lm2:12048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12048)

  Источник: [qcbor_encode.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1366) · [Адаптер LMX: document.lm2:12048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12048)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4a268222c72eb58e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1366 (qcbor: QCBOREncode_AddTB64URLTextToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1366) · [Адаптер LMX: document.lm2:12048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12048)

- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L13002)

  **Форма вызова [`QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L13002):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3603) · [Адаптер LMX: document.lm2:12988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12988)

  Источник: [qcbor_encode.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1266) · [Адаптер LMX: document.lm2:12988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12988)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9a72ba79a2b5f37e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1266 (qcbor: QCBOREncode_AddTBigFloatBigNumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1266) · [Адаптер LMX: document.lm2:12988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12988)

- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12181)

  **Форма вызова [`QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12181):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3587) · [Адаптер LMX: document.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12167)

  Источник: [qcbor_encode.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1258) · [Адаптер LMX: document.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12167)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_eb006b3997d8ea59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1258 (qcbor: QCBOREncode_AddTBigFloatBigNumToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1258) · [Адаптер LMX: document.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12167)

- [`document\binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L13085)

  **Форма вызова [`QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L13085):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3516) · [Адаптер LMX: document.lm2:13074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13074)

  Источник: [qcbor_encode.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1222) · [Адаптер LMX: document.lm2:13074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13074)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5e8829f96465394a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1222 (qcbor: QCBOREncode_AddTBigFloatToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1222) · [Адаптер LMX: document.lm2:13074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13074)

- [`document\binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12264)

  **Форма вызова [`QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12264):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3505) · [Адаптер LMX: document.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12253)

  Источник: [qcbor_encode.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1215) · [Адаптер LMX: document.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12253)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_631048c2ebae9c9b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1215 (qcbor: QCBOREncode_AddTBigFloatToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1215) · [Адаптер LMX: document.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12253)

- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12923)

  **Форма вызова [`QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12923):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapN(input_pCtx input_nLabel input_uTagRequirement input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3139) · [Адаптер LMX: document.lm2:12913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12913)

  Источник: [qcbor_encode.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-981) · [Адаптер LMX: document.lm2:12913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12913)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aa0be28e832b35a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:981 (qcbor: QCBOREncode_AddTBinaryUUIDToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-981) · [Адаптер LMX: document.lm2:12913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12913)

- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12102)

  **Форма вызова [`QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12102):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3129) · [Адаптер LMX: document.lm2:12092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12092)

  Источник: [qcbor_encode.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-975) · [Адаптер LMX: document.lm2:12092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12092)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0fd299e8e665ce3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:975 (qcbor: QCBOREncode_AddTBinaryUUIDToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-975) · [Адаптер LMX: document.lm2:12092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12092)

- [`document\binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L13040)

  **Форма вызова [`QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L13040):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2974) · [Адаптер LMX: document.lm2:13030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13030)

  Источник: [qcbor_encode.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:13030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13030)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fc5cf2b1b9973869).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:821 (qcbor: QCBOREncode_AddTDateEpochToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:13030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13030)

- [`document\binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12219)

  **Форма вызова [`QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12219):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2964) · [Адаптер LMX: document.lm2:12209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12209)

  Источник: [qcbor_encode.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-815) · [Адаптер LMX: document.lm2:12209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12209)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8e2d4a933906cc86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:815 (qcbor: QCBOREncode_AddTDateEpochToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-815) · [Адаптер LMX: document.lm2:12209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12209)

- [`document\binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L13017)

  **Форма вызова [`QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L13017):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3962) · [Адаптер LMX: document.lm2:13007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13007)

  Источник: [qcbor_encode.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1491) · [Адаптер LMX: document.lm2:13007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13007)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_53f42ccb6e963166).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1491 (qcbor: QCBOREncode_AddTDateStringToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1491) · [Адаптер LMX: document.lm2:13007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13007)

- [`document\binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12196)

  **Форма вызова [`QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12196):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3952) · [Адаптер LMX: document.lm2:12186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12186)

  Источник: [qcbor_encode.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1485) · [Адаптер LMX: document.lm2:12186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12186)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6f25c1a7900b4275).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1485 (qcbor: QCBOREncode_AddTDateStringToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1485) · [Адаптер LMX: document.lm2:12186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12186)

- [`document\binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L13054)

  **Форма вызова [`QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L13054):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDays)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3031) · [Адаптер LMX: document.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13044)

  Источник: [qcbor_encode.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-860) · [Адаптер LMX: document.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13044)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ba5fa92b55736a95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:860 (qcbor: QCBOREncode_AddTDaysEpochToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-860) · [Адаптер LMX: document.lm2:13044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13044)

- [`document\binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12233)

  **Форма вызова [`QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12233):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDays)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3021) · [Адаптер LMX: document.lm2:12223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12223)

  Источник: [qcbor_encode.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-854) · [Адаптер LMX: document.lm2:12223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12223)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9e8a656d658d3f65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:854 (qcbor: QCBOREncode_AddTDaysEpochToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-854) · [Адаптер LMX: document.lm2:12223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12223)

- [`document\binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L13025)

  **Форма вызова [`QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L13025):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4016) · [Адаптер LMX: document.lm2:13007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13007)

  Источник: [qcbor_encode.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1534) · [Адаптер LMX: document.lm2:13007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13007)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2c5c1eb91c14e6ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1534 (qcbor: QCBOREncode_AddTDaysStringToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1534) · [Адаптер LMX: document.lm2:13007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13007)

- [`document\binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12204)

  **Форма вызова [`QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12204):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4006) · [Адаптер LMX: document.lm2:12186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12186)

  Источник: [qcbor_encode.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1528) · [Адаптер LMX: document.lm2:12186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12186)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0544e969399f74e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1528 (qcbor: QCBOREncode_AddTDaysStringToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1528) · [Адаптер LMX: document.lm2:12186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12186)

- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12984)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12984):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3422) · [Адаптер LMX: document.lm2:12970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12970)

  Источник: [qcbor_encode.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:12970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12970)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0932281b956ed610).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1164 (qcbor: QCBOREncode_AddTDecimalFractionBigNumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:12970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12970)

- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12163)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12163):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3406) · [Адаптер LMX: document.lm2:12149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12149)

  Источник: [qcbor_encode.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1156) · [Адаптер LMX: document.lm2:12149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12149)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d48f6656486f4ed6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1156 (qcbor: QCBOREncode_AddTDecimalFractionBigNumToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1156) · [Адаптер LMX: document.lm2:12149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12149)

- [`document\binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L13070)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L13070):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3332) · [Адаптер LMX: document.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13059)

  Источник: [qcbor_encode.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1121) · [Адаптер LMX: document.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13059)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bd3164b3a6d4b966).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1121 (qcbor: QCBOREncode_AddTDecimalFractionToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1121) · [Адаптер LMX: document.lm2:13059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13059)

- [`document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12249)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12249):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3318) · [Адаптер LMX: document.lm2:12238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

  Источник: [qcbor_encode.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1114) · [Адаптер LMX: document.lm2:12238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_00bb7e43f37c89d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1114 (qcbor: QCBOREncode_AddTDecimalFractionToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1114) · [Адаптер LMX: document.lm2:12238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

- [`document\binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12937)

  **Форма вызова [`QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12937):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTMIMEDataToMapN(input_pCtx input_nLabel input_uTagRequirement input_MIMEData)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3908) · [Адаптер LMX: document.lm2:12927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12927)

  Источник: [qcbor_encode.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1450) · [Адаптер LMX: document.lm2:12927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12927)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b9eb0d9d2734316d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1450 (qcbor: QCBOREncode_AddTMIMEDataToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1450) · [Адаптер LMX: document.lm2:12927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12927)

- [`document\binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12116)

  **Форма вызова [`QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12116):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTMIMEDataToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MIMEData)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3898) · [Адаптер LMX: document.lm2:12106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12106)

  Источник: [qcbor_encode.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1444) · [Адаптер LMX: document.lm2:12106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12106)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cc7195ca69a186e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1444 (qcbor: QCBOREncode_AddTMIMEDataToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1444) · [Адаптер LMX: document.lm2:12106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12106)

- [`document\binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12901)

  **Форма вызова [`QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12901):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTNegativeBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3256) · [Адаптер LMX: document.lm2:12891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12891)

  Источник: [qcbor_encode.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1060) · [Адаптер LMX: document.lm2:12891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12891)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_830f5bc244fe9a88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1060 (qcbor: QCBOREncode_AddTNegativeBignumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1060) · [Адаптер LMX: document.lm2:12891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12891)

- [`document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12080)

  **Форма вызова [`QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12080):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTNegativeBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3246) · [Адаптер LMX: document.lm2:12070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12070)

  Источник: [qcbor_encode.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1054) · [Адаптер LMX: document.lm2:12070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12070)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ea6b018e598b18a9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1054 (qcbor: QCBOREncode_AddTNegativeBignumToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1054) · [Адаптер LMX: document.lm2:12070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12070)

- [`document\binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12909)

  **Форма вызова [`QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12909):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTPositiveBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3196) · [Адаптер LMX: document.lm2:12891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12891)

  Источник: [qcbor_encode.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1020) · [Адаптер LMX: document.lm2:12891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12891)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9798afdfb6834e41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1020 (qcbor: QCBOREncode_AddTPositiveBignumToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1020) · [Адаптер LMX: document.lm2:12891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12891)

- [`document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12088)

  **Форма вызова [`QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12088):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTPositiveBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3186) · [Адаптер LMX: document.lm2:12070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12070)

  Источник: [qcbor_encode.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1014) · [Адаптер LMX: document.lm2:12070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12070)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_acf9068428c074a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1014 (qcbor: QCBOREncode_AddTPositiveBignumToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1014) · [Адаптер LMX: document.lm2:12070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12070)

- [`document\binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12951)

  **Форма вызова [`QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12951):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTRegexToMapN(input_pCtx input_nLabel input_uTagRequirement input_Regex)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3853) · [Адаптер LMX: document.lm2:12941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12941)

  Источник: [qcbor_encode.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1404) · [Адаптер LMX: document.lm2:12941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12941)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_61a5a3fc23665851).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1404 (qcbor: QCBOREncode_AddTRegexToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1404) · [Адаптер LMX: document.lm2:12941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12941)

- [`document\binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12130)

  **Форма вызова [`QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12130):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTRegexToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Regex)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3843) · [Адаптер LMX: document.lm2:12120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12120)

  Источник: [qcbor_encode.h:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1398) · [Адаптер LMX: document.lm2:12120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12120)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5460369e61ce1a73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1398 (qcbor: QCBOREncode_AddTRegexToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1398) · [Адаптер LMX: document.lm2:12120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12120)

- [`document\binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12965)

  **Форма вызова [`QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12965):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTURIToMapN(input_pCtx input_nLabel input_uTagRequirement input_URI)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3685) · [Адаптер LMX: document.lm2:12955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12955)

  Источник: [qcbor_encode.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1307) · [Адаптер LMX: document.lm2:12955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12955)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cf888e74f3f54918).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1307 (qcbor: QCBOREncode_AddTURIToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1307) · [Адаптер LMX: document.lm2:12955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12955)

- [`document\binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12144)

  **Форма вызова [`QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12144):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTURIToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_URI)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3675) · [Адаптер LMX: document.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12134)

  Источник: [qcbor_encode.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1301) · [Адаптер LMX: document.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12134)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9d8366878588873).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1301 (qcbor: QCBOREncode_AddTURIToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1301) · [Адаптер LMX: document.lm2:12134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12134)

- [`document\binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11745)

  Вместо этого используйте QCBOREncode_AddTextToMapSZ().

  **Форма вызова [`QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11745):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTextToMap(input_pCtx input_szLabel input_Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2756) · [Адаптер LMX: document.lm2:11736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11736)

  Источник: [qcbor_encode.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2238) · [Адаптер LMX: document.lm2:11736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11736) · [qcbor_encode.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2240) · [Адаптер LMX: document.lm2:11736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11736)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c0e5a0811fc63ad3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2240 (qcbor: QCBOREncode_AddTextToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2240) · [Адаптер LMX: document.lm2:11736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11736)

- [`document\binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12631)

  **Форма вызова [`QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12631):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTextToMapN(input_pCtx input_nLabel input_Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2762) · [Адаптер LMX: document.lm2:12623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12623)

  Источник: [qcbor_encode.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-608) · [Адаптер LMX: document.lm2:12623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12623)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e0d69865a7ced0e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:608 (qcbor: QCBOREncode_AddTextToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-608) · [Адаптер LMX: document.lm2:12623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12623)

- [`document\binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11752)

  **Форма вызова [`QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11752):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTextToMapSZ(input_pCtx input_szLabel input_Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2747) · [Адаптер LMX: document.lm2:11736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11736)

  Источник: [qcbor_encode.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-605) · [Адаптер LMX: document.lm2:11736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11736)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4e8ea98c25ae7037).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:605 (qcbor: QCBOREncode_AddTextToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-605) · [Адаптер LMX: document.lm2:11736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11736)

- [`document\binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L12036)

  Вместо этого используйте QCBOREncode_AddUInt64ToMapSZ().

  **Форма вызова [`QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L12036):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64ToMap(input_pCtx input_szLabel input_uNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2725) · [Адаптер LMX: document.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12027)

  Источник: [qcbor_encode.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2234) · [Адаптер LMX: document.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12027) · [qcbor_encode.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2236) · [Адаптер LMX: document.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12027)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2a7477cfbf939be3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2236 (qcbor: QCBOREncode_AddUInt64ToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2236) · [Адаптер LMX: document.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12027)

- [`document\binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12864)

  **Форма вызова [`QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12864):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64ToMapN(input_pCtx input_nLabel input_uNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2731) · [Адаптер LMX: document.lm2:12856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12856)

  Источник: [qcbor_encode.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-560) · [Адаптер LMX: document.lm2:12856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12856)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c53bdad16b9fc2a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:560 (qcbor: QCBOREncode_AddUInt64ToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-560) · [Адаптер LMX: document.lm2:12856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12856)

- [`document\binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12043)

  **Форма вызова [`QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12043):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64ToMapSZ(input_pCtx input_szLabel input_uNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2716) · [Адаптер LMX: document.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12027)

  Источник: [qcbor_encode.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-557) · [Адаптер LMX: document.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12027)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b096d533959ae064).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:557 (qcbor: QCBOREncode_AddUInt64ToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-557) · [Адаптер LMX: document.lm2:12027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12027)

- [`document\binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L11765)

  Вместо этого используйте QCBOREncode_AddTURIToMapSZ().

  **Форма вызова [`QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L11765):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddURIToMap(input_pCtx input_szLabel input_URI)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3701) · [Адаптер LMX: document.lm2:11756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11756)

  Источник: [qcbor_encode.h:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2414) · [Адаптер LMX: document.lm2:11756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11756) · [qcbor_encode.h:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2416) · [Адаптер LMX: document.lm2:11756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11756)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_12547a8e4ecf438f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2416 (qcbor: QCBOREncode_AddURIToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2416) · [Адаптер LMX: document.lm2:11756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11756)

- [`document\binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12644)

  Вместо этого используйте QCBOREncode_AddTURIToMapN().

  **Форма вызова [`QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12644):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddURIToMapN(input_pCtx input_nLabel input_URI)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3709) · [Адаптер LMX: document.lm2:12635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12635)

  Источник: [qcbor_encode.h:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2418) · [Адаптер LMX: document.lm2:12635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12635) · [qcbor_encode.h:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2420) · [Адаптер LMX: document.lm2:12635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12635)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_dd9b9a85a45f2216).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2420 (qcbor: QCBOREncode_AddURIToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2420) · [Адаптер LMX: document.lm2:12635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12635)

- [`document\binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L11526)

  Вместо этого используйте QCBOREncode_AddUndefToMapSZ().

  **Форма вызова [`QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L11526):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndefToMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4139) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2506) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506) · [qcbor_encode.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2508) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_85a1eb30673ab3bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2508 (qcbor: QCBOREncode_AddUndefToMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2508) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L12454)

  **Форма вызова [`QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L12454):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndefToMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4145) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  Источник: [qcbor_encode.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1603) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ac918d3a4ad4e8a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1603 (qcbor: QCBOREncode_AddUndefToMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1603) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

- [`document\binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11532)

  **Форма вызова [`QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11532):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndefToMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4132) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1600) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_084b8200a1c96fcd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1600 (qcbor: QCBOREncode_AddUndefToMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1600) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L11539)

  Вместо этого используйте QCBOREncode_BstrWrapInMapSZ().

  **Форма вызова [`QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L11539):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrapInMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4304) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2534) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506) · [qcbor_encode.h:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2536) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_900b5474c33caa54).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2536 (qcbor: QCBOREncode_BstrWrapInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2536) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12460)

  **Форма вызова [`QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12460):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrapInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4310) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  Источник: [qcbor_encode.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1883) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f4d41619faf0b2ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1883 (qcbor: QCBOREncode_BstrWrapInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1883) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

- [`document\binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11545)

  **Форма вызова [`QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11545):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrapInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4297) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1880) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_256893b4f4da49a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1880 (qcbor: QCBOREncode_BstrWrapInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1880) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L14303)

  Закройте открытый array.

  **Форма вызова [`QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L14303):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseArray(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_TOO_MANY_CLOSES будет возвращен при вызове QCBOREncode_Finish().

  Если это вызывается и это не открытый в данный момент array, QCBOR_ERR_CLOSE_MISMATCH будет возвращен при вызове QCBOREncode_Finish().

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:4180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4180) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1681) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1703) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d33c3a9638e20e49).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1703 (qcbor: QCBOREncode_CloseArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1703) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14310)

  Закройте открытый array неопределенной длины.

  **Форма вызова [`QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14310):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseArrayIndefiniteLength(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4248) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1795) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1804) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7211e07611f448e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1804 (qcbor: QCBOREncode_CloseArrayIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1804) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L13185)

  **Форма вызова [`QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L13185):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseBstrWrap(input_pCtx input_pWrappedCBOR)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4317) · [Адаптер LMX: document.lm2:13179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13179)

  Источник: [qcbor_encode.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1925) · [Адаптер LMX: document.lm2:13179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13179)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c615c401475ca0bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1925 (qcbor: QCBOREncode_CloseBstrWrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1925) · [Адаптер LMX: document.lm2:13179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13179)

- [`document\binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L13124)

  Закройте обертку bstr.

  **Форма вызова [`QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L13124):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseBstrWrap2(input_pCtx input_bIncludeCBORHead input_pWrappedCBOR)
  ```

  **Реализация C:** [qcbor_encode.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-926)

  Источник: [qcbor_encode.h:1886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1886) · [Адаптер LMX: document.lm2:13103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13103) · [qcbor_encode.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1922) · [Адаптер LMX: document.lm2:13103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13103)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0ae4a9b3b9e4e298).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1922 (qcbor: QCBOREncode_CloseBstrWrap2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1922) · [Адаптер LMX: document.lm2:13103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13103)

- [`document\binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L13215)

  Закройте string byte, записанную непосредственно в закодированный вывод.

  **Форма вызова [`QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L13215):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseBytes(input_pCtx input_uAmount)
  ```

  **Реализация C:** [qcbor_encode.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1019)

  Источник: [qcbor_encode.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13205) · [qcbor_encode.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-951) · [Адаптер LMX: document.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13205)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_260e624667ba42cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:951 (qcbor: QCBOREncode_CloseBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-951) · [Адаптер LMX: document.lm2:13205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13205)

- [`document\binary\QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L14319)

  Закройте открытую карту.

  **Форма вызова [`QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L14319):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseMap(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_TOO_MANY_CLOSES будет возвращен при вызове QCBOREncode_Finish().

  Если это вызывается и это не открытая в данный момент карта, QCBOR_ERR_CLOSE_MISMATCH будет возвращен при вызове QCBOREncode_Finish().

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:4213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4213) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1749) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1770) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_87056016a159aa6f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1770 (qcbor: QCBOREncode_CloseMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1770) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14326)

  Закройте открытую карту неопределенной длины.

  **Форма вызова [`QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14326):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CloseMapIndefiniteLength(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4284) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1831) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1840) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f75c89fbe4b39e21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1840 (qcbor: QCBOREncode_CloseMapIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1840) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L14333)

  Указывает, что следующие добавленные элементы находятся в array.

  **Форма вызова [`QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L14333):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArray(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOREncode_AddXxx() — для добавления элементов в array. Затем вызовите QCBOREncode_CloseArray(), когда все элементы будут добавлены. Элементы данных в array могут быть любого type или смешанного type.

  Вложенность array и карт разрешена и поддерживается простым повторным вызовом QCBOREncode_OpenArray() перед вызовом QCBOREncode_CloseArray().  Хотя CBOR не имеет ограничений на вложенность, эта реализация позволяет сделать ее меньше и проще.  Предел — `QCBOR_MAX_ARRAY_NESTING`. Это максимальное количество раз, которое можно вызвать без вызова QCBOREncode_CloseArray(). QCBOREncode_Finish() , который вернет QCBOR_ERR_ARRAY_NESTING_TOO_DEEP при вызове, поскольку эта function просто устанавливает состояние ошибки и не возвращает никакого значения, когда это происходит.

  Если вы попытаетесь добавить более `QCBOR_MAX_ITEMS_IN_ARRAY` элементов в один array или карту, `QCBOR_ERR_ARRAY_TOO_LONG` будет возвращен при вызове QCBOREncode_Finish().

  Сам array должен иметь метку, если он добавляется на карту.
  Обратите внимание, что элементы array не имеют меток (но элементы карты имеют).

  Сам array можно пометить, вызвав QCBOREncode_AddTag() перед этим вызовом.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4153) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1638) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1672) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b0e45de2f7f5a22f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1672 (qcbor: QCBOREncode_OpenArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1672) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  <a id="scenario-more_data_qcbor_array"></a>
  **Записать и прочитать массив CBOR через QCBOR**

  CBOR — двоичный формат структурированных данных. Закодируем массив [7, -2] в буфер вызывающей стороны и передадим полученный диапазон декодеру.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_qcbor.lm2"

  QcborArray:
      return: int
      run:
          [32]uint8_t: bytes
          document\binary\qcbor\UsefulBuf: storage
          storage\ptr := @bytes[0]
          storage\len := 32
          document\binary\qcbor\UsefulBufC: encoded
          document\binary\qcbor\QCBOREncodeContext: encoder
          document\binary\qcbor\QCBORDecodeContext: decoder
          int64_t:
              first := 0
              second := 0
          document\binary\QCBOREncode_Init(@encoder, storage)
          document\binary\QCBOREncode_OpenArray(@encoder)
          document\binary\QCBOREncode_AddInt64(@encoder, 7)
          document\binary\QCBOREncode_AddInt64(@encoder, -2)
          document\binary\QCBOREncode_CloseArray(@encoder)
          Standard\assert(document\binary\QCBOREncode_Finish(@encoder, @encoded) = QcborNative\QCBOR_SUCCESS())
          Standard\assert(encoded\len = 3 && bytes[0] = 0x82 && bytes[1] = 7 && bytes[2] = 0x21)
          document\binary\QCBORDecode_Init(@decoder, encoded, QcborNative\QCBOR_DECODE_MODE_NORMAL())
          document\binary\QCBORDecode_EnterArray(@decoder, 0)
          document\binary\QCBORDecode_GetInt64(@decoder, @first)
          document\binary\QCBORDecode_GetInt64(@decoder, @second)
          document\binary\QCBORDecode_ExitArray(@decoder)
          Standard\assert(document\binary\QCBORDecode_Finish(@decoder) = QcborNative\QCBOR_SUCCESS() && first = 7 && second = -2)
          Standard\puts("QCBOR array: 7, -2; 3 bytes")
          return: 0
  ```

  Каноническая запись занимает три байта: 82 07 21. Проверим оба числа и успешное завершение декодирования после закрытия массива.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_qcbor_array.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_qcbor_array.lm3&lang=ru&ref=main#line-1)

- [`document\binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L11552)

  Вместо этого используйте QCBOREncode_OpenArrayInMapSZ().

  **Форма вызова [`QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L11552):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayInMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4166) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2516) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506) · [qcbor_encode.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2518) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2e086e284890ef6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2518 (qcbor: QCBOREncode_OpenArrayInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2518) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L12466)

  **Форма вызова [`QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L12466):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4173) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  Источник: [qcbor_encode.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1678) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_23e24a24707fa930).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1678 (qcbor: QCBOREncode_OpenArrayInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1678) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

- [`document\binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11558)

  **Форма вызова [`QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11558):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4159) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1675) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_228fb5fe1e89db6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1675 (qcbor: QCBOREncode_OpenArrayInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1675) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14341)

  Указывает, что следующие добавленные элементы находятся в array неопределенной длины.

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14341):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLength(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4219) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1773) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1784) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0c95333196e102bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1784 (qcbor: QCBOREncode_OpenArrayIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1784) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11565)

  Вместо этого используйте QCBOREncode_OpenArrayIndefiniteLengthInMapSZ().

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11565):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4233) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2524) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506) · [qcbor_encode.h:2526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2526) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_15d20460473dbe26).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2526 (qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2526) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12472)

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12472):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4240) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  Источник: [qcbor_encode.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1791) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_608b0c7f1bef3437).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1791 (qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1791) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11571)

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11571):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4225) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1787) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1f07b21e5bb87a3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1787 (qcbor: QCBOREncode_OpenArrayIndefiniteLengthInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1787) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L13147)

  Настройте запись значения байтовой string непосредственно в закодированный вывод.

  **Форма вызова [`QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L13147):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenBytes(input_pCtx input_pPlace)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function для открытия байтовой string. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-998)

  Источник: [qcbor_encode.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-994) · [qcbor_encode.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-891) · [Адаптер LMX: document.lm2:13129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13129)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0b32c8334303ff3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:923 (qcbor: QCBOREncode_OpenBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-923) · [Адаптер LMX: document.lm2:13129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13129)

- [`document\binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L12851)

  **Форма вызова [`QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L12851):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenBytesInMapN(input_pCtx input_nLabel input_pPlace)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3082) · [Адаптер LMX: document.lm2:12843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12843)

  Источник: [qcbor_encode.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-931) · [Адаптер LMX: document.lm2:12843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12843)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d3d3fc87c4e65db8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:931 (qcbor: QCBOREncode_OpenBytesInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-931) · [Адаптер LMX: document.lm2:12843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12843)

- [`document\binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12022)

  **Форма вызова [`QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12022):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenBytesInMapSZ(input_pCtx input_szLabel input_pPlace)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3073) · [Адаптер LMX: document.lm2:12014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12014)

  Источник: [qcbor_encode.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-926) · [Адаптер LMX: document.lm2:12014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12014)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8a360af2297c9be3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:926 (qcbor: QCBOREncode_OpenBytesInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-926) · [Адаптер LMX: document.lm2:12014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12014)

- [`document\binary\QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L14352)

  Указывает, что следующие добавленные элементы находятся на карте.

  **Форма вызова [`QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L14352):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMap(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  InMap для добавления элементов на карты со строковыми метками и тот, который заканчивается на `InMapN`, предназначен для добавления integer меток.

  RFC 8949  использует термин "key" вместо "label".

  Если вы хотите использовать метки карты, которые не являются ни integer метками, ни текстовыми string, просто вызовите function QCBOREncode_AddXxx() явно, чтобы добавить метку. Затем вызовите его еще раз, чтобы добавить значение.

  См. [RFC 8949] (https://www.rfc-editor.org/rfc/rfc8949.html)
  ] для получения дополнительной информации о создании карт.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:4187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4187) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1708) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1740) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51161fbcc30cd078).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1740 (qcbor: QCBOREncode_OpenMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1740) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L11578)

  Вместо этого используйте QCBOREncode_OpenMapInMapSZ().

  **Форма вызова [`QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L11578):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapInMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4200) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2520) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506) · [qcbor_encode.h:2522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2522) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_869021cfab6248c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2522 (qcbor: QCBOREncode_OpenMapInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2522) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12478)

  **Форма вызова [`QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12478):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4206) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  Источник: [qcbor_encode.h:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1746) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_57fefece97acf1b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1746 (qcbor: QCBOREncode_OpenMapInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1746) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

- [`document\binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11584)

  **Форма вызова [`QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11584):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4193) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1743) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fca7b389d6e51444).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1743 (qcbor: QCBOREncode_OpenMapInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1743) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14360)

  Указывает, что следующие добавленные элементы находятся на карте неопределенной длины.

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14360):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(input_pCtx)
  ```

  <a id="worked-capi_f5c16c4e87434922"></a>
  **Пример на LMX · `QCBOREncode_OpenMapIndefiniteLength`**

  Вызовем `QCBOREncode_OpenMapIndefiniteLength` только при изменении настроек.

  ```lm2
  if: settingsChanged
      document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(pCtx)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [qcbor_encode.h:4255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4255) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1807) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1818) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f5c16c4e87434922).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1818 (qcbor: QCBOREncode_OpenMapIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1818) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11591)

  Вместо этого используйте QCBOREncode_OpenMapIndefiniteLengthInMapSZ().

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11591):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4269) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2529) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506) · [qcbor_encode.h:2531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2531) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_85f142e38ab6e7cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2531 (qcbor: QCBOREncode_OpenMapIndefiniteLengthInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2531) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12484)

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12484):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4276) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  Источник: [qcbor_encode.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1825) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6e90be68541a1f51).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1825 (qcbor: QCBOREncode_OpenMapIndefiniteLengthInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1825) · [Адаптер LMX: document.lm2:12442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12442)

- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11597)

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11597):**

  ```lm2
  document\binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4261) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  Источник: [qcbor_encode.h:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1821) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aaadf5865a951636).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1821 (qcbor: QCBOREncode_OpenMapIndefiniteLengthInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1821) · [Адаптер LMX: document.lm2:11506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11506)

- [`document\binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13278)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13278):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_CloseMapOrArray(input_pCtx input_uMajorType)
  ```

  **Реализация C:** [qcbor_encode.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-915)

  Источник: [qcbor_encode.h:2591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2591) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271) · [qcbor_encode.h:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2593) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6f3c03d3c34312da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2593 (qcbor: QCBOREncode_Private_CloseMapOrArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2593) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271)

- [`document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13285)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13285):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
  ```

  **Реализация C:** [qcbor_encode.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1042)

  Источник: [qcbor_encode.h:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2597) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271) · [qcbor_encode.h:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2599) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_406f978d99005a8f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2599 (qcbor: QCBOREncode_Private_CloseMapOrArrayIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2599) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271)

- [`document\binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13292)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13292):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_OpenMapOrArray(input_pCtx input_uMajorType)
  ```

  **Реализация C:** [qcbor_encode.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-752)

  Источник: [qcbor_encode.h:2579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2579) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271) · [qcbor_encode.h:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2581) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fd49c6f2eb2ab14c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2581 (qcbor: QCBOREncode_Private_OpenMapOrArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2581) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271)

- [`document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13299)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13299):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
  ```

  **Реализация C:** [qcbor_encode.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-797)

  Источник: [qcbor_encode.h:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2585) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271) · [qcbor_encode.h:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2587) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_44627be16f57cc3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2587 (qcbor: QCBOREncode_Private_OpenMapOrArrayIndefiniteLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2587) · [Адаптер LMX: document.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13271)

- [`document\binary\cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L15841)

  Закрывает контейнер CBOR (array or map), предоставленный `containerEncoder`, и обновляет stream CBOR, предоставленный `encoder.`. Оба parameter должны быть такими же, как были переданы в cbor_encoder_create_array() или cbor_encoder_create_map().

  **Форма вызова [`cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L15841):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_close_container(input_parentEncoder input_containerEncoder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Начиная с версии 0.5, эта function проверяет правильность количества элементов (или пар элементов, в случае карты). Вместо этого больше нет необходимости вызывать cbor_encoder_close_container_checked().

  са: cbor_encoder_create_array(), cbor_encoder_create_map()

  </details>

  **Реализация C:** [cborencoder.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-580)

  Источник: [cborencoder.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-568) · [cbor.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:15831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15831)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_ff38cfdaaceea25a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:272 (tinycbor: cbor_encoder_close_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:15831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15831)

- [`document\binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L15847)

  **Форма вызова [`cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L15847):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_close_container_checked(input_parentEncoder input_containerEncoder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел:

  Закрывает контейнер CBOR (array or map), предоставленный `containerEncoder`, и обновляет stream CBOR, предоставленный `encoder.`. Оба parameter должны быть такими же, как были переданы в cbor_encoder_create_array() или cbor_encoder_create_map().

  До версии 0.5, cbor_encoder_close_container()  не проверял количество добавленных элементов. Начиная с этой версии, это так, и теперь cbor_encoder_close_container_checked() больше не нужен.

  са: cbor_encoder_create_array(), cbor_encoder_create_map()

  </details>

  **Реализация C:** [cborencoder_close_container_checked.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=ru#line-48)

  Источник: [cborencoder_close_container_checked.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=ru#line-34) · [cbor.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:15831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15831)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_3be371876f420812).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:273 (tinycbor: cbor_encoder_close_container_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:15831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15831)

- [`document\binary\cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L1970)

  Записывает array на серверную часть.

  **Форма вызова [`cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L1970):**

  ```lm2
  document\binary\cmp\cmp_write_array(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1292)

  Источник: [cmp.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-220) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961) · [cmp.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_798f82f9d92ebb39).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:221 (cmp: cmp_write_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

  <a id="scenario-more_data_cmp_messagepack"></a>
  **Записать и прочитать массив MessagePack**

  Сохраним массив из целого -7 и строки ok в компактном формате MessagePack. Три небольших обработчика связывают cmp с обычным файловым потоком C.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/archives_cmp.lm2"

  CmpMessagepack:
      return: int
      run:
          @Standard\File: file := Standard\tmpfile()
          document\binary\cmp\cmp_ctx_t: writer reader
          uint32_t:
              count := 0
              capacity := 8
          int32_t: number := 0
          [8]char: text
          Standard\assert(file != 0)
          document\binary\cmp_init(@writer, file, CmpNative\readerCallback(), CmpNative\skipCallback(), CmpNative\writerCallback())
          Standard\assert(document\binary\cmp_write_array(@writer, 2))
          Standard\assert(document\binary\cmp_write_integer(@writer, -7))
          Standard\assert(document\binary\cmp_write_str(@writer, "ok", 2))
          Standard\rewind(file)
          document\binary\cmp_init(@reader, file, CmpNative\readerCallback(), CmpNative\skipCallback(), CmpNative\writerCallback())
          Standard\assert(document\binary\cmp_read_array(@reader, @count) && count = 2)
          Standard\assert(document\binary\cmp_read_int(@reader, @number) && number = -7)
          Standard\assert(document\binary\cmp_read_str(@reader, @text[0], @capacity) && capacity = 2 && Standard\strcmp(@text[0], "ok") = 0)
          Standard\assert(Standard\fclose(file) = 0)
          Standard\puts("MessagePack: [-7, ok]")
          return: 0
  ```

  Повторное чтение проверяет длину массива, целое и строку. При чтении строки размер буфера передаётся на вход и заменяется фактической длиной без завершающего нуля.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cmp_messagepack.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cmp_messagepack.lm3&lang=ru&ref=main#line-1)

- [`document\binary\cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L1921)

  **Форма вызова [`cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L1921):**

  ```lm2
  document\binary\cmp\cmp_write_array16(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1266)

  Источник: [cmp.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-439) · [Адаптер LMX: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1913)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_aa08e38259e058c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:439 (cmp: cmp_write_array16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-439) · [Адаптер LMX: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1913)

- [`document\binary\cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L1977)

  **Форма вызова [`cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L1977):**

  ```lm2
  document\binary\cmp\cmp_write_array32(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1279)

  Источник: [cmp.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-440) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c7c04a6f37dcd583).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:440 (cmp: cmp_write_array32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-440) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `dNum`, `fNum`, `b`, `nNum`, `uNum` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `uPos` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uTagRequirement` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |

- [`document\binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L12798)

  Вместо этого используйте QCBOREncode_AddTBigFloat().

  **Форма вызова [`QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L12798):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloat(input_pCtx input_nMantissa input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3527) · [Адаптер LMX: document.lm2:12790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12790)

  Источник: [qcbor_encode.h:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2366) · [Адаптер LMX: document.lm2:12790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12790) · [qcbor_encode.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2368) · [Адаптер LMX: document.lm2:12790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12790)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8c3310b3d1c98fb6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2368 (qcbor: QCBOREncode_AddBigFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2368) · [Адаптер LMX: document.lm2:12790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12790)

- [`document\binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L11490)

  Вместо этого используйте QCBOREncode_AddTBigFloatBigNum().

  **Форма вызова [`QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L11490):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBigFloatBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3620) · [Адаптер LMX: document.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11479)

  Источник: [qcbor_encode.h:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2386) · [Адаптер LMX: document.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11479) · [qcbor_encode.h:2388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2388) · [Адаптер LMX: document.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11479)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8db36298ed9b31f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2388 (qcbor: QCBOREncode_AddBigFloatBigNum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2388) · [Адаптер LMX: document.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11479)

- [`document\binary\QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L13098)

  Добавьте стандартное boolean значение.

  **Форма вызова [`QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L13098):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBool(input_pCtx input_b)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4068) · [Адаптер LMX: document.lm2:13090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13090)

  Источник: [qcbor_encode.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1540) · [Адаптер LMX: document.lm2:13090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13090) · [qcbor_encode.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1551) · [Адаптер LMX: document.lm2:13090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13090)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8163573b9a7410f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1551 (qcbor: QCBOREncode_AddBool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1551) · [Адаптер LMX: document.lm2:13090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13090)

- [`document\binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L12786)

  Вместо этого используйте QCBOREncode_AddTDecimalFraction().

  **Форма вызова [`QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L12786):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFraction(input_pCtx input_nMantissa input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3346) · [Адаптер LMX: document.lm2:12778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12778)

  Источник: [qcbor_encode.h:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2323) · [Адаптер LMX: document.lm2:12778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12778) · [qcbor_encode.h:2325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2325) · [Адаптер LMX: document.lm2:12778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12778)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_de03b68b2e90f32d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2325 (qcbor: QCBOREncode_AddDecimalFraction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2325) · [Адаптер LMX: document.lm2:12778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12778)

- [`document\binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L11475)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNum().

  **Форма вызова [`QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L11475):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDecimalFractionBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3438) · [Адаптер LMX: document.lm2:11464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11464)

  Источник: [qcbor_encode.h:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2343) · [Адаптер LMX: document.lm2:11464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11464) · [qcbor_encode.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2345) · [Адаптер LMX: document.lm2:11464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11464)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_67abd936248ab31a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2345 (qcbor: QCBOREncode_AddDecimalFractionBigNum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2345) · [Адаптер LMX: document.lm2:11464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11464)

- [`document\binary\QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L12393)

  Добавьте число с плавающей запятой точностью double к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L12393):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDouble(input_pCtx input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2831) · [Адаптер LMX: document.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12373)

  Источник: [qcbor_encode.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-630) · [Адаптер LMX: document.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12373) · [qcbor_encode.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-667) · [Адаптер LMX: document.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12373)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_22e9f0f1c56f8760).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:667 (qcbor: QCBOREncode_AddDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-667) · [Адаптер LMX: document.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12373)

- [`document\binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12402)

  Добавьте число с плавающей запятой точностью double без предпочтительной кодировки.

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12402):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDoubleNoPreferred(input_pCtx input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2814) · [Адаптер LMX: document.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12373)

  Источник: [qcbor_encode.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-699) · [Адаптер LMX: document.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12373) · [qcbor_encode.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-714) · [Адаптер LMX: document.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12373)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_44f541a9cdb257ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:714 (qcbor: QCBOREncode_AddDoubleNoPreferred)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-714) · [Адаптер LMX: document.lm2:12373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12373)

- [`document\binary\QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L12417)

  Добавьте число single precision с плавающей запятой к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L12417):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloat(input_pCtx input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2866) · [Адаптер LMX: document.lm2:12407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12407)

  Источник: [qcbor_encode.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-676) · [Адаптер LMX: document.lm2:12407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12407) · [qcbor_encode.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-690) · [Адаптер LMX: document.lm2:12407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12407)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_599b14a0d22fed9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:690 (qcbor: QCBOREncode_AddFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-690) · [Адаптер LMX: document.lm2:12407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12407)

- [`document\binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12426)

  Добавьте число с плавающей запятой single precision без предпочтительной кодировки.

  **Форма вызова [`QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12426):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddFloatNoPreferred(input_pCtx input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2822) · [Адаптер LMX: document.lm2:12407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12407)

  Источник: [qcbor_encode.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-723) · [Адаптер LMX: document.lm2:12407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12407) · [qcbor_encode.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-738) · [Адаптер LMX: document.lm2:12407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12407)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f8379f8076741be0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:738 (qcbor: QCBOREncode_AddFloatNoPreferred)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-738) · [Адаптер LMX: document.lm2:12407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12407)

- [`document\binary\QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L12511)

  Добавьте битовое integer 64 со знаком в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L12511):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddInt64(input_pCtx input_nNum)
  ```

  **Реализация C:** [qcbor_encode.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-585)

  Источник: [qcbor_encode.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-489) · [Адаптер LMX: document.lm2:12488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12488) · [qcbor_encode.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-530) · [Адаптер LMX: document.lm2:12488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12488)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7d4a38de93f55aba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:530 (qcbor: QCBOREncode_AddInt64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-530) · [Адаптер LMX: document.lm2:12488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12488)

- [`document\binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L11345)

  Вместо этого используйте QCBOREncode_AddTNegativeBignum().

  **Форма вызова [`QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L11345):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNegativeBignum(input_pCtx input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3266) · [Адаптер LMX: document.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11338)

  Источник: [qcbor_encode.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2308) · [Адаптер LMX: document.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11338) · [qcbor_encode.h:2310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2310) · [Адаптер LMX: document.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11338)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3ae51b14838e83af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2310 (qcbor: QCBOREncode_AddNegativeBignum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2310) · [Адаптер LMX: document.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11338)

- [`document\binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L11352)

  Вместо этого используйте QCBOREncode_AddTPositiveBignum().

  **Форма вызова [`QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L11352):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddPositiveBignum(input_pCtx input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3206) · [Адаптер LMX: document.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11338)

  Источник: [qcbor_encode.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2292) · [Адаптер LMX: document.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11338) · [qcbor_encode.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2294) · [Адаптер LMX: document.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11338)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e9d11a8d13690ba7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2294 (qcbor: QCBOREncode_AddPositiveBignum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2294) · [Адаптер LMX: document.lm2:11338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11338)

- [`document\binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13577)

  Добавьте большое число с плавающей запятой к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13577):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloat(input_pCtx input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.
  INT64_MAX  для кодирования и декодирования (CBOR позволяет @c
  от -UINT64_MAX до `UINT64_MAX`, но эта реализация не поддерживает этот диапазон, чтобы немного уменьшить размер кода и сложность интерфейса).

  Предпочтительная сериализация используется, когда мантисса или показатель степени являются integer, поэтому они будут закодированы наименьшим количеством byte.

  Это также можно использовать для представления чисел с плавающей запятой в средах, которые не поддерживают IEEE 754.

  . Декодированное представление см. в `expAndMantissa`.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3485) · [Адаптер LMX: document.lm2:13561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13561)

  Источник: [qcbor_encode.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1171) · [Адаптер LMX: document.lm2:13561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13561) · [qcbor_encode.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1209) · [Адаптер LMX: document.lm2:13561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13561)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b7ba66835d6933f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1209 (qcbor: QCBOREncode_AddTBigFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1209) · [Адаптер LMX: document.lm2:13561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13561)

- [`document\binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L13462)

  Добавьте в закодированный вывод большое число с плавающей запятой и большой мантиссой.

  **Форма вызова [`QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L13462):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBigFloatBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3566) · [Адаптер LMX: document.lm2:13446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13446)

  Источник: [qcbor_encode.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1229) · [Адаптер LMX: document.lm2:13446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13446) · [qcbor_encode.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1251) · [Адаптер LMX: document.lm2:13446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13446)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6ed93b9ce87ba9bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1251 (qcbor: QCBOREncode_AddTBigFloatBigNum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1251) · [Адаптер LMX: document.lm2:13446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13446)

- [`document\binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13557)

  Добавьте десятичную дробь к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13557):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFraction(input_pCtx input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.
  INT64_MAX  для кодирования и декодирования (CBOR позволяет
  от -UINT64_MAX до `UINT64_MAX`, но эта реализация не поддерживает этот диапазон, чтобы немного уменьшить размер кода и сложность интерфейса).

  Предпочтительная сериализация используется, когда мантисса или показатель степени являются integer, поэтому они будут закодированы наименьшим количеством byte.

  См. также QCBOREncode_AddTDecimalFractionBigNum() для десятичной дроби с произвольно большой точностью и QCBOREncode_AddTBigFloat().

  Не существует представления положительной или отрицательной бесконечности или NaN (не числа). Используйте QCBOREncode_AddDouble() для их кодирования.

  См. `expAndMantissa` для декодированного представления.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3298) · [Адаптер LMX: document.lm2:13542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13542)

  Источник: [qcbor_encode.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1067) · [Адаптер LMX: document.lm2:13542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13542) · [qcbor_encode.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1108) · [Адаптер LMX: document.lm2:13542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13542)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5541db1b82b5e91a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1108 (qcbor: QCBOREncode_AddTDecimalFraction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1108) · [Адаптер LMX: document.lm2:13542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13542)

- [`document\binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L13442)

  Добавьте десятичную дробь с большой мантиссой к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L13442):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDecimalFractionBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3385) · [Адаптер LMX: document.lm2:13425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13425)

  Источник: [qcbor_encode.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1128) · [Адаптер LMX: document.lm2:13425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13425) · [qcbor_encode.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1149) · [Адаптер LMX: document.lm2:13425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13425)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_36cba87e48d12ce3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1149 (qcbor: QCBOREncode_AddTDecimalFractionBigNum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1149) · [Адаптер LMX: document.lm2:13425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13425)

- [`document\binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L13351)

  Добавьте отрицательное большое число к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L13351):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTNegativeBignum(input_pCtx input_uTagRequirement input_BigNumber)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.
  BigNumber представляет собой integer произвольной точности в сетевом/обратном byte order.  Первый byte является самым значимым.

  Он закодирован как основной type CBOR 2, двоичная string, возможно, с тегом `CBOR_TAG_NEG_BIGNUM`. См. раздел RFC 8949  3.4.3]
  (https://www.rfc-editor.org/rfc/rfc8949.html#section-3.4.3). . Никакая обработка, такая как удаление ведущих нулей или необходимое offset 1 для отрицательных значений, не выполняется.

  RFC 8949 Предпочтительная сериализация требует больших чисел, которые
  будет соответствовать integer и будет закодирован как integer. Это не выполняется.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3235) · [Адаптер LMX: document.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13342)

  Источник: [qcbor_encode.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1026) · [Адаптер LMX: document.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13342) · [qcbor_encode.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1049) · [Адаптер LMX: document.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13342)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_469a5eb2fc0558ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1049 (qcbor: QCBOREncode_AddTNegativeBignum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1049) · [Адаптер LMX: document.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13342)

- [`document\binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L13359)

  Добавьте положительное большое число к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L13359):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTPositiveBignum(input_pCtx input_uTagRequirement input_BigNumber)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.
  BigNumber представляет собой integer произвольной точности в сетевом/обратном byte order.  Первый byte является самым значимым.

  Он закодирован как основной type CBOR 2, двоичная string, возможно, с тегом `CBOR_TAG_POS_BIGNUM`. См. [RFC 8949 раздел 3.4.3]
  (https://www.rfc-editor.org/rfc/rfc8949.html#section-3.4.3). . Никакая обработка, такая как удаление ведущих нулей, не выполняется.

  RFC 8949 Предпочтительная сериализация требует, чтобы большие числа, которые помещаются в integer, были закодированы как integer. Это не выполняется.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3175) · [Адаптер LMX: document.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13342)

  Источник: [qcbor_encode.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-987) · [Адаптер LMX: document.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13342) · [qcbor_encode.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1009) · [Адаптер LMX: document.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13342)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5c76516daae9f2c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1009 (qcbor: QCBOREncode_AddTPositiveBignum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1009) · [Адаптер LMX: document.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13342)

- [`document\binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L13228)

  Добавьте unsigned 64-битное integer к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L13228):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUInt64(input_pCtx input_uNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  INT64_MAX и меньше, чем `UINT64_MAX.`. В противном случае QCBOREncode_AddInt64() будет работать нормально.

  Обработка ошибок такая же, как и для QCBOREncode_AddInt64().

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:2709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2709) · [Адаптер LMX: document.lm2:13220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13220)

  Источник: [qcbor_encode.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:13220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13220) · [qcbor_encode.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:13220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13220)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bfb5b767ddb4cd21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:554 (qcbor: QCBOREncode_AddUInt64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:13220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13220)

- [`document\binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L12277)

  Полуприватная function для добавления double с предпочтительной кодировкой. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L12277):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddPreferredDouble(input_pMe input_dNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Полуприватный method добавления double с использованием предпочтительной кодировки.

  </details>

  **Реализация C:** [qcbor_encode.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-653)

  Источник: [qcbor_encode.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-643) · [qcbor_encode.h:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2569) · [Адаптер LMX: document.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12269)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a8b3ab26eaa1c3a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2571 (qcbor: QCBOREncode_Private_AddPreferredDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2571) · [Адаптер LMX: document.lm2:12269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12269)

- [`document\binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L12290)

  Полуприватная function для добавления float с предпочтительной кодировкой. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L12290):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddPreferredFloat(input_pMe input_fNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Полуприватный method добавления float с использованием предпочтительной кодировки.

  </details>

  **Реализация C:** [qcbor_encode.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-670)

  Источник: [qcbor_encode.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-660) · [qcbor_encode.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2574) · [Адаптер LMX: document.lm2:12282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12282)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_26edc01e051e9057).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2576 (qcbor: QCBOREncode_Private_AddPreferredFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2576) · [Адаптер LMX: document.lm2:12282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12282)

- [`document\binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L13831)

  Добавьте `double` к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L13831):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendDouble(input_pUOutBuf input_d)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2234) · [Адаптер LMX: document.lm2:13823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13823)

  Источник: [UsefulBuf.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1235) · [Адаптер LMX: document.lm2:13823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13823) · [UsefulBuf.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1246) · [Адаптер LMX: document.lm2:13823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13823)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_43b50ed29bf0b49d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1246 (qcbor: UsefulOutBuf_AppendDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1246) · [Адаптер LMX: document.lm2:13823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13823)

- [`document\binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L13860)

  Добавьте `float` к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L13860):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendFloat(input_pUOutBuf input_f)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2227) · [Адаптер LMX: document.lm2:13852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13852)

  Источник: [UsefulBuf.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1220) · [Адаптер LMX: document.lm2:13852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13852) · [UsefulBuf.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1231) · [Адаптер LMX: document.lm2:13852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13852)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_92ff907c5b7ee3e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1231 (qcbor: UsefulOutBuf_AppendFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1231) · [Адаптер LMX: document.lm2:13852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13852)

- [`document\binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L13918)

  Добавьте integer к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L13918):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUint16(input_pUOutBuf input_uInteger16)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2206) · [Адаптер LMX: document.lm2:13909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13909)

  Источник: [UsefulBuf.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1174) · [Адаптер LMX: document.lm2:13909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13909) · [UsefulBuf.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1185) · [Адаптер LMX: document.lm2:13909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13909)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_020a5200f25c469d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1185 (qcbor: UsefulOutBuf_AppendUint16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1185) · [Адаптер LMX: document.lm2:13909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13909)

- [`document\binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L13948)

  Добавьте integer к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L13948):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUint32(input_pUOutBuf input_uInteger32)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2212) · [Адаптер LMX: document.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13939)

  Источник: [UsefulBuf.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1189) · [Адаптер LMX: document.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13939) · [UsefulBuf.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1200) · [Адаптер LMX: document.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13939)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a5e96707dee58d99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1200 (qcbor: UsefulOutBuf_AppendUint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1200) · [Адаптер LMX: document.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13939)

- [`document\binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L13978)

  Добавьте integer к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L13978):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUint64(input_pUOutBuf input_uInteger64)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2219) · [Адаптер LMX: document.lm2:13969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13969)

  Источник: [UsefulBuf.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1204) · [Адаптер LMX: document.lm2:13969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13969) · [UsefulBuf.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1215) · [Адаптер LMX: document.lm2:13969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13969)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_43f3c6950eea39d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1215 (qcbor: UsefulOutBuf_AppendUint64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1215) · [Адаптер LMX: document.lm2:13969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13969)

- [`document\binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L13847)

  Вставьте `double` в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L13847):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertDouble(input_pUOutBuf input_d input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2162) · [Адаптер LMX: document.lm2:13836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13836)

  Источник: [UsefulBuf.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1105) · [Адаптер LMX: document.lm2:13836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13836) · [UsefulBuf.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1117) · [Адаптер LMX: document.lm2:13836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13836)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a9bb2aaad58365c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1117 (qcbor: UsefulOutBuf_InsertDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1117) · [Адаптер LMX: document.lm2:13836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13836)

- [`document\binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L13876)

  Вставьте `float` в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L13876):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertFloat(input_pUOutBuf input_f input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2154) · [Адаптер LMX: document.lm2:13865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13865)

  Источник: [UsefulBuf.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1088) · [Адаптер LMX: document.lm2:13865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13865) · [UsefulBuf.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1100) · [Адаптер LMX: document.lm2:13865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13865)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6c88abef91a03ab9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1100 (qcbor: UsefulOutBuf_InsertFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1100) · [Адаптер LMX: document.lm2:13865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13865)

- [`document\binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L13934)

  Вставьте битовое integer 16 в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L13934):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUint16(input_pUOutBuf input_uInteger16 input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2027) · [Адаптер LMX: document.lm2:13923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13923)

  Источник: [UsefulBuf.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1036) · [Адаптер LMX: document.lm2:13923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13923) · [UsefulBuf.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1048) · [Адаптер LMX: document.lm2:13923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13923)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_623b83dc39a1f833).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1048 (qcbor: UsefulOutBuf_InsertUint16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1048) · [Адаптер LMX: document.lm2:13923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13923)

- [`document\binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L13964)

  Вставьте битовое integer 32 в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L13964):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUint32(input_pUOutBuf input_uInteger32 input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2059) · [Адаптер LMX: document.lm2:13953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13953)

  Источник: [UsefulBuf.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1053) · [Адаптер LMX: document.lm2:13953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13953) · [UsefulBuf.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1065) · [Адаптер LMX: document.lm2:13953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13953)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b33894a3c4c3c0b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1065 (qcbor: UsefulOutBuf_InsertUint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1065) · [Адаптер LMX: document.lm2:13953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13953)

- [`document\binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L13994)

  Вставьте битовое integer 64 в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L13994):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUint64(input_pUOutBuf input_uInteger64 input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2093) · [Адаптер LMX: document.lm2:13983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13983)

  Источник: [UsefulBuf.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1070) · [Адаптер LMX: document.lm2:13983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13983) · [UsefulBuf.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1082) · [Адаптер LMX: document.lm2:13983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13983)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_931f2cbf7894f92a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1082 (qcbor: UsefulOutBuf_InsertUint64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1082) · [Адаптер LMX: document.lm2:13983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13983)

- [`document\binary\cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L15793)

  **Форма вызова [`cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L15793):**

  ```lm2
  document\binary\tinycbor\cbor_encode_boolean(input_encoder input_value)
  ```

  **Реализация в заголовке:** [cbor.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15786)

  Источник: [cbor.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15786)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_fd9b235559a8a400).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:255 (tinycbor: cbor_encode_boolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15786)

- [`document\binary\cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L15750)

  **Форма вызова [`cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L15750):**

  ```lm2
  document\binary\tinycbor\cbor_encode_double(input_encoder input_value)
  ```

  **Реализация в заголовке:** [cbor.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15743)

  Источник: [cbor.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15743)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2ec45fef08afa3c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:267 (tinycbor: cbor_encode_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:15743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15743)

- [`document\binary\cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L15762)

  **Форма вызова [`cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L15762):**

  ```lm2
  document\binary\tinycbor\cbor_encode_float(input_encoder input_value)
  ```

  **Реализация в заголовке:** [cbor.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:15755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15755)

  Источник: [cbor.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:15755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15755)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_667e2f5d3be5a8fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:265 (tinycbor: cbor_encode_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:15755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15755)

- [`document\binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L15768)

  **Форма вызова [`cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L15768):**

  ```lm2
  document\binary\tinycbor\cbor_encode_float_as_half_float(input_encoder input_value)
  ```

  **Реализация C:** [cborencoder_float.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_float.c&lang=ru#line-32)

  Источник: [cbor.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:15755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15755)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_5ad9e83294d022bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:264 (tinycbor: cbor_encode_float_as_half_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:15755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15755)

- [`document\binary\cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L15664)

  Добавляет значение с плавающей запятой type `fpType`, на которое указывает значение \a, к stream CBOR, предоставленному `encoder.`. Значение `fpType` должно быть одним из CborHalfFloatType, CborFloatType или CborDoubleType, в противном случае поведение этой function не определено.

  **Форма вызова [`cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L15664):**

  ```lm2
  document\binary\tinycbor\cbor_encode_floating_point(input_encoder input_fpType input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function полезна для кода, который должен передавать значения с плавающей запятой, но не желает иметь фактический код с плавающей запятой.

  са: cbor_encode_half_float, cbor_encode_float_as_half_float, cbor_encode_float, cbor_encode_double

  </details>

  **Реализация C:** [cborencoder.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-409)

  Источник: [cborencoder.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-398) · [cbor.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:15651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15651)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_7a72603aae96a3cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:252 (tinycbor: cbor_encode_floating_point)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:15651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15651)

- [`document\binary\cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L15738)

  **Форма вызова [`cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L15738):**

  ```lm2
  document\binary\tinycbor\cbor_encode_half_float(input_encoder input_value)
  ```

  **Реализация в заголовке:** [cbor.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:15730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15730)

  Источник: [cbor.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:15730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15730)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_516d0e40f68be172).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:262 (tinycbor: cbor_encode_half_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:15730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15730)

- [`document\binary\cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L15781)

  Добавляет подписанное битовое integer 64 `value` к stream CBOR, предоставленному кодировщиком.

  **Форма вызова [`cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L15781):**

  ```lm2
  document\binary\tinycbor\cbor_encode_int(input_encoder input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: cbor_encode_negative_int, cbor_encode_uint

  </details>

  **Реализация C:** [cborencoder.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-372)

  Источник: [cborencoder.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-366) · [cbor.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:15773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15773)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_870a3e6cf75adef5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:244 (tinycbor: cbor_encode_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:15773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15773)

- [`document\binary\cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L15879)

  Добавляет отрицательное integer 64, абсолютное значение которого равно \a absolute_value, к stream CBOR, предоставленному `encoder.`.

  **Форма вызова [`cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L15879):**

  ```lm2
  document\binary\tinycbor\cbor_encode_negative_int(input_encoder input_absolute_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если значение `absolute_value` равно нулю, эта function кодирует -2^64.

  са: cbor_encode_uint, cbor_encode_int

  </details>

  **Реализация C:** [cborencoder.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-361)

  Источник: [cborencoder.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-353) · [cbor.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15869)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_804ef0db8e4520bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:245 (tinycbor: cbor_encode_negative_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15869)

- [`document\binary\cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L15891)

  Добавляет unsigned битовое integer 64 `value` к stream CBOR, предоставленному кодировщиком.

  **Форма вызова [`cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L15891):**

  ```lm2
  document\binary\tinycbor\cbor_encode_uint(input_encoder input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: cbor_encode_negative_int, cbor_encode_int

  </details>

  **Реализация C:** [cborencoder.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-348)

  Источник: [cborencoder.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-342) · [cbor.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:15883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15883)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0b001572144f2387).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:243 (tinycbor: cbor_encode_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:15883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15883)

- [`document\binary\cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L1186)

  Записывает boolean значение в серверную часть

  **Форма вызова [`cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L1186):**

  ```lm2
  document\binary\cmp\cmp_write_bool(input_ctx input_b)
  ```

  <a id="worked-capi_b784a2e284b05fc3"></a>
  **Пример на LMX · `cmp_write_bool`**

  Сохраним ответ `cmp_write_bool` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\cmp\cmp_write_bool(ctx b)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [cmp.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1006)

  Источник: [cmp.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1177) · [cmp.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b784a2e284b05fc3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:174 (cmp: cmp_write_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1177)

- [`document\binary\cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L862)

  Записывает значение с плавающей запятой (одинарной точности или точности double) на серверную часть.

  **Форма вызова [`cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L862):**

  ```lm2
  document\binary\cmp\cmp_write_decimal(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-983)

  Источник: [cmp.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-853) · [cmp.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-853)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_28824b8a4487b1d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:161 (cmp: cmp_write_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-853)

- [`document\binary\cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L869)

  **Форма вызова [`cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L869):**

  ```lm2
  document\binary\cmp\cmp_write_double(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-964)

  Источник: [cmp.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-853)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_bcd5e61b1a8445df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:419 (cmp: cmp_write_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-853)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `encoder`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `data`, `Bytes`, `szString`, `string`, `value`, `uNum`, `Text` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `len`, `slen`, `length`, `uPos`, `uStart` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type`, `uTagRequirement`, `uTag`, `tag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |

- [`document\binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L11327)

  Вместо этого используйте QCBOREncode_AddTB64Text().

  **Форма вызова [`QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L11327):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64Text(input_pCtx input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3750) · [Адаптер LMX: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11320)

  Источник: [qcbor_encode.h:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2422) · [Адаптер LMX: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11320) · [qcbor_encode.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2424) · [Адаптер LMX: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11320)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a616d2201b55f6ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2424 (qcbor: QCBOREncode_AddB64Text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2424) · [Адаптер LMX: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11320)

- [`document\binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L11334)

  Вместо этого используйте QCBOREncode_AddTB64URLText().

  **Форма вызова [`QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L11334):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddB64URLText(input_pCtx input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3805) · [Адаптер LMX: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11320)

  Источник: [qcbor_encode.h:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2434) · [Адаптер LMX: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11320) · [qcbor_encode.h:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2436) · [Адаптер LMX: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11320)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_64240c88dd3bdd07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2436 (qcbor: QCBOREncode_AddB64URLText)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2436) · [Адаптер LMX: document.lm2:11320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11320)

- [`document\binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11363)

  Вместо этого используйте QCBOREncode_AddTBinaryUUID().

  **Форма вызова [`QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11363):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBinaryUUID(input_pCtx input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3149) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356)

  Источник: [qcbor_encode.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2280) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356) · [qcbor_encode.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2282) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b3c4a47ced47db59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2282 (qcbor: QCBOREncode_AddBinaryUUID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2282) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356)

- [`document\binary\QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L11372)

  Добавьте string byte в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L11372):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytes(input_pCtx input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3042) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356)

  Источник: [qcbor_encode.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-868) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356) · [qcbor_encode.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-882) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_123eb2a2fe9749e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:882 (qcbor: QCBOREncode_AddBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-882) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356)

- [`document\binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L11387)

  Полуприватный method, позволяющий добавить только type и длину байтовой string.

  **Форма вызова [`QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L11387):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddBytesLenOnly(input_pCtx input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3092) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356)

  Источник: [qcbor_encode.h:2637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2637) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356) · [qcbor_encode.h:2662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2662) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_da18987150e50bfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2662 (qcbor: QCBOREncode_AddBytesLenOnly)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2662) · [Адаптер LMX: document.lm2:11356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11356)

- [`document\binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L12438)

  Вместо этого используйте QCBOREncode_AddTDateEpoch().

  **Форма вызова [`QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L12438):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateEpoch(input_pCtx input_nDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2984) · [Адаптер LMX: document.lm2:12431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12431)

  Источник: [qcbor_encode.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2264) · [Адаптер LMX: document.lm2:12431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12431) · [qcbor_encode.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2266) · [Адаптер LMX: document.lm2:12431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12431)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e7c7fa8af9fc6ed3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2266 (qcbor: QCBOREncode_AddDateEpoch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2266) · [Адаптер LMX: document.lm2:12431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12431)

- [`document\binary\QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L11502)

  Вместо этого используйте QCBOREncode_AddTDateString().

  **Форма вызова [`QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L11502):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddDateString(input_pCtx input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3972) · [Адаптер LMX: document.lm2:11495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11495)

  Источник: [qcbor_encode.h:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2482) · [Адаптер LMX: document.lm2:11495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11495) · [qcbor_encode.h:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2484) · [Адаптер LMX: document.lm2:11495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11495)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_552b731ae8681f2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2484 (qcbor: QCBOREncode_AddDateString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2484) · [Адаптер LMX: document.lm2:11495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11495)

- [`document\binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L11414)

  Вместо этого используйте QCBOREncode_AddTMIMEData().

  **Форма вызова [`QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L11414):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddMIMEData(input_pCtx input_MIMEData)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3918) · [Адаптер LMX: document.lm2:11407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11407)

  Источник: [qcbor_encode.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2466) · [Адаптер LMX: document.lm2:11407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11407) · [qcbor_encode.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2468) · [Адаптер LMX: document.lm2:11407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11407)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2825120695121111).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2468 (qcbor: QCBOREncode_AddMIMEData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2468) · [Адаптер LMX: document.lm2:11407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11407)

- [`document\binary\QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L14256)

  Добавьте NULL к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L14256):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddNULL(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4099) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1560) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1573) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_50773885ba193c4d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1573 (qcbor: QCBOREncode_AddNULL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1573) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L11608)

  Добавьте текстовую string UTF-8  к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L11608):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSZString(input_pCtx input_szString)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2772) · [Адаптер LMX: document.lm2:11601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11601)

  Источник: [qcbor_encode.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-611) · [Адаптер LMX: document.lm2:11601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11601) · [qcbor_encode.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-620) · [Адаптер LMX: document.lm2:11601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11601)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ae049ff88c80597f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:620 (qcbor: QCBOREncode_AddSZString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-620) · [Адаптер LMX: document.lm2:11601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11601)

- [`document\binary\QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L12334)

  Добавьте простое значение.

  **Форма вызова [`QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L12334):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddSimple(input_pCtx input_uNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4027) · [Адаптер LMX: document.lm2:12322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12322)

  Источник: [qcbor_encode.h:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1606) · [Адаптер LMX: document.lm2:12322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12322) · [qcbor_encode.h:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1625) · [Адаптер LMX: document.lm2:12322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12322)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_11786bd6aa0f684a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1625 (qcbor: QCBOREncode_AddSimple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1625) · [Адаптер LMX: document.lm2:12322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12322)

- [`document\binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L13328)

  Добавьте текст в кодировке Base64 в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L13328):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64Text(input_pCtx input_uTagRequirement input_B64Text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3719) · [Адаптер LMX: document.lm2:13317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13317)

  Источник: [qcbor_encode.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1313) · [Адаптер LMX: document.lm2:13317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13317) · [qcbor_encode.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1328) · [Адаптер LMX: document.lm2:13317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13317)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9c53e670c0032226).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1328 (qcbor: QCBOREncode_AddTB64Text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1328) · [Адаптер LMX: document.lm2:13317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13317)

- [`document\binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L13338)

  Добавьте данные в кодировке base64url в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L13338):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTB64URLText(input_pCtx input_uTagRequirement input_B64Text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.
  CBOR_TAG_B64URL  указывает, что текстовая string имеет кодировку Base64url.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3774) · [Адаптер LMX: document.lm2:13317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13317)

  Источник: [qcbor_encode.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1345) · [Адаптер LMX: document.lm2:13317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13317) · [qcbor_encode.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1361) · [Адаптер LMX: document.lm2:13317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13317)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b4d69e1d64986e22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1361 (qcbor: QCBOREncode_AddTB64URLText)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1361) · [Адаптер LMX: document.lm2:13317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13317)

- [`document\binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13374)

  Добавьте двоичный код UUID к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13374):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTBinaryUUID(input_pCtx input_uTagRequirement input_Bytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3118) · [Адаптер LMX: document.lm2:13363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13363)

  Источник: [qcbor_encode.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-954) · [Адаптер LMX: document.lm2:13363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13363) · [qcbor_encode.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-970) · [Адаптер LMX: document.lm2:13363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13363)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3553f495834444ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:970 (qcbor: QCBOREncode_AddTBinaryUUID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-970) · [Адаптер LMX: document.lm2:13363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13363)

- [`document\binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L13520)

  Добавьте дату на основе эпохи.

  **Форма вызова [`QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L13520):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateEpoch(input_pCtx input_uTagRequirement input_nDate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2953) · [Адаптер LMX: document.lm2:13501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13501)

  Источник: [qcbor_encode.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-775) · [Адаптер LMX: document.lm2:13501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13501) · [qcbor_encode.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-810) · [Адаптер LMX: document.lm2:13501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13501)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_65e617a5631f727e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:810 (qcbor: QCBOREncode_AddTDateEpoch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-810) · [Адаптер LMX: document.lm2:13501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13501)

- [`document\binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L13482)

  Добавьте string RFC 3339 date.

  **Форма вызова [`QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L13482):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDateString(input_pCtx input_uTagRequirement input_szDate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3941) · [Адаптер LMX: document.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13467)

  Источник: [qcbor_encode.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1456) · [Адаптер LMX: document.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13467) · [qcbor_encode.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1480) · [Адаптер LMX: document.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13467)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ee6cb086fff05157).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1480 (qcbor: QCBOREncode_AddTDateString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1480) · [Адаптер LMX: document.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13467)

- [`document\binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L13537)

  Добавьте дату отсчета дней на основе эпохи.

  **Форма вызова [`QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L13537):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysEpoch(input_pCtx input_uTagRequirement input_nDays)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3010) · [Адаптер LMX: document.lm2:13524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13524)

  Источник: [qcbor_encode.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-830) · [Адаптер LMX: document.lm2:13524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13524) · [qcbor_encode.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-849) · [Адаптер LMX: document.lm2:13524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13524)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ebd59f7fcb0761ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:849 (qcbor: QCBOREncode_AddTDaysEpoch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-849) · [Адаптер LMX: document.lm2:13524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13524)

- [`document\binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L13496)

  Добавьте string только с датой.

  **Форма вызова [`QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L13496):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTDaysString(input_pCtx input_uTagRequirement input_szDate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3995) · [Адаптер LMX: document.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13467)

  Источник: [qcbor_encode.h:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1497) · [Адаптер LMX: document.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13467) · [qcbor_encode.h:1523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1523) · [Адаптер LMX: document.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13467)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f0a3b53923ac2f85).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1523 (qcbor: QCBOREncode_AddTDaysString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1523) · [Адаптер LMX: document.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13467)

- [`document\binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L13389)

  MIME закодированные данные на закодированный вывод.

  **Форма вызова [`QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L13389):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTMIMEData(input_pCtx input_uTagRequirement input_MIMEData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.
  CBOR_TAG_BINARY_MIME , указывающая, что строка представляет собой данные MIME.  В результате выводится тег 257, а не тег 36, поскольку он может содержать любой type двоичного файла MIME, bit 7, bit 8, цитируемый-печатный и base64, где тег 36 не может.

  Предыдущие версии QCBOR, те, что были до быстрого декодирования, выводили тег 36. Декодирование поддерживает оба тега 36 и 257.  (если необходимо старое поведение с тегом 36, скопируйте встроенные function ниже и измените номер тега).

  См. также QCBORDecode_GetMIMEMessage() и QCBOR_TYPE_BINARY_MIME.

  Это не переводит окончания строк. См. QCBOREncode_AddText() для обсуждения окончания строк в CBOR.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3887) · [Адаптер LMX: document.lm2:13378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13378)

  Источник: [qcbor_encode.h:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1410) · [Адаптер LMX: document.lm2:13378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13378) · [qcbor_encode.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1439) · [Адаптер LMX: document.lm2:13378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13378)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f776ee8e2d65153d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1439 (qcbor: QCBOREncode_AddTMIMEData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1439) · [Адаптер LMX: document.lm2:13378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13378)

- [`document\binary\QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L13420)

  Добавьте текст URI к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L13420):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTURI(input_pCtx input_uTagRequirement input_URI)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3664) · [Адаптер LMX: document.lm2:13408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13408)

  Источник: [qcbor_encode.h:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1276) · [Адаптер LMX: document.lm2:13408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13408) · [qcbor_encode.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1296) · [Адаптер LMX: document.lm2:13408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13408)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cdd691ed25ea22df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1296 (qcbor: QCBOREncode_AddTURI)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1296) · [Адаптер LMX: document.lm2:13408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13408)

- [`document\binary\QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L13246)

  Добавьте номер тега.

  **Форма вызова [`QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L13246):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTag(input_pCtx input_uTag)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2803) · [Адаптер LMX: document.lm2:13232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13232)

  Источник: [qcbor_encode.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-748) · [Адаптер LMX: document.lm2:13232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13232) · [qcbor_encode.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:13232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13232)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9c30bd0346293e21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:772 (qcbor: QCBOREncode_AddTag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:13232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13232)

- [`document\binary\QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L11448)

  Добавьте текстовую string UTF-8  к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L11448):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddText(input_pCtx input_Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2741) · [Адаптер LMX: document.lm2:11429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11429)

  Источник: [qcbor_encode.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-563) · [Адаптер LMX: document.lm2:11429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11429) · [qcbor_encode.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-602) · [Адаптер LMX: document.lm2:11429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11429)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_03cbea4c681446d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:602 (qcbor: QCBOREncode_AddText)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-602) · [Адаптер LMX: document.lm2:11429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11429)

- [`document\binary\QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L11459)

  Вместо этого используйте QCBOREncode_AddTURI().

  **Форма вызова [`QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L11459):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddURI(input_pCtx input_URI)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3695) · [Адаптер LMX: document.lm2:11452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11452)

  Источник: [qcbor_encode.h:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2410) · [Адаптер LMX: document.lm2:11452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11452) · [qcbor_encode.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2412) · [Адаптер LMX: document.lm2:11452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11452)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6c9e7ce7c1aacb3c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2412 (qcbor: QCBOREncode_AddURI)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2412) · [Адаптер LMX: document.lm2:11452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11452)

- [`document\binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14284)

  Укажите начало закодированного CBOR, которое нужно обернуть в bstr.

  **Форма вызова [`QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14284):**

  ```lm2
  document\binary\qcbor\QCBOREncode_BstrWrap(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4291) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1845) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1877) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7c62738cdbecb7e2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1877 (qcbor: QCBOREncode_BstrWrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1877) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14293)

  Отменить перенос string byte.

  **Форма вызова [`QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14293):**

  ```lm2
  document\binary\qcbor\QCBOREncode_CancelBstrWrap(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_CANNOT_CANCEL.

  Открытая function для отмены переноса bstr. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-967)

  Источник: [qcbor_encode.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-963) · [qcbor_encode.h:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1928) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1ac16fb0aea0aec7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1945 (qcbor: QCBOREncode_CancelBstrWrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1945) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14223)

  Укажите, является ли выходной buffer хранения NULL.

  **Результат:** 1, если output buffer — `NULL.`.

  Как описано в QCBOREncode_Init(), `Storage.ptr` , для расчета выходного размера можно указать `NULL`. Это возвращает 1, если это правда, и 0, если нет.

  **Форма вызова [`QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14223):**

  ```lm2
  document\binary\qcbor\QCBOREncode_IsBufferNULL(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4350) · [Адаптер LMX: document.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14215)

  Источник: [qcbor_encode.h:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2066) · [Адаптер LMX: document.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14215) · [qcbor_encode.h:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2077) · [Адаптер LMX: document.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14215)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c6a797e5dae0ace3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2077 (qcbor: QCBOREncode_IsBufferNULL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2077) · [Адаптер LMX: document.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14215)

- [`document\binary\QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L12317)

  Получите подстроку закодированного CBOR для криптографического хеша.

  **Результат:** pointer и длина подстроки.

  **Форма вызова [`QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L12317):**

  ```lm2
  document\binary\qcbor\QCBOREncode_SubString(input_pCtx input_uStart)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  uStart получается путем вызова QCBOREncode_Tell() перед кодированием первого элемента подстроки. Затем закодируйте некоторые элементы данных. Тогда позвони сюда. Возвращенная подстрока содержит закодированные элементы данных.

  Подстрока может иметь глубоко вложенные array и карты, при условии, что все открытые после вызова QCBOREncode_Tell() закрываются до этого вызова.

  Это вернет `NULLUsefulBufC`, если кодер находится в состоянии ошибки или если `uStart` находится за пределами закодированных на данный момент элементов данных.

  Если `uStart` равен 0, будут возвращены все закодированные на данный момент CBOR.
  В отличие от QCBOREncode_Finish(), это произойдет, даже если некоторые array и карты не закрыты.

  См. важное предупреждение об использовании в QCBOREncode_Tell().

  Открытая function для получения подстроки уже закодированной. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1102)

  Источник: [qcbor_encode.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1098) · [qcbor_encode.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2148) · [Адаптер LMX: document.lm2:12308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12308)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5b5ac1f25193aeb2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2175 (qcbor: QCBOREncode_SubString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2175) · [Адаптер LMX: document.lm2:12308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12308)

- [`document\binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L14007)

  Добавить byte к `UsefulOutBuf`

  **Форма вызова [`UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L14007):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendByte(input_pUOutBuf input_byte)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2199) · [Адаптер LMX: document.lm2:13999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13999)

  Источник: [UsefulBuf.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1161) · [Адаптер LMX: document.lm2:13999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13999) · [UsefulBuf.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1170) · [Адаптер LMX: document.lm2:13999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13999)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3547bba9b6f8d936).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1170 (qcbor: UsefulOutBuf_AppendByte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1170) · [Адаптер LMX: document.lm2:13999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13999)

- [`document\binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L13757)

  Добавьте string, завершающуюся NULL, к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L13757):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendString(input_pUOutBuf input_szString)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2188) · [Адаптер LMX: document.lm2:13750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13750)

  Источник: [UsefulBuf.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1151) · [Адаптер LMX: document.lm2:13750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13750) · [UsefulBuf.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1157) · [Адаптер LMX: document.lm2:13750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13750)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_135389ac075ec40d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1157 (qcbor: UsefulOutBuf_AppendString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1157) · [Адаптер LMX: document.lm2:13750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13750)

- [`document\binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L14022)

  Вставьте byte в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L14022):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertByte(input_pUOutBuf input_byte input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2019) · [Адаптер LMX: document.lm2:14012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14012)

  Источник: [UsefulBuf.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1021) · [Адаптер LMX: document.lm2:14012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14012) · [UsefulBuf.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1031) · [Адаптер LMX: document.lm2:14012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14012)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f169a66743292d86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1031 (qcbor: UsefulOutBuf_InsertByte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1031) · [Адаптер LMX: document.lm2:14012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14012)

- [`document\binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L13771)

  Вставьте string, завершающуюся NULL, в UsefulOutBuf.

  **Форма вызова [`UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L13771):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertString(input_pUOutBuf input_szString input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2007) · [Адаптер LMX: document.lm2:13762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13762)

  Источник: [UsefulBuf.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1009) · [Адаптер LMX: document.lm2:13762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13762) · [UsefulBuf.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1016) · [Адаптер LMX: document.lm2:13762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13762)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2aaf62a764bd359c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1016 (qcbor: UsefulOutBuf_InsertString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1016) · [Адаптер LMX: document.lm2:13762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13762)

- [`document\binary\base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L623)

  Закодируйте string EBCDIC, используя кодировку base64.

  **Результат:** длина закодированной string

  **Форма вызова [`apr_base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L623):**

  ```lm2
  document\binary\apr_util\base64_encode_binary(input_coded_dst input_plain_src input_len_plain_src)
  ```

  **Реализация C:** [apr_base64.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-257)

  Источник: [apr_base64.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-612) · [apr_base64.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-612)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fbd6edc84e2fb2f8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L482)

  Преобразуйте base16 (шестнадцатеричный) в двоичные данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base16 или APR_BADCH, если присутствует символ, отличный от base16, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L482):**

  ```lm2
  document\binary\apr\decode_base16_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1451)

  Источник: [apr_encode.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-585) · [Адаптер LMX: document.lm2:458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-458) · [apr_encode.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-458)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4c9205777c369a1b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L502)

  Преобразуйте base32 или base32hex с заполнением или без него в двоичные данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base32 или APR_BADCH, если присутствует символ, отличный от base32, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L502):**

  ```lm2
  document\binary\apr\decode_base32_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1031)

  Источник: [apr_encode.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-421) · [Адаптер LMX: document.lm2:458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-458) · [apr_encode.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-442) · [Адаптер LMX: document.lm2:458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-458)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_caef99ffcca2ed3c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L522)

  Преобразуйте base64 или base64url с заполнением или без него в двоичные данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base64 или APR_BADCH, если присутствует символ, отличный от base64, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L522):**

  ```lm2
  document\binary\apr\decode_base64_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-488)

  Источник: [apr_encode.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-458) · [apr_encode.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-458)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_83e08e9cb4cb5d5d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L420)

  Преобразуйте двоичные данные в base16 (шестнадцатеричный).

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L420):**

  ```lm2
  document\binary\apr\encode_base16_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1269)

  Источник: [apr_encode.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-504) · [Адаптер LMX: document.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-400) · [apr_encode.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_707f4b5ed133e322).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L436)

  Преобразование двоичных данных в base32.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L436):**

  ```lm2
  document\binary\apr\encode_base32_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-741)

  Источник: [apr_encode.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-340) · [Адаптер LMX: document.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-400) · [apr_encode.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-357) · [Адаптер LMX: document.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_05475446fd031b31).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L453)

  Преобразуйте двоичные данные в base64.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L453):**

  ```lm2
  document\binary\apr\encode_base64_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-280)

  Источник: [apr_encode.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-400) · [apr_encode.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-400)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4bddd0d97753e159).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L200)

  Преобразуйте base16 (шестнадцатеричный) в двоичные данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base16_binary).

  **Форма вызова [`apr_pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L200):**

  ```lm2
  document\binary\apr\pdecode_base16_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1553)

  Источник: [apr_encode.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-627) · [Адаптер LMX: document.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-182) · [apr_encode.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-641) · [Адаптер LMX: document.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cca1eb2b12f2f6c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L214)

  Преобразуйте base32 или base32hex с заполнением или без него в двоичные данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base32_binary).

  **Форма вызова [`apr_pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L214):**

  ```lm2
  document\binary\apr\pdecode_base32_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1187)

  Источник: [apr_encode.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-182) · [apr_encode.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4c71e00d05c83701).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L228)

  Преобразуйте base64 или base64url с заполнением или без него в двоичные данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base64_binary).

  **Форма вызова [`apr_pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L228):**

  ```lm2
  document\binary\apr\pdecode_base64_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-604)

  Источник: [apr_encode.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-182) · [apr_encode.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ce384f583f23f9e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L250)

  Преобразуйте двоичные данные в формат base16 (шестнадцатеричный) и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base16_binary).

  **Форма вызова [`apr_pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L250):**

  ```lm2
  document\binary\apr\pencode_base16_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1347)

  Источник: [apr_encode.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-233) · [apr_encode.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-557) · [Адаптер LMX: document.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5e8dd1c9282f3be7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L263)

  Преобразуйте двоичные данные в base32 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base32_binary).

  **Форма вызова [`apr_pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L263):**

  ```lm2
  document\binary\apr\pencode_base32_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-874)

  Источник: [apr_encode.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-233) · [apr_encode.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_df90b5125e8ec03f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L277)

  Преобразуйте двоичные данные в base64 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base64_binary).

  **Форма вызова [`apr_pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L277):**

  ```lm2
  document\binary\apr\pencode_base64_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-371)

  Источник: [apr_encode.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-233) · [apr_encode.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8403892f34d54a45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15725)

  Добавляет string byte `string` длиной `length` к stream CBOR, предоставленному `encoder.` CBOR . string byte представляют собой произвольные необработанные данные.

  **Форма вызова [`cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15725):**

  ```lm2
  document\binary\tinycbor\cbor_encode_byte_string(input_encoder input_string input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: cbor_encode_text_stringz, cbor_encode_text_string

  </details>

  **Реализация C:** [cborencoder.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-463)

  Источник: [cborencoder.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-457) · [cbor.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:15714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15714)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_9897ab74852ae1c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:251 (tinycbor: cbor_encode_byte_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:15714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15714)

- [`document\binary\cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L16349)

  **Форма вызова [`cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L16349):**

  ```lm2
  document\binary\tinycbor\cbor_encode_null(input_encoder)
  ```

  **Реализация в заголовке:** [cbor.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:16344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16344)

  Источник: [cbor.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:16344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16344)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0c319438c6713f6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:257 (tinycbor: cbor_encode_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:16344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16344)

- [`document\binary\cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L15904)

  Добавляет значение CBOR Simple Type `value` к stream CBOR, предоставленному кодировщиком.

  **Форма вызова [`cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L15904):**

  ```lm2
  document\binary\tinycbor\cbor_encode_simple_value(input_encoder input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function может вернуть ошибку CborErrorIllegalSimpleType, если переменная `value` содержит число, которое не является допустимым простым type.

  </details>

  **Реализация C:** [cborencoder.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-388)

  Источник: [cborencoder.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-381) · [cbor.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:15896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15896)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f09bcc52bab29783).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:246 (tinycbor: cbor_encode_simple_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:15896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15896)

- [`document\binary\cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L15646)

  Добавляет тег CBOR `tag` к stream CBOR, предоставленному `encoder.`.

  **Форма вызова [`cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L15646):**

  ```lm2
  document\binary\tinycbor\cbor_encode_tag(input_encoder input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sa: CborTag

  </details>

  **Реализация C:** [cborencoder.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-432)

  Источник: [cborencoder.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-427) · [cbor.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:15638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15638)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_3c731a0a6687cfab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:247 (tinycbor: cbor_encode_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:15638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15638)

- [`document\binary\cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L15692)

  Добавляет текстовую string `string` длины `length` к stream CBOR, предоставленному `encoder.` CBOR , требуется, чтобы `string` был действительным UTF-8, , но TinyCBOR не выполняет проверку правильности.

  **Форма вызова [`cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L15692):**

  ```lm2
  document\binary\tinycbor\cbor_encode_text_string(input_encoder input_string input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sa: CborError cbor_encode_text_stringz, cbor_encode_byte_string

  </details>

  **Реализация C:** [cborencoder.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-475)

  Источник: [cborencoder.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-468) · [cbor.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:15681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15681)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0a4e4e1df444fd28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:248 (tinycbor: cbor_encode_text_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:15681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15681)

- [`document\binary\cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L15676)

  **Форма вызова [`cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L15676):**

  ```lm2
  document\binary\tinycbor\cbor_encode_text_stringz(input_encoder input_string)
  ```

  **Реализация в заголовке:** [cbor.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:15669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15669)

  Источник: [cbor.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:15669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15669)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2c514d2518f2afbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:249 (tinycbor: cbor_encode_text_stringz)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:15669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15669)

- [`document\binary\cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L16354)

  **Форма вызова [`cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L16354):**

  ```lm2
  document\binary\tinycbor\cbor_encode_undefined(input_encoder)
  ```

  **Реализация в заголовке:** [cbor.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:16344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16344)

  Источник: [cbor.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:16344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16344)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_e7f2f7406fd20a8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:259 (tinycbor: cbor_encode_undefined)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:16344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16344)

- [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L16412)

  **Форма вызова [`cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L16412):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(input_encoder)
  ```

  <a id="worked-capi_a902960495df5f9d"></a>
  **Пример на LMX · `cbor_encoder_get_extra_bytes_needed`**

  Сравним результат `cbor_encoder_get_extra_bytes_needed` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\binary\tinycbor\cbor_encoder_get_extra_bytes_needed(encoder)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [cbor.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:16407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16407)

  Источник: [cbor.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:16407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16407)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_a902960495df5f9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:285 (tinycbor: cbor_encoder_get_extra_bytes_needed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:16407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16407)

- [`document\binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16402)

  **Форма вызова [`cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16402):**

  ```lm2
  document\binary\tinycbor\cbor_value_finish_string_iteration(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:16392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16392)

  Источник: [cbor.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:16392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16392)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_fe4672b56ff872cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:541 (tinycbor: cbor_value_finish_string_iteration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:16392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16392)

- [`document\binary\cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L823)

  Записывает двоичные данные на серверную часть

  **Форма вызова [`cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L823):**

  ```lm2
  document\binary\cmp\cmp_write_bin(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1249)

  Источник: [cmp.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-811) · [cmp.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-811)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_f7319ee4b9eb8076).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:212 (cmp: cmp_write_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-811)

- [`document\binary\cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L806)

  **Форма вызова [`cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L806):**

  ```lm2
  document\binary\cmp\cmp_write_bin16(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1199)

  Источник: [cmp.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-434) · [Адаптер LMX: document.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-795)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cd257871b9acd186).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:434 (cmp: cmp_write_bin16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-434) · [Адаптер LMX: document.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-795)

- [`document\binary\cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L1929)

  **Форма вызова [`cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L1929):**

  ```lm2
  document\binary\cmp\cmp_write_bin16_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1186)

  Источник: [cmp.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1913)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d69dafc0201525dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:433 (cmp: cmp_write_bin16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1913)

- [`document\binary\cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L832)

  **Форма вызова [`cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L832):**

  ```lm2
  document\binary\cmp\cmp_write_bin32(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1226)

  Источник: [cmp.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-811)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cab43d4d75b94f6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:436 (cmp: cmp_write_bin32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-811)

- [`document\binary\cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L1985)

  **Форма вызова [`cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L1985):**

  ```lm2
  document\binary\cmp\cmp_write_bin32_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1213)

  Источник: [cmp.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-435) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_529e6dbe75ce9b71).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:435 (cmp: cmp_write_bin32_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-435) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

- [`document\binary\cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L848)

  **Форма вызова [`cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L848):**

  ```lm2
  document\binary\cmp\cmp_write_bin8(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1172)

  Источник: [cmp.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-837)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ddb1239a2dd62fc1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:432 (cmp: cmp_write_bin8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-837)

- [`document\binary\cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L2119)

  **Форма вызова [`cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L2119):**

  ```lm2
  document\binary\cmp\cmp_write_bin8_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1161)

  Источник: [cmp.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2110)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c450b79a4cd29f78).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:431 (cmp: cmp_write_bin8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2110)

- [`document\binary\cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L1995)

  Записывает маркер двоичных данных на серверную часть. Это полезно, если вы записываете данные порциями, а не по одному.

  **Форма вызова [`cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L1995):**

  ```lm2
  document\binary\cmp\cmp_write_bin_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1240)

  Источник: [cmp.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961) · [cmp.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_47d19190a37e840b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:218 (cmp: cmp_write_bin_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1961)

- [`document\binary\cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L1128)

  Записывает расширенный type в бэкэнд

  **Форма вызова [`cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L1128):**

  ```lm2
  document\binary\cmp\cmp_write_ext(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1558)

  Источник: [cmp.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-226) · [Адаптер LMX: document.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1114) · [cmp.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1114)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3831e1bf4c984107).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:227 (cmp: cmp_write_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1114)

- [`document\binary\cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L1082)

  **Форма вызова [`cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L1082):**

  ```lm2
  document\binary\cmp\cmp_write_ext16(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1499)

  Источник: [cmp.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1069)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_7e9e698e49a5f143).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:461 (cmp: cmp_write_ext16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1069)

- [`document\binary\cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1064)

  **Форма вызова [`cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1064):**

  ```lm2
  document\binary\cmp\cmp_write_ext16_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1481)

  Источник: [cmp.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-460) · [Адаптер LMX: document.lm2:1053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1053)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c06d5d9cbbb366bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:460 (cmp: cmp_write_ext16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-460) · [Адаптер LMX: document.lm2:1053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1053)

- [`document\binary\cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L1138)

  **Форма вызова [`cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L1138):**

  ```lm2
  document\binary\cmp\cmp_write_ext32(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1528)

  Источник: [cmp.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1114)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_616527daebee7c3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:464 (cmp: cmp_write_ext32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:1114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1114)

- [`document\binary\cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1098)

  **Форма вызова [`cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1098):**

  ```lm2
  document\binary\cmp\cmp_write_ext32_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1510)

  Источник: [cmp.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-463) · [Адаптер LMX: document.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1087)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b0ab43f7200f8dfb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:463 (cmp: cmp_write_ext32_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-463) · [Адаптер LMX: document.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1087)

- [`document\binary\cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L1172)

  **Форма вызова [`cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L1172):**

  ```lm2
  document\binary\cmp\cmp_write_ext8(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1470)

  Источник: [cmp.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1159)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_6bae142263d72eed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:458 (cmp: cmp_write_ext8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-458) · [Адаптер LMX: document.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1159)

- [`document\binary\cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1154)

  **Форма вызова [`cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1154):**

  ```lm2
  document\binary\cmp\cmp_write_ext8_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1454)

  Источник: [cmp.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-457) · [Адаптер LMX: document.lm2:1143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1143)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2e618ed425a6381b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:457 (cmp: cmp_write_ext8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-457) · [Адаптер LMX: document.lm2:1143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1143)

- [`document\binary\cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1109)

  Записывает маркер расширенного type в серверную часть. Это полезно, если вы хотите записывать данные type порциями, а не по одному.

  **Форма вызова [`cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1109):**

  ```lm2
  document\binary\cmp\cmp_write_ext_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1539)

  Источник: [cmp.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1087) · [cmp.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1087)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_abf4f14fe8d5eb9b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:234 (cmp: cmp_write_ext_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1087)

- [`document\binary\cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1016)

  **Форма вызова [`cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1016):**

  ```lm2
  document\binary\cmp\cmp_write_fixext1(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1355)

  Источник: [cmp.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-447) · [Адаптер LMX: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1006)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8a2bfaef832b60d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:447 (cmp: cmp_write_fixext1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-447) · [Адаптер LMX: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1006)

- [`document\binary\cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1024)

  **Форма вызова [`cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1024):**

  ```lm2
  document\binary\cmp\cmp_write_fixext16(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1443)

  Источник: [cmp.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1006)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b1b62887f7b19663).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:455 (cmp: cmp_write_fixext16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:1006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1006)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx`, `writer` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `Bytes` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `len`, `slen`, `length`, `uMinLen`, `size`, `uPos`, `uLen` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uMajorType`, `uTagRequirement`, `uTag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `nExponent`, `BigNumMantissa`, `bBigNumIsNegative` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |
| `parentEncoder`, `buffer`, `pBytes`, `Storage`, `pEncodedCBOR`, `uEncodedLen` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document\binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L11403)

  Добавьте несколько уже закодированных byte CBOR.

  **Форма вызова [`QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L11403):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddEncoded(input_pCtx input_Encoded)
  ```

  **Реализация C:** [qcbor_encode.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-635)

  Источник: [qcbor_encode.h:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1948) · [Адаптер LMX: document.lm2:11391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11391) · [qcbor_encode.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1967) · [Адаптер LMX: document.lm2:11391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11391)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_975fb575b95f18af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1967 (qcbor: QCBOREncode_AddEncoded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1967) · [Адаптер LMX: document.lm2:11391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11391)

- [`document\binary\QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L11425)

  Вместо этого используйте QCBOREncode_AddTRegex().

  **Форма вызова [`QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L11425):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddRegex(input_pCtx input_Regex)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3863) · [Адаптер LMX: document.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11418)

  Источник: [qcbor_encode.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2450) · [Адаптер LMX: document.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11418) · [qcbor_encode.h:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2452) · [Адаптер LMX: document.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11418)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2f82fea169b5d45a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2452 (qcbor: QCBOREncode_AddRegex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2452) · [Адаптер LMX: document.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11418)

- [`document\binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L13404)

  Добавьте регулярное выражение, совместимое с Perl.

  **Форма вызова [`QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L13404):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddTRegex(input_pCtx input_uTagRequirement input_Regex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3832) · [Адаптер LMX: document.lm2:13393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13393)

  Источник: [qcbor_encode.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1378) · [Адаптер LMX: document.lm2:13393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13393) · [qcbor_encode.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1393) · [Адаптер LMX: document.lm2:13393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13393)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aaa8ed91f7428828).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1393 (qcbor: QCBOREncode_AddTRegex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1393) · [Адаптер LMX: document.lm2:13393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13393)

- [`document\binary\QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L14265)

  Добавьте "undef" к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L14265):**

  ```lm2
  document\binary\qcbor\QCBOREncode_AddUndef(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4126) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  Источник: [qcbor_encode.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1582) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249) · [qcbor_encode.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1597) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8cb5ac618d0d2da8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:1597 (qcbor: QCBOREncode_AddUndef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1597) · [Адаптер LMX: document.lm2:14249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14249)

- [`document\binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L9147)

  Закодируйте заголовок элемента данных CBOR.

  **Результат:** pointer и длина закодированной головки или

  **Форма вызова [`QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L9147):**

  ```lm2
  document\binary\qcbor\QCBOREncode_EncodeHead(input_Buffer input_uMajorType input_uMinLen input_uNumber)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Размер QCBOR_HEAD_BUFFER_SIZE byte.
  NULLUsefulBufC, если output buffer слишком мал или `uMinLen` больше, чем 8.

  Вызывающие абоненты не должны вызывать это для обычной кодировки CBOR. Обратите внимание, что он даже не принимает argument `QCBOREncodeContext`.

  При этом кодируется основной type и часть argument элемента данных. argument представляет собой integer, которое обычно представляет собой либо значение, либо длину элемента данных.

  Это отображается в общедоступном интерфейсе, чтобы обеспечить хеширование некоторых datatype CBOR, в частности bstr, по частям, поэтому полный CBOR не нужно кодировать в непрерывном buffer.

  Например, если у вас есть двоичный объект 100,000 byte в buffer, который необходимо закодировать в формате bstr, а затем хэшировать. Вы можете выделить buffer 100,010 byte и закодировать его обычным способом. В качестве альтернативы вы можете закодировать заголовок в байтовом buffer 10 с помощью этой function, хешировать его, а затем хешировать byte 100,000 , используя тот же хэш-context.

  Открытая function для кодирования головы CBOR. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-269)

  Источник: [qcbor_encode.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-265) · [qcbor_encode.h:2178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2178) · [Адаптер LMX: document.lm2:9132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9132)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ef6f1f9a89cb86b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2215 (qcbor: QCBOREncode_EncodeHead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2215) · [Адаптер LMX: document.lm2:9132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9132)

- [`document\binary\QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13175)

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

  **Форма вызова [`QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13175):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Finish(input_pCtx input_pEncodedCBOR)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_ARRAY_NESTING_TOO_DEEP можно обойти, закодировав CBOR в две (или более) фазы и добавив CBOR из первой фазы во вторую с помощью `QCBOREncode_AddEncoded`().

  Если возвращается ошибка, возможно, в buffer частично закодирован неправильный CBOR, и его не следует использовать. Кроме того, длина может быть неправильной, и ее не следует использовать.

  Обратите внимание, что ошибка могла возникнуть в одном из многих вызовов QCBOREncode_AddXxx() задолго до вызова QCBOREncode_Finish(). Такая обработка ошибок уменьшает размер реализации CBOR, но усложняет отладку.

  Это может быть вызвано несколько раз. Он всегда будет возвращать то же самое. Его также можно чередовать с вызовами QCBOREncode_FinishGetSize(). См. QCBOREncode_SubString(), чтобы узнать, как получить закодированный на данный момент CBOR.

  QCBOREncode_GetErrorState() . Можно вызвать для получения текущего состояния ошибки, чтобы прервать кодирование на раннем этапе в качестве оптимизации, но его вызов никогда не требуется.

  Открытая function для завершения и получения закодированного результата. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1060)

  Источник: [qcbor_encode.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1056) · [qcbor_encode.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1976) · [Адаптер LMX: document.lm2:13152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13152)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e6647c020fd84248).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2047 (qcbor: QCBOREncode_Finish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2047) · [Адаптер LMX: document.lm2:13152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13152)

- [`document\binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L13200)

  Получите закодированный CBOR и статус ошибки.

  **Результат:** Те же ошибки, что и у QCBOREncode_Finish().

  Эта function аналогична QCBOREncode_Finish(), но возвращает только размер закодированного вывода.

  **Форма вызова [`QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L13200):**

  ```lm2
  document\binary\qcbor\QCBOREncode_FinishGetSize(input_pCtx input_uEncodedLen)
  ```

  <a id="worked-capi_a540d99b5d4e2cfc"></a>
  **Пример на LMX · `QCBOREncode_FinishGetSize`**

  Соберём входные данные для `QCBOREncode_FinishGetSize` в одном описании метода.

  ```lm2
  ReadQCBOREncodeFinishGetSize:
      @document\binary\qcbor\QCBOREncodeContext: pCtx
      @size_t: uEncodedLen
      return: document\binary\qcbor\QCBORError
      run:
          return: document\binary\qcbor\QCBOREncode_FinishGetSize(pCtx uEncodedLen)
  ```

  При вызове `run` получим значение типа `QCBORError`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function для получения размера закодированного результата. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1084)

  Источник: [qcbor_encode.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1080) · [qcbor_encode.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2050) · [Адаптер LMX: document.lm2:13190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13190)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a540d99b5d4e2cfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2063 (qcbor: QCBOREncode_FinishGetSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2063) · [Адаптер LMX: document.lm2:13190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13190)

- [`document\binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L14199)

  Получите состояние ошибки кодирования.

  **Результат:** Один из `QCBORError`. См. return value из QCBOREncode_Finish().

  Обычно ошибки кодирования необходимо обрабатывать только в конце кодирования, когда вызывается QCBOREncode_Finish(). Это можно вызвать, чтобы получить результат ошибки до завершения, если возникнет необходимость остановить кодирование перед вызовом QCBOREncode_Finish().

  **Форма вызова [`QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L14199):**

  ```lm2
  document\binary\qcbor\QCBOREncode_GetErrorState(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4364) · [Адаптер LMX: document.lm2:14190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14190)

  Источник: [qcbor_encode.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2095) · [Адаптер LMX: document.lm2:14190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14190) · [qcbor_encode.h:2109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2109) · [Адаптер LMX: document.lm2:14190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14190)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_70693b5c57065d9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2109 (qcbor: QCBOREncode_GetErrorState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2109) · [Адаптер LMX: document.lm2:14190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14190)

- [`document\binary\QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L11315)

  Инициализируйте кодировщик.

  **Форма вызова [`QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L11315):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Init(input_pCtx input_Storage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UINT32_MAX (4 ГБ) даже на 64-битных CPUs, поскольку внутренние offset, используемые для отслеживания начала array/карты, представляют собой bit 32 для уменьшения размера context кодирования.

  `QCBOREncodeContext` можно использовать повторно снова и снова, если перед каждым использованием вызывается QCBOREncode_Init().

  Открытая function для инициализации. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-257)

  Источник: [qcbor_encode.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-253) · [qcbor_encode.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-430) · [Адаптер LMX: document.lm2:11290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11290)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_408f897c03725f99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:486 (qcbor: QCBOREncode_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-486) · [Адаптер LMX: document.lm2:11290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11290)

- [`document\binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L13313)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L13313):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddBuffer(input_pCtx input_uMajorType input_Bytes)
  ```

  **Реализация C:** [qcbor_encode.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-622)

  Источник: [qcbor_encode.h:2562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2562) · [Адаптер LMX: document.lm2:13304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13304) · [qcbor_encode.h:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2564) · [Адаптер LMX: document.lm2:13304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13304)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_af3d981c95ba879b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2564 (qcbor: QCBOREncode_Private_AddBuffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2564) · [Адаптер LMX: document.lm2:13304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13304)

- [`document\binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L13266)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L13266):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddExpMantissa(input_pCtx input_uTag input_BigNumMantissa input_bBigNumIsNegative input_nMantissa input_nExponent)
  ```

  **Реализация C:** [qcbor_encode.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-710)

  Источник: [qcbor_encode.h:2603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2603) · [Адаптер LMX: document.lm2:13251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13251) · [qcbor_encode.h:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2605) · [Адаптер LMX: document.lm2:13251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13251)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c5414ce7ed5ad81c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2605 (qcbor: QCBOREncode_Private_AddExpMantissa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2605) · [Адаптер LMX: document.lm2:13251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13251)

- [`document\binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L12351)

  Полуприватный method для добавления простых элементов и чисел с плавающей запятой.

  **Форма вызова [`QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L12351):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AddType7(input_pMe input_uMinLen input_uArgument)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2629) · [Адаптер LMX: document.lm2:12339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12339)

  Источник: [qcbor_encode.h:2613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2613) · [Адаптер LMX: document.lm2:12339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12339) · [qcbor_encode.h:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2629) · [Адаптер LMX: document.lm2:12339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12339)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1f0027d9b27dfd0a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2629 (qcbor: QCBOREncode_Private_AddType7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2629) · [Адаптер LMX: document.lm2:12339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12339)

- [`document\binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L12368)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L12368):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Private_AppendCBORHead(input_pMe input_uMajorType input_uArgument input_uMinLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте заголовок CBOR, основной type и argument.

  </details>

  **Реализация C:** [qcbor_encode.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-548)

  Источник: [qcbor_encode.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-535) · [qcbor_encode.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2555) · [Адаптер LMX: document.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12356)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ba0daeeb620d8333).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2556 (qcbor: QCBOREncode_Private_AppendCBORHead)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2556) · [Адаптер LMX: document.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12356)

- [`document\binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14211)

  Получите buffer хранения, переданный в QCBOREncode_Init().

  **Результат:** buffer хранения вывода передается в QCBOREncode_Init().

  Это не дает никакой информации о том, сколько было закодировано или о состоянии ошибки. Он просто возвращает точный `UsefulOutBuf`, указанный в QCBOREncode_Init().

  **Форма вызова [`QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14211):**

  ```lm2
  document\binary\qcbor\QCBOREncode_RetrieveOutputStorage(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4357) · [Адаптер LMX: document.lm2:14203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14203)

  Источник: [qcbor_encode.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2080) · [Адаптер LMX: document.lm2:14203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14203) · [qcbor_encode.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2092) · [Адаптер LMX: document.lm2:14203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14203)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0c14e08a600a8956).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2092 (qcbor: QCBOREncode_RetrieveOutputStorage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2092) · [Адаптер LMX: document.lm2:14203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14203)

- [`document\binary\QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14245)

  Возвращает текущий конец закодированных данных.

  **Результат:** Байтовое offset конца закодированных данных.

  Целью этого является обеспечение возможности криптографического хеширования части уже закодированных данных CBOR. Тогда, возможно, к закодированному выводу добавляется подпись поверх хешированного CBOR. В этом нет ничего особенного для хеширования или подписи, поэтому это можно использовать и для других целей.

  Вызовите это, чтобы получить offset начала закодированных элементов CBOR, подлежащих хэшированию, затем вызов QCBOREncode_SubString().
  QCBOREncode_Tell()  также может быть вызван дважды, сначала для получения
  offset начала и второе для offset конца. Эти offset могут быть применены к выходному buffer хранения.

  Это вернет успешно, даже если кодер находится в состоянии ошибки.

  предупреждение: все array и карты определенной длины, открытые до первого вызова QCBOREncode_Tell(), не должны закрываться до тех пор, пока подстрока не будет получена и обработана. Аналогично, каждый array или карта определенной длины, открытый после первого вызова QCBOREncode_Tell(), должен быть закрыт до того, как будет получена подстрока.
  и обработано.  То же самое относится и к открытым байтовым string. Эти ошибки не обнаруживаются. Это происходит потому, что QCBOR возвращается и вставляет длины array и карт определенной длины, когда они закрыты. Эта вставка сделает offset неправильными.

  **Форма вызова [`QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14245):**

  ```lm2
  document\binary\qcbor\QCBOREncode_Tell(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4385) · [Адаптер LMX: document.lm2:14227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14227)

  Источник: [qcbor_encode.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2112) · [Адаптер LMX: document.lm2:14227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14227) · [qcbor_encode.h:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2145) · [Адаптер LMX: document.lm2:14227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14227)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2df2ef5f2c86a43a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_encode.h:2145 (qcbor: QCBOREncode_Tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2145) · [Адаптер LMX: document.lm2:14227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14227)

- [`document\binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L13802)

  Добавьте byte в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L13802):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendData(input_pUOutBuf input_pBytes input_uLen)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2179) · [Адаптер LMX: document.lm2:13792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13792)

  Источник: [UsefulBuf.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1136) · [Адаптер LMX: document.lm2:13792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13792) · [UsefulBuf.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1146) · [Адаптер LMX: document.lm2:13792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13792)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_628d1844a1850c99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1146 (qcbor: UsefulOutBuf_AppendData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1146) · [Адаптер LMX: document.lm2:13792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13792)

- [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13731)

  Добавьте `UsefulBuf` в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13731):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AppendUsefulBuf(input_pUOutBuf input_NewData)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2171) · [Адаптер LMX: document.lm2:13723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13723)

  Источник: [UsefulBuf.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1123) · [Адаптер LMX: document.lm2:13723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13723) · [UsefulBuf.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1132) · [Адаптер LMX: document.lm2:13723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13723)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_878181554c338cce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1132 (qcbor: UsefulOutBuf_AppendUsefulBuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1132) · [Адаптер LMX: document.lm2:13723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13723)

- [`document\binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L14541)

  Возвращает, были ли добавлены какие-либо данные в `UsefulOutBuf`.

  **Результат:** 1, если выходное положение находится в начале, 0, если нет.

  **Форма вызова [`UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L14541):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_AtStart(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1991) · [Адаптер LMX: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14534)

  Источник: [UsefulBuf.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-942) · [Адаптер LMX: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14534) · [UsefulBuf.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-949) · [Адаптер LMX: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14534)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9044b9d41ffac7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:949 (qcbor: UsefulOutBuf_AtStart)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-949) · [Адаптер LMX: document.lm2:14534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14534)

- [`document\binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L13818)

  Вставьте buffer данных в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L13818):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertData(input_pUOutBuf input_pBytes input_uLen input_uPos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UsefulBufC.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1997) · [Адаптер LMX: document.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13807)

  Источник: [UsefulBuf.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-991) · [Адаптер LMX: document.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13807) · [UsefulBuf.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1003) · [Адаптер LMX: document.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13807)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aac6a6d14cfea7cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1003 (qcbor: UsefulOutBuf_InsertData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1003) · [Адаптер LMX: document.lm2:13807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13807)

- [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13745)

  Вставляет byte в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13745):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_InsertUsefulBuf(input_pUOutBuf input_NewData input_uPos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NewData — это pointer и длина byte, добавляемых в output buffer. В output buffer должно быть место для всех `NewData`, иначе произойдет ошибка.

  Точка вставки должна находиться между 0 и текущими действительными данными. В противном случае произойдет ошибка. Добавление данных в output buffer достигается путем вставки в конец допустимых данных. Это можно получить, вызвав UsefulOutBuf_GetEndPosition().

  При выполнении вставки byte между точкой вставки
  и конец данных, ранее добавленных в output buffer, сдвигаются вправо, чтобы освободить место для новых данных.

  Перекрывающиеся buffer OK. `NewData`  могут указывать на данные в output buffer.

  NewData.len может быть 0, и в этом случае ничего не будет вставлено.

  В случае возникновения ошибки состояние ошибки устанавливается в @ref UsefulOutBuf. Никакая ошибка не возвращается.  Все последующие попытки добавить данные ничего не дадут.

  Предполагаемое использование заключается в том, что все добавления выполняются без проверки на наличие ошибок. Ошибка будет учтена, когда UsefulOutBuf_OutUBuf() вернет `NullUsefulBufC.`
  UsefulOutBuf_GetError() , также можно вызвать для проверки наличия ошибки.

  Открытая function — см. UsefulBuf.h.

  Ядро UsefulOutBuf — помещает в buffer несколько byte, не списывая его конец.

  Рецензенты кода: эта FUNCTION выполняет POINTER MATH

  Эта function вставляет исходный buffer NewData в целевой buffer me->UB.ptr.

  Пункт назначения представлен как:
  me->UB.ptr -- начало buffer
  me->UB.len -- размер buffer UB.ptr me->data_len -- длина значений данных в UB

  Источник - данные:
  NewData.ptr — начало исходного buffer NewData.len — длина исходного buffer

  Точка вставки:
  uInsertionPos.

  Шаги:

  0. Проверка на наличие повреждений в UsefulOutBuf

  1. Выясните, подойдут ли новые данные или нет.

  2. Находится ли позиция вставки в диапазоне допустимых данных?

  3. Если точка вставки не в конце, переместите данные справа от
  точка вставки справа

  4. Поместите новые данные в позицию вставки.

  </details>

  **Реализация C:** [UsefulBuf.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-224)

  Источник: [UsefulBuf.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-187) · [UsefulBuf.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-952) · [Адаптер LMX: document.lm2:13736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13736)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a6ae11544afc013f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:986 (qcbor: UsefulOutBuf_InsertUsefulBuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-986) · [Адаптер LMX: document.lm2:13736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13736)

- [`document\binary\base64_encode`](../../docs/core_catalog/bindings/document.lm2#L607)

  Закодируйте текстовую string, используя кодировку base64.

  **Результат:** длина закодированной string

  **Форма вызова [`apr_base64_encode`](../../docs/core_catalog/bindings/document.lm2#L607):**

  ```lm2
  document\binary\apr_util\base64_encode(input_coded_dst input_plain_src input_len_plain_src)
  ```

  **Реализация C:** [apr_base64.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-216)

  Источник: [apr_base64.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-62) · [Адаптер LMX: document.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-596) · [apr_base64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-596)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_becddb92e2c387dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L577)

  Учитывая длину незакодированной string, получите длину закодированной string.

  **Результат:** длина string после ее кодирования, включая завершающий \0

  **Форма вызова [`apr_base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L577):**

  ```lm2
  document\binary\apr_util\base64_encode_len(input_len)
  ```

  **Реализация C:** [apr_base64.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-209)

  Источник: [apr_base64.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-570) · [apr_base64.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-570)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4995926417c4fdcd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\decode_base16`](../../docs/core_catalog/bindings/document.lm2#L305)

  Преобразование base16 (шестнадцатеричного) в текстовые данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base16 или APR_BADCH, если присутствует символ, отличный от base16, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base16`](../../docs/core_catalog/bindings/document.lm2#L305):**

  ```lm2
  document\binary\apr\decode_base16(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1373)

  Источник: [apr_encode.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-561) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282) · [apr_encode.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-582) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3165a34b7313dd81).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base32`](../../docs/core_catalog/bindings/document.lm2#L324)

  Преобразование base32 или base32hex с заполнением или без него в текстовые данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base32 или APR_BADCH, если присутствует символ, отличный от base32, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base32`](../../docs/core_catalog/bindings/document.lm2#L324):**

  ```lm2
  document\binary\apr\decode_base32(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-899)

  Источник: [apr_encode.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282) · [apr_encode.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b5c1ce9bec8bffb5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\decode_base64`](../../docs/core_catalog/bindings/document.lm2#L343)

  Преобразуйте base64 или base64url с заполнением или без него в текстовые данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base64 или APR_BADCH, если присутствует символ, отличный от base64, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base64`](../../docs/core_catalog/bindings/document.lm2#L343):**

  ```lm2
  document\binary\apr\decode_base64(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-396)

  Источник: [apr_encode.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-228) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282) · [apr_encode.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_688b34c38afc3349).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base16`](../../docs/core_catalog/bindings/document.lm2#L360)

  Преобразование текстовых данных в формат base16 (шестнадцатеричный).

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base16`](../../docs/core_catalog/bindings/document.lm2#L360):**

  ```lm2
  document\binary\apr\encode_base16(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1213)

  Источник: [apr_encode.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282) · [apr_encode.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-501) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9db2edfa2a75cd61).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base32`](../../docs/core_catalog/bindings/document.lm2#L377)

  Преобразование текстовых данных в base32.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base32`](../../docs/core_catalog/bindings/document.lm2#L377):**

  ```lm2
  document\binary\apr\encode_base32(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-630)

  Источник: [apr_encode.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282) · [apr_encode.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d72d6aac7a7af5e2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\encode_base64`](../../docs/core_catalog/bindings/document.lm2#L395)

  Преобразование текстовых данных в base64.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base64`](../../docs/core_catalog/bindings/document.lm2#L395):**

  ```lm2
  document\binary\apr\encode_base64(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-211)

  Источник: [apr_encode.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282) · [apr_encode.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c6abc19fc9e0d94b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L107)

  Преобразуйте base16 (шестнадцатеричный) и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base16).

  **Форма вызова [`apr_pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L107):**

  ```lm2
  document\binary\apr\pdecode_base16(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1528)

  Источник: [apr_encode.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-609) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89) · [apr_encode.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_226196d816cff592).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L121)

  Преобразуйте base32 или base32hex с заполнением или без него в текстовые данные и возвращайте результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base32).

  **Форма вызова [`apr_pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L121):**

  ```lm2
  document\binary\apr\pdecode_base32(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1162)

  Источник: [apr_encode.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-445) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89) · [apr_encode.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-460) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_297ece0fd111b1f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L135)

  Преобразуйте base64 или base64url с заполнением или без него в текстовые данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base64_binary).

  **Форма вызова [`apr_pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L135):**

  ```lm2
  document\binary\apr\pdecode_base64(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-579)

  Источник: [apr_encode.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89) · [apr_encode.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d51f3374bdae55f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L149)

  Преобразуйте текстовые данные в формат base16 (шестнадцатеричный) и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base16).

  **Форма вызова [`apr_pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L149):**

  ```lm2
  document\binary\apr\pencode_base16(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1322)

  Источник: [apr_encode.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89) · [apr_encode.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6faed1cb2468169b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L163)

  Преобразуйте текстовые данные в формат base32 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base32).

  **Форма вызова [`apr_pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L163):**

  ```lm2
  document\binary\apr\pencode_base32(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-849)

  Источник: [apr_encode.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89) · [apr_encode.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-375) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8425c9b9605718ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L178)

  Преобразуйте текстовые данные в формат base64 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base64).

  **Форма вызова [`apr_pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L178):**

  ```lm2
  document\binary\apr\pencode_base64(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-346)

  Источник: [apr_encode.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-191) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89) · [apr_encode.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_68b889904b38692e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`document\binary\cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L15710)

  Помещает данные длиной `length` из `raw` в buffer кодирования \a encoder. Эту function можно использовать, если вы сохранили данные в кодировке CBOR и хотите поместить их в текущий buffer кодирования. Помните, что вы несете ответственность за достоверность данных в `raw` и за то, чтобы достоверность результирующего stream после этой операции оставалась действительной.

  **Форма вызова [`cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L15710):**

  ```lm2
  document\binary\tinycbor\cbor_encode_raw(input_encoder input_raw input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sa: CborError cbor_encode_byte_string

  </details>

  **Реализация C:** [cborencoder.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-489)

  Источник: [cborencoder.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-480) · [cbor.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:15697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15697)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_19d3364e050caf23).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:253 (tinycbor: cbor_encode_raw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:15697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15697)

- [`document\binary\cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L15810)

  Создает array CBOR в stream CBOR, предоставленном `parentEncoder`, и инициализирует `arrayEncoder`, чтобы элементы можно было добавлять в array с помощью function CborEncoder. array необходимо завершить вызовом cbor_encoder_close_container() или cbor_encoder_close_container_checked() с теми же parameter `encoder` и `arrayEncoder`.

  **Форма вызова [`cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L15810):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_create_array(input_parentEncoder input_arrayEncoder input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество элементов, вставленных в array, должно быть ровно `length` элементов, иначе stream недействителен. Если при создании array количество элементов неизвестно, вместо длины можно передать константу `CborIndefiniteLength`, и будет создан array неопределенной длины.

  са: cbor_encoder_create_map

  </details>

  **Реализация C:** [cborencoder.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-537)

  Источник: [cborencoder.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-523) · [cbor.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:15798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15798)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b6416bcee224a875).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:270 (tinycbor: cbor_encoder_create_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:15798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15798)

  <a id="scenario-more_data_tinycbor_array"></a>
  **Пройти элементы массива TinyCBOR**

  Запишем два целых числа в массив заданной длины. Проверяемое закрытие контейнера обнаруживает несоответствие между обещанным и фактическим числом элементов.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_tinycbor.lm2"

  TinycborArray:
      return: int
      run:
          [32]uint8_t: bytes
          document\binary\tinycbor\CborEncoder: encoder array
          document\binary\tinycbor\CborParser: parser
          document\binary\tinycbor\CborValue: root item
          int: first second
          document\binary\cbor_encoder_init(@encoder, @bytes[0], 32, 0)
          Standard\assert(document\binary\cbor_encoder_create_array(@encoder, @array, 2) = TinyCborNative\CborNoError())
          Standard\assert(document\binary\cbor_encode_int(@array, 7) = TinyCborNative\CborNoError() && document\binary\cbor_encode_int(@array, -2) = TinyCborNative\CborNoError())
          Standard\assert(document\binary\cbor_encoder_close_container_checked(@encoder, @array) = TinyCborNative\CborNoError())
          size_t: length := document\binary\cbor_encoder_get_buffer_size(@encoder, @bytes[0])
          Standard\assert(length = 3 && bytes[0] = 0x82 && bytes[1] = 7 && bytes[2] = 0x21)
          Standard\assert(document\binary\cbor_parser_init(@bytes[0], length, 0, @parser, @root) = TinyCborNative\CborNoError())
          Standard\assert(document\binary\cbor_value_enter_container(@root, @item) = TinyCborNative\CborNoError())
          Standard\assert(document\binary\cbor_value_get_int(@item, @first) = TinyCborNative\CborNoError() && first = 7)
          Standard\assert(document\binary\cbor_value_advance(@item) = TinyCborNative\CborNoError())
          Standard\assert(document\binary\cbor_value_get_int(@item, @second) = TinyCborNative\CborNoError() && second = -2)
          Standard\assert(document\binary\cbor_value_advance(@item) = TinyCborNative\CborNoError() && document\binary\cbor_value_at_end(@item))
          Standard\assert(document\binary\cbor_value_leave_container(@root, @item) = TinyCborNative\CborNoError() && document\binary\cbor_value_at_end(@root))
          Standard\puts("TinyCBOR array: 7, -2; 3 bytes")
          return: 0
  ```

  Прочитаем 7 и -2 последовательным продвижением итератора и убедимся, что массив и весь вход закончились. Выход занимает те же три канонических байта 82 07 21.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tinycbor_array.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tinycbor_array.lm3&lang=ru&ref=main#line-1)

- [`document\binary\cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L15826)

  Создает карту CBOR в stream CBOR, предоставленном `parentEncoder`, и инициализирует `mapEncoder`, чтобы элементы можно было добавлять на карту с помощью function CborEncoder. Сопоставление должно быть завершено путем вызова cbor_encoder_close_container() или cbor_encoder_close_container_checked() с теми же parameter `encoder` и `mapEncoder`.

  **Форма вызова [`cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L15826):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_create_map(input_parentEncoder input_mapEncoder input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество пар элементов, вставленных в карту, должно быть ровно `length` элементов, иначе stream недействителен. Если при создании карты число неизвестно, вместо длины можно передать константу `CborIndefiniteLength`, и будет создана карта неопределенной длины.

  Ограничение реализации: TinyCBOR не может кодировать в stream более SIZE_MAX/2
   пар ключ-значение. Если длина `length` больше этого значения (и не равна `CborIndefiniteLength`), эта function возвращает ошибку CborErrorDataTooLarge.

  са: cbor_encoder_create_array

  </details>

  **Реализация C:** [cborencoder.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-561)

  Источник: [cborencoder.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-542) · [cbor.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:15814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15814)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_51dca7d4afcb8b06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:271 (tinycbor: cbor_encoder_create_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:15814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15814)

- [`document\binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L15973)

  **Форма вызова [`cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L15973):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_get_buffer_size(input_encoder input_buffer)
  ```

  **Реализация в заголовке:** [cbor.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:15966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15966)

  Источник: [cbor.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:15966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15966)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b4614a8ac8da2f6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:280 (tinycbor: cbor_encoder_get_buffer_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:15966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15966)

- [`document\binary\cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L15864)

  Инициализирует structure CborEncoder `encoder`, указывая ее на buffer \a buffer размера `size.`. field `flags` в настоящее время не используется и должно быть равно нулю.

  **Форма вызова [`cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L15864):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_init(input_encoder input_buffer input_size input_flags)
  ```

  **Реализация C:** [cborencoder.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-195)

  Источник: [cborencoder.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-190) · [cbor.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:15852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15852)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_1cbc8a834cc08c9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:241 (tinycbor: cbor_encoder_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:15852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15852)

- [`document\binary\cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L15633)

  **Форма вызова [`cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L15633):**

  ```lm2
  document\binary\tinycbor\cbor_encoder_init_writer(input_encoder input_writer input_arg3)
  ```

  **Реализация C:** [cborencoder.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-203)

  Источник: [cbor.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:15624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15624) · [cborencoder.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-203)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0c0b86380a757226).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:242 (tinycbor: cbor_encoder_init_writer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:15624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15624)

- [`document\binary\cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L2399)

  Записывает false на серверную часть

  **Форма вызова [`cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L2399):**

  ```lm2
  document\binary\cmp\cmp_write_false(input_ctx)
  ```

  **Реализация C:** [cmp.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1002)

  Источник: [cmp.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2378) · [cmp.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2378)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a983a6e7bdc377da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:171 (cmp: cmp_write_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:2378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2378)

- [`document\binary\cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L2126)

  **Форма вызова [`cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L2126):**

  ```lm2
  document\binary\cmp\cmp_write_fixarray(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1258)

  Источник: [cmp.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-438) · [Адаптер LMX: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2110)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_5591b46df7cfe23f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:438 (cmp: cmp_write_fixarray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-438) · [Адаптер LMX: document.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2110)

<a id="example-capi_4995926417c4fdcd"></a>
#### Пример на LMX · `apr_base64_encode_len`

Для трёх байтов входа рассчитаем размер строки Base64 вместе с завершающим нулём.

```lm2
Base64Capacity:
    return: int
    run:
        int: sourceBytes := 3
        return: document\binary\apr_util\base64_encode_len(sourceBytes)
```

Три исходных байта превращаются в четыре символа. С учётом нуля для результата нужно выделить 5 байтов.

[`apr_base64_encode_len`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4995926417c4fdcd) · [Исходные данные](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2#L54) · [Проверка вызова](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2#L68)

**Практические примеры**

- [Собрать публичный URL из разобранных частей](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#scenario-more_systems_apu_uri_components)

<a id="example-capi_b4614a8ac8da2f6c"></a>
#### Пример на LMX · `cbor_encoder_get_buffer_size`

В восьмибайтовый буфер запишем через `cbor_encode_uint` целое число 24. Для измерения передадим тот же указатель на начало буфера.

```lm2
EncodedBytes:
    const: @document\binary\tinycbor\CborEncoder: encoder
    const: @uint8_t: buffer
    return: size_t
    run:
        return: document\binary\tinycbor\cbor_encoder_get_buffer_size(encoder buffer)
```

Длина равна 2. Первый байт CBOR указывает способ записи, второй содержит число 24.

[`cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b4614a8ac8da2f6c) · [Исходные данные](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2#L64) · [Проверка вызова](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2#L86)

**Практические примеры**

- [Пройти элементы массива TinyCBOR](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#scenario-more_data_tinycbor_array)
