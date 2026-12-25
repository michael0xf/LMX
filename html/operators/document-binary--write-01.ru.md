# Кодирование и запись — 1

Кодирование и запись — библиотеки Apache APR, Apache APR-util, CMP, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.binary`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L645) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L37) | Преобразование двоичных данных в Base64 и другие текстовые представления. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L547) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8507) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15286) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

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

- [`document.binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L11453)

  Вместо этого используйте QCBOREncode_AddTB64TextToMapSZ().

  **Форма вызова [`QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/bindings/document.lm2#L11453):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddB64TextToMap(input_pCtx input_szLabel input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3756) · [LMX adapter: document.lm2:11444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444)

  Источник: [qcbor_encode.h:2426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2426) · [LMX adapter: document.lm2:11444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444) · [qcbor_encode.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2428) · [LMX adapter: document.lm2:11444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7ba1112261d1cc6d).

  <a id="reading-method-capi_7ba1112261d1cc6d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12356)

  Вместо этого используйте QCBOREncode_AddTB64TextToMapN().

  **Форма вызова [`QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12356):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddB64TextToMapN(input_pCtx input_nLabel input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3764) · [LMX adapter: document.lm2:12347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347)

  Источник: [qcbor_encode.h:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2430) · [LMX adapter: document.lm2:12347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347) · [qcbor_encode.h:2432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2432) · [LMX adapter: document.lm2:12347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3b823661a0dadfe3).

  <a id="reading-method-capi_3b823661a0dadfe3"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11461)

  Вместо этого используйте QCBOREncode_AddTB64URLTextToMapSZ().

  **Форма вызова [`QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11461):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddB64URLTextToMap(input_pCtx input_szLabel input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3811) · [LMX adapter: document.lm2:11444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444)

  Источник: [qcbor_encode.h:2438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2438) · [LMX adapter: document.lm2:11444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444) · [qcbor_encode.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2440) · [LMX adapter: document.lm2:11444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_121a34921b0888d9).

  <a id="reading-method-capi_121a34921b0888d9"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12364)

  Вместо этого используйте QCBOREncode_AddTB64URLTextToMapN().

  **Форма вызова [`QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12364):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddB64URLTextToMapN(input_pCtx input_nLabel input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3822) · [LMX adapter: document.lm2:12347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347)

  Источник: [qcbor_encode.h:2444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2444) · [LMX adapter: document.lm2:12347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347) · [qcbor_encode.h:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2446) · [LMX adapter: document.lm2:12347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1c1b9df43a2c9bf8).

  <a id="reading-method-capi_1c1b9df43a2c9bf8"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L11631)

  Вместо этого используйте QCBOREncode_AddTBigFloatBigNumToMapSZ().

  **Форма вызова [`QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/bindings/document.lm2#L11631):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBigFloatBigNumToMap(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3632) · [LMX adapter: document.lm2:11618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11618)

  Источник: [qcbor_encode.h:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2393) · [LMX adapter: document.lm2:11618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11618) · [qcbor_encode.h:2395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2395) · [LMX adapter: document.lm2:11618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11618)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_37ca9dadc56ab263).

  <a id="reading-method-capi_37ca9dadc56ab263"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12510)

  Вместо этого используйте QCBOREncode_AddTBigFloatBigNumToMapN().

  **Форма вызова [`QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12510):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBigFloatBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3647) · [LMX adapter: document.lm2:12497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12497)

  Источник: [qcbor_encode.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2401) · [LMX adapter: document.lm2:12497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12497) · [qcbor_encode.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2403) · [LMX adapter: document.lm2:12497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12497)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8cc94a0cb03f6ac6).

  <a id="reading-method-capi_8cc94a0cb03f6ac6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11819)

  Вместо этого используйте QCBOREncode_AddTBigFloatToMapSZ().

  **Форма вызова [`QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11819):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBigFloatToMap(input_pCtx input_szLabel input_nMantissa input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3538) · [LMX adapter: document.lm2:11809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11809)

  Источник: [qcbor_encode.h:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2372) · [LMX adapter: document.lm2:11809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11809) · [qcbor_encode.h:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2374) · [LMX adapter: document.lm2:11809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11809)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_27d3ed680c38701d).

  <a id="reading-method-capi_27d3ed680c38701d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12656)

  Вместо этого используйте QCBOREncode_AddTBigFloatToMapN().

  **Форма вызова [`QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12656):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBigFloatToMapN(input_pCtx input_nLabel input_nMantissa input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3551) · [LMX adapter: document.lm2:12647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12647)

  Источник: [qcbor_encode.h:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2379) · [LMX adapter: document.lm2:12647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12647) · [qcbor_encode.h:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2381) · [LMX adapter: document.lm2:12647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12647)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2ddc351002304c94).

  <a id="reading-method-capi_2ddc351002304c94"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L11495)

  Вместо этого используйте QCBOREncode_AddTBinaryUUIDToMapSZ().

  **Форма вызова [`QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/bindings/document.lm2#L11495):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBinaryUUIDToMap(input_pCtx input_szLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3155) · [LMX adapter: document.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

  Источник: [qcbor_encode.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2284) · [LMX adapter: document.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486) · [qcbor_encode.h:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2286) · [LMX adapter: document.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f96b159b6b25f8b2).

  <a id="reading-method-capi_f96b159b6b25f8b2"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12398)

  Вместо этого используйте QCBOREncode_AddTBinaryUUIDToMapN().

  **Форма вызова [`QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12398):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBinaryUUIDToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3163) · [LMX adapter: document.lm2:12389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

  Источник: [qcbor_encode.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2288) · [LMX adapter: document.lm2:12389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389) · [qcbor_encode.h:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2290) · [LMX adapter: document.lm2:12389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fdfa761053be03b3).

  <a id="reading-method-capi_fdfa761053be03b3"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L11833)

  Вместо этого используйте QCBOREncode_AddBoolToMapSZ().

  **Форма вызова [`QCBOREncode_AddBoolToMap`](../../docs/core_catalog/bindings/document.lm2#L11833):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBoolToMap(input_pCtx input_szLabel input_b)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4085) · [LMX adapter: document.lm2:11824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11824)

  Источник: [qcbor_encode.h:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2498) · [LMX adapter: document.lm2:11824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11824) · [qcbor_encode.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2500) · [LMX adapter: document.lm2:11824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11824)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0ed7036221e72333).

  <a id="reading-method-capi_0ed7036221e72333"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L12669)

  **Форма вызова [`QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/bindings/document.lm2#L12669):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBoolToMapN(input_pCtx input_nLabel input_b)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4091) · [LMX adapter: document.lm2:12661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12661)

  Источник: [qcbor_encode.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1557) · [LMX adapter: document.lm2:12661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12661)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5a9877ad6416b160).

  <a id="reading-method-capi_5a9877ad6416b160"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11840)

  **Форма вызова [`QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11840):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBoolToMapSZ(input_pCtx input_szLabel input_b)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4078) · [LMX adapter: document.lm2:11824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11824)

  Источник: [qcbor_encode.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1554) · [LMX adapter: document.lm2:11824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11824)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0053932039d23dda).

  <a id="reading-method-capi_0053932039d23dda"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L11502)

  **Форма вызова [`QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/bindings/document.lm2#L11502):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBytesLenOnlyToMap(input_pCtx input_szLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3099) · [LMX adapter: document.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

  Источник: [qcbor_encode.h:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2666) · [LMX adapter: document.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8da220cfb562480a).

  <a id="reading-method-capi_8da220cfb562480a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L12405)

  **Форма вызова [`QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/bindings/document.lm2#L12405):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBytesLenOnlyToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3108) · [LMX adapter: document.lm2:12389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

  Источник: [qcbor_encode.h:2671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2671) · [LMX adapter: document.lm2:12389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b2b48ccfc2b1282e).

  <a id="reading-method-capi_b2b48ccfc2b1282e"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L11510)

  Вместо этого используйте QCBOREncode_AddBytesToMapSZ().

  **Форма вызова [`QCBOREncode_AddBytesToMap`](../../docs/core_catalog/bindings/document.lm2#L11510):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBytesToMap(input_pCtx input_szLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3058) · [LMX adapter: document.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

  Источник: [qcbor_encode.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2276) · [LMX adapter: document.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486) · [qcbor_encode.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2278) · [LMX adapter: document.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b183e9e1084f0b3a).

  <a id="reading-method-capi_b183e9e1084f0b3a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L12412)

  **Форма вызова [`QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/bindings/document.lm2#L12412):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBytesToMapN(input_pCtx input_nLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3064) · [LMX adapter: document.lm2:12389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

  Источник: [qcbor_encode.h:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-888) · [LMX adapter: document.lm2:12389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_719be8c075a64963).

  <a id="reading-method-capi_719be8c075a64963"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11517)

  **Форма вызова [`QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11517):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBytesToMapSZ(input_pCtx input_szLabel input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3049) · [LMX adapter: document.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

  Источник: [qcbor_encode.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-885) · [LMX adapter: document.lm2:11486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f436095f1c2aca57).

  <a id="reading-method-capi_f436095f1c2aca57"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L11770)

  Вместо этого используйте QCBOREncode_AddTDateEpochToMapSZ().

  **Форма вызова [`QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/bindings/document.lm2#L11770):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDateEpochToMap(input_pCtx input_szLabel input_nDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2991) · [LMX adapter: document.lm2:11761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11761)

  Источник: [qcbor_encode.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2268) · [LMX adapter: document.lm2:11761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11761) · [qcbor_encode.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2270) · [LMX adapter: document.lm2:11761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11761)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_16382eae73da181b).

  <a id="reading-method-capi_16382eae73da181b"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12594)

  Вместо этого используйте QCBOREncode_AddTDateEpochToMapN().

  **Форма вызова [`QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12594):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDateEpochToMapN(input_pCtx input_nLabel input_nDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3000) · [LMX adapter: document.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12586)

  Источник: [qcbor_encode.h:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2272) · [LMX adapter: document.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12586) · [qcbor_encode.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2274) · [LMX adapter: document.lm2:12586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12586)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_035901e701535699).

  <a id="reading-method-capi_035901e701535699"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11644)

  Вместо этого используйте QCBOREncode_AddTDateStringToMapSZ().

  **Форма вызова [`QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11644):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDateStringToMap(input_pCtx input_szLabel input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3978) · [LMX adapter: document.lm2:11636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11636)

  Источник: [qcbor_encode.h:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2486) · [LMX adapter: document.lm2:11636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11636) · [qcbor_encode.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2488) · [LMX adapter: document.lm2:11636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11636)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3fc331892ef1abe2).

  <a id="reading-method-capi_3fc331892ef1abe2"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12524)

  Вместо этого используйте QCBOREncode_AddTDateStringToMapN.

  **Форма вызова [`QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12524):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDateStringToMapN(input_pCtx input_nLabel input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3986) · [LMX adapter: document.lm2:12515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12515)

  Источник: [qcbor_encode.h:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2492) · [LMX adapter: document.lm2:12515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12515) · [qcbor_encode.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2494) · [LMX adapter: document.lm2:12515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12515)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0344642129de2da8).

  <a id="reading-method-capi_0344642129de2da8"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12493)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNumToMapN().

  **Форма вызова [`QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12493):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3466) · [LMX adapter: document.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12480)

  Источник: [qcbor_encode.h:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2358) · [LMX adapter: document.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12480) · [qcbor_encode.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2360) · [LMX adapter: document.lm2:12480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12480)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3ce5209b9d31312a).

  <a id="reading-method-capi_3ce5209b9d31312a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11614)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNumToMapSZ().

  **Форма вызова [`QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11614):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3451) · [LMX adapter: document.lm2:11601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11601)

  Источник: [qcbor_encode.h:2350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2350) · [LMX adapter: document.lm2:11601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11601) · [qcbor_encode.h:2352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2352) · [LMX adapter: document.lm2:11601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11601)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_44f8bfbd2287a318).

  <a id="reading-method-capi_44f8bfbd2287a318"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L11805)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionToMapSZ().

  **Форма вызова [`QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/bindings/document.lm2#L11805):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDecimalFractionToMap(input_pCtx input_szLabel input_nMantissa input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3357) · [LMX adapter: document.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11795)

  Источник: [qcbor_encode.h:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2329) · [LMX adapter: document.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11795) · [qcbor_encode.h:2331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2331) · [LMX adapter: document.lm2:11795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11795)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7a7cb70cfd82e704).

  <a id="reading-method-capi_7a7cb70cfd82e704"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12643)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionToMapN().

  **Форма вызова [`QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12643):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDecimalFractionToMapN(input_pCtx input_nLabel input_nMantissa input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3370) · [LMX adapter: document.lm2:12634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12634)

  Источник: [qcbor_encode.h:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2336) · [LMX adapter: document.lm2:12634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12634) · [qcbor_encode.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2338) · [LMX adapter: document.lm2:12634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12634)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b0ed83355d8a7fbf).

  <a id="reading-method-capi_b0ed83355d8a7fbf"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11698)

  Вместо этого используйте QCBOREncode_AddDoubleNoPreferredToMapSZ().

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11698):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMap(input_pCtx input_szLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2909) · [LMX adapter: document.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

  Источник: [qcbor_encode.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2255) · [LMX adapter: document.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689) · [qcbor_encode.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2257) · [LMX adapter: document.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a50fb9c72b6b14b7).

  <a id="reading-method-capi_a50fb9c72b6b14b7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12549)

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12549):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapN(input_pCtx input_nLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2915) · [LMX adapter: document.lm2:12541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12541)

  Источник: [qcbor_encode.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-720) · [LMX adapter: document.lm2:12541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12541)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e7c6824ddc443109).

  <a id="reading-method-capi_e7c6824ddc443109"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11705)

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11705):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapSZ(input_pCtx input_szLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2900) · [LMX adapter: document.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

  Источник: [qcbor_encode.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-717) · [LMX adapter: document.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_01747b87feefaf81).

  <a id="reading-method-capi_01747b87feefaf81"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L11713)

  Вместо этого используйте QCBOREncode_AddDoubleToMapSZ().

  **Форма вызова [`QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/bindings/document.lm2#L11713):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDoubleToMap(input_pCtx input_szLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2850) · [LMX adapter: document.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

  Источник: [qcbor_encode.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2247) · [LMX adapter: document.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689) · [qcbor_encode.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2249) · [LMX adapter: document.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ad97eb14f1dd8dfc).

  <a id="reading-method-capi_ad97eb14f1dd8dfc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12556)

  **Форма вызова [`QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12556):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDoubleToMapN(input_pCtx input_nLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2856) · [LMX adapter: document.lm2:12541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12541)

  Источник: [qcbor_encode.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-673) · [LMX adapter: document.lm2:12541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12541)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_df866b18f70bbfd8).

  <a id="reading-method-capi_df866b18f70bbfd8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11720)

  **Форма вызова [`QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11720):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDoubleToMapSZ(input_pCtx input_szLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2841) · [LMX adapter: document.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

  Источник: [qcbor_encode.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-670) · [LMX adapter: document.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_de62b74a3fea9251).

  <a id="reading-method-capi_de62b74a3fea9251"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L11530)

  Вместо этого используйте QCBOREncode_AddEncodedToMapSZ().

  **Форма вызова [`QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/bindings/document.lm2#L11530):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddEncodedToMap(input_pCtx input_szLabel input_Encoded)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4334) · [LMX adapter: document.lm2:11521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11521)

  Источник: [qcbor_encode.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2538) · [LMX adapter: document.lm2:11521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11521) · [qcbor_encode.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2540) · [LMX adapter: document.lm2:11521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11521)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2a8f5b6a50d16cbb).

  <a id="reading-method-capi_2a8f5b6a50d16cbb"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L12424)

  **Форма вызова [`QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/bindings/document.lm2#L12424):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddEncodedToMapN(input_pCtx input_nLabel input_Encoded)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4340) · [LMX adapter: document.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12416)

  Источник: [qcbor_encode.h:1973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1973) · [LMX adapter: document.lm2:12416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12416)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_90cfce567cc18a69).

  <a id="reading-method-capi_90cfce567cc18a69"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11537)

  **Форма вызова [`QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11537):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddEncodedToMapSZ(input_pCtx input_szLabel input_Encoded)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4325) · [LMX adapter: document.lm2:11521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11521)

  Источник: [qcbor_encode.h:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1970) · [LMX adapter: document.lm2:11521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11521)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_164ad9d8effa5cb0).

  <a id="reading-method-capi_164ad9d8effa5cb0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11734)

  Вместо этого используйте QCBOREncode_AddFloatNoPreferredToMapSZ().

  **Форма вызова [`QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/bindings/document.lm2#L11734):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddFloatNoPreferredToMap(input_pCtx input_szLabel input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2933) · [LMX adapter: document.lm2:11725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

  Источник: [qcbor_encode.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2259) · [LMX adapter: document.lm2:11725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725) · [qcbor_encode.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2261) · [LMX adapter: document.lm2:11725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_93aa7cc12143f2de).

  <a id="reading-method-capi_93aa7cc12143f2de"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12581)

  **Форма вызова [`QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/bindings/document.lm2#L12581):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapN(input_pCtx input_nLabel input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2939) · [LMX adapter: document.lm2:12573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12573)

  Источник: [qcbor_encode.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-744) · [LMX adapter: document.lm2:12573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12573)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51e6c154aa3ab369).

  <a id="reading-method-capi_51e6c154aa3ab369"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11741)

  **Форма вызова [`QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11741):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapSZ(input_pCtx input_szLabel input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2924) · [LMX adapter: document.lm2:11725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

  Источник: [qcbor_encode.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-741) · [LMX adapter: document.lm2:11725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a95d01768ccc2e78).

  <a id="reading-method-capi_a95d01768ccc2e78"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11749)

  Вместо этого используйте QCBOREncode_AddFloatToMapSZ().

  **Форма вызова [`QCBOREncode_AddFloatToMap`](../../docs/core_catalog/bindings/document.lm2#L11749):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddFloatToMap(input_pCtx input_szLabel input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2885) · [LMX adapter: document.lm2:11725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

  Источник: [qcbor_encode.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2251) · [LMX adapter: document.lm2:11725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725) · [qcbor_encode.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2253) · [LMX adapter: document.lm2:11725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_19607bfd5af0e6f4).

  <a id="reading-method-capi_19607bfd5af0e6f4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12569)

  **Форма вызова [`QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12569):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddFloatToMapN(input_pCtx input_nLabel input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2891) · [LMX adapter: document.lm2:12561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12561)

  Источник: [qcbor_encode.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-696) · [LMX adapter: document.lm2:12561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12561)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3502ecff52828ed9).

  <a id="reading-method-capi_3502ecff52828ed9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11756)

  **Форма вызова [`QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11756):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddFloatToMapSZ(input_pCtx input_szLabel input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2876) · [LMX adapter: document.lm2:11725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

  Источник: [qcbor_encode.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-693) · [LMX adapter: document.lm2:11725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_344730ac5fbda747).

  <a id="reading-method-capi_344730ac5fbda747"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11783)

  Вместо этого используйте QCBOREncode_AddInt64ToMapSZ().

  **Форма вызова [`QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11783):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddInt64ToMap(input_pCtx input_szLabel input_nNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2693) · [LMX adapter: document.lm2:11774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774)

  Источник: [qcbor_encode.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2230) · [LMX adapter: document.lm2:11774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774) · [qcbor_encode.h:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2232) · [LMX adapter: document.lm2:11774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_780cfb63070e7bf0).

  <a id="reading-method-capi_780cfb63070e7bf0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12605)

  **Форма вызова [`QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12605):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddInt64ToMapN(input_pCtx input_nLabel input_nNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2699) · [LMX adapter: document.lm2:12598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12598)

  Источник: [qcbor_encode.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-536) · [LMX adapter: document.lm2:12598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12598)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_13ef46b2b70f4cf4).

  <a id="reading-method-capi_13ef46b2b70f4cf4"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11790)

  **Форма вызова [`QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11790):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddInt64ToMapSZ(input_pCtx input_szLabel input_nNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2684) · [LMX adapter: document.lm2:11774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774)

  Источник: [qcbor_encode.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-533) · [LMX adapter: document.lm2:11774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1557746cbd4a3ba4).

  <a id="reading-method-capi_1557746cbd4a3ba4"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L11550)

  Вместо этого используйте QCBOREncode_AddTMIMEDataToMapSZ().

  **Форма вызова [`QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/bindings/document.lm2#L11550):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddMIMEDataToMap(input_pCtx input_szLabel input_MIMEData)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3924) · [LMX adapter: document.lm2:11541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11541)

  Источник: [qcbor_encode.h:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2470) · [LMX adapter: document.lm2:11541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11541) · [qcbor_encode.h:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2472) · [LMX adapter: document.lm2:11541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11541)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6f8cc28fcd3defb0).

  <a id="reading-method-capi_6f8cc28fcd3defb0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12437)

  Вместо этого используйте QCBOREncode_AddTMIMEDataToMapN().

  **Форма вызова [`QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12437):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddMIMEDataToMapN(input_pCtx input_nLabel input_MIMEData)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3932) · [LMX adapter: document.lm2:12428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12428)

  Источник: [qcbor_encode.h:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2476) · [LMX adapter: document.lm2:12428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12428) · [qcbor_encode.h:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2478) · [LMX adapter: document.lm2:12428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12428)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fb5a5f99edd33a09).

  <a id="reading-method-capi_fb5a5f99edd33a09"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L11344)

  Вместо этого используйте QCBOREncode_AddNULLToMapSZ().

  **Форма вызова [`QCBOREncode_AddNULLToMap`](../../docs/core_catalog/bindings/document.lm2#L11344):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddNULLToMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4112) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2502) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2504) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7b0023d2366f2dfa).

  <a id="reading-method-capi_7b0023d2366f2dfa"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L12279)

  **Форма вызова [`QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/bindings/document.lm2#L12279):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddNULLToMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4118) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  Источник: [qcbor_encode.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1579) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c981bce2b549e8e1).

  <a id="reading-method-capi_c981bce2b549e8e1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11350)

  **Форма вызова [`QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11350):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddNULLToMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4105) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1576) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2899ce3d63222ee0).

  <a id="reading-method-capi_2899ce3d63222ee0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11474)

  Вместо этого используйте QCBOREncode_AddTNegativeBignumToMapSZ().

  **Форма вызова [`QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11474):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddNegativeBignumToMap(input_pCtx input_szLabel input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3272) · [LMX adapter: document.lm2:11465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465)

  Источник: [qcbor_encode.h:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2312) · [LMX adapter: document.lm2:11465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465) · [qcbor_encode.h:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2314) · [LMX adapter: document.lm2:11465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4b2b1b01655d335a).

  <a id="reading-method-capi_4b2b1b01655d335a"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12377)

  Вместо этого используйте QCBOREncode_AddTNegativeBignumToMapN().

  **Форма вызова [`QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12377):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddNegativeBignumToMapN(input_pCtx input_nLabel input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3283) · [LMX adapter: document.lm2:12368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368)

  Источник: [qcbor_encode.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2316) · [LMX adapter: document.lm2:12368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368) · [qcbor_encode.h:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2318) · [LMX adapter: document.lm2:12368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e11bb083eaaca0cf).

  <a id="reading-method-capi_e11bb083eaaca0cf"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11482)

  QCBOREncode_AddTPositiveBignumToMapSZ() вместо этого

  **Форма вызова [`QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/bindings/document.lm2#L11482):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddPositiveBignumToMap(input_pCtx input_szLabel input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3212) · [LMX adapter: document.lm2:11465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465)

  Источник: [qcbor_encode.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2296) · [LMX adapter: document.lm2:11465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465) · [qcbor_encode.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2298) · [LMX adapter: document.lm2:11465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_56f5c3d79d6014ae).

  <a id="reading-method-capi_56f5c3d79d6014ae"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12385)

  Вместо этого используйте QCBOREncode_AddTPositiveBignumToMapN().

  **Форма вызова [`QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12385):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddPositiveBignumToMapN(input_pCtx input_nLabel input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3223) · [LMX adapter: document.lm2:12368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368)

  Источник: [qcbor_encode.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2302) · [LMX adapter: document.lm2:12368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368) · [qcbor_encode.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2304) · [LMX adapter: document.lm2:12368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ec2badffec5df847).

  <a id="reading-method-capi_ec2badffec5df847"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L11563)

  Вместо этого используйте QCBOREncode_AddTRegexToMapSZ().

  **Форма вызова [`QCBOREncode_AddRegexToMap`](../../docs/core_catalog/bindings/document.lm2#L11563):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddRegexToMap(input_pCtx input_szLabel input_Regex)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3869) · [LMX adapter: document.lm2:11554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11554)

  Источник: [qcbor_encode.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2454) · [LMX adapter: document.lm2:11554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11554) · [qcbor_encode.h:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2456) · [LMX adapter: document.lm2:11554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11554)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_327e3989f317dfc0).

  <a id="reading-method-capi_327e3989f317dfc0"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12450)

  Вместо этого используйте QCBOREncode_AddTRegexToMapN().

  **Форма вызова [`QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12450):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddRegexToMapN(input_pCtx input_nLabel input_Regex)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3877) · [LMX adapter: document.lm2:12441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12441)

  Источник: [qcbor_encode.h:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2460) · [LMX adapter: document.lm2:12441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12441) · [qcbor_encode.h:2462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2462) · [LMX adapter: document.lm2:12441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12441)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a71ba1905f96956f).

  <a id="reading-method-capi_a71ba1905f96956f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11656)

  Вместо этого используйте QCBOREncode_AddSZStringToMapSZ().

  **Форма вызова [`QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/bindings/document.lm2#L11656):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddSZStringToMap(input_pCtx input_szLabel input_szString)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2787) · [LMX adapter: document.lm2:11648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648)

  Источник: [qcbor_encode.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2242) · [LMX adapter: document.lm2:11648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648) · [qcbor_encode.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2244) · [LMX adapter: document.lm2:11648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_054857e7d082c95e).

  <a id="reading-method-capi_054857e7d082c95e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12536)

  **Форма вызова [`QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12536):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddSZStringToMapN(input_pCtx input_nLabel input_szString)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2793) · [LMX adapter: document.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12528)

  Источник: [qcbor_encode.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-626) · [LMX adapter: document.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12528)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2e8210011507e0c3).

  <a id="reading-method-capi_2e8210011507e0c3"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11663)

  **Форма вызова [`QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11663):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddSZStringToMapSZ(input_pCtx input_szLabel input_szString)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2778) · [LMX adapter: document.lm2:11648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648)

  Источник: [qcbor_encode.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-623) · [LMX adapter: document.lm2:11648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_65fc61bb01abb08c).

  <a id="reading-method-capi_65fc61bb01abb08c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L11677)

  Вместо этого используйте QCBOREncode_AddSimpleToMapSZ.

  **Форма вызова [`QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/bindings/document.lm2#L11677):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddSimpleToMap(input_pCtx input_szLabel input_uSimple)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4050) · [LMX adapter: document.lm2:11668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668)

  Источник: [qcbor_encode.h:2510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2510) · [LMX adapter: document.lm2:11668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668) · [qcbor_encode.h:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2512) · [LMX adapter: document.lm2:11668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_32bcf6e5b214ea13).

  <a id="reading-method-capi_32bcf6e5b214ea13"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12134)

  **Форма вызова [`QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/bindings/document.lm2#L12134):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddSimpleToMapN(input_pCtx input_nLabel input_uSimple)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4058) · [LMX adapter: document.lm2:12126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12126)

  Источник: [qcbor_encode.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1633) · [LMX adapter: document.lm2:12126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12126)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bc99b056ae0b42f2).

  <a id="reading-method-capi_bc99b056ae0b42f2"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11684)

  **Форма вызова [`QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11684):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddSimpleToMapSZ(input_pCtx input_szLabel input_uSimple)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4041) · [LMX adapter: document.lm2:11668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668)

  Источник: [qcbor_encode.h:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1628) · [LMX adapter: document.lm2:11668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_251619d97d4d44b1).

  <a id="reading-method-capi_251619d97d4d44b1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12710)

  **Форма вызова [`QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12710):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTB64TextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3740) · [LMX adapter: document.lm2:12700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12700)

  Источник: [qcbor_encode.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1339) · [LMX adapter: document.lm2:12700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12700)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_12c5ac79b6ced970).

  <a id="reading-method-capi_12c5ac79b6ced970"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11889)

  **Форма вызова [`QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11889):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTB64TextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3730) · [LMX adapter: document.lm2:11879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11879)

  Источник: [qcbor_encode.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1333) · [LMX adapter: document.lm2:11879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11879)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_04a385c5d41c0474).

  <a id="reading-method-capi_04a385c5d41c0474"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12718)

  **Форма вызова [`QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12718):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTB64URLTextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3795) · [LMX adapter: document.lm2:12700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12700)

  Источник: [qcbor_encode.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1372) · [LMX adapter: document.lm2:12700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12700)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f688b0cdb69025f0).

  <a id="reading-method-capi_f688b0cdb69025f0"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11897)

  **Форма вызова [`QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11897):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTB64URLTextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3785) · [LMX adapter: document.lm2:11879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11879)

  Источник: [qcbor_encode.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1366) · [LMX adapter: document.lm2:11879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11879)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4a268222c72eb58e).

  <a id="reading-method-capi_4a268222c72eb58e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12833)

  **Форма вызова [`QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12833):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3603) · [LMX adapter: document.lm2:12819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12819)

  Источник: [qcbor_encode.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1266) · [LMX adapter: document.lm2:12819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12819)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9a72ba79a2b5f37e).

  <a id="reading-method-capi_9a72ba79a2b5f37e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12012)

  **Форма вызова [`QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12012):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3587) · [LMX adapter: document.lm2:11998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11998)

  Источник: [qcbor_encode.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1258) · [LMX adapter: document.lm2:11998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11998)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_eb006b3997d8ea59).

  <a id="reading-method-capi_eb006b3997d8ea59"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12916)

  **Форма вызова [`QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/bindings/document.lm2#L12916):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTBigFloatToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3516) · [LMX adapter: document.lm2:12905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12905)

  Источник: [qcbor_encode.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1222) · [LMX adapter: document.lm2:12905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12905)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5e8829f96465394a).

  <a id="reading-method-capi_5e8829f96465394a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12095)

  **Форма вызова [`QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12095):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTBigFloatToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3505) · [LMX adapter: document.lm2:12084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12084)

  Источник: [qcbor_encode.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1215) · [LMX adapter: document.lm2:12084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12084)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_631048c2ebae9c9b).

  <a id="reading-method-capi_631048c2ebae9c9b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12754)

  **Форма вызова [`QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/bindings/document.lm2#L12754):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapN(input_pCtx input_nLabel input_uTagRequirement input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3139) · [LMX adapter: document.lm2:12744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12744)

  Источник: [qcbor_encode.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-981) · [LMX adapter: document.lm2:12744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12744)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aa0be28e832b35a3).

  <a id="reading-method-capi_aa0be28e832b35a3"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11933)

  **Форма вызова [`QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11933):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3129) · [LMX adapter: document.lm2:11923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11923)

  Источник: [qcbor_encode.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-975) · [LMX adapter: document.lm2:11923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11923)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0fd299e8e665ce3e).

  <a id="reading-method-capi_0fd299e8e665ce3e"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12871)

  **Форма вызова [`QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12871):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDateEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2974) · [LMX adapter: document.lm2:12861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12861)

  Источник: [qcbor_encode.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-821) · [LMX adapter: document.lm2:12861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12861)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fc5cf2b1b9973869).

  <a id="reading-method-capi_fc5cf2b1b9973869"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12050)

  **Форма вызова [`QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12050):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDateEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2964) · [LMX adapter: document.lm2:12040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12040)

  Источник: [qcbor_encode.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-815) · [LMX adapter: document.lm2:12040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12040)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8e2d4a933906cc86).

  <a id="reading-method-capi_8e2d4a933906cc86"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12848)

  **Форма вызова [`QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12848):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDateStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3962) · [LMX adapter: document.lm2:12838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12838)

  Источник: [qcbor_encode.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1491) · [LMX adapter: document.lm2:12838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12838)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_53f42ccb6e963166).

  <a id="reading-method-capi_53f42ccb6e963166"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12027)

  **Форма вызова [`QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12027):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDateStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3952) · [LMX adapter: document.lm2:12017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12017)

  Источник: [qcbor_encode.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1485) · [LMX adapter: document.lm2:12017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12017)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6f25c1a7900b4275).

  <a id="reading-method-capi_6f25c1a7900b4275"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12885)

  **Форма вызова [`QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/bindings/document.lm2#L12885):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDaysEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDays)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3031) · [LMX adapter: document.lm2:12875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12875)

  Источник: [qcbor_encode.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-860) · [LMX adapter: document.lm2:12875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12875)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ba5fa92b55736a95).

  <a id="reading-method-capi_ba5fa92b55736a95"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12064)

  **Форма вызова [`QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12064):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDaysEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDays)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3021) · [LMX adapter: document.lm2:12054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12054)

  Источник: [qcbor_encode.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-854) · [LMX adapter: document.lm2:12054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12054)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9e8a656d658d3f65).

  <a id="reading-method-capi_9e8a656d658d3f65"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12856)

  **Форма вызова [`QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/bindings/document.lm2#L12856):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDaysStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4016) · [LMX adapter: document.lm2:12838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12838)

  Источник: [qcbor_encode.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1534) · [LMX adapter: document.lm2:12838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12838)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2c5c1eb91c14e6ba).

  <a id="reading-method-capi_2c5c1eb91c14e6ba"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12035)

  **Форма вызова [`QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12035):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDaysStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4006) · [LMX adapter: document.lm2:12017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12017)

  Источник: [qcbor_encode.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1528) · [LMX adapter: document.lm2:12017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12017)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0544e969399f74e6).

  <a id="reading-method-capi_0544e969399f74e6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12815)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12815):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3422) · [LMX adapter: document.lm2:12801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12801)

  Источник: [qcbor_encode.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1164) · [LMX adapter: document.lm2:12801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12801)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0932281b956ed610).

  <a id="reading-method-capi_0932281b956ed610"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11994)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11994):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3406) · [LMX adapter: document.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11980)

  Источник: [qcbor_encode.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1156) · [LMX adapter: document.lm2:11980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11980)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d48f6656486f4ed6).

  <a id="reading-method-capi_d48f6656486f4ed6"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12901)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/bindings/document.lm2#L12901):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDecimalFractionToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3332) · [LMX adapter: document.lm2:12890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12890)

  Источник: [qcbor_encode.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1121) · [LMX adapter: document.lm2:12890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12890)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bd3164b3a6d4b966).

  <a id="reading-method-capi_bd3164b3a6d4b966"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12080)

  **Форма вызова [`QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L12080):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDecimalFractionToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3318) · [LMX adapter: document.lm2:12069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12069)

  Источник: [qcbor_encode.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1114) · [LMX adapter: document.lm2:12069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12069)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_00bb7e43f37c89d1).

  <a id="reading-method-capi_00bb7e43f37c89d1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12768)

  **Форма вызова [`QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/bindings/document.lm2#L12768):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTMIMEDataToMapN(input_pCtx input_nLabel input_uTagRequirement input_MIMEData)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3908) · [LMX adapter: document.lm2:12758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12758)

  Источник: [qcbor_encode.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1450) · [LMX adapter: document.lm2:12758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12758)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b9eb0d9d2734316d).

  <a id="reading-method-capi_b9eb0d9d2734316d"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11947)

  **Форма вызова [`QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11947):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTMIMEDataToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MIMEData)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3898) · [LMX adapter: document.lm2:11937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11937)

  Источник: [qcbor_encode.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1444) · [LMX adapter: document.lm2:11937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11937)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cc7195ca69a186e1).

  <a id="reading-method-capi_cc7195ca69a186e1"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12732)

  **Форма вызова [`QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12732):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTNegativeBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3256) · [LMX adapter: document.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12722)

  Источник: [qcbor_encode.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1060) · [LMX adapter: document.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12722)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_830f5bc244fe9a88).

  <a id="reading-method-capi_830f5bc244fe9a88"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11911)

  **Форма вызова [`QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11911):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTNegativeBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3246) · [LMX adapter: document.lm2:11901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11901)

  Источник: [qcbor_encode.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1054) · [LMX adapter: document.lm2:11901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11901)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ea6b018e598b18a9).

  <a id="reading-method-capi_ea6b018e598b18a9"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12740)

  **Форма вызова [`QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/bindings/document.lm2#L12740):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTPositiveBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3196) · [LMX adapter: document.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12722)

  Источник: [qcbor_encode.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1020) · [LMX adapter: document.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12722)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9798afdfb6834e41).

  <a id="reading-method-capi_9798afdfb6834e41"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11919)

  **Форма вызова [`QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11919):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTPositiveBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3186) · [LMX adapter: document.lm2:11901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11901)

  Источник: [qcbor_encode.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1014) · [LMX adapter: document.lm2:11901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11901)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_acf9068428c074a6).

  <a id="reading-method-capi_acf9068428c074a6"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12782)

  **Форма вызова [`QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/bindings/document.lm2#L12782):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTRegexToMapN(input_pCtx input_nLabel input_uTagRequirement input_Regex)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3853) · [LMX adapter: document.lm2:12772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12772)

  Источник: [qcbor_encode.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1404) · [LMX adapter: document.lm2:12772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12772)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_61a5a3fc23665851).

  <a id="reading-method-capi_61a5a3fc23665851"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11961)

  **Форма вызова [`QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11961):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTRegexToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Regex)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3843) · [LMX adapter: document.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11951)

  Источник: [qcbor_encode.h:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1398) · [LMX adapter: document.lm2:11951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11951)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5460369e61ce1a73).

  <a id="reading-method-capi_5460369e61ce1a73"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12796)

  **Форма вызова [`QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12796):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTURIToMapN(input_pCtx input_nLabel input_uTagRequirement input_URI)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3685) · [LMX adapter: document.lm2:12786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12786)

  Источник: [qcbor_encode.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1307) · [LMX adapter: document.lm2:12786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12786)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cf888e74f3f54918).

  <a id="reading-method-capi_cf888e74f3f54918"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11975)

  **Форма вызова [`QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11975):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTURIToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_URI)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3675) · [LMX adapter: document.lm2:11965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11965)

  Источник: [qcbor_encode.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1301) · [LMX adapter: document.lm2:11965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11965)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9d8366878588873).

  <a id="reading-method-capi_d9d8366878588873"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11576)

  Вместо этого используйте QCBOREncode_AddTextToMapSZ().

  **Форма вызова [`QCBOREncode_AddTextToMap`](../../docs/core_catalog/bindings/document.lm2#L11576):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTextToMap(input_pCtx input_szLabel input_Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2756) · [LMX adapter: document.lm2:11567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11567)

  Источник: [qcbor_encode.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2238) · [LMX adapter: document.lm2:11567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11567) · [qcbor_encode.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2240) · [LMX adapter: document.lm2:11567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11567)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c0e5a0811fc63ad3).

  <a id="reading-method-capi_c0e5a0811fc63ad3"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12462)

  **Форма вызова [`QCBOREncode_AddTextToMapN`](../../docs/core_catalog/bindings/document.lm2#L12462):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTextToMapN(input_pCtx input_nLabel input_Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2762) · [LMX adapter: document.lm2:12454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12454)

  Источник: [qcbor_encode.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-608) · [LMX adapter: document.lm2:12454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12454)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e0d69865a7ced0e8).

  <a id="reading-method-capi_e0d69865a7ced0e8"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11583)

  **Форма вызова [`QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11583):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTextToMapSZ(input_pCtx input_szLabel input_Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2747) · [LMX adapter: document.lm2:11567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11567)

  Источник: [qcbor_encode.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-605) · [LMX adapter: document.lm2:11567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11567)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4e8ea98c25ae7037).

  <a id="reading-method-capi_4e8ea98c25ae7037"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11867)

  Вместо этого используйте QCBOREncode_AddUInt64ToMapSZ().

  **Форма вызова [`QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/bindings/document.lm2#L11867):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddUInt64ToMap(input_pCtx input_szLabel input_uNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2725) · [LMX adapter: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  Источник: [qcbor_encode.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2234) · [LMX adapter: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858) · [qcbor_encode.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2236) · [LMX adapter: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2a7477cfbf939be3).

  <a id="reading-method-capi_2a7477cfbf939be3"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12695)

  **Форма вызова [`QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/bindings/document.lm2#L12695):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddUInt64ToMapN(input_pCtx input_nLabel input_uNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2731) · [LMX adapter: document.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12687)

  Источник: [qcbor_encode.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-560) · [LMX adapter: document.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12687)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c53bdad16b9fc2a7).

  <a id="reading-method-capi_c53bdad16b9fc2a7"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11874)

  **Форма вызова [`QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11874):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddUInt64ToMapSZ(input_pCtx input_szLabel input_uNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2716) · [LMX adapter: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  Источник: [qcbor_encode.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-557) · [LMX adapter: document.lm2:11858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b096d533959ae064).

  <a id="reading-method-capi_b096d533959ae064"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L11596)

  Вместо этого используйте QCBOREncode_AddTURIToMapSZ().

  **Форма вызова [`QCBOREncode_AddURIToMap`](../../docs/core_catalog/bindings/document.lm2#L11596):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddURIToMap(input_pCtx input_szLabel input_URI)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3701) · [LMX adapter: document.lm2:11587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11587)

  Источник: [qcbor_encode.h:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2414) · [LMX adapter: document.lm2:11587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11587) · [qcbor_encode.h:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2416) · [LMX adapter: document.lm2:11587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11587)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_12547a8e4ecf438f).

  <a id="reading-method-capi_12547a8e4ecf438f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12475)

  Вместо этого используйте QCBOREncode_AddTURIToMapN().

  **Форма вызова [`QCBOREncode_AddURIToMapN`](../../docs/core_catalog/bindings/document.lm2#L12475):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddURIToMapN(input_pCtx input_nLabel input_URI)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3709) · [LMX adapter: document.lm2:12466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12466)

  Источник: [qcbor_encode.h:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2418) · [LMX adapter: document.lm2:12466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12466) · [qcbor_encode.h:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2420) · [LMX adapter: document.lm2:12466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12466)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_dd9b9a85a45f2216).

  <a id="reading-method-capi_dd9b9a85a45f2216"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L11357)

  Вместо этого используйте QCBOREncode_AddUndefToMapSZ().

  **Форма вызова [`QCBOREncode_AddUndefToMap`](../../docs/core_catalog/bindings/document.lm2#L11357):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddUndefToMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4139) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2506) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2508) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_85a1eb30673ab3bf).

  <a id="reading-method-capi_85a1eb30673ab3bf"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L12285)

  **Форма вызова [`QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/bindings/document.lm2#L12285):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddUndefToMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4145) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  Источник: [qcbor_encode.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1603) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ac918d3a4ad4e8a8).

  <a id="reading-method-capi_ac918d3a4ad4e8a8"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11363)

  **Форма вызова [`QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11363):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddUndefToMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4132) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1600) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_084b8200a1c96fcd).

  <a id="reading-method-capi_084b8200a1c96fcd"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L11370)

  Вместо этого используйте QCBOREncode_BstrWrapInMapSZ().

  **Форма вызова [`QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/bindings/document.lm2#L11370):**

  ```lm2
  document.binary\qcbor\QCBOREncode_BstrWrapInMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4304) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:2534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2534) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2536) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_900b5474c33caa54).

  <a id="reading-method-capi_900b5474c33caa54"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12291)

  **Форма вызова [`QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12291):**

  ```lm2
  document.binary\qcbor\QCBOREncode_BstrWrapInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4310) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  Источник: [qcbor_encode.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1883) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f4d41619faf0b2ed).

  <a id="reading-method-capi_f4d41619faf0b2ed"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11376)

  **Форма вызова [`QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11376):**

  ```lm2
  document.binary\qcbor\QCBOREncode_BstrWrapInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4297) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1880) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_256893b4f4da49a1).

  <a id="reading-method-capi_256893b4f4da49a1"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L14134)

  Закройте открытый array.

  **Форма вызова [`QCBOREncode_CloseArray`](../../docs/core_catalog/bindings/document.lm2#L14134):**

  ```lm2
  document.binary\qcbor\QCBOREncode_CloseArray(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_TOO_MANY_CLOSES будет возвращен при вызове QCBOREncode_Finish().

  Если это вызывается и это не открытый в данный момент array, QCBOR_ERR_CLOSE_MISMATCH будет возвращен при вызове QCBOREncode_Finish().

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:4180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4180) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1681) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1703) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d33c3a9638e20e49).

  <a id="reading-method-capi_d33c3a9638e20e49"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14141)

  Закройте открытый array неопределенной длины.

  **Форма вызова [`QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14141):**

  ```lm2
  document.binary\qcbor\QCBOREncode_CloseArrayIndefiniteLength(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4248) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1795) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1804) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7211e07611f448e8).

  <a id="reading-method-capi_7211e07611f448e8"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L13016)

  **Форма вызова [`QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L13016):**

  ```lm2
  document.binary\qcbor\QCBOREncode_CloseBstrWrap(input_pCtx input_pWrappedCBOR)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4317) · [LMX adapter: document.lm2:13010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13010)

  Источник: [qcbor_encode.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1925) · [LMX adapter: document.lm2:13010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13010)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c615c401475ca0bd).

  <a id="reading-method-capi_c615c401475ca0bd"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L12955)

  Закройте обертку bstr.

  **Форма вызова [`QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/bindings/document.lm2#L12955):**

  ```lm2
  document.binary\qcbor\QCBOREncode_CloseBstrWrap2(input_pCtx input_bIncludeCBORHead input_pWrappedCBOR)
  ```

  **Реализация C:** [qcbor_encode.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-926)

  Источник: [qcbor_encode.h:1886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1886) · [LMX adapter: document.lm2:12934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12934) · [qcbor_encode.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1922) · [LMX adapter: document.lm2:12934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12934)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0ae4a9b3b9e4e298).

  <a id="reading-method-capi_0ae4a9b3b9e4e298"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L13046)

  Закройте string byte, записанную непосредственно в закодированный вывод.

  **Форма вызова [`QCBOREncode_CloseBytes`](../../docs/core_catalog/bindings/document.lm2#L13046):**

  ```lm2
  document.binary\qcbor\QCBOREncode_CloseBytes(input_pCtx input_uAmount)
  ```

  **Реализация C:** [qcbor_encode.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1019)

  Источник: [qcbor_encode.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-936) · [LMX adapter: document.lm2:13036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13036) · [qcbor_encode.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-951) · [LMX adapter: document.lm2:13036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13036)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_260e624667ba42cc).

  <a id="reading-method-capi_260e624667ba42cc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L14150)

  Закройте открытую карту.

  **Форма вызова [`QCBOREncode_CloseMap`](../../docs/core_catalog/bindings/document.lm2#L14150):**

  ```lm2
  document.binary\qcbor\QCBOREncode_CloseMap(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_TOO_MANY_CLOSES будет возвращен при вызове QCBOREncode_Finish().

  Если это вызывается и это не открытая в данный момент карта, QCBOR_ERR_CLOSE_MISMATCH будет возвращен при вызове QCBOREncode_Finish().

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:4213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4213) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1749) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1770) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_87056016a159aa6f).

  <a id="reading-method-capi_87056016a159aa6f"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14157)

  Закройте открытую карту неопределенной длины.

  **Форма вызова [`QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14157):**

  ```lm2
  document.binary\qcbor\QCBOREncode_CloseMapIndefiniteLength(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4284) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1831) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1840) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f75c89fbe4b39e21).

  <a id="reading-method-capi_f75c89fbe4b39e21"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L14164)

  Указывает, что следующие добавленные элементы находятся в array.

  **Форма вызова [`QCBOREncode_OpenArray`](../../docs/core_catalog/bindings/document.lm2#L14164):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenArray(input_pCtx)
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

  **Реализация в заголовке:** [qcbor_encode.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4153) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1638) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1672) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b0e45de2f7f5a22f).

  <a id="reading-method-capi_b0e45de2f7f5a22f"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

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
          bytes :[32]uint8_t
          storage :document.binary\qcbor\UsefulBuf
          storage\ptr := @bytes[0]
          storage\len := 32
          encoded :document.binary\qcbor\UsefulBufC
          encoder :document.binary\qcbor\QCBOREncodeContext
          decoder :document.binary\qcbor\QCBORDecodeContext
          int64_t:
              first := 0
              second := 0
          document.binary\QCBOREncode_Init(@encoder, storage)
          document.binary\QCBOREncode_OpenArray(@encoder)
          document.binary\QCBOREncode_AddInt64(@encoder, 7)
          document.binary\QCBOREncode_AddInt64(@encoder, -2)
          document.binary\QCBOREncode_CloseArray(@encoder)
          standard.assert(document.binary\QCBOREncode_Finish(@encoder, @encoded) = storage_extra_qcbor.QCBOR_SUCCESS())
          standard.assert(encoded\len = 3 && bytes[0] = 0x82 && bytes[1] = 7 && bytes[2] = 0x21)
          document.binary\QCBORDecode_Init(@decoder, encoded, storage_extra_qcbor.QCBOR_DECODE_MODE_NORMAL())
          document.binary\QCBORDecode_EnterArray(@decoder, 0)
          document.binary\QCBORDecode_GetInt64(@decoder, @first)
          document.binary\QCBORDecode_GetInt64(@decoder, @second)
          document.binary\QCBORDecode_ExitArray(@decoder)
          standard.assert(document.binary\QCBORDecode_Finish(@decoder) = storage_extra_qcbor.QCBOR_SUCCESS() && first = 7 && second = -2)
          standard.puts("QCBOR array: 7, -2; 3 bytes")
          return: 0
  ```

  Каноническая запись занимает три байта: 82 07 21. Проверим оба числа и успешное завершение декодирования после закрытия массива.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_qcbor_array.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_qcbor_array.lm3&lang=ru&ref=main#line-1)

- [`document.binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L11383)

  Вместо этого используйте QCBOREncode_OpenArrayInMapSZ().

  **Форма вызова [`QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/bindings/document.lm2#L11383):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenArrayInMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4166) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2516) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2518) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2e086e284890ef6d).

  <a id="reading-method-capi_2e086e284890ef6d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L12297)

  **Форма вызова [`QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/bindings/document.lm2#L12297):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenArrayInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4173) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  Источник: [qcbor_encode.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1678) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_23e24a24707fa930).

  <a id="reading-method-capi_23e24a24707fa930"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11389)

  **Форма вызова [`QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11389):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenArrayInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4159) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1675) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_228fb5fe1e89db6e).

  <a id="reading-method-capi_228fb5fe1e89db6e"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14172)

  Указывает, что следующие добавленные элементы находятся в array неопределенной длины.

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14172):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLength(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4219) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1773) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1784) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0c95333196e102bb).

  <a id="reading-method-capi_0c95333196e102bb"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11396)

  Вместо этого используйте QCBOREncode_OpenArrayIndefiniteLengthInMapSZ().

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11396):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4233) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2524) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2526) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_15d20460473dbe26).

  <a id="reading-method-capi_15d20460473dbe26"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12303)

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12303):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4240) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  Источник: [qcbor_encode.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1791) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_608b0c7f1bef3437).

  <a id="reading-method-capi_608b0c7f1bef3437"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11402)

  **Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11402):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4225) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1787) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1f07b21e5bb87a3a).

  <a id="reading-method-capi_1f07b21e5bb87a3a"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L12978)

  Настройте запись значения байтовой string непосредственно в закодированный вывод.

  **Форма вызова [`QCBOREncode_OpenBytes`](../../docs/core_catalog/bindings/document.lm2#L12978):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenBytes(input_pCtx input_pPlace)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function для открытия байтовой string. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-998)

  Источник: [qcbor_encode.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-994) · [qcbor_encode.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-891) · [LMX adapter: document.lm2:12960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12960)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0b32c8334303ff3f).

  <a id="reading-method-capi_0b32c8334303ff3f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L12682)

  **Форма вызова [`QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/bindings/document.lm2#L12682):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenBytesInMapN(input_pCtx input_nLabel input_pPlace)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3082) · [LMX adapter: document.lm2:12674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12674)

  Источник: [qcbor_encode.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-931) · [LMX adapter: document.lm2:12674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12674)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d3d3fc87c4e65db8).

  <a id="reading-method-capi_d3d3fc87c4e65db8"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11853)

  **Форма вызова [`QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11853):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenBytesInMapSZ(input_pCtx input_szLabel input_pPlace)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3073) · [LMX adapter: document.lm2:11845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11845)

  Источник: [qcbor_encode.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-926) · [LMX adapter: document.lm2:11845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11845)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8a360af2297c9be3).

  <a id="reading-method-capi_8a360af2297c9be3"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L14183)

  Указывает, что следующие добавленные элементы находятся на карте.

  **Форма вызова [`QCBOREncode_OpenMap`](../../docs/core_catalog/bindings/document.lm2#L14183):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenMap(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  InMap для добавления элементов на карты со строковыми метками и тот, который заканчивается на `InMapN`, предназначен для добавления integer меток.

  RFC 8949  использует термин "key" вместо "label".

  Если вы хотите использовать метки карты, которые не являются ни integer метками, ни текстовыми string, просто вызовите function QCBOREncode_AddXxx() явно, чтобы добавить метку. Затем вызовите его еще раз, чтобы добавить значение.

  См. [RFC 8949] (https://www.rfc-editor.org/rfc/rfc8949.html)
  ] для получения дополнительной информации о создании карт.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:4187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4187) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1708) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1740) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51161fbcc30cd078).

  <a id="reading-method-capi_51161fbcc30cd078"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L11409)

  Вместо этого используйте QCBOREncode_OpenMapInMapSZ().

  **Форма вызова [`QCBOREncode_OpenMapInMap`](../../docs/core_catalog/bindings/document.lm2#L11409):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenMapInMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4200) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2520) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2522) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_869021cfab6248c7).

  <a id="reading-method-capi_869021cfab6248c7"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12309)

  **Форма вызова [`QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/bindings/document.lm2#L12309):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenMapInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4206) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  Источник: [qcbor_encode.h:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1746) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_57fefece97acf1b9).

  <a id="reading-method-capi_57fefece97acf1b9"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11415)

  **Форма вызова [`QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11415):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenMapInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4193) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1743) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fca7b389d6e51444).

  <a id="reading-method-capi_fca7b389d6e51444"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14191)

  Указывает, что следующие добавленные элементы находятся на карте неопределенной длины.

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L14191):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(input_pCtx)
  ```

  <a id="worked-capi_f5c16c4e87434922"></a>
  **Пример на LMX · `QCBOREncode_OpenMapIndefiniteLength`**

  Вызовем `QCBOREncode_OpenMapIndefiniteLength` только при изменении настроек.

  ```lm2
  if: settingsChanged
      document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(pCtx)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [qcbor_encode.h:4255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4255) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1807) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1818) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f5c16c4e87434922).

  <a id="reading-method-capi_f5c16c4e87434922"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11422)

  Вместо этого используйте QCBOREncode_OpenMapIndefiniteLengthInMapSZ().

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/bindings/document.lm2#L11422):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMap(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4269) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2529) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2531) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_85f142e38ab6e7cc).

  <a id="reading-method-capi_85f142e38ab6e7cc"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12315)

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/bindings/document.lm2#L12315):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4276) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  Источник: [qcbor_encode.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1825) · [LMX adapter: document.lm2:12273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6e90be68541a1f51).

  <a id="reading-method-capi_6e90be68541a1f51"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11428)

  **Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L11428):**

  ```lm2
  document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4261) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  Источник: [qcbor_encode.h:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1821) · [LMX adapter: document.lm2:11337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aaadf5865a951636).

  <a id="reading-method-capi_aaadf5865a951636"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13109)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13109):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Private_CloseMapOrArray(input_pCtx input_uMajorType)
  ```

  **Реализация C:** [qcbor_encode.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-915)

  Источник: [qcbor_encode.h:2591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2591) · [LMX adapter: document.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2593) · [LMX adapter: document.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6f3c03d3c34312da).

  <a id="reading-method-capi_6f3c03d3c34312da"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13116)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13116):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
  ```

  **Реализация C:** [qcbor_encode.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1042)

  Источник: [qcbor_encode.h:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2597) · [LMX adapter: document.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2599) · [LMX adapter: document.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_406f978d99005a8f).

  <a id="reading-method-capi_406f978d99005a8f"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13123)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L13123):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Private_OpenMapOrArray(input_pCtx input_uMajorType)
  ```

  **Реализация C:** [qcbor_encode.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-752)

  Источник: [qcbor_encode.h:2579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2579) · [LMX adapter: document.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2581) · [LMX adapter: document.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fd49c6f2eb2ab14c).

  <a id="reading-method-capi_fd49c6f2eb2ab14c"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13130)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/bindings/document.lm2#L13130):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
  ```

  **Реализация C:** [qcbor_encode.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-797)

  Источник: [qcbor_encode.h:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2585) · [LMX adapter: document.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2587) · [LMX adapter: document.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_44627be16f57cc3d).

  <a id="reading-method-capi_44627be16f57cc3d"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L15637)

  Закрывает контейнер CBOR (array or map), предоставленный `containerEncoder`, и обновляет stream CBOR, предоставленный `encoder.`. Оба parameter должны быть такими же, как были переданы в cbor_encoder_create_array() или cbor_encoder_create_map().

  **Форма вызова [`cbor_encoder_close_container`](../../docs/core_catalog/bindings/document.lm2#L15637):**

  ```lm2
  document.binary\tinycbor\cbor_encoder_close_container(input_parentEncoder input_containerEncoder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Начиная с версии 0.5, эта function проверяет правильность количества элементов (или пар элементов, в случае карты). Вместо этого больше нет необходимости вызывать cbor_encoder_close_container_checked().

  са: cbor_encoder_create_array(), cbor_encoder_create_map()

  </details>

  **Реализация C:** [cborencoder.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-580)

  Источник: [cborencoder.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-568) · [cbor.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-272) · [LMX adapter: document.lm2:15627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15627)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_ff38cfdaaceea25a).

  <a id="reading-method-capi_ff38cfdaaceea25a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L15643)

  **Форма вызова [`cbor_encoder_close_container_checked`](../../docs/core_catalog/bindings/document.lm2#L15643):**

  ```lm2
  document.binary\tinycbor\cbor_encoder_close_container_checked(input_parentEncoder input_containerEncoder)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел:

  Закрывает контейнер CBOR (array or map), предоставленный `containerEncoder`, и обновляет stream CBOR, предоставленный `encoder.`. Оба parameter должны быть такими же, как были переданы в cbor_encoder_create_array() или cbor_encoder_create_map().

  До версии 0.5, cbor_encoder_close_container()  не проверял количество добавленных элементов. Начиная с этой версии, это так, и теперь cbor_encoder_close_container_checked() больше не нужен.

  са: cbor_encoder_create_array(), cbor_encoder_create_map()

  </details>

  **Реализация C:** [cborencoder_close_container_checked.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=ru#line-48)

  Источник: [cborencoder_close_container_checked.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_close_container_checked.c&lang=ru#line-34) · [cbor.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-273) · [LMX adapter: document.lm2:15627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15627)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_3be371876f420812).

  <a id="reading-method-capi_3be371876f420812"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L1904)

  Записывает array на серверную часть.

  **Форма вызова [`cmp_write_array`](../../docs/core_catalog/bindings/document.lm2#L1904):**

  ```lm2
  document.binary\cmp\cmp_write_array(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1292)

  Источник: [cmp.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-220) · [LMX adapter: document.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895) · [cmp.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-221) · [LMX adapter: document.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_798f82f9d92ebb39).

  <a id="reading-method-capi_798f82f9d92ebb39"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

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
          file :@standard.File standard.tmpfile()
          document.binary\cmp\cmp_ctx_t: writer reader
          uint32_t:
              count := 0
              capacity := 8
          number :int32_t 0
          text :[8]char
          standard.assert(file != 0)
          document.binary\cmp_init(@writer, file, archives_cmp.readerCallback(), archives_cmp.skipCallback(), archives_cmp.writerCallback())
          standard.assert(document.binary\cmp_write_array(@writer, 2))
          standard.assert(document.binary\cmp_write_integer(@writer, -7))
          standard.assert(document.binary\cmp_write_str(@writer, "ok", 2))
          standard.rewind(file)
          document.binary\cmp_init(@reader, file, archives_cmp.readerCallback(), archives_cmp.skipCallback(), archives_cmp.writerCallback())
          standard.assert(document.binary\cmp_read_array(@reader, @count) && count = 2)
          standard.assert(document.binary\cmp_read_int(@reader, @number) && number = -7)
          standard.assert(document.binary\cmp_read_str(@reader, @text[0], @capacity) && capacity = 2 && standard.strcmp(@text[0], "ok") = 0)
          standard.assert(standard.fclose(file) = 0)
          standard.puts("MessagePack: [-7, ok]")
          return: 0
  ```

  Повторное чтение проверяет длину массива, целое и строку. При чтении строки размер буфера передаётся на вход и заменяется фактической длиной без завершающего нуля.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cmp_messagepack.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_cmp_messagepack.lm3&lang=ru&ref=main#line-1)

- [`document.binary\cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L1855)

  **Форма вызова [`cmp_write_array16`](../../docs/core_catalog/bindings/document.lm2#L1855):**

  ```lm2
  document.binary\cmp\cmp_write_array16(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1266)

  Источник: [cmp.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-439) · [LMX adapter: document.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1847)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_aa08e38259e058c3).

  <a id="reading-method-capi_aa08e38259e058c3"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

- [`document.binary\cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L1911)

  **Форма вызова [`cmp_write_array32`](../../docs/core_catalog/bindings/document.lm2#L1911):**

  ```lm2
  document.binary\cmp\cmp_write_array32(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1279)

  Источник: [cmp.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-440) · [LMX adapter: document.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c7c04a6f37dcd583).

  <a id="reading-method-capi_c7c04a6f37dcd583"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `dNum`, `fNum`, `b`, `nNum`, `uNum` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `uPos` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uTagRequirement` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `Mantissa`, `nBase2Exponent`, `nBase10Exponent`, `bIsNegative`, `BigNumber` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |

- [`document.binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L12629)

  Вместо этого используйте QCBOREncode_AddTBigFloat().

  **Форма вызова [`QCBOREncode_AddBigFloat`](../../docs/core_catalog/bindings/document.lm2#L12629):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBigFloat(input_pCtx input_nMantissa input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3527) · [LMX adapter: document.lm2:12621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12621)

  Источник: [qcbor_encode.h:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2366) · [LMX adapter: document.lm2:12621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12621) · [qcbor_encode.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2368) · [LMX adapter: document.lm2:12621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12621)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8c3310b3d1c98fb6).

  <a id="reading-method-capi_8c3310b3d1c98fb6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L11321)

  Вместо этого используйте QCBOREncode_AddTBigFloatBigNum().

  **Форма вызова [`QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L11321):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBigFloatBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3620) · [LMX adapter: document.lm2:11310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11310)

  Источник: [qcbor_encode.h:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2386) · [LMX adapter: document.lm2:11310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11310) · [qcbor_encode.h:2388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2388) · [LMX adapter: document.lm2:11310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11310)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8db36298ed9b31f1).

  <a id="reading-method-capi_8db36298ed9b31f1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L12929)

  Добавьте стандартное boolean значение.

  **Форма вызова [`QCBOREncode_AddBool`](../../docs/core_catalog/bindings/document.lm2#L12929):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBool(input_pCtx input_b)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4068) · [LMX adapter: document.lm2:12921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12921)

  Источник: [qcbor_encode.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1540) · [LMX adapter: document.lm2:12921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12921) · [qcbor_encode.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1551) · [LMX adapter: document.lm2:12921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12921)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8163573b9a7410f4).

  <a id="reading-method-capi_8163573b9a7410f4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L12617)

  Вместо этого используйте QCBOREncode_AddTDecimalFraction().

  **Форма вызова [`QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L12617):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDecimalFraction(input_pCtx input_nMantissa input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3346) · [LMX adapter: document.lm2:12609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12609)

  Источник: [qcbor_encode.h:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2323) · [LMX adapter: document.lm2:12609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12609) · [qcbor_encode.h:2325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2325) · [LMX adapter: document.lm2:12609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12609)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_de03b68b2e90f32d).

  <a id="reading-method-capi_de03b68b2e90f32d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L11306)

  Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNum().

  **Форма вызова [`QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L11306):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDecimalFractionBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3438) · [LMX adapter: document.lm2:11295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11295)

  Источник: [qcbor_encode.h:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2343) · [LMX adapter: document.lm2:11295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11295) · [qcbor_encode.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2345) · [LMX adapter: document.lm2:11295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11295)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_67abd936248ab31a).

  <a id="reading-method-capi_67abd936248ab31a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L12224)

  Добавьте число с плавающей запятой точностью double к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddDouble`](../../docs/core_catalog/bindings/document.lm2#L12224):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDouble(input_pCtx input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2831) · [LMX adapter: document.lm2:12204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204)

  Источник: [qcbor_encode.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-630) · [LMX adapter: document.lm2:12204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204) · [qcbor_encode.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-667) · [LMX adapter: document.lm2:12204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_22e9f0f1c56f8760).

  <a id="reading-method-capi_22e9f0f1c56f8760"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12233)

  Добавьте число с плавающей запятой точностью double без предпочтительной кодировки.

  **Форма вызова [`QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12233):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDoubleNoPreferred(input_pCtx input_dNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2814) · [LMX adapter: document.lm2:12204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204)

  Источник: [qcbor_encode.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-699) · [LMX adapter: document.lm2:12204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204) · [qcbor_encode.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-714) · [LMX adapter: document.lm2:12204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_44f541a9cdb257ab).

  <a id="reading-method-capi_44f541a9cdb257ab"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L12248)

  Добавьте число single precision с плавающей запятой к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddFloat`](../../docs/core_catalog/bindings/document.lm2#L12248):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddFloat(input_pCtx input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2866) · [LMX adapter: document.lm2:12238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

  Источник: [qcbor_encode.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-676) · [LMX adapter: document.lm2:12238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238) · [qcbor_encode.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-690) · [LMX adapter: document.lm2:12238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_599b14a0d22fed9c).

  <a id="reading-method-capi_599b14a0d22fed9c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12257)

  Добавьте число с плавающей запятой single precision без предпочтительной кодировки.

  **Форма вызова [`QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/bindings/document.lm2#L12257):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddFloatNoPreferred(input_pCtx input_fNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2822) · [LMX adapter: document.lm2:12238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

  Источник: [qcbor_encode.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-723) · [LMX adapter: document.lm2:12238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238) · [qcbor_encode.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-738) · [LMX adapter: document.lm2:12238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f8379f8076741be0).

  <a id="reading-method-capi_f8379f8076741be0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L12342)

  Добавьте битовое integer 64 со знаком в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddInt64`](../../docs/core_catalog/bindings/document.lm2#L12342):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddInt64(input_pCtx input_nNum)
  ```

  **Реализация C:** [qcbor_encode.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-585)

  Источник: [qcbor_encode.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-489) · [LMX adapter: document.lm2:12319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12319) · [qcbor_encode.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-530) · [LMX adapter: document.lm2:12319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12319)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7d4a38de93f55aba).

  <a id="reading-method-capi_7d4a38de93f55aba"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L11176)

  Вместо этого используйте QCBOREncode_AddTNegativeBignum().

  **Форма вызова [`QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L11176):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddNegativeBignum(input_pCtx input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3266) · [LMX adapter: document.lm2:11169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169)

  Источник: [qcbor_encode.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2308) · [LMX adapter: document.lm2:11169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169) · [qcbor_encode.h:2310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2310) · [LMX adapter: document.lm2:11169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3ae51b14838e83af).

  <a id="reading-method-capi_3ae51b14838e83af"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L11183)

  Вместо этого используйте QCBOREncode_AddTPositiveBignum().

  **Форма вызова [`QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L11183):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddPositiveBignum(input_pCtx input_BigNumber)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3206) · [LMX adapter: document.lm2:11169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169)

  Источник: [qcbor_encode.h:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2292) · [LMX adapter: document.lm2:11169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169) · [qcbor_encode.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2294) · [LMX adapter: document.lm2:11169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e9d11a8d13690ba7).

  <a id="reading-method-capi_e9d11a8d13690ba7"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13408)

  Добавьте большое число с плавающей запятой к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTBigFloat`](../../docs/core_catalog/bindings/document.lm2#L13408):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTBigFloat(input_pCtx input_uTagRequirement input_nMantissa input_nBase2Exponent)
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

  **Реализация в заголовке:** [qcbor_encode.h:3485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3485) · [LMX adapter: document.lm2:13392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13392)

  Источник: [qcbor_encode.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1171) · [LMX adapter: document.lm2:13392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13392) · [qcbor_encode.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1209) · [LMX adapter: document.lm2:13392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13392)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b7ba66835d6933f7).

  <a id="reading-method-capi_b7ba66835d6933f7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L13293)

  Добавьте в закодированный вывод большое число с плавающей запятой и большой мантиссой.

  **Форма вызова [`QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/bindings/document.lm2#L13293):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTBigFloatBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3566) · [LMX adapter: document.lm2:13277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13277)

  Источник: [qcbor_encode.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1229) · [LMX adapter: document.lm2:13277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13277) · [qcbor_encode.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1251) · [LMX adapter: document.lm2:13277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13277)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6ed93b9ce87ba9bb).

  <a id="reading-method-capi_6ed93b9ce87ba9bb"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13388)

  Добавьте десятичную дробь к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L13388):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDecimalFraction(input_pCtx input_uTagRequirement input_nMantissa input_nBase10Exponent)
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

  **Реализация в заголовке:** [qcbor_encode.h:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3298) · [LMX adapter: document.lm2:13373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13373)

  Источник: [qcbor_encode.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1067) · [LMX adapter: document.lm2:13373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13373) · [qcbor_encode.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1108) · [LMX adapter: document.lm2:13373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13373)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5541db1b82b5e91a).

  <a id="reading-method-capi_5541db1b82b5e91a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L13273)

  Добавьте десятичную дробь с большой мантиссой к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/bindings/document.lm2#L13273):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDecimalFractionBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3385) · [LMX adapter: document.lm2:13256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13256)

  Источник: [qcbor_encode.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1128) · [LMX adapter: document.lm2:13256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13256) · [qcbor_encode.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1149) · [LMX adapter: document.lm2:13256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13256)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_36cba87e48d12ce3).

  <a id="reading-method-capi_36cba87e48d12ce3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L13182)

  Добавьте отрицательное большое число к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/bindings/document.lm2#L13182):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTNegativeBignum(input_pCtx input_uTagRequirement input_BigNumber)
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

  **Реализация в заголовке:** [qcbor_encode.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3235) · [LMX adapter: document.lm2:13173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173)

  Источник: [qcbor_encode.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1026) · [LMX adapter: document.lm2:13173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173) · [qcbor_encode.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1049) · [LMX adapter: document.lm2:13173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_469a5eb2fc0558ed).

  <a id="reading-method-capi_469a5eb2fc0558ed"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L13190)

  Добавьте положительное большое число к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/bindings/document.lm2#L13190):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTPositiveBignum(input_pCtx input_uTagRequirement input_BigNumber)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.
  BigNumber представляет собой integer произвольной точности в сетевом/обратном byte order.  Первый byte является самым значимым.

  Он закодирован как основной type CBOR 2, двоичная string, возможно, с тегом `CBOR_TAG_POS_BIGNUM`. См. [RFC 8949 раздел 3.4.3]
  (https://www.rfc-editor.org/rfc/rfc8949.html#section-3.4.3). . Никакая обработка, такая как удаление ведущих нулей, не выполняется.

  RFC 8949 Предпочтительная сериализация требует, чтобы большие числа, которые помещаются в integer, были закодированы как integer. Это не выполняется.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3175) · [LMX adapter: document.lm2:13173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173)

  Источник: [qcbor_encode.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-987) · [LMX adapter: document.lm2:13173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173) · [qcbor_encode.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1009) · [LMX adapter: document.lm2:13173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5c76516daae9f2c8).

  <a id="reading-method-capi_5c76516daae9f2c8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L13059)

  Добавьте unsigned 64-битное integer к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddUInt64`](../../docs/core_catalog/bindings/document.lm2#L13059):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddUInt64(input_pCtx input_uNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  INT64_MAX и меньше, чем `UINT64_MAX.`. В противном случае QCBOREncode_AddInt64() будет работать нормально.

  Обработка ошибок такая же, как и для QCBOREncode_AddInt64().

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:2709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2709) · [LMX adapter: document.lm2:13051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13051)

  Источник: [qcbor_encode.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-539) · [LMX adapter: document.lm2:13051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13051) · [qcbor_encode.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-554) · [LMX adapter: document.lm2:13051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13051)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_bfb5b767ddb4cd21).

  <a id="reading-method-capi_bfb5b767ddb4cd21"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L12108)

  Полуприватная function для добавления double с предпочтительной кодировкой. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/bindings/document.lm2#L12108):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Private_AddPreferredDouble(input_pMe input_dNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Полуприватный method добавления double с использованием предпочтительной кодировки.

  </details>

  **Реализация C:** [qcbor_encode.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-653)

  Источник: [qcbor_encode.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-643) · [qcbor_encode.h:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2569) · [LMX adapter: document.lm2:12100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12100)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a8b3ab26eaa1c3a4).

  <a id="reading-method-capi_a8b3ab26eaa1c3a4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L12121)

  Полуприватная function для добавления float с предпочтительной кодировкой. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/bindings/document.lm2#L12121):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Private_AddPreferredFloat(input_pMe input_fNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Полуприватный method добавления float с использованием предпочтительной кодировки.

  </details>

  **Реализация C:** [qcbor_encode.c:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-670)

  Источник: [qcbor_encode.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-660) · [qcbor_encode.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2574) · [LMX adapter: document.lm2:12113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12113)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_26edc01e051e9057).

  <a id="reading-method-capi_26edc01e051e9057"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L13662)

  Добавьте `double` к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendDouble`](../../docs/core_catalog/bindings/document.lm2#L13662):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_AppendDouble(input_pUOutBuf input_d)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2234) · [LMX adapter: document.lm2:13654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13654)

  Источник: [UsefulBuf.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1235) · [LMX adapter: document.lm2:13654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13654) · [UsefulBuf.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1246) · [LMX adapter: document.lm2:13654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13654)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_43b50ed29bf0b49d).

  <a id="reading-method-capi_43b50ed29bf0b49d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L13691)

  Добавьте `float` к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendFloat`](../../docs/core_catalog/bindings/document.lm2#L13691):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_AppendFloat(input_pUOutBuf input_f)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2227) · [LMX adapter: document.lm2:13683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13683)

  Источник: [UsefulBuf.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1220) · [LMX adapter: document.lm2:13683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13683) · [UsefulBuf.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1231) · [LMX adapter: document.lm2:13683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13683)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_92ff907c5b7ee3e9).

  <a id="reading-method-capi_92ff907c5b7ee3e9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L13749)

  Добавьте integer к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUint16`](../../docs/core_catalog/bindings/document.lm2#L13749):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_AppendUint16(input_pUOutBuf input_uInteger16)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2206) · [LMX adapter: document.lm2:13740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13740)

  Источник: [UsefulBuf.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1174) · [LMX adapter: document.lm2:13740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13740) · [UsefulBuf.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1185) · [LMX adapter: document.lm2:13740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13740)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_020a5200f25c469d).

  <a id="reading-method-capi_020a5200f25c469d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L13779)

  Добавьте integer к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUint32`](../../docs/core_catalog/bindings/document.lm2#L13779):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_AppendUint32(input_pUOutBuf input_uInteger32)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2212) · [LMX adapter: document.lm2:13770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13770)

  Источник: [UsefulBuf.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1189) · [LMX adapter: document.lm2:13770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13770) · [UsefulBuf.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1200) · [LMX adapter: document.lm2:13770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13770)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a5e96707dee58d99).

  <a id="reading-method-capi_a5e96707dee58d99"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L13809)

  Добавьте integer к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUint64`](../../docs/core_catalog/bindings/document.lm2#L13809):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_AppendUint64(input_pUOutBuf input_uInteger64)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2219) · [LMX adapter: document.lm2:13800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13800)

  Источник: [UsefulBuf.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1204) · [LMX adapter: document.lm2:13800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13800) · [UsefulBuf.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1215) · [LMX adapter: document.lm2:13800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13800)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_43f3c6950eea39d3).

  <a id="reading-method-capi_43f3c6950eea39d3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L13678)

  Вставьте `double` в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertDouble`](../../docs/core_catalog/bindings/document.lm2#L13678):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_InsertDouble(input_pUOutBuf input_d input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2162) · [LMX adapter: document.lm2:13667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13667)

  Источник: [UsefulBuf.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1105) · [LMX adapter: document.lm2:13667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13667) · [UsefulBuf.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1117) · [LMX adapter: document.lm2:13667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13667)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a9bb2aaad58365c0).

  <a id="reading-method-capi_a9bb2aaad58365c0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L13707)

  Вставьте `float` в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertFloat`](../../docs/core_catalog/bindings/document.lm2#L13707):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_InsertFloat(input_pUOutBuf input_f input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2154) · [LMX adapter: document.lm2:13696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13696)

  Источник: [UsefulBuf.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1088) · [LMX adapter: document.lm2:13696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13696) · [UsefulBuf.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1100) · [LMX adapter: document.lm2:13696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13696)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6c88abef91a03ab9).

  <a id="reading-method-capi_6c88abef91a03ab9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L13765)

  Вставьте битовое integer 16 в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUint16`](../../docs/core_catalog/bindings/document.lm2#L13765):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_InsertUint16(input_pUOutBuf input_uInteger16 input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2027) · [LMX adapter: document.lm2:13754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13754)

  Источник: [UsefulBuf.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1036) · [LMX adapter: document.lm2:13754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13754) · [UsefulBuf.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1048) · [LMX adapter: document.lm2:13754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13754)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_623b83dc39a1f833).

  <a id="reading-method-capi_623b83dc39a1f833"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L13795)

  Вставьте битовое integer 32 в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUint32`](../../docs/core_catalog/bindings/document.lm2#L13795):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_InsertUint32(input_pUOutBuf input_uInteger32 input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2059) · [LMX adapter: document.lm2:13784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13784)

  Источник: [UsefulBuf.h:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1053) · [LMX adapter: document.lm2:13784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13784) · [UsefulBuf.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1065) · [LMX adapter: document.lm2:13784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13784)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b33894a3c4c3c0b3).

  <a id="reading-method-capi_b33894a3c4c3c0b3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L13825)

  Вставьте битовое integer 64 в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUint64`](../../docs/core_catalog/bindings/document.lm2#L13825):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_InsertUint64(input_pUOutBuf input_uInteger64 input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2093) · [LMX adapter: document.lm2:13814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13814)

  Источник: [UsefulBuf.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1070) · [LMX adapter: document.lm2:13814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13814) · [UsefulBuf.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1082) · [LMX adapter: document.lm2:13814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13814)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_931f2cbf7894f92a).

  <a id="reading-method-capi_931f2cbf7894f92a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L15589)

  **Форма вызова [`cbor_encode_boolean`](../../docs/core_catalog/bindings/document.lm2#L15589):**

  ```lm2
  document.binary\tinycbor\cbor_encode_boolean(input_encoder input_value)
  ```

  **Реализация в заголовке:** [cbor.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-255) · [LMX adapter: document.lm2:15582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15582)

  Источник: [cbor.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-255) · [LMX adapter: document.lm2:15582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15582)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_fd9b235559a8a400).

  <a id="reading-method-capi_fd9b235559a8a400"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L15546)

  **Форма вызова [`cbor_encode_double`](../../docs/core_catalog/bindings/document.lm2#L15546):**

  ```lm2
  document.binary\tinycbor\cbor_encode_double(input_encoder input_value)
  ```

  **Реализация в заголовке:** [cbor.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-267) · [LMX adapter: document.lm2:15539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15539)

  Источник: [cbor.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-267) · [LMX adapter: document.lm2:15539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15539)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2ec45fef08afa3c8).

  <a id="reading-method-capi_2ec45fef08afa3c8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L15558)

  **Форма вызова [`cbor_encode_float`](../../docs/core_catalog/bindings/document.lm2#L15558):**

  ```lm2
  document.binary\tinycbor\cbor_encode_float(input_encoder input_value)
  ```

  **Реализация в заголовке:** [cbor.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-265) · [LMX adapter: document.lm2:15551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15551)

  Источник: [cbor.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-265) · [LMX adapter: document.lm2:15551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15551)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_667e2f5d3be5a8fa).

  <a id="reading-method-capi_667e2f5d3be5a8fa"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L15564)

  **Форма вызова [`cbor_encode_float_as_half_float`](../../docs/core_catalog/bindings/document.lm2#L15564):**

  ```lm2
  document.binary\tinycbor\cbor_encode_float_as_half_float(input_encoder input_value)
  ```

  **Реализация C:** [cborencoder_float.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder_float.c&lang=ru#line-32)

  Источник: [cbor.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-264) · [LMX adapter: document.lm2:15551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15551)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_5ad9e83294d022bc).

  <a id="reading-method-capi_5ad9e83294d022bc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L15460)

  Добавляет значение с плавающей запятой type `fpType`, на которое указывает значение \a, к stream CBOR, предоставленному `encoder.`. Значение `fpType` должно быть одним из CborHalfFloatType, CborFloatType или CborDoubleType, в противном случае поведение этой function не определено.

  **Форма вызова [`cbor_encode_floating_point`](../../docs/core_catalog/bindings/document.lm2#L15460):**

  ```lm2
  document.binary\tinycbor\cbor_encode_floating_point(input_encoder input_fpType input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function полезна для кода, который должен передавать значения с плавающей запятой, но не желает иметь фактический код с плавающей запятой.

  са: cbor_encode_half_float, cbor_encode_float_as_half_float, cbor_encode_float, cbor_encode_double

  </details>

  **Реализация C:** [cborencoder.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-409)

  Источник: [cborencoder.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-398) · [cbor.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-252) · [LMX adapter: document.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15447)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_7a72603aae96a3cf).

  <a id="reading-method-capi_7a72603aae96a3cf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L15534)

  **Форма вызова [`cbor_encode_half_float`](../../docs/core_catalog/bindings/document.lm2#L15534):**

  ```lm2
  document.binary\tinycbor\cbor_encode_half_float(input_encoder input_value)
  ```

  **Реализация в заголовке:** [cbor.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-262) · [LMX adapter: document.lm2:15526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15526)

  Источник: [cbor.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-262) · [LMX adapter: document.lm2:15526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15526)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_516d0e40f68be172).

  <a id="reading-method-capi_516d0e40f68be172"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`document.binary\cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L15577)

  Добавляет подписанное битовое integer 64 `value` к stream CBOR, предоставленному кодировщиком.

  **Форма вызова [`cbor_encode_int`](../../docs/core_catalog/bindings/document.lm2#L15577):**

  ```lm2
  document.binary\tinycbor\cbor_encode_int(input_encoder input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: cbor_encode_negative_int, cbor_encode_uint

  </details>

  **Реализация C:** [cborencoder.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-372)

  Источник: [cborencoder.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-366) · [cbor.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-244) · [LMX adapter: document.lm2:15569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15569)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_870a3e6cf75adef5).

  <a id="reading-method-capi_870a3e6cf75adef5"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L15675)

  Добавляет отрицательное integer 64, абсолютное значение которого равно \a absolute_value, к stream CBOR, предоставленному `encoder.`.

  **Форма вызова [`cbor_encode_negative_int`](../../docs/core_catalog/bindings/document.lm2#L15675):**

  ```lm2
  document.binary\tinycbor\cbor_encode_negative_int(input_encoder input_absolute_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если значение `absolute_value` равно нулю, эта function кодирует -2^64.

  са: cbor_encode_uint, cbor_encode_int

  </details>

  **Реализация C:** [cborencoder.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-361)

  Источник: [cborencoder.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-353) · [cbor.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-245) · [LMX adapter: document.lm2:15665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15665)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_804ef0db8e4520bf).

  <a id="reading-method-capi_804ef0db8e4520bf"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L15687)

  Добавляет unsigned битовое integer 64 `value` к stream CBOR, предоставленному кодировщиком.

  **Форма вызова [`cbor_encode_uint`](../../docs/core_catalog/bindings/document.lm2#L15687):**

  ```lm2
  document.binary\tinycbor\cbor_encode_uint(input_encoder input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: cbor_encode_negative_int, cbor_encode_int

  </details>

  **Реализация C:** [cborencoder.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-348)

  Источник: [cborencoder.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-342) · [cbor.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-243) · [LMX adapter: document.lm2:15679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15679)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0b001572144f2387).

  <a id="reading-method-capi_0b001572144f2387"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L1120)

  Записывает boolean значение в серверную часть

  **Форма вызова [`cmp_write_bool`](../../docs/core_catalog/bindings/document.lm2#L1120):**

  ```lm2
  document.binary\cmp\cmp_write_bool(input_ctx input_b)
  ```

  <a id="worked-capi_b784a2e284b05fc3"></a>
  **Пример на LMX · `cmp_write_bool`**

  Сохраним ответ `cmp_write_bool` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document.binary\cmp\cmp_write_bool(ctx b)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [cmp.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1006)

  Источник: [cmp.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-173) · [LMX adapter: document.lm2:1111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1111) · [cmp.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-174) · [LMX adapter: document.lm2:1111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1111)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b784a2e284b05fc3).

  <a id="reading-method-capi_b784a2e284b05fc3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L796)

  Записывает значение с плавающей запятой (одинарной точности или точности double) на серверную часть.

  **Форма вызова [`cmp_write_decimal`](../../docs/core_catalog/bindings/document.lm2#L796):**

  ```lm2
  document.binary\cmp\cmp_write_decimal(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-983)

  Источник: [cmp.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-156) · [LMX adapter: document.lm2:787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-787) · [cmp.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-161) · [LMX adapter: document.lm2:787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-787)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_28824b8a4487b1d1).

  <a id="reading-method-capi_28824b8a4487b1d1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L803)

  **Форма вызова [`cmp_write_double`](../../docs/core_catalog/bindings/document.lm2#L803):**

  ```lm2
  document.binary\cmp\cmp_write_double(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-964)

  Источник: [cmp.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-419) · [LMX adapter: document.lm2:787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-787)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_bcd5e61b1a8445df).

  <a id="reading-method-capi_bcd5e61b1a8445df"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `encoder`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `data`, `Bytes`, `szString`, `string`, `value`, `uNum`, `Text` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `size`, `len`, `slen`, `length`, `uPos`, `uStart` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `type`, `uTagRequirement`, `uTag`, `tag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |

- [`document.binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L11158)

  Вместо этого используйте QCBOREncode_AddTB64Text().

  **Форма вызова [`QCBOREncode_AddB64Text`](../../docs/core_catalog/bindings/document.lm2#L11158):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddB64Text(input_pCtx input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3750) · [LMX adapter: document.lm2:11151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151)

  Источник: [qcbor_encode.h:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2422) · [LMX adapter: document.lm2:11151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151) · [qcbor_encode.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2424) · [LMX adapter: document.lm2:11151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a616d2201b55f6ca).

  <a id="reading-method-capi_a616d2201b55f6ca"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L11165)

  Вместо этого используйте QCBOREncode_AddTB64URLText().

  **Форма вызова [`QCBOREncode_AddB64URLText`](../../docs/core_catalog/bindings/document.lm2#L11165):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddB64URLText(input_pCtx input_B64Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3805) · [LMX adapter: document.lm2:11151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151)

  Источник: [qcbor_encode.h:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2434) · [LMX adapter: document.lm2:11151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151) · [qcbor_encode.h:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2436) · [LMX adapter: document.lm2:11151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_64240c88dd3bdd07).

  <a id="reading-method-capi_64240c88dd3bdd07"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11194)

  Вместо этого используйте QCBOREncode_AddTBinaryUUID().

  **Форма вызова [`QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11194):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBinaryUUID(input_pCtx input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3149) · [LMX adapter: document.lm2:11187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

  Источник: [qcbor_encode.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2280) · [LMX adapter: document.lm2:11187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187) · [qcbor_encode.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2282) · [LMX adapter: document.lm2:11187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b3c4a47ced47db59).

  <a id="reading-method-capi_b3c4a47ced47db59"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L11203)

  Добавьте string byte в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddBytes`](../../docs/core_catalog/bindings/document.lm2#L11203):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBytes(input_pCtx input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3042) · [LMX adapter: document.lm2:11187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

  Источник: [qcbor_encode.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-868) · [LMX adapter: document.lm2:11187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187) · [qcbor_encode.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-882) · [LMX adapter: document.lm2:11187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_123eb2a2fe9749e8).

  <a id="reading-method-capi_123eb2a2fe9749e8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L11218)

  Полуприватный method, позволяющий добавить только type и длину байтовой string.

  **Форма вызова [`QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/bindings/document.lm2#L11218):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddBytesLenOnly(input_pCtx input_Bytes)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3092) · [LMX adapter: document.lm2:11187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

  Источник: [qcbor_encode.h:2637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2637) · [LMX adapter: document.lm2:11187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187) · [qcbor_encode.h:2662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2662) · [LMX adapter: document.lm2:11187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_da18987150e50bfc).

  <a id="reading-method-capi_da18987150e50bfc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L12269)

  Вместо этого используйте QCBOREncode_AddTDateEpoch().

  **Форма вызова [`QCBOREncode_AddDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L12269):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDateEpoch(input_pCtx input_nDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2984) · [LMX adapter: document.lm2:12262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12262)

  Источник: [qcbor_encode.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2264) · [LMX adapter: document.lm2:12262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12262) · [qcbor_encode.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2266) · [LMX adapter: document.lm2:12262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12262)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e7c7fa8af9fc6ed3).

  <a id="reading-method-capi_e7c7fa8af9fc6ed3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L11333)

  Вместо этого используйте QCBOREncode_AddTDateString().

  **Форма вызова [`QCBOREncode_AddDateString`](../../docs/core_catalog/bindings/document.lm2#L11333):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddDateString(input_pCtx input_szDate)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3972) · [LMX adapter: document.lm2:11326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11326)

  Источник: [qcbor_encode.h:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2482) · [LMX adapter: document.lm2:11326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11326) · [qcbor_encode.h:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2484) · [LMX adapter: document.lm2:11326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11326)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_552b731ae8681f2c).

  <a id="reading-method-capi_552b731ae8681f2c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L11245)

  Вместо этого используйте QCBOREncode_AddTMIMEData().

  **Форма вызова [`QCBOREncode_AddMIMEData`](../../docs/core_catalog/bindings/document.lm2#L11245):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddMIMEData(input_pCtx input_MIMEData)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3918) · [LMX adapter: document.lm2:11238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11238)

  Источник: [qcbor_encode.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2466) · [LMX adapter: document.lm2:11238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11238) · [qcbor_encode.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2468) · [LMX adapter: document.lm2:11238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11238)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2825120695121111).

  <a id="reading-method-capi_2825120695121111"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L14087)

  Добавьте NULL к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddNULL`](../../docs/core_catalog/bindings/document.lm2#L14087):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddNULL(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4099) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1560) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1573) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_50773885ba193c4d).

  <a id="reading-method-capi_50773885ba193c4d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L11439)

  Добавьте текстовую string UTF-8  к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddSZString`](../../docs/core_catalog/bindings/document.lm2#L11439):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddSZString(input_pCtx input_szString)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2772) · [LMX adapter: document.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11432)

  Источник: [qcbor_encode.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-611) · [LMX adapter: document.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11432) · [qcbor_encode.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-620) · [LMX adapter: document.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11432)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ae049ff88c80597f).

  <a id="reading-method-capi_ae049ff88c80597f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L12165)

  Добавьте простое значение.

  **Форма вызова [`QCBOREncode_AddSimple`](../../docs/core_catalog/bindings/document.lm2#L12165):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddSimple(input_pCtx input_uNum)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4027) · [LMX adapter: document.lm2:12153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12153)

  Источник: [qcbor_encode.h:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1606) · [LMX adapter: document.lm2:12153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12153) · [qcbor_encode.h:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1625) · [LMX adapter: document.lm2:12153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12153)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_11786bd6aa0f684a).

  <a id="reading-method-capi_11786bd6aa0f684a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L13159)

  Добавьте текст в кодировке Base64 в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddTB64Text`](../../docs/core_catalog/bindings/document.lm2#L13159):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTB64Text(input_pCtx input_uTagRequirement input_B64Text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3719) · [LMX adapter: document.lm2:13148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148)

  Источник: [qcbor_encode.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1313) · [LMX adapter: document.lm2:13148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148) · [qcbor_encode.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1328) · [LMX adapter: document.lm2:13148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9c53e670c0032226).

  <a id="reading-method-capi_9c53e670c0032226"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L13169)

  Добавьте данные в кодировке base64url в закодированный вывод.

  **Форма вызова [`QCBOREncode_AddTB64URLText`](../../docs/core_catalog/bindings/document.lm2#L13169):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTB64URLText(input_pCtx input_uTagRequirement input_B64Text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.
  CBOR_TAG_B64URL  указывает, что текстовая string имеет кодировку Base64url.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3774) · [LMX adapter: document.lm2:13148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148)

  Источник: [qcbor_encode.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1345) · [LMX adapter: document.lm2:13148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148) · [qcbor_encode.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1361) · [LMX adapter: document.lm2:13148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b4d69e1d64986e22).

  <a id="reading-method-capi_b4d69e1d64986e22"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13205)

  Добавьте двоичный код UUID к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L13205):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTBinaryUUID(input_pCtx input_uTagRequirement input_Bytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3118) · [LMX adapter: document.lm2:13194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13194)

  Источник: [qcbor_encode.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-954) · [LMX adapter: document.lm2:13194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13194) · [qcbor_encode.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-970) · [LMX adapter: document.lm2:13194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13194)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3553f495834444ec).

  <a id="reading-method-capi_3553f495834444ec"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L13351)

  Добавьте дату на основе эпохи.

  **Форма вызова [`QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/bindings/document.lm2#L13351):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDateEpoch(input_pCtx input_uTagRequirement input_nDate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2953) · [LMX adapter: document.lm2:13332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13332)

  Источник: [qcbor_encode.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-775) · [LMX adapter: document.lm2:13332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13332) · [qcbor_encode.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-810) · [LMX adapter: document.lm2:13332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13332)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_65e617a5631f727e).

  <a id="reading-method-capi_65e617a5631f727e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L13313)

  Добавьте string RFC 3339 date.

  **Форма вызова [`QCBOREncode_AddTDateString`](../../docs/core_catalog/bindings/document.lm2#L13313):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDateString(input_pCtx input_uTagRequirement input_szDate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3941) · [LMX adapter: document.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298)

  Источник: [qcbor_encode.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1456) · [LMX adapter: document.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298) · [qcbor_encode.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1480) · [LMX adapter: document.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ee6cb086fff05157).

  <a id="reading-method-capi_ee6cb086fff05157"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L13368)

  Добавьте дату отсчета дней на основе эпохи.

  **Форма вызова [`QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/bindings/document.lm2#L13368):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDaysEpoch(input_pCtx input_uTagRequirement input_nDays)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3010) · [LMX adapter: document.lm2:13355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13355)

  Источник: [qcbor_encode.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-830) · [LMX adapter: document.lm2:13355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13355) · [qcbor_encode.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-849) · [LMX adapter: document.lm2:13355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13355)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ebd59f7fcb0761ea).

  <a id="reading-method-capi_ebd59f7fcb0761ea"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L13327)

  Добавьте string только с датой.

  **Форма вызова [`QCBOREncode_AddTDaysString`](../../docs/core_catalog/bindings/document.lm2#L13327):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTDaysString(input_pCtx input_uTagRequirement input_szDate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3995) · [LMX adapter: document.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298)

  Источник: [qcbor_encode.h:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1497) · [LMX adapter: document.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298) · [qcbor_encode.h:1523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1523) · [LMX adapter: document.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f0a3b53923ac2f85).

  <a id="reading-method-capi_f0a3b53923ac2f85"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L13220)

  MIME закодированные данные на закодированный вывод.

  **Форма вызова [`QCBOREncode_AddTMIMEData`](../../docs/core_catalog/bindings/document.lm2#L13220):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTMIMEData(input_pCtx input_uTagRequirement input_MIMEData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.
  CBOR_TAG_BINARY_MIME , указывающая, что строка представляет собой данные MIME.  В результате выводится тег 257, а не тег 36, поскольку он может содержать любой type двоичного файла MIME, bit 7, bit 8, цитируемый-печатный и base64, где тег 36 не может.

  Предыдущие версии QCBOR, те, что были до быстрого декодирования, выводили тег 36. Декодирование поддерживает оба тега 36 и 257.  (если необходимо старое поведение с тегом 36, скопируйте встроенные function ниже и измените номер тега).

  См. также QCBORDecode_GetMIMEMessage() и QCBOR_TYPE_BINARY_MIME.

  Это не переводит окончания строк. См. QCBOREncode_AddText() для обсуждения окончания строк в CBOR.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3887) · [LMX adapter: document.lm2:13209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13209)

  Источник: [qcbor_encode.h:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1410) · [LMX adapter: document.lm2:13209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13209) · [qcbor_encode.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1439) · [LMX adapter: document.lm2:13209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13209)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f776ee8e2d65153d).

  <a id="reading-method-capi_f776ee8e2d65153d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L13251)

  Добавьте текст URI к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddTURI`](../../docs/core_catalog/bindings/document.lm2#L13251):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTURI(input_pCtx input_uTagRequirement input_URI)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3664) · [LMX adapter: document.lm2:13239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13239)

  Источник: [qcbor_encode.h:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1276) · [LMX adapter: document.lm2:13239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13239) · [qcbor_encode.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1296) · [LMX adapter: document.lm2:13239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13239)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cdd691ed25ea22df).

  <a id="reading-method-capi_cdd691ed25ea22df"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L13077)

  Добавьте номер тега.

  **Форма вызова [`QCBOREncode_AddTag`](../../docs/core_catalog/bindings/document.lm2#L13077):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTag(input_pCtx input_uTag)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2803) · [LMX adapter: document.lm2:13063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13063)

  Источник: [qcbor_encode.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-748) · [LMX adapter: document.lm2:13063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13063) · [qcbor_encode.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-772) · [LMX adapter: document.lm2:13063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13063)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9c30bd0346293e21).

  <a id="reading-method-capi_9c30bd0346293e21"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L11279)

  Добавьте текстовую string UTF-8  к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddText`](../../docs/core_catalog/bindings/document.lm2#L11279):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddText(input_pCtx input_Text)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2741) · [LMX adapter: document.lm2:11260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11260)

  Источник: [qcbor_encode.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-563) · [LMX adapter: document.lm2:11260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11260) · [qcbor_encode.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-602) · [LMX adapter: document.lm2:11260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11260)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_03cbea4c681446d9).

  <a id="reading-method-capi_03cbea4c681446d9"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L11290)

  Вместо этого используйте QCBOREncode_AddTURI().

  **Форма вызова [`QCBOREncode_AddURI`](../../docs/core_catalog/bindings/document.lm2#L11290):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddURI(input_pCtx input_URI)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3695) · [LMX adapter: document.lm2:11283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11283)

  Источник: [qcbor_encode.h:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2410) · [LMX adapter: document.lm2:11283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11283) · [qcbor_encode.h:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2412) · [LMX adapter: document.lm2:11283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11283)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6c9e7ce7c1aacb3c).

  <a id="reading-method-capi_6c9e7ce7c1aacb3c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14115)

  Укажите начало закодированного CBOR, которое нужно обернуть в bstr.

  **Форма вызова [`QCBOREncode_BstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14115):**

  ```lm2
  document.binary\qcbor\QCBOREncode_BstrWrap(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4291) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1845) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1877) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7c62738cdbecb7e2).

  <a id="reading-method-capi_7c62738cdbecb7e2"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14124)

  Отменить перенос string byte.

  **Форма вызова [`QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/bindings/document.lm2#L14124):**

  ```lm2
  document.binary\qcbor\QCBOREncode_CancelBstrWrap(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_CANNOT_CANCEL.

  Открытая function для отмены переноса bstr. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-967)

  Источник: [qcbor_encode.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-963) · [qcbor_encode.h:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1928) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1ac16fb0aea0aec7).

  <a id="reading-method-capi_1ac16fb0aea0aec7"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14054)

  Укажите, является ли выходной buffer хранения NULL.

  **Результат:** 1, если output buffer — `NULL.`.

  Как описано в QCBOREncode_Init(), `Storage.ptr` , для расчета выходного размера можно указать `NULL`. Это возвращает 1, если это правда, и 0, если нет.

  **Форма вызова [`QCBOREncode_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14054):**

  ```lm2
  document.binary\qcbor\QCBOREncode_IsBufferNULL(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4350) · [LMX adapter: document.lm2:14046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14046)

  Источник: [qcbor_encode.h:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2066) · [LMX adapter: document.lm2:14046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14046) · [qcbor_encode.h:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2077) · [LMX adapter: document.lm2:14046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14046)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c6a797e5dae0ace3).

  <a id="reading-method-capi_c6a797e5dae0ace3"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L12148)

  Получите подстроку закодированного CBOR для криптографического хеша.

  **Результат:** pointer и длина подстроки.

  **Форма вызова [`QCBOREncode_SubString`](../../docs/core_catalog/bindings/document.lm2#L12148):**

  ```lm2
  document.binary\qcbor\QCBOREncode_SubString(input_pCtx input_uStart)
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

  Источник: [qcbor_encode.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1098) · [qcbor_encode.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2148) · [LMX adapter: document.lm2:12139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12139)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5b5ac1f25193aeb2).

  <a id="reading-method-capi_5b5ac1f25193aeb2"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L13838)

  Добавить byte к `UsefulOutBuf`

  **Форма вызова [`UsefulOutBuf_AppendByte`](../../docs/core_catalog/bindings/document.lm2#L13838):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_AppendByte(input_pUOutBuf input_byte)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2199) · [LMX adapter: document.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13830)

  Источник: [UsefulBuf.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1161) · [LMX adapter: document.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13830) · [UsefulBuf.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1170) · [LMX adapter: document.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13830)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3547bba9b6f8d936).

  <a id="reading-method-capi_3547bba9b6f8d936"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L13588)

  Добавьте string, завершающуюся NULL, к `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendString`](../../docs/core_catalog/bindings/document.lm2#L13588):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_AppendString(input_pUOutBuf input_szString)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2188) · [LMX adapter: document.lm2:13581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13581)

  Источник: [UsefulBuf.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1151) · [LMX adapter: document.lm2:13581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13581) · [UsefulBuf.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1157) · [LMX adapter: document.lm2:13581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13581)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_135389ac075ec40d).

  <a id="reading-method-capi_135389ac075ec40d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L13853)

  Вставьте byte в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertByte`](../../docs/core_catalog/bindings/document.lm2#L13853):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_InsertByte(input_pUOutBuf input_byte input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2019) · [LMX adapter: document.lm2:13843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13843)

  Источник: [UsefulBuf.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1021) · [LMX adapter: document.lm2:13843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13843) · [UsefulBuf.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1031) · [LMX adapter: document.lm2:13843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13843)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f169a66743292d86).

  <a id="reading-method-capi_f169a66743292d86"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L13602)

  Вставьте string, завершающуюся NULL, в UsefulOutBuf.

  **Форма вызова [`UsefulOutBuf_InsertString`](../../docs/core_catalog/bindings/document.lm2#L13602):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_InsertString(input_pUOutBuf input_szString input_uPos)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2007) · [LMX adapter: document.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13593)

  Источник: [UsefulBuf.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1009) · [LMX adapter: document.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13593) · [UsefulBuf.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1016) · [LMX adapter: document.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13593)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2aaf62a764bd359c).

  <a id="reading-method-capi_2aaf62a764bd359c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L616)

  Закодируйте string EBCDIC, используя кодировку base64.

  **Результат:** длина закодированной string

  **Форма вызова [`apr_base64_encode_binary`](../../docs/core_catalog/bindings/document.lm2#L616):**

  ```lm2
  document.binary\apr_util\base64_encode_binary(input_coded_dst input_plain_src input_len_plain_src)
  ```

  **Реализация C:** [apr_base64.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-257)

  Источник: [apr_base64.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-72) · [LMX adapter: document.lm2:605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-605) · [apr_base64.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-79) · [LMX adapter: document.lm2:605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-605)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fbd6edc84e2fb2f8).

  <a id="reading-method-capi_fbd6edc84e2fb2f8"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L474)

  Преобразуйте base16 (шестнадцатеричный) в двоичные данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base16 или APR_BADCH, если присутствует символ, отличный от base16, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L474):**

  ```lm2
  document.binary\apr\decode_base16_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1451)

  Источник: [apr_encode.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-585) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-450) · [apr_encode.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-606) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-450)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4c9205777c369a1b).

  <a id="reading-method-capi_4c9205777c369a1b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L494)

  Преобразуйте base32 или base32hex с заполнением или без него в двоичные данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base32 или APR_BADCH, если присутствует символ, отличный от base32, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L494):**

  ```lm2
  document.binary\apr\decode_base32_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1031)

  Источник: [apr_encode.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-421) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-450) · [apr_encode.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-442) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-450)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_caef99ffcca2ed3c).

  <a id="reading-method-capi_caef99ffcca2ed3c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L514)

  Преобразуйте base64 или base64url с заполнением или без него в двоичные данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base64 или APR_BADCH, если присутствует символ, отличный от base64, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L514):**

  ```lm2
  document.binary\apr\decode_base64_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-488)

  Источник: [apr_encode.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-253) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-450) · [apr_encode.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-275) · [LMX adapter: document.lm2:450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-450)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_83e08e9cb4cb5d5d).

  <a id="reading-method-capi_83e08e9cb4cb5d5d"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L412)

  Преобразуйте двоичные данные в base16 (шестнадцатеричный).

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L412):**

  ```lm2
  document.binary\apr\encode_base16_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1269)

  Источник: [apr_encode.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-504) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-392) · [apr_encode.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-520) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-392)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_707f4b5ed133e322).

  <a id="reading-method-capi_707f4b5ed133e322"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L428)

  Преобразование двоичных данных в base32.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L428):**

  ```lm2
  document.binary\apr\encode_base32_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-741)

  Источник: [apr_encode.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-340) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-392) · [apr_encode.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-357) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-392)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_05475446fd031b31).

  <a id="reading-method-capi_05475446fd031b31"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L445)

  Преобразуйте двоичные данные в base64.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L445):**

  ```lm2
  document.binary\apr\encode_base64_binary(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-280)

  Источник: [apr_encode.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-170) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-392) · [apr_encode.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-188) · [LMX adapter: document.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-392)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4bddd0d97753e159).

  <a id="reading-method-capi_4bddd0d97753e159"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L192)

  Преобразуйте base16 (шестнадцатеричный) в двоичные данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base16_binary).

  **Форма вызова [`apr_pdecode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L192):**

  ```lm2
  document.binary\apr\pdecode_base16_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1553)

  Источник: [apr_encode.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-627) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-174) · [apr_encode.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-641) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cca1eb2b12f2f6c2).

  <a id="reading-method-capi_cca1eb2b12f2f6c2"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L206)

  Преобразуйте base32 или base32hex с заполнением или без него в двоичные данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base32_binary).

  **Форма вызова [`apr_pdecode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L206):**

  ```lm2
  document.binary\apr\pdecode_base32_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1187)

  Источник: [apr_encode.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-464) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-174) · [apr_encode.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-479) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4c71e00d05c83701).

  <a id="reading-method-capi_4c71e00d05c83701"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L220)

  Преобразуйте base64 или base64url с заполнением или без него в двоичные данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base64_binary).

  **Форма вызова [`apr_pdecode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L220):**

  ```lm2
  document.binary\apr\pdecode_base64_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-604)

  Источник: [apr_encode.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-298) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-174) · [apr_encode.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-314) · [LMX adapter: document.lm2:174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ce384f583f23f9e5).

  <a id="reading-method-capi_ce384f583f23f9e5"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L242)

  Преобразуйте двоичные данные в формат base16 (шестнадцатеричный) и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base16_binary).

  **Форма вызова [`apr_pencode_base16_binary`](../../docs/core_catalog/bindings/document.lm2#L242):**

  ```lm2
  document.binary\apr\pencode_base16_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1347)

  Источник: [apr_encode.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-543) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-225) · [apr_encode.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-557) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-225)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5e8dd1c9282f3be7).

  <a id="reading-method-capi_5e8dd1c9282f3be7"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L255)

  Преобразуйте двоичные данные в base32 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base32_binary).

  **Форма вызова [`apr_pencode_base32_binary`](../../docs/core_catalog/bindings/document.lm2#L255):**

  ```lm2
  document.binary\apr\pencode_base32_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-874)

  Источник: [apr_encode.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-379) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-225) · [apr_encode.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-393) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-225)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_df90b5125e8ec03f).

  <a id="reading-method-capi_df90b5125e8ec03f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L269)

  Преобразуйте двоичные данные в base64 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base64_binary).

  **Форма вызова [`apr_pencode_base64_binary`](../../docs/core_catalog/bindings/document.lm2#L269):**

  ```lm2
  document.binary\apr\pencode_base64_binary(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-371)

  Источник: [apr_encode.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-210) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-225) · [apr_encode.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-225) · [LMX adapter: document.lm2:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-225)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8403892f34d54a45).

  <a id="reading-method-capi_8403892f34d54a45"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15521)

  Добавляет string byte `string` длиной `length` к stream CBOR, предоставленному `encoder.` CBOR . string byte представляют собой произвольные необработанные данные.

  **Форма вызова [`cbor_encode_byte_string`](../../docs/core_catalog/bindings/document.lm2#L15521):**

  ```lm2
  document.binary\tinycbor\cbor_encode_byte_string(input_encoder input_string input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: cbor_encode_text_stringz, cbor_encode_text_string

  </details>

  **Реализация C:** [cborencoder.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-463)

  Источник: [cborencoder.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-457) · [cbor.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-251) · [LMX adapter: document.lm2:15510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15510)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_9897ab74852ae1c3).

  <a id="reading-method-capi_9897ab74852ae1c3"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L16145)

  **Форма вызова [`cbor_encode_null`](../../docs/core_catalog/bindings/document.lm2#L16145):**

  ```lm2
  document.binary\tinycbor\cbor_encode_null(input_encoder)
  ```

  **Реализация в заголовке:** [cbor.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-257) · [LMX adapter: document.lm2:16140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16140)

  Источник: [cbor.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-257) · [LMX adapter: document.lm2:16140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16140)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0c319438c6713f6e).

  <a id="reading-method-capi_0c319438c6713f6e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L15700)

  Добавляет значение CBOR Simple Type `value` к stream CBOR, предоставленному кодировщиком.

  **Форма вызова [`cbor_encode_simple_value`](../../docs/core_catalog/bindings/document.lm2#L15700):**

  ```lm2
  document.binary\tinycbor\cbor_encode_simple_value(input_encoder input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function может вернуть ошибку CborErrorIllegalSimpleType, если переменная `value` содержит число, которое не является допустимым простым type.

  </details>

  **Реализация C:** [cborencoder.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-388)

  Источник: [cborencoder.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-381) · [cbor.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-246) · [LMX adapter: document.lm2:15692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15692)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f09bcc52bab29783).

  <a id="reading-method-capi_f09bcc52bab29783"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L15442)

  Добавляет тег CBOR `tag` к stream CBOR, предоставленному `encoder.`.

  **Форма вызова [`cbor_encode_tag`](../../docs/core_catalog/bindings/document.lm2#L15442):**

  ```lm2
  document.binary\tinycbor\cbor_encode_tag(input_encoder input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sa: CborTag

  </details>

  **Реализация C:** [cborencoder.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-432)

  Источник: [cborencoder.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-427) · [cbor.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-247) · [LMX adapter: document.lm2:15434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15434)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_3c731a0a6687cfab).

  <a id="reading-method-capi_3c731a0a6687cfab"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L15488)

  Добавляет текстовую string `string` длины `length` к stream CBOR, предоставленному `encoder.` CBOR , требуется, чтобы `string` был действительным UTF-8, , но TinyCBOR не выполняет проверку правильности.

  **Форма вызова [`cbor_encode_text_string`](../../docs/core_catalog/bindings/document.lm2#L15488):**

  ```lm2
  document.binary\tinycbor\cbor_encode_text_string(input_encoder input_string input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sa: CborError cbor_encode_text_stringz, cbor_encode_byte_string

  </details>

  **Реализация C:** [cborencoder.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-475)

  Источник: [cborencoder.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-468) · [cbor.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-248) · [LMX adapter: document.lm2:15477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15477)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0a4e4e1df444fd28).

  <a id="reading-method-capi_0a4e4e1df444fd28"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L15472)

  **Форма вызова [`cbor_encode_text_stringz`](../../docs/core_catalog/bindings/document.lm2#L15472):**

  ```lm2
  document.binary\tinycbor\cbor_encode_text_stringz(input_encoder input_string)
  ```

  **Реализация в заголовке:** [cbor.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-249) · [LMX adapter: document.lm2:15465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15465)

  Источник: [cbor.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-249) · [LMX adapter: document.lm2:15465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15465)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2c514d2518f2afbb).

  <a id="reading-method-capi_2c514d2518f2afbb"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L16150)

  **Форма вызова [`cbor_encode_undefined`](../../docs/core_catalog/bindings/document.lm2#L16150):**

  ```lm2
  document.binary\tinycbor\cbor_encode_undefined(input_encoder)
  ```

  **Реализация в заголовке:** [cbor.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-259) · [LMX adapter: document.lm2:16140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16140)

  Источник: [cbor.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-259) · [LMX adapter: document.lm2:16140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16140)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_e7f2f7406fd20a8b).

  <a id="reading-method-capi_e7f2f7406fd20a8b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L16208)

  **Форма вызова [`cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/bindings/document.lm2#L16208):**

  ```lm2
  document.binary\tinycbor\cbor_encoder_get_extra_bytes_needed(input_encoder)
  ```

  <a id="worked-capi_a902960495df5f9d"></a>
  **Пример на LMX · `cbor_encoder_get_extra_bytes_needed`**

  Сравним результат `cbor_encoder_get_extra_bytes_needed` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document.binary\tinycbor\cbor_encoder_get_extra_bytes_needed(encoder)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [cbor.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-285) · [LMX adapter: document.lm2:16203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16203)

  Источник: [cbor.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-285) · [LMX adapter: document.lm2:16203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16203)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_a902960495df5f9d).

  <a id="reading-method-capi_a902960495df5f9d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16198)

  **Форма вызова [`cbor_value_finish_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16198):**

  ```lm2
  document.binary\tinycbor\cbor_value_finish_string_iteration(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-541) · [LMX adapter: document.lm2:16188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16188)

  Источник: [cbor.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-541) · [LMX adapter: document.lm2:16188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16188)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_fe4672b56ff872cf).

  <a id="reading-method-capi_fe4672b56ff872cf"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`document.binary\cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L757)

  Записывает двоичные данные на серверную часть

  **Форма вызова [`cmp_write_bin`](../../docs/core_catalog/bindings/document.lm2#L757):**

  ```lm2
  document.binary\cmp\cmp_write_bin(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1249)

  Источник: [cmp.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-211) · [LMX adapter: document.lm2:745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-745) · [cmp.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-212) · [LMX adapter: document.lm2:745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-745)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_f7319ee4b9eb8076).

  <a id="reading-method-capi_f7319ee4b9eb8076"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L740)

  **Форма вызова [`cmp_write_bin16`](../../docs/core_catalog/bindings/document.lm2#L740):**

  ```lm2
  document.binary\cmp\cmp_write_bin16(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1199)

  Источник: [cmp.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-434) · [LMX adapter: document.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-729)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cd257871b9acd186).

  <a id="reading-method-capi_cd257871b9acd186"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L1863)

  **Форма вызова [`cmp_write_bin16_marker`](../../docs/core_catalog/bindings/document.lm2#L1863):**

  ```lm2
  document.binary\cmp\cmp_write_bin16_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1186)

  Источник: [cmp.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-433) · [LMX adapter: document.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1847)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d69dafc0201525dd).

  <a id="reading-method-capi_d69dafc0201525dd"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L766)

  **Форма вызова [`cmp_write_bin32`](../../docs/core_catalog/bindings/document.lm2#L766):**

  ```lm2
  document.binary\cmp\cmp_write_bin32(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1226)

  Источник: [cmp.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-436) · [LMX adapter: document.lm2:745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-745)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cab43d4d75b94f6b).

  <a id="reading-method-capi_cab43d4d75b94f6b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L1919)

  **Форма вызова [`cmp_write_bin32_marker`](../../docs/core_catalog/bindings/document.lm2#L1919):**

  ```lm2
  document.binary\cmp\cmp_write_bin32_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1213)

  Источник: [cmp.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-435) · [LMX adapter: document.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_529e6dbe75ce9b71).

  <a id="reading-method-capi_529e6dbe75ce9b71"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L782)

  **Форма вызова [`cmp_write_bin8`](../../docs/core_catalog/bindings/document.lm2#L782):**

  ```lm2
  document.binary\cmp\cmp_write_bin8(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1172)

  Источник: [cmp.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-432) · [LMX adapter: document.lm2:771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ddb1239a2dd62fc1).

  <a id="reading-method-capi_ddb1239a2dd62fc1"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L2053)

  **Форма вызова [`cmp_write_bin8_marker`](../../docs/core_catalog/bindings/document.lm2#L2053):**

  ```lm2
  document.binary\cmp\cmp_write_bin8_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1161)

  Источник: [cmp.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-431) · [LMX adapter: document.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2044)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c450b79a4cd29f78).

  <a id="reading-method-capi_c450b79a4cd29f78"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L1929)

  Записывает маркер двоичных данных на серверную часть. Это полезно, если вы записываете данные порциями, а не по одному.

  **Форма вызова [`cmp_write_bin_marker`](../../docs/core_catalog/bindings/document.lm2#L1929):**

  ```lm2
  document.binary\cmp\cmp_write_bin_marker(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1240)

  Источник: [cmp.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-214) · [LMX adapter: document.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895) · [cmp.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-218) · [LMX adapter: document.lm2:1895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1895)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_47d19190a37e840b).

  <a id="reading-method-capi_47d19190a37e840b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L1062)

  Записывает расширенный type в бэкэнд

  **Форма вызова [`cmp_write_ext`](../../docs/core_catalog/bindings/document.lm2#L1062):**

  ```lm2
  document.binary\cmp\cmp_write_ext(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1558)

  Источник: [cmp.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-226) · [LMX adapter: document.lm2:1048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1048) · [cmp.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-227) · [LMX adapter: document.lm2:1048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1048)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3831e1bf4c984107).

  <a id="reading-method-capi_3831e1bf4c984107"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L1016)

  **Форма вызова [`cmp_write_ext16`](../../docs/core_catalog/bindings/document.lm2#L1016):**

  ```lm2
  document.binary\cmp\cmp_write_ext16(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1499)

  Источник: [cmp.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-461) · [LMX adapter: document.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1003)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_7e9e698e49a5f143).

  <a id="reading-method-capi_7e9e698e49a5f143"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L998)

  **Форма вызова [`cmp_write_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L998):**

  ```lm2
  document.binary\cmp\cmp_write_ext16_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1481)

  Источник: [cmp.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-460) · [LMX adapter: document.lm2:987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-987)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c06d5d9cbbb366bf).

  <a id="reading-method-capi_c06d5d9cbbb366bf"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L1072)

  **Форма вызова [`cmp_write_ext32`](../../docs/core_catalog/bindings/document.lm2#L1072):**

  ```lm2
  document.binary\cmp\cmp_write_ext32(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1528)

  Источник: [cmp.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-464) · [LMX adapter: document.lm2:1048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1048)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_616527daebee7c3d).

  <a id="reading-method-capi_616527daebee7c3d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1032)

  **Форма вызова [`cmp_write_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1032):**

  ```lm2
  document.binary\cmp\cmp_write_ext32_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1510)

  Источник: [cmp.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-463) · [LMX adapter: document.lm2:1021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1021)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b0ab43f7200f8dfb).

  <a id="reading-method-capi_b0ab43f7200f8dfb"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L1106)

  **Форма вызова [`cmp_write_ext8`](../../docs/core_catalog/bindings/document.lm2#L1106):**

  ```lm2
  document.binary\cmp\cmp_write_ext8(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1470)

  Источник: [cmp.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-458) · [LMX adapter: document.lm2:1093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1093)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_6bae142263d72eed).

  <a id="reading-method-capi_6bae142263d72eed"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1088)

  **Форма вызова [`cmp_write_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1088):**

  ```lm2
  document.binary\cmp\cmp_write_ext8_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1454)

  Источник: [cmp.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-457) · [LMX adapter: document.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1077)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2e618ed425a6381b).

  <a id="reading-method-capi_2e618ed425a6381b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1043)

  Записывает маркер расширенного type в серверную часть. Это полезно, если вы хотите записывать данные type порциями, а не по одному.

  **Форма вызова [`cmp_write_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1043):**

  ```lm2
  document.binary\cmp\cmp_write_ext_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1539)

  Источник: [cmp.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-230) · [LMX adapter: document.lm2:1021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1021) · [cmp.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-234) · [LMX adapter: document.lm2:1021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1021)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_abf4f14fe8d5eb9b).

  <a id="reading-method-capi_abf4f14fe8d5eb9b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L950)

  **Форма вызова [`cmp_write_fixext1`](../../docs/core_catalog/bindings/document.lm2#L950):**

  ```lm2
  document.binary\cmp\cmp_write_fixext1(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1355)

  Источник: [cmp.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-447) · [LMX adapter: document.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-940)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8a2bfaef832b60d8).

  <a id="reading-method-capi_8a2bfaef832b60d8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L958)

  **Форма вызова [`cmp_write_fixext16`](../../docs/core_catalog/bindings/document.lm2#L958):**

  ```lm2
  document.binary\cmp\cmp_write_fixext16(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1443)

  Источник: [cmp.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-455) · [LMX adapter: document.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-940)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b1b62887f7b19663).

  <a id="reading-method-capi_b1b62887f7b19663"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `pUOutBuf`, `encoder`, `ctx`, `writer` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `src`, `Bytes` | Значение для кодирования: число, boolean, текст или байтовый диапазон. Длину текстового/байтового буфера передают в предусмотренном этим вариантом поле. |
| `len`, `slen`, `length`, `uMinLen`, `size`, `uPos`, `uLen` | Число элементов контейнера или длина строковых данных; позиции и длины UsefulOutBuf измеряются в байтах. |
| `uMajorType`, `uTagRequirement`, `uTag` | Тип или семантический тег формата. Для Protocol Buffers field_number выбирает поле, wiretype задаёт его представление. |
| `nMantissa`, `nExponent`, `BigNumMantissa`, `bBigNumIsNegative` | Мантисса, знак и степень для больших чисел и дробей CBOR; варианты Base2 и Base10 задают основание степени. |
| `parentEncoder`, `buffer`, `pBytes`, `Storage`, `pEncodedCBOR`, `uEncodedLen` | Вложенный encoder связывают с родительским; Nanopb получает описание полей и исходный объект. Finish возвращает закодированный диапазон, callbacks обслуживают вывод и завершение. |

- [`document.binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L11234)

  Добавьте несколько уже закодированных byte CBOR.

  **Форма вызова [`QCBOREncode_AddEncoded`](../../docs/core_catalog/bindings/document.lm2#L11234):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddEncoded(input_pCtx input_Encoded)
  ```

  **Реализация C:** [qcbor_encode.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-635)

  Источник: [qcbor_encode.h:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1948) · [LMX adapter: document.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11222) · [qcbor_encode.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1967) · [LMX adapter: document.lm2:11222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11222)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_975fb575b95f18af).

  <a id="reading-method-capi_975fb575b95f18af"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L11256)

  Вместо этого используйте QCBOREncode_AddTRegex().

  **Форма вызова [`QCBOREncode_AddRegex`](../../docs/core_catalog/bindings/document.lm2#L11256):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddRegex(input_pCtx input_Regex)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3863) · [LMX adapter: document.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11249)

  Источник: [qcbor_encode.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2450) · [LMX adapter: document.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11249) · [qcbor_encode.h:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2452) · [LMX adapter: document.lm2:11249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11249)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2f82fea169b5d45a).

  <a id="reading-method-capi_2f82fea169b5d45a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L13235)

  Добавьте регулярное выражение, совместимое с Perl.

  **Форма вызова [`QCBOREncode_AddTRegex`](../../docs/core_catalog/bindings/document.lm2#L13235):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddTRegex(input_pCtx input_uTagRequirement input_Regex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ENCODE_AS_BORROWED.

  </details>

  **Реализация в заголовке:** [qcbor_encode.h:3832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3832) · [LMX adapter: document.lm2:13224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13224)

  Источник: [qcbor_encode.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1378) · [LMX adapter: document.lm2:13224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13224) · [qcbor_encode.h:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1393) · [LMX adapter: document.lm2:13224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13224)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aaa8ed91f7428828).

  <a id="reading-method-capi_aaa8ed91f7428828"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L14096)

  Добавьте "undef" к закодированному выводу.

  **Форма вызова [`QCBOREncode_AddUndef`](../../docs/core_catalog/bindings/document.lm2#L14096):**

  ```lm2
  document.binary\qcbor\QCBOREncode_AddUndef(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4126) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  Источник: [qcbor_encode.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1582) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1597) · [LMX adapter: document.lm2:14080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8cb5ac618d0d2da8).

  <a id="reading-method-capi_8cb5ac618d0d2da8"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L8978)

  Закодируйте заголовок элемента данных CBOR.

  **Результат:** pointer и длина закодированной головки или

  **Форма вызова [`QCBOREncode_EncodeHead`](../../docs/core_catalog/bindings/document.lm2#L8978):**

  ```lm2
  document.binary\qcbor\QCBOREncode_EncodeHead(input_Buffer input_uMajorType input_uMinLen input_uNumber)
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

  Источник: [qcbor_encode.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-265) · [qcbor_encode.h:2178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2178) · [LMX adapter: document.lm2:8963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8963)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ef6f1f9a89cb86b4).

  <a id="reading-method-capi_ef6f1f9a89cb86b4"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13006)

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

  **Форма вызова [`QCBOREncode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13006):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Finish(input_pCtx input_pEncodedCBOR)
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

  Источник: [qcbor_encode.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1056) · [qcbor_encode.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1976) · [LMX adapter: document.lm2:12983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12983)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e6647c020fd84248).

  <a id="reading-method-capi_e6647c020fd84248"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L13031)

  Получите закодированный CBOR и статус ошибки.

  **Результат:** Те же ошибки, что и у QCBOREncode_Finish().

  Эта function аналогична QCBOREncode_Finish(), но возвращает только размер закодированного вывода.

  **Форма вызова [`QCBOREncode_FinishGetSize`](../../docs/core_catalog/bindings/document.lm2#L13031):**

  ```lm2
  document.binary\qcbor\QCBOREncode_FinishGetSize(input_pCtx input_uEncodedLen)
  ```

  <a id="worked-capi_a540d99b5d4e2cfc"></a>
  **Пример на LMX · `QCBOREncode_FinishGetSize`**

  Соберём входные данные для `QCBOREncode_FinishGetSize` в одном описании метода.

  ```lm2
  ReadQCBOREncodeFinishGetSize:
      pCtx :@document.binary\qcbor\QCBOREncodeContext
      uEncodedLen :@size_t
      return: document.binary\qcbor\QCBORError
      run:
          return: document.binary\qcbor\QCBOREncode_FinishGetSize(pCtx uEncodedLen)
  ```

  При вызове `run` получим значение типа `QCBORError`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function для получения размера закодированного результата. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1084)

  Источник: [qcbor_encode.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1080) · [qcbor_encode.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2050) · [LMX adapter: document.lm2:13021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13021)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a540d99b5d4e2cfc).

  <a id="reading-method-capi_a540d99b5d4e2cfc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L14030)

  Получите состояние ошибки кодирования.

  **Результат:** Один из `QCBORError`. См. return value из QCBOREncode_Finish().

  Обычно ошибки кодирования необходимо обрабатывать только в конце кодирования, когда вызывается QCBOREncode_Finish(). Это можно вызвать, чтобы получить результат ошибки до завершения, если возникнет необходимость остановить кодирование перед вызовом QCBOREncode_Finish().

  **Форма вызова [`QCBOREncode_GetErrorState`](../../docs/core_catalog/bindings/document.lm2#L14030):**

  ```lm2
  document.binary\qcbor\QCBOREncode_GetErrorState(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4364) · [LMX adapter: document.lm2:14021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14021)

  Источник: [qcbor_encode.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2095) · [LMX adapter: document.lm2:14021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14021) · [qcbor_encode.h:2109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2109) · [LMX adapter: document.lm2:14021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14021)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_70693b5c57065d9c).

  <a id="reading-method-capi_70693b5c57065d9c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L11146)

  Инициализируйте кодировщик.

  **Форма вызова [`QCBOREncode_Init`](../../docs/core_catalog/bindings/document.lm2#L11146):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Init(input_pCtx input_Storage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UINT32_MAX (4 ГБ) даже на 64-битных CPUs, поскольку внутренние offset, используемые для отслеживания начала array/карты, представляют собой bit 32 для уменьшения размера context кодирования.

  `QCBOREncodeContext` можно использовать повторно снова и снова, если перед каждым использованием вызывается QCBOREncode_Init().

  Открытая function для инициализации. См. qcbor/qcbor_encode.h.

  </details>

  **Реализация C:** [qcbor_encode.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-257)

  Источник: [qcbor_encode.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-253) · [qcbor_encode.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-430) · [LMX adapter: document.lm2:11121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11121)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_408f897c03725f99).

  <a id="reading-method-capi_408f897c03725f99"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L13144)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/bindings/document.lm2#L13144):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Private_AddBuffer(input_pCtx input_uMajorType input_Bytes)
  ```

  **Реализация C:** [qcbor_encode.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-622)

  Источник: [qcbor_encode.h:2562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2562) · [LMX adapter: document.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13135) · [qcbor_encode.h:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2564) · [LMX adapter: document.lm2:13135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13135)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_af3d981c95ba879b).

  <a id="reading-method-capi_af3d981c95ba879b"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L13097)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/bindings/document.lm2#L13097):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Private_AddExpMantissa(input_pCtx input_uTag input_BigNumMantissa input_bBigNumIsNegative input_nMantissa input_nExponent)
  ```

  **Реализация C:** [qcbor_encode.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-710)

  Источник: [qcbor_encode.h:2603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2603) · [LMX adapter: document.lm2:13082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13082) · [qcbor_encode.h:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2605) · [LMX adapter: document.lm2:13082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13082)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c5414ce7ed5ad81c).

  <a id="reading-method-capi_c5414ce7ed5ad81c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L12182)

  Полуприватный method для добавления простых элементов и чисел с плавающей запятой.

  **Форма вызова [`QCBOREncode_Private_AddType7`](../../docs/core_catalog/bindings/document.lm2#L12182):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Private_AddType7(input_pMe input_uMinLen input_uArgument)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2629) · [LMX adapter: document.lm2:12170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12170)

  Источник: [qcbor_encode.h:2613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2613) · [LMX adapter: document.lm2:12170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12170) · [qcbor_encode.h:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2629) · [LMX adapter: document.lm2:12170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12170)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1f0027d9b27dfd0a).

  <a id="reading-method-capi_1f0027d9b27dfd0a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L12199)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

  **Форма вызова [`QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/bindings/document.lm2#L12199):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Private_AppendCBORHead(input_pMe input_uMajorType input_uArgument input_uMinLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте заголовок CBOR, основной type и argument.

  </details>

  **Реализация C:** [qcbor_encode.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-548)

  Источник: [qcbor_encode.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-535) · [qcbor_encode.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2555) · [LMX adapter: document.lm2:12187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12187)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ba0daeeb620d8333).

  <a id="reading-method-capi_ba0daeeb620d8333"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14042)

  Получите buffer хранения, переданный в QCBOREncode_Init().

  **Результат:** buffer хранения вывода передается в QCBOREncode_Init().

  Это не дает никакой информации о том, сколько было закодировано или о состоянии ошибки. Он просто возвращает точный `UsefulOutBuf`, указанный в QCBOREncode_Init().

  **Форма вызова [`QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/bindings/document.lm2#L14042):**

  ```lm2
  document.binary\qcbor\QCBOREncode_RetrieveOutputStorage(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4357) · [LMX adapter: document.lm2:14034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14034)

  Источник: [qcbor_encode.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2080) · [LMX adapter: document.lm2:14034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14034) · [qcbor_encode.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2092) · [LMX adapter: document.lm2:14034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14034)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0c14e08a600a8956).

  <a id="reading-method-capi_0c14e08a600a8956"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14076)

  Возвращает текущий конец закодированных данных.

  **Результат:** Байтовое offset конца закодированных данных.

  Целью этого является обеспечение возможности криптографического хеширования части уже закодированных данных CBOR. Тогда, возможно, к закодированному выводу добавляется подпись поверх хешированного CBOR. В этом нет ничего особенного для хеширования или подписи, поэтому это можно использовать и для других целей.

  Вызовите это, чтобы получить offset начала закодированных элементов CBOR, подлежащих хэшированию, затем вызов QCBOREncode_SubString().
  QCBOREncode_Tell()  также может быть вызван дважды, сначала для получения
  offset начала и второе для offset конца. Эти offset могут быть применены к выходному buffer хранения.

  Это вернет успешно, даже если кодер находится в состоянии ошибки.

  предупреждение: все array и карты определенной длины, открытые до первого вызова QCBOREncode_Tell(), не должны закрываться до тех пор, пока подстрока не будет получена и обработана. Аналогично, каждый array или карта определенной длины, открытый после первого вызова QCBOREncode_Tell(), должен быть закрыт до того, как будет получена подстрока.
  и обработано.  То же самое относится и к открытым байтовым string. Эти ошибки не обнаруживаются. Это происходит потому, что QCBOR возвращается и вставляет длины array и карт определенной длины, когда они закрыты. Эта вставка сделает offset неправильными.

  **Форма вызова [`QCBOREncode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14076):**

  ```lm2
  document.binary\qcbor\QCBOREncode_Tell(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_encode.h:4385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4385) · [LMX adapter: document.lm2:14058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14058)

  Источник: [qcbor_encode.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2112) · [LMX adapter: document.lm2:14058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14058) · [qcbor_encode.h:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2145) · [LMX adapter: document.lm2:14058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14058)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2df2ef5f2c86a43a).

  <a id="reading-method-capi_2df2ef5f2c86a43a"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L13633)

  Добавьте byte в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendData`](../../docs/core_catalog/bindings/document.lm2#L13633):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_AppendData(input_pUOutBuf input_pBytes input_uLen)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2179) · [LMX adapter: document.lm2:13623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13623)

  Источник: [UsefulBuf.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1136) · [LMX adapter: document.lm2:13623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13623) · [UsefulBuf.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1146) · [LMX adapter: document.lm2:13623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13623)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_628d1844a1850c99).

  <a id="reading-method-capi_628d1844a1850c99"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13562)

  Добавьте `UsefulBuf` в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13562):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_AppendUsefulBuf(input_pUOutBuf input_NewData)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2171) · [LMX adapter: document.lm2:13554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13554)

  Источник: [UsefulBuf.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1123) · [LMX adapter: document.lm2:13554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13554) · [UsefulBuf.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1132) · [LMX adapter: document.lm2:13554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13554)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_878181554c338cce).

  <a id="reading-method-capi_878181554c338cce"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L14372)

  Возвращает, были ли добавлены какие-либо данные в `UsefulOutBuf`.

  **Результат:** 1, если выходное положение находится в начале, 0, если нет.

  **Форма вызова [`UsefulOutBuf_AtStart`](../../docs/core_catalog/bindings/document.lm2#L14372):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_AtStart(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1991) · [LMX adapter: document.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365)

  Источник: [UsefulBuf.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-942) · [LMX adapter: document.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365) · [UsefulBuf.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-949) · [LMX adapter: document.lm2:14365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9044b9d41ffac7d).

  <a id="reading-method-capi_d9044b9d41ffac7d"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L13649)

  Вставьте buffer данных в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertData`](../../docs/core_catalog/bindings/document.lm2#L13649):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_InsertData(input_pUOutBuf input_pBytes input_uLen input_uPos)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UsefulBufC.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1997) · [LMX adapter: document.lm2:13638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13638)

  Источник: [UsefulBuf.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-991) · [LMX adapter: document.lm2:13638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13638) · [UsefulBuf.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1003) · [LMX adapter: document.lm2:13638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13638)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aac6a6d14cfea7cc).

  <a id="reading-method-capi_aac6a6d14cfea7cc"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13576)

  Вставляет byte в `UsefulOutBuf`.

  **Форма вызова [`UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13576):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_InsertUsefulBuf(input_pUOutBuf input_NewData input_uPos)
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

  Источник: [UsefulBuf.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-187) · [UsefulBuf.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-952) · [LMX adapter: document.lm2:13567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13567)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a6ae11544afc013f).

  <a id="reading-method-capi_a6ae11544afc013f"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\base64_encode`](../../docs/core_catalog/bindings/document.lm2#L600)

  Закодируйте текстовую string, используя кодировку base64.

  **Результат:** длина закодированной string

  **Форма вызова [`apr_base64_encode`](../../docs/core_catalog/bindings/document.lm2#L600):**

  ```lm2
  document.binary\apr_util\base64_encode(input_coded_dst input_plain_src input_len_plain_src)
  ```

  **Реализация C:** [apr_base64.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-216)

  Источник: [apr_base64.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-62) · [LMX adapter: document.lm2:589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-589) · [apr_base64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-69) · [LMX adapter: document.lm2:589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_becddb92e2c387dc).

  <a id="reading-method-capi_becddb92e2c387dc"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L570)

  Учитывая длину незакодированной string, получите длину закодированной string.

  **Результат:** длина string после ее кодирования, включая завершающий \0

  **Форма вызова [`apr_base64_encode_len`](../../docs/core_catalog/bindings/document.lm2#L570):**

  ```lm2
  document.binary\apr_util\base64_encode_len(input_len)
  ```

  **Реализация C:** [apr_base64.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-209)

  Источник: [apr_base64.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-53) · [LMX adapter: document.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-563) · [apr_base64.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-60) · [LMX adapter: document.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4995926417c4fdcd).

  <a id="reading-method-capi_4995926417c4fdcd"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\decode_base16`](../../docs/core_catalog/bindings/document.lm2#L297)

  Преобразование base16 (шестнадцатеричного) в текстовые данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base16 или APR_BADCH, если присутствует символ, отличный от base16, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base16`](../../docs/core_catalog/bindings/document.lm2#L297):**

  ```lm2
  document.binary\apr\decode_base16(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1373)

  Источник: [apr_encode.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-561) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274) · [apr_encode.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-582) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3165a34b7313dd81).

  <a id="reading-method-capi_3165a34b7313dd81"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\decode_base32`](../../docs/core_catalog/bindings/document.lm2#L316)

  Преобразование base32 или base32hex с заполнением или без него в текстовые данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base32 или APR_BADCH, если присутствует символ, отличный от base32, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base32`](../../docs/core_catalog/bindings/document.lm2#L316):**

  ```lm2
  document.binary\apr\decode_base32(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-899)

  Источник: [apr_encode.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-397) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274) · [apr_encode.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-418) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b5c1ce9bec8bffb5).

  <a id="reading-method-capi_b5c1ce9bec8bffb5"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\decode_base64`](../../docs/core_catalog/bindings/document.lm2#L335)

  Преобразуйте base64 или base64url с заполнением или без него в текстовые данные.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base64 или APR_BADCH, если присутствует символ, отличный от base64, и APR_ENCODE_RELAXED не указан.

  **Форма вызова [`apr_decode_base64`](../../docs/core_catalog/bindings/document.lm2#L335):**

  ```lm2
  document.binary\apr\decode_base64(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-396)

  Источник: [apr_encode.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-228) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274) · [apr_encode.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-250) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_688b34c38afc3349).

  <a id="reading-method-capi_688b34c38afc3349"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\encode_base16`](../../docs/core_catalog/bindings/document.lm2#L352)

  Преобразование текстовых данных в формат base16 (шестнадцатеричный).

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base16`](../../docs/core_catalog/bindings/document.lm2#L352):**

  ```lm2
  document.binary\apr\encode_base16(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1213)

  Источник: [apr_encode.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-483) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274) · [apr_encode.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-501) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9db2edfa2a75cd61).

  <a id="reading-method-capi_9db2edfa2a75cd61"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\encode_base32`](../../docs/core_catalog/bindings/document.lm2#L369)

  Преобразование текстовых данных в base32.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base32`](../../docs/core_catalog/bindings/document.lm2#L369):**

  ```lm2
  document.binary\apr\encode_base32(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-630)

  Источник: [apr_encode.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-318) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274) · [apr_encode.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-337) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d72d6aac7a7af5e2).

  <a id="reading-method-capi_d72d6aac7a7af5e2"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\encode_base64`](../../docs/core_catalog/bindings/document.lm2#L387)

  Преобразование текстовых данных в base64.

  **Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

  **Форма вызова [`apr_encode_base64`](../../docs/core_catalog/bindings/document.lm2#L387):**

  ```lm2
  document.binary\apr\encode_base64(input_dest input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-211)

  Источник: [apr_encode.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-147) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274) · [apr_encode.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-167) · [LMX adapter: document.lm2:274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c6abc19fc9e0d94b).

  <a id="reading-method-capi_c6abc19fc9e0d94b"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L99)

  Преобразуйте base16 (шестнадцатеричный) и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base16).

  **Форма вызова [`apr_pdecode_base16`](../../docs/core_catalog/bindings/document.lm2#L99):**

  ```lm2
  document.binary\apr\pdecode_base16(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1528)

  Источник: [apr_encode.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-609) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81) · [apr_encode.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-623) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_226196d816cff592).

  <a id="reading-method-capi_226196d816cff592"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L113)

  Преобразуйте base32 или base32hex с заполнением или без него в текстовые данные и возвращайте результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base32).

  **Форма вызова [`apr_pdecode_base32`](../../docs/core_catalog/bindings/document.lm2#L113):**

  ```lm2
  document.binary\apr\pdecode_base32(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1162)

  Источник: [apr_encode.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-445) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81) · [apr_encode.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-460) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_297ece0fd111b1f5).

  <a id="reading-method-capi_297ece0fd111b1f5"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L127)

  Преобразуйте base64 или base64url с заполнением или без него в текстовые данные и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base64_binary).

  **Форма вызова [`apr_pdecode_base64`](../../docs/core_catalog/bindings/document.lm2#L127):**

  ```lm2
  document.binary\apr\pdecode_base64(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-579)

  Источник: [apr_encode.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-278) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81) · [apr_encode.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-294) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d51f3374bdae55f3).

  <a id="reading-method-capi_d51f3374bdae55f3"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L141)

  Преобразуйте текстовые данные в формат base16 (шестнадцатеричный) и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base16).

  **Форма вызова [`apr_pencode_base16`](../../docs/core_catalog/bindings/document.lm2#L141):**

  ```lm2
  document.binary\apr\pencode_base16(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-1322)

  Источник: [apr_encode.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-524) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81) · [apr_encode.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-539) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_6faed1cb2468169b).

  <a id="reading-method-capi_6faed1cb2468169b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L155)

  Преобразуйте текстовые данные в формат base32 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base32).

  **Форма вызова [`apr_pencode_base32`](../../docs/core_catalog/bindings/document.lm2#L155):**

  ```lm2
  document.binary\apr\pencode_base32(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-849)

  Источник: [apr_encode.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-360) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81) · [apr_encode.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-375) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8425c9b9605718ba).

  <a id="reading-method-capi_8425c9b9605718ba"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`document.binary\pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L170)

  Преобразуйте текстовые данные в формат base64 и верните результаты из пула.

  **Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base64).

  **Форма вызова [`apr_pencode_base64`](../../docs/core_catalog/bindings/document.lm2#L170):**

  ```lm2
  document.binary\apr\pencode_base64(input_p input_src input_slen input_flags input_len)
  ```

  **Реализация C:** [apr_encode.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_encode.c&lang=ru#line-346)

  Источник: [apr_encode.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-191) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81) · [apr_encode.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_encode.h&lang=ru#line-207) · [LMX adapter: document.lm2:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_68b889904b38692e).

  <a id="reading-method-capi_68b889904b38692e"></a>

  [По теме: Как Base64 переносит binary data через текстовый канал](../read.html?doc=html/reading/base64.ru.md&lang=ru)

- [`document.binary\cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L15506)

  Помещает данные длиной `length` из `raw` в buffer кодирования \a encoder. Эту function можно использовать, если вы сохранили данные в кодировке CBOR и хотите поместить их в текущий buffer кодирования. Помните, что вы несете ответственность за достоверность данных в `raw` и за то, чтобы достоверность результирующего stream после этой операции оставалась действительной.

  **Форма вызова [`cbor_encode_raw`](../../docs/core_catalog/bindings/document.lm2#L15506):**

  ```lm2
  document.binary\tinycbor\cbor_encode_raw(input_encoder input_raw input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sa: CborError cbor_encode_byte_string

  </details>

  **Реализация C:** [cborencoder.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-489)

  Источник: [cborencoder.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-480) · [cbor.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-253) · [LMX adapter: document.lm2:15493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15493)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_19d3364e050caf23).

  <a id="reading-method-capi_19d3364e050caf23"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L15606)

  Создает array CBOR в stream CBOR, предоставленном `parentEncoder`, и инициализирует `arrayEncoder`, чтобы элементы можно было добавлять в array с помощью function CborEncoder. array необходимо завершить вызовом cbor_encoder_close_container() или cbor_encoder_close_container_checked() с теми же parameter `encoder` и `arrayEncoder`.

  **Форма вызова [`cbor_encoder_create_array`](../../docs/core_catalog/bindings/document.lm2#L15606):**

  ```lm2
  document.binary\tinycbor\cbor_encoder_create_array(input_parentEncoder input_arrayEncoder input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество элементов, вставленных в array, должно быть ровно `length` элементов, иначе stream недействителен. Если при создании array количество элементов неизвестно, вместо длины можно передать константу `CborIndefiniteLength`, и будет создан array неопределенной длины.

  са: cbor_encoder_create_map

  </details>

  **Реализация C:** [cborencoder.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-537)

  Источник: [cborencoder.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-523) · [cbor.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-270) · [LMX adapter: document.lm2:15594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15594)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b6416bcee224a875).

  <a id="reading-method-capi_b6416bcee224a875"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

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
          bytes :[32]uint8_t
          document.binary\tinycbor\CborEncoder: encoder array
          parser :document.binary\tinycbor\CborParser
          document.binary\tinycbor\CborValue: root item
          int: first second
          document.binary\cbor_encoder_init(@encoder, @bytes[0], 32, 0)
          standard.assert(document.binary\cbor_encoder_create_array(@encoder, @array, 2) = storage_extra_tinycbor.CborNoError())
          standard.assert(document.binary\cbor_encode_int(@array, 7) = storage_extra_tinycbor.CborNoError() && document.binary\cbor_encode_int(@array, -2) = storage_extra_tinycbor.CborNoError())
          standard.assert(document.binary\cbor_encoder_close_container_checked(@encoder, @array) = storage_extra_tinycbor.CborNoError())
          length :size_t document.binary\cbor_encoder_get_buffer_size(@encoder, @bytes[0])
          standard.assert(length = 3 && bytes[0] = 0x82 && bytes[1] = 7 && bytes[2] = 0x21)
          standard.assert(document.binary\cbor_parser_init(@bytes[0], length, 0, @parser, @root) = storage_extra_tinycbor.CborNoError())
          standard.assert(document.binary\cbor_value_enter_container(@root, @item) = storage_extra_tinycbor.CborNoError())
          standard.assert(document.binary\cbor_value_get_int(@item, @first) = storage_extra_tinycbor.CborNoError() && first = 7)
          standard.assert(document.binary\cbor_value_advance(@item) = storage_extra_tinycbor.CborNoError())
          standard.assert(document.binary\cbor_value_get_int(@item, @second) = storage_extra_tinycbor.CborNoError() && second = -2)
          standard.assert(document.binary\cbor_value_advance(@item) = storage_extra_tinycbor.CborNoError() && document.binary\cbor_value_at_end(@item))
          standard.assert(document.binary\cbor_value_leave_container(@root, @item) = storage_extra_tinycbor.CborNoError() && document.binary\cbor_value_at_end(@root))
          standard.puts("TinyCBOR array: 7, -2; 3 bytes")
          return: 0
  ```

  Прочитаем 7 и -2 последовательным продвижением итератора и убедимся, что массив и весь вход закончились. Выход занимает те же три канонических байта 82 07 21.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tinycbor_array.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tinycbor_array.lm3&lang=ru&ref=main#line-1)

- [`document.binary\cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L15622)

  Создает карту CBOR в stream CBOR, предоставленном `parentEncoder`, и инициализирует `mapEncoder`, чтобы элементы можно было добавлять на карту с помощью function CborEncoder. Сопоставление должно быть завершено путем вызова cbor_encoder_close_container() или cbor_encoder_close_container_checked() с теми же parameter `encoder` и `mapEncoder`.

  **Форма вызова [`cbor_encoder_create_map`](../../docs/core_catalog/bindings/document.lm2#L15622):**

  ```lm2
  document.binary\tinycbor\cbor_encoder_create_map(input_parentEncoder input_mapEncoder input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество пар элементов, вставленных в карту, должно быть ровно `length` элементов, иначе stream недействителен. Если при создании карты число неизвестно, вместо длины можно передать константу `CborIndefiniteLength`, и будет создана карта неопределенной длины.

  Ограничение реализации: TinyCBOR не может кодировать в stream более SIZE_MAX/2
   пар ключ-значение. Если длина `length` больше этого значения (и не равна `CborIndefiniteLength`), эта function возвращает ошибку CborErrorDataTooLarge.

  са: cbor_encoder_create_array

  </details>

  **Реализация C:** [cborencoder.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-561)

  Источник: [cborencoder.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-542) · [cbor.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-271) · [LMX adapter: document.lm2:15610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15610)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_51dca7d4afcb8b06).

  <a id="reading-method-capi_51dca7d4afcb8b06"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

- [`document.binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L15769)

  **Форма вызова [`cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L15769):**

  ```lm2
  document.binary\tinycbor\cbor_encoder_get_buffer_size(input_encoder input_buffer)
  ```

  **Реализация в заголовке:** [cbor.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-280) · [LMX adapter: document.lm2:15762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15762)

  Источник: [cbor.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-280) · [LMX adapter: document.lm2:15762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15762)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b4614a8ac8da2f6c).

  <a id="reading-method-capi_b4614a8ac8da2f6c"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L15660)

  Инициализирует structure CborEncoder `encoder`, указывая ее на buffer \a buffer размера `size.`. field `flags` в настоящее время не используется и должно быть равно нулю.

  **Форма вызова [`cbor_encoder_init`](../../docs/core_catalog/bindings/document.lm2#L15660):**

  ```lm2
  document.binary\tinycbor\cbor_encoder_init(input_encoder input_buffer input_size input_flags)
  ```

  **Реализация C:** [cborencoder.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-195)

  Источник: [cborencoder.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-190) · [cbor.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-241) · [LMX adapter: document.lm2:15648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15648)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_1cbc8a834cc08c9e).

  <a id="reading-method-capi_1cbc8a834cc08c9e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L15429)

  **Форма вызова [`cbor_encoder_init_writer`](../../docs/core_catalog/bindings/document.lm2#L15429):**

  ```lm2
  document.binary\tinycbor\cbor_encoder_init_writer(input_encoder input_writer input_arg3)
  ```

  **Реализация C:** [cborencoder.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-203)

  Источник: [cbor.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-242) · [LMX adapter: document.lm2:15420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15420) · [cborencoder.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborencoder.c&lang=ru#line-203)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0c0b86380a757226).

  <a id="reading-method-capi_0c0b86380a757226"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L2333)

  Записывает false на серверную часть

  **Форма вызова [`cmp_write_false`](../../docs/core_catalog/bindings/document.lm2#L2333):**

  ```lm2
  document.binary\cmp\cmp_write_false(input_ctx)
  ```

  **Реализация C:** [cmp.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1002)

  Источник: [cmp.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-170) · [LMX adapter: document.lm2:2312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2312) · [cmp.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-171) · [LMX adapter: document.lm2:2312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2312)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a983a6e7bdc377da).

  <a id="reading-method-capi_a983a6e7bdc377da"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`document.binary\cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L2060)

  **Форма вызова [`cmp_write_fixarray`](../../docs/core_catalog/bindings/document.lm2#L2060):**

  ```lm2
  document.binary\cmp\cmp_write_fixarray(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1258)

  Источник: [cmp.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-438) · [LMX adapter: document.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2044)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_5591b46df7cfe23f).

  <a id="reading-method-capi_5591b46df7cfe23f"></a>

  [По теме: Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

<a id="example-capi_4995926417c4fdcd"></a>
#### Пример на LMX · `apr_base64_encode_len`

Для трёх байтов входа рассчитаем размер строки Base64 вместе с завершающим нулём.

```lm2
Base64Capacity:
    return: int
    run:
        sourceBytes :int 3
        return: document.binary\apr_util\base64_encode_len(sourceBytes)
```

Три исходных байта превращаются в четыре символа. С учётом нуля для результата нужно выделить 5 байтов.

[`apr_base64_encode_len`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4995926417c4fdcd) · [Исходные данные](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2#L61)

**Практические примеры**

- [Собрать публичный URL из разобранных частей](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#scenario-more_systems_apu_uri_components)

<a id="example-capi_b4614a8ac8da2f6c"></a>
#### Пример на LMX · `cbor_encoder_get_buffer_size`

В восьмибайтовый буфер запишем через `cbor_encode_uint` целое число 24. Для измерения передадим тот же указатель на начало буфера.

```lm2
EncodedBytes:
    const: encoder :@document.binary\tinycbor\CborEncoder
    const: buffer :@uint8_t
    return: size_t
    run:
        return: document.binary\tinycbor\cbor_encoder_get_buffer_size(encoder buffer)
```

Длина равна 2. Первый байт CBOR указывает способ записи, второй содержит число 24.

[`cbor_encoder_get_buffer_size`](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b4614a8ac8da2f6c) · [Исходные данные](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2#L77)

**Практические примеры**

- [Пройти элементы массива TinyCBOR](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#scenario-more_data_tinycbor_array)
