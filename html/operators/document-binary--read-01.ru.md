# Декодирование и чтение — 1

Декодирование и чтение — библиотеки Apache APR-util, CMP, MPack, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L644) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L2753) | Чтение и запись MessagePack, теги и деревья. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L547) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L8525) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L15331) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

<a id="purpose-read"></a>
## Декодирование и чтение

Декодирование продвигается по входным байтам и проверяет ожидаемый тип. В MPack expect-варианты также проверяют границы или точное значение; QCBOR позволяет входить в контейнер и выбирать поле map по метке.

### Контейнеры и поля map

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `reader`, `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `szLabel`, `nLabel` | Метка поля map: szLabel задаёт строковую метку, nLabel — целочисленную. Варианты FromMap/InMap/ToMap используют её вместо последовательного выбора поля. |
| `pItem`, `pnValue`, `puValue`, `pdValue`, `pItemList`, `pValue`, `pbBool` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pEncodedCBOR`, `pDateString`, `MantissaBuffer`, `pBstr`, `pMantissa`, `pBytes`, `pText`, `pString` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uTagRequirement`, `uConvertTypes`, `max_count`, `count`, `min_count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `size` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10392)

  Введите array для декодирования в ограниченном режиме.

  **Форма вызова [`QCBORDecode_EnterArray`](../../docs/core_catalog/bindings/document.lm2#L10392):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArray(input_pCtx input_pItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_NO_MORE_ITEMS. Другие method, такие как QCBORDecode_GetInt64(),
  QCBORDecode_GetBignum()  и подобные, также могут вызываться до тех пор, пока QCBORDecode_GetError() не вернет QCBOR_SUCCESS.

  Другой вариант — получить количество элементов array из pItem->val.uCount, но учтите, что это не будет работать с array неопределенной длины, в отличие от QCBORDecode_GetError().

  Вложенное декодирование array может выполняться путем вызова QCBORDecode_EnterArray() или использования QCBORDecode_VGetNext() для спуска во вложенный array и обратно из него.

  QCBORDecode_Rewind() можно вызвать для перезапуска декодирования с первого элемента array.

  Когда все декодирование в array завершено, необходимо вызвать QCBORDecode_ExitArray(). Отсутствие соответствующего вызова QCBORDecode_ExitArray() для каждого вызова QCBORDecode_EnterArray() является ошибкой декодирования.
  В противном случае `QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN` будет возвращен при вызове QCBORDecode_Finish().

  После вызова QCBORDecode_ExitArray() кусор обхода находится в элементе сразу после array. Это справедливо независимо от того, были ли использованы все элементы array. QCBORDecode_ExitArray() можно даже вызвать сразу после QCBORDecode_EnterArray(), чтобы пропустить array и все его содержимое.

  Это работает одинаково для array определенной и неопределенной длины.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  При попытке ввести элемент данных, который не является array, будет установлен QCBOR_ERR_UNEXPECTED_TYPE.

  Вложенные array и карты можно вводить на глубину QCBOR_MAX_ARRAY_NESTING.

  См. также QCBORDecode_ExitArray(), QCBORDecode_EnterMap(),
  QCBORDecode_EnterBstrWrapped()  и QCBORDecode_GetArray().

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2256) · [Адаптер LMX: document.lm2:10381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10381)

  Источник: [qcbor_spiffy_decode.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-650) · [Адаптер LMX: document.lm2:10381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10381) · [qcbor_spiffy_decode.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-705) · [Адаптер LMX: document.lm2:10381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10381)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a6c23271a94b39e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:705 (qcbor: QCBORDecode_EnterArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-705) · [Адаптер LMX: document.lm2:10381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10381)

- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9800)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9800):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArrayFromMapN(input_pMe input_uLabel)
  ```

  **Реализация C:** [qcbor_decode.c:4116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4116)

  Источник: [qcbor_decode.c:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4112) · [qcbor_spiffy_decode.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9793)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_84785822a1b275a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:708 (qcbor: QCBORDecode_EnterArrayFromMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:9793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9793)

- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9254)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9254):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterArrayFromMapSZ(input_pMe input_szLabel)
  ```

  **Реализация C:** [qcbor_decode.c:4131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4131)

  Источник: [qcbor_decode.c:4127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4127) · [qcbor_spiffy_decode.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-711) · [Адаптер LMX: document.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9247)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_72788ab6dad08ce3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:711 (qcbor: QCBORDecode_EnterArrayFromMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-711) · [Адаптер LMX: document.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9247)

- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L10950)

  Декодируйте некоторую байтовую string CBOR.

  **Форма вызова [`QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L10950):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrapped(input_pCtx input_uTagRequirement input_pBstr)
  ```

  **Реализация C:** [qcbor_decode.c:4451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4451)

  Источник: [qcbor_spiffy_decode.h:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1950) · [Адаптер LMX: document.lm2:10923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10923) · [qcbor_spiffy_decode.h:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2002) · [Адаптер LMX: document.lm2:10923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10923)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2928f73f1a1cb071).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2002 (qcbor: QCBORDecode_EnterBstrWrapped)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2002) · [Адаптер LMX: document.lm2:10923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10923)

- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10157)

  **Форма вызова [`QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/bindings/document.lm2#L10157):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapN(input_pCtx input_nLabel input_uTagRequirement input_pBstr)
  ```

  **Реализация C:** [qcbor_decode.c:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4467)

  Источник: [qcbor_spiffy_decode.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2007) · [Адаптер LMX: document.lm2:10147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10147)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_01f4e009dbd3f7e3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2007 (qcbor: QCBORDecode_EnterBstrWrappedFromMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2007) · [Адаптер LMX: document.lm2:10147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10147)

- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9604)

  **Форма вызова [`QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9604):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pBstr)
  ```

  **Реализация C:** [qcbor_decode.c:4483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4483)

  Источник: [qcbor_spiffy_decode.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2013) · [Адаптер LMX: document.lm2:9594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9594)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b37ed48811b60e79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2013 (qcbor: QCBORDecode_EnterBstrWrappedFromMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2013) · [Адаптер LMX: document.lm2:9594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9594)

- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10418)

  Введите карту для расшифровки и поиска.

  **Форма вызова [`QCBORDecode_EnterMap`](../../docs/core_catalog/bindings/document.lm2#L10418):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMap(input_pCtx input_pItem)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2251) · [Адаптер LMX: document.lm2:10381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10381)

  Источник: [qcbor_spiffy_decode.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-796) · [Адаптер LMX: document.lm2:10381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10381) · [qcbor_spiffy_decode.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:10381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10381)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_68d6dd2a23e4c6ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:851 (qcbor: QCBORDecode_EnterMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:10381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10381)

- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9777)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9777):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMapFromMapN(input_pCtx input_nLabel)
  ```

  **Реализация C:** [qcbor_decode.c:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4079)

  Источник: [qcbor_decode.c:4075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4075) · [qcbor_spiffy_decode.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-854) · [Адаптер LMX: document.lm2:9770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9770)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_aac9a0f6db3def5a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:854 (qcbor: QCBORDecode_EnterMapFromMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-854) · [Адаптер LMX: document.lm2:9770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9770)

- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9231)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9231):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EnterMapFromMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация C:** [qcbor_decode.c:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4096)

  Источник: [qcbor_decode.c:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4092) · [qcbor_spiffy_decode.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-857) · [Адаптер LMX: document.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9224)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6879d6e6fc80f44e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:857 (qcbor: QCBORDecode_EnterMapFromMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-857) · [Адаптер LMX: document.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9224)

- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L14020)

  Выйти из array, который был введен.

  **Форма вызова [`QCBORDecode_ExitArray`](../../docs/core_catalog/bindings/document.lm2#L14020):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitArray(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2262) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

  Источник: [qcbor_spiffy_decode.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-714) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011) · [qcbor_spiffy_decode.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-732) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0aca1ce275336039).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:732 (qcbor: QCBORDecode_ExitArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-732) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L14028)

  Был введен выход из CBOR, завернутого в bstr.

  **Форма вызова [`QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/bindings/document.lm2#L14028):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitBstrWrapped(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:4499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4499)

  Источник: [qcbor_decode.c:4495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4495) · [qcbor_spiffy_decode.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2019) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e5e2233ceb82b1b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2033 (qcbor: QCBORDecode_ExitBstrWrapped)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2033) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L14038)

  Выйдите из введенной карты.

  **Форма вызова [`QCBORDecode_ExitMap`](../../docs/core_catalog/bindings/document.lm2#L14038):**

  ```lm2
  document\binary\qcbor\QCBORDecode_ExitMap(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2268) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

  Источник: [qcbor_spiffy_decode.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-860) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011) · [qcbor_spiffy_decode.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-878) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1d9b3ce434185c7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:878 (qcbor: QCBORDecode_ExitMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-878) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9832)

  **Форма вызова [`QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9832):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArrayFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2300) · [Адаптер LMX: document.lm2:9822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9822)

  Источник: [qcbor_spiffy_decode.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-784) · [Адаптер LMX: document.lm2:9822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9822)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_dfccf4ca4e04e607).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:784 (qcbor: QCBORDecode_GetArrayFromMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-784) · [Адаптер LMX: document.lm2:9822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9822)

- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9286)

  **Форма вызова [`QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9286):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArrayFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2316) · [Адаптер LMX: document.lm2:9276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9276)

  Источник: [qcbor_spiffy_decode.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-790) · [Адаптер LMX: document.lm2:9276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9276)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_106eec530b745175).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:790 (qcbor: QCBORDecode_GetArrayFromMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-790) · [Адаптер LMX: document.lm2:9276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9276)

- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10135)

  **Форма вызова [`QCBORDecode_GetB64InMapN`](../../docs/core_catalog/bindings/document.lm2#L10135):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64InMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2832) · [Адаптер LMX: document.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10125)

  Источник: [qcbor_spiffy_decode.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1777) · [Адаптер LMX: document.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10125)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ef0e3b8ac8d35bdb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1777 (qcbor: QCBORDecode_GetB64InMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1777) · [Адаптер LMX: document.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10125)

- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9582)

  **Форма вызова [`QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9582):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64InMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2848) · [Адаптер LMX: document.lm2:9572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9572)

  Источник: [qcbor_spiffy_decode.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1783) · [Адаптер LMX: document.lm2:9572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9572)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b341e277a9e0c08c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1783 (qcbor: QCBORDecode_GetB64InMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1783) · [Адаптер LMX: document.lm2:9572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9572)

- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L10143)

  **Форма вызова [`QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/bindings/document.lm2#L10143):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URLInMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2879) · [Адаптер LMX: document.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10125)

  Источник: [qcbor_spiffy_decode.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1814) · [Адаптер LMX: document.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10125)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_63a3d6d4803e202d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1814 (qcbor: QCBORDecode_GetB64URLInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1814) · [Адаптер LMX: document.lm2:10125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10125)

- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9590)

  **Форма вызова [`QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9590):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URLInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2895) · [Адаптер LMX: document.lm2:9572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9572)

  Источник: [qcbor_spiffy_decode.h:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1820) · [Адаптер LMX: document.lm2:9572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9572)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b53fb4b2bbd70442).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1820 (qcbor: QCBORDecode_GetB64URLInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1820) · [Адаптер LMX: document.lm2:9572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9572)

- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10084)

  **Форма вызова [`QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10084):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7309)

  Источник: [qcbor_spiffy_decode.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1694) · [Адаптер LMX: document.lm2:10067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10067)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_911b17b72d9bfc62).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1694 (qcbor: QCBORDecode_GetBigFloatBigInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1694) · [Адаптер LMX: document.lm2:10067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10067)

- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9539)

  **Форма вызова [`QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9539):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7342)

  Источник: [qcbor_spiffy_decode.h:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1703) · [Адаптер LMX: document.lm2:9522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9522)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a74b2b12c64faf8e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1703 (qcbor: QCBORDecode_GetBigFloatBigInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1703) · [Адаптер LMX: document.lm2:9522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9522)

- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L10302)

  **Форма вызова [`QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/bindings/document.lm2#L10302):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7219)

  Источник: [qcbor_spiffy_decode.h:1646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1646) · [Адаптер LMX: document.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10290)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2188b27a74c9fdc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1646 (qcbor: QCBORDecode_GetBigFloatInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1646) · [Адаптер LMX: document.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10290)

- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9749)

  **Форма вызова [`QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9749):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7248)

  Источник: [qcbor_spiffy_decode.h:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1653) · [Адаптер LMX: document.lm2:9737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9737)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2a9603369b985c79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1653 (qcbor: QCBORDecode_GetBigFloatInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1653) · [Адаптер LMX: document.lm2:9737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9737)

- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L10254)

  **Форма вызова [`QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/bindings/document.lm2#L10254):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignumInMapN(input_pCtx input_nLabel input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  **Реализация C:** [qcbor_decode.c:4979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4979)

  Источник: [qcbor_spiffy_decode.h:1457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1457) · [Адаптер LMX: document.lm2:10242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10242)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_08e421a21f242338).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1457 (qcbor: QCBORDecode_GetBignumInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1457) · [Адаптер LMX: document.lm2:10242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10242)

- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9701)

  **Форма вызова [`QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9701):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignumInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  **Реализация C:** [qcbor_decode.c:5002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5002)

  Источник: [qcbor_spiffy_decode.h:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1464) · [Адаптер LMX: document.lm2:9689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9689)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d7edbfc5536ee5b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1464 (qcbor: QCBORDecode_GetBignumInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1464) · [Адаптер LMX: document.lm2:9689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9689)

- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L10221)

  **Форма вызова [`QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/bindings/document.lm2#L10221):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapN(input_pCtx input_nLabel input_uTagRequirement input_pUUID)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3036) · [Адаптер LMX: document.lm2:10211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10211)

  Источник: [qcbor_spiffy_decode.h:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1937) · [Адаптер LMX: document.lm2:10211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10211)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c36eb74f122f813a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1937 (qcbor: QCBORDecode_GetBinaryUUIDInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1937) · [Адаптер LMX: document.lm2:10211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10211)

- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9668)

  **Форма вызова [`QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9668):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUIDInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pUUID)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3052) · [Адаптер LMX: document.lm2:9658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9658)

  Источник: [qcbor_spiffy_decode.h:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1943) · [Адаптер LMX: document.lm2:9658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9658)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5cdc575c2bfcd25f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1943 (qcbor: QCBORDecode_GetBinaryUUIDInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1943) · [Адаптер LMX: document.lm2:9658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9658)

- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L9905)

  **Форма вызова [`QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/bindings/document.lm2#L9905):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBoolInMapN(input_pCtx input_nLabel input_pbBool)
  ```

  **Реализация C:** [qcbor_decode.c:4579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4579)

  Источник: [qcbor_spiffy_decode.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:9897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9897)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_834b21dd3cd1a045).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1144 (qcbor: QCBORDecode_GetBoolInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:9897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9897)

- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9360)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9360):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBoolInMapSZ(input_pCtx input_szLabel input_pbBool)
  ```

  **Реализация C:** [qcbor_decode.c:4593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4593)

  Источник: [qcbor_decode.c:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4589) · [qcbor_spiffy_decode.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1149) · [Адаптер LMX: document.lm2:9351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9351)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a7f35d7f0e950820).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1149 (qcbor: QCBORDecode_GetBoolInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1149) · [Адаптер LMX: document.lm2:9351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9351)

- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9853)

  **Форма вызова [`QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9853):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteStringInMapN(input_pCtx input_nLabel input_pBytes)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2541) · [Адаптер LMX: document.lm2:9845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9845)

  Источник: [qcbor_spiffy_decode.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-478) · [Адаптер LMX: document.lm2:9845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9845)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3c090c61e6666667).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:478 (qcbor: QCBORDecode_GetByteStringInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-478) · [Адаптер LMX: document.lm2:9845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9845)

- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9307)

  **Форма вызова [`QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9307):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteStringInMapSZ(input_pCtx input_szLabel input_pBytes)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2555) · [Адаптер LMX: document.lm2:9299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9299)

  Источник: [qcbor_spiffy_decode.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:9299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9299)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e2b4c2e5e0bbe7f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:483 (qcbor: QCBORDecode_GetByteStringInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:9299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9299)

- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10171)

  **Форма вызова [`QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10171):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2688) · [Адаптер LMX: document.lm2:10161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10161)

  Источник: [qcbor_spiffy_decode.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1254) · [Адаптер LMX: document.lm2:10161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10161)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7bb249e46163df25).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1254 (qcbor: QCBORDecode_GetDateStringInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1254) · [Адаптер LMX: document.lm2:10161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10161)

- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9618)

  **Форма вызова [`QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9618):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2704) · [Адаптер LMX: document.lm2:9608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9608)

  Источник: [qcbor_spiffy_decode.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1260) · [Адаптер LMX: document.lm2:9608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9608)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c867b9752a83652e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1260 (qcbor: QCBORDecode_GetDateStringInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1260) · [Адаптер LMX: document.lm2:9608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9608)

- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10179)

  **Форма вызова [`QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L10179):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2735) · [Адаптер LMX: document.lm2:10161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10161)

  Источник: [qcbor_spiffy_decode.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1290) · [Адаптер LMX: document.lm2:10161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10161)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a465f4c36b50bb92).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1290 (qcbor: QCBORDecode_GetDaysStringInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1290) · [Адаптер LMX: document.lm2:10161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10161)

- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9626)

  **Форма вызова [`QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9626):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2751) · [Адаптер LMX: document.lm2:9608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9608)

  Источник: [qcbor_spiffy_decode.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1296) · [Адаптер LMX: document.lm2:9608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9608)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6b38df4a184f64e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1296 (qcbor: QCBORDecode_GetDaysStringInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1296) · [Адаптер LMX: document.lm2:9608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9608)

- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10104)

  **Форма вызова [`QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/bindings/document.lm2#L10104):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pbMantissaIsNegative input_pbIsNegative input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7124)

  Источник: [qcbor_spiffy_decode.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1594) · [Адаптер LMX: document.lm2:10088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10088)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ba9538e5e36ec1a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1594 (qcbor: QCBORDecode_GetDecimalFractionBigInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1594) · [Адаптер LMX: document.lm2:10088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10088)

- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9551)

  **Форма вызова [`QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9551):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7158)

  Источник: [qcbor_spiffy_decode.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1603) · [Адаптер LMX: document.lm2:9522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9522)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_99f1713232cc2a93).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1603 (qcbor: QCBORDecode_GetDecimalFractionBigInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1603) · [Адаптер LMX: document.lm2:9522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9522)

- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L10311)

  **Форма вызова [`QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/bindings/document.lm2#L10311):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7034)

  Источник: [qcbor_spiffy_decode.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1527) · [Адаптер LMX: document.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10290)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b5bb981e04cc1f85).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1527 (qcbor: QCBORDecode_GetDecimalFractionInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1527) · [Адаптер LMX: document.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10290)

- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9765)

  **Форма вызова [`QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9765):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionInMapSZ(input_pMe input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7063)

  Источник: [qcbor_spiffy_decode.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1534) · [Адаптер LMX: document.lm2:9753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9753)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_48aee0961251bbd0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1534 (qcbor: QCBORDecode_GetDecimalFractionInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1534) · [Адаптер LMX: document.lm2:9753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9753)

- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9948)

  **Форма вызова [`QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9948):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
  ```

  **Реализация C:** [qcbor_decode.c:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6635)

  Источник: [qcbor_spiffy_decode.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-635) · [Адаптер LMX: document.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9938)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4a600a216af48471).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:635 (qcbor: QCBORDecode_GetDoubleConvertAllInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-635) · [Адаптер LMX: document.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9938)

- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9403)

  **Форма вызова [`QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9403):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
  ```

  **Реализация C:** [qcbor_decode.c:6668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6668)

  Источник: [qcbor_spiffy_decode.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-641) · [Адаптер LMX: document.lm2:9393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9393)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_811c49839eea803e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:641 (qcbor: QCBORDecode_GetDoubleConvertAllInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-641) · [Адаптер LMX: document.lm2:9393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9393)

- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9956)

  **Форма вызова [`QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9956):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2466) · [Адаптер LMX: document.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9938)

  Источник: [qcbor_spiffy_decode.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-594) · [Адаптер LMX: document.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9938)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0552689181f9a7f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:594 (qcbor: QCBORDecode_GetDoubleConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-594) · [Адаптер LMX: document.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9938)

- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9411)

  **Форма вызова [`QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9411):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2480) · [Адаптер LMX: document.lm2:9393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9393)

  Источник: [qcbor_spiffy_decode.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-600) · [Адаптер LMX: document.lm2:9393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9393)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_db27994ce0e48d67).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:600 (qcbor: QCBORDecode_GetDoubleConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-600) · [Адаптер LMX: document.lm2:9393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9393)

- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9878)

  **Форма вызова [`QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9878):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleInMapN(input_pCtx input_nLabel input_pdValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2500) · [Адаптер LMX: document.lm2:9870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9870)

  Источник: [qcbor_spiffy_decode.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-547) · [Адаптер LMX: document.lm2:9870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9870)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c2df94aaed52fd87).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:547 (qcbor: QCBORDecode_GetDoubleInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-547) · [Адаптер LMX: document.lm2:9870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9870)

- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9332)

  **Форма вызова [`QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9332):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleInMapSZ(input_pCtx input_szLabel input_pdValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2511) · [Адаптер LMX: document.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9324)

  Источник: [qcbor_spiffy_decode.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-552) · [Адаптер LMX: document.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9324)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3b67c2aa9cc2be09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:552 (qcbor: QCBORDecode_GetDoubleInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-552) · [Адаптер LMX: document.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9324)

- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L10285)

  Открытая function, см. заголовок файла qcbor/qcbor_spiffy_decode.h.

  **Форма вызова [`QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/bindings/document.lm2#L10285):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDateInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnTime)
  ```

  **Реализация C:** [qcbor_decode.c:4761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4761)

  Источник: [qcbor_decode.c:4757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4757) · [qcbor_spiffy_decode.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1351) · [Адаптер LMX: document.lm2:10274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10274)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_02a1ddd2f526091c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1351 (qcbor: QCBORDecode_GetEpochDateInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1351) · [Адаптер LMX: document.lm2:10274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10274)

- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9732)

  Открытая function, см. заголовок файла qcbor/qcbor_spiffy_decode.h.

  **Форма вызова [`QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9732):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDateInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnTime)
  ```

  **Реализация C:** [qcbor_decode.c:4776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4776)

  Источник: [qcbor_decode.c:4772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4772) · [qcbor_spiffy_decode.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1357) · [Адаптер LMX: document.lm2:9721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9721)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0fa4bd328b692ff6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1357 (qcbor: QCBORDecode_GetEpochDateInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1357) · [Адаптер LMX: document.lm2:9721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9721)

- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L10270)

  Открытая function, см. заголовок qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/bindings/document.lm2#L10270):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDaysInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnDays)
  ```

  **Реализация C:** [qcbor_decode.c:4857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4857)

  Источник: [qcbor_decode.c:4853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4853) · [qcbor_spiffy_decode.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1388) · [Адаптер LMX: document.lm2:10259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10259)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_db441bd5632fbb0b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1388 (qcbor: QCBORDecode_GetEpochDaysInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1388) · [Адаптер LMX: document.lm2:10259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10259)

- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9717)

  Открытая function, см. заголовок qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9717):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDaysInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnDays)
  ```

  **Реализация C:** [qcbor_decode.c:4872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4872)

  Источник: [qcbor_decode.c:4868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4868) · [qcbor_spiffy_decode.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1394) · [Адаптер LMX: document.lm2:9706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9706)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f5f5771a986bcb2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1394 (qcbor: QCBORDecode_GetEpochDaysInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1394) · [Адаптер LMX: document.lm2:9706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9706)

- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9990)

  **Форма вызова [`QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L9990):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
  ```

  **Реализация C:** [qcbor_decode.c:5828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5828)

  Источник: [qcbor_spiffy_decode.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-343) · [Адаптер LMX: document.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9979)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1adb48ac336f51ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:343 (qcbor: QCBORDecode_GetInt64ConvertAllInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-343) · [Адаптер LMX: document.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9979)

- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9445)

  **Форма вызова [`QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9445):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
  ```

  **Реализация C:** [qcbor_decode.c:5861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5861)

  Источник: [qcbor_spiffy_decode.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:9434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9434)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ec5424325926d34e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:349 (qcbor: QCBORDecode_GetInt64ConvertAllInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-349) · [Адаптер LMX: document.lm2:9434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9434)

- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9999)

  **Форма вызова [`QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9999):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2396) · [Адаптер LMX: document.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9979)

  Источник: [qcbor_spiffy_decode.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9979)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3d48bfc090753083).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:288 (qcbor: QCBORDecode_GetInt64ConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:9979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9979)

- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9454)

  **Форма вызова [`QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9454):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2410) · [Адаптер LMX: document.lm2:9434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9434)

  Источник: [qcbor_spiffy_decode.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:9434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9434)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fadd33cdeb17846d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:294 (qcbor: QCBORDecode_GetInt64ConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:9434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9434)

- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9892)

  **Форма вызова [`QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9892):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64InMapN(input_pCtx input_nLabel input_pnValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2430) · [Адаптер LMX: document.lm2:9883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9883)

  Источник: [qcbor_spiffy_decode.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:9883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9883)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ee64f8dd8efc3884).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:235 (qcbor: QCBORDecode_GetInt64InMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:9883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9883)

- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9346)

  **Форма вызова [`QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9346):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64InMapSZ(input_pCtx input_szLabel input_pnValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2441) · [Адаптер LMX: document.lm2:9337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9337)

  Источник: [qcbor_spiffy_decode.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:9337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9337)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cd03128b56f6de1f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:240 (qcbor: QCBORDecode_GetInt64InMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:9337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9337)

- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L10120)

  Получите элемент на карте по метке и type.

  **Форма вызова [`QCBORDecode_GetItemInMapN`](../../docs/core_catalog/bindings/document.lm2#L10120):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemInMapN(input_pCtx input_nLabel input_uQcborType input_pItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_MAP_NOT_ENTERED установлен.

  На карте осуществляется поиск элемента с запрошенной меткой и type.
  QCBOR_TYPE_ANY можно указать для поиска label без проверки type.

  Это всегда будет выполнять поиск по всей карте. При этом всегда будет выполняться обнаружение повторяющихся меток с установкой `QCBOR_ERR_DUPLICATE_LABEL`, если искомая метка встречается более одного раза.

  Повторяющиеся labels обнаруживаются только для искомого item.

  При этом выполняется полное декодирование каждого искомого элемента на карте, что включает в себя полный обход каждого элемента. Для карт с небольшой вложенностью это не имеет большого значения, но может иметь значение для больших глубоко вложенных structure CBOR на медленных CPUs.

  Положение курсора перемещения не изменяется.

  См. `Decode`-Errors-Overview "Decode Errors Overview".

  См. также QCBORDecode_GetItemsInMap() для обсуждения ошибок.

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:3535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3535)

  Источник: [qcbor_decode.c:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3531) · [qcbor_spiffy_decode.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-966) · [Адаптер LMX: document.lm2:10109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10109)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_01056ac818259299).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1001 (qcbor: QCBORDecode_GetItemInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1001) · [Адаптер LMX: document.lm2:10109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10109)

- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9567)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9567):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemInMapSZ(input_pCtx input_szLabel input_uQcborType input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:3574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3574)

  Источник: [qcbor_decode.c:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3570) · [qcbor_spiffy_decode.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1007) · [Адаптер LMX: document.lm2:9556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9556)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b66ba4262de31122).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1007 (qcbor: QCBORDecode_GetItemInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1007) · [Адаптер LMX: document.lm2:9556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9556)

- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10377)

  Эффективно получайте несколько помеченных элементов с карты CBOR.

  **Форма вызова [`QCBORDecode_GetItemsInMap`](../../docs/core_catalog/bindings/document.lm2#L10377):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemsInMap(input_pCtx input_pItemList)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pItemList — это array, содержащий до `QCBOR_DECODE_MAX_GET_ITEMS` элементов, оканчивающийся элементом с `uLabelType` == `QCBOR_TYPE_NONE`.

  . На входе каждый элемент в `pItemList` указывает:
  - Метка для поиска (field `uLabelType` и `label`).
  - Ожидаемый type CBOR (`uDataType`).
  - Чтобы соответствовать любому type, независимо от его type CBOR, установите для `uDataType` значение QCBOR_TYPE_ANY.

  При выводе каждый элемент в `pItemList` может содержать найденный элемент:
  - `uDataType` — datatype для найденных элементов или `QCBOR_TYPE_NONE`, если метка не совпала.
  — `value` — значение найденного предмета.

  Это CPU эффективно, поскольку карта просматривается только один раз, а не сканируется для каждой метки отдельно.

  Эта function возвращает карты и array, содержащиеся в карте, но не предоставляет возможности спускаться к ним или декодировать их. Для обработки вложенных карт и array используйте function type QCBORDecode_EnterMapFromMapN(), QCBORDecode_EnterArrayFromMapN(),
   и подобные.

  Положение курсора в декодере сохраняется; эта function не продвигает его.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  Эта function может устанавливать следующие ошибки:

  - `QCBOR_ERR_MAP_NOT_ENTERED` --- вызывается перед вводом карты с помощью QCBORDecode_EnterMap() или аналогичного.

  - `QCBOR_ERR_DUPLICATE_LABEL` --- Одна из искомых меток дублируется во входных данных CBOR.

  - `QCBOR_ERR_HIT_END` ---  и другие ошибки корректности согласно QCBORDecode_IsNotWellFormedError().

  - `QCBOR_ERR_UNEXPECTED_TYPE` --- . type найденного элемента не соответствует ожидаемому `uDataType.`

  - `QCBOR_ERR_ARRAY_NESTING_TOO_DEEP` ---  и другие ошибки ограничения реализации QCBOR.

  Поскольку просматривается вся карта, эти ошибки могут возникать в несвязанных элементах, а не только в тех, которые ищутся.

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  sa: QCBORDecode_GetItemInMapN(), QCBORDecode_GetItemInMapSZ()  и QCBORDecode_GetItemsInMapWithCallback().

  </details>

  **Реализация C:** [qcbor_decode.c:3986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3986)

  Источник: [qcbor_decode.c:3982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3982) · [qcbor_spiffy_decode.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1013) · [Адаптер LMX: document.lm2:10370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10370)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a9f0d8abb54d91b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1072 (qcbor: QCBORDecode_GetItemsInMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1072) · [Адаптер LMX: document.lm2:10370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10370)

- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10501)

  Получите сразу группу помеченных элементов с карты с помощью callback.

  **Форма вызова [`QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/bindings/document.lm2#L10501):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetItemsInMapWithCallback(input_pCtx input_pItemList input_pCallbackCtx input_pfCB)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBORItemCallback QCBORItemCallback, который вызывается для несовпадающих элементов.

  Это ищет карту типа QCBORDecode_GetItemsInMap(), но вызывает callback для несовпадающих элементов, а не игнорирует их. Если @c pItemList пуст, callback будет вызываться для каждого элемента на карте.

  Как и QCBORDecode_GetItemsInMap(), он находит и выполняет callback только для элементов на верхнем уровне введенной карты. Элементы во вложенных картах и ​​array пропускаются и не являются кандидатами на сопоставление или callback.

  См. QCBORItemCallback() для обработки ошибок.

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3996)

  Источник: [qcbor_decode.c:3992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3992) · [qcbor_spiffy_decode.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1094) · [Адаптер LMX: document.lm2:10490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10490)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3b10f3f342b58df9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1119 (qcbor: QCBORDecode_GetItemsInMapWithCallback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1119) · [Адаптер LMX: document.lm2:10490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10490)

- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L10238)

  **Форма вызова [`QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/bindings/document.lm2#L10238):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapN(input_pCtx input_nLabel input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2984) · [Адаптер LMX: document.lm2:10226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10226)

  Источник: [qcbor_spiffy_decode.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1899) · [Адаптер LMX: document.lm2:10226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10226)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ea5e1eb3196af387).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1899 (qcbor: QCBORDecode_GetMIMEMessageInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1899) · [Адаптер LMX: document.lm2:10226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10226)

- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9685)

  **Форма вызова [`QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9685):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessageInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3002) · [Адаптер LMX: document.lm2:9673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9673)

  Источник: [qcbor_spiffy_decode.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1907) · [Адаптер LMX: document.lm2:9673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9673)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_89e0775921dbb7e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1907 (qcbor: QCBORDecode_GetMIMEMessageInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1907) · [Адаптер LMX: document.lm2:9673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9673)

- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9840)

  **Форма вызова [`QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/bindings/document.lm2#L9840):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMapFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2347) · [Адаптер LMX: document.lm2:9822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9822)

  Источник: [qcbor_spiffy_decode.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-930) · [Адаптер LMX: document.lm2:9822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9822)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fd9c983236d57170).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:930 (qcbor: QCBORDecode_GetMapFromMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-930) · [Адаптер LMX: document.lm2:9822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9822)

- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9294)

  **Форма вызова [`QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9294):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMapFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2363) · [Адаптер LMX: document.lm2:9276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9276)

  Источник: [qcbor_spiffy_decode.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:9276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9276)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d5e71383d045ac66).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:936 (qcbor: QCBORDecode_GetMapFromMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:9276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9276)

- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L9783)

  **Форма вызова [`QCBORDecode_GetNullInMapN`](../../docs/core_catalog/bindings/document.lm2#L9783):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNullInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2628) · [Адаптер LMX: document.lm2:9770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9770)

  Источник: [qcbor_spiffy_decode.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1168) · [Адаптер LMX: document.lm2:9770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9770)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_695e6a75d6ff24cd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1168 (qcbor: QCBORDecode_GetNullInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1168) · [Адаптер LMX: document.lm2:9770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9770)

- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9237)

  **Форма вызова [`QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9237):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNullInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2636) · [Адаптер LMX: document.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9224)

  Источник: [qcbor_spiffy_decode.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1172) · [Адаптер LMX: document.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9224)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f5bd69e163543174).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1172 (qcbor: QCBORDecode_GetNullInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1172) · [Адаптер LMX: document.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9224)

- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L10193)

  **Форма вызова [`QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/bindings/document.lm2#L10193):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegexInMapN(input_pCtx input_nLabel input_uTagRequirement input_pRegex)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2927) · [Адаптер LMX: document.lm2:10183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10183)

  Источник: [qcbor_spiffy_decode.h:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1849) · [Адаптер LMX: document.lm2:10183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10183)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c7bc51f1783517d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1849 (qcbor: QCBORDecode_GetRegexInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1849) · [Адаптер LMX: document.lm2:10183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10183)

- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9640)

  **Форма вызова [`QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9640):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegexInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pRegex)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2943) · [Адаптер LMX: document.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9630)

  Источник: [qcbor_spiffy_decode.h:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1855) · [Адаптер LMX: document.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9630)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a140aa3aab0ab591).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1855 (qcbor: QCBORDecode_GetRegexInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1855) · [Адаптер LMX: document.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9630)

- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9933)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/bindings/document.lm2#L9933):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimpleInMapN(input_pCtx input_nLabel input_puSimpleValue)
  ```

  **Реализация C:** [qcbor_decode.c:4668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4668)

  Источник: [qcbor_decode.c:4664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4664) · [qcbor_spiffy_decode.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1218) · [Адаптер LMX: document.lm2:9924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9924)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_04e2d4372bf0581d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1218 (qcbor: QCBORDecode_GetSimpleInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1218) · [Адаптер LMX: document.lm2:9924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9924)

- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9388)

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  **Форма вызова [`QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9388):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimpleInMapSZ(input_pCtx input_szLabel input_puSimpleValue)
  ```

  **Реализация C:** [qcbor_decode.c:4681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4681)

  Источник: [qcbor_decode.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4677) · [qcbor_spiffy_decode.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1223) · [Адаптер LMX: document.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9379)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7b6bcef90ca90c5c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1223 (qcbor: QCBORDecode_GetSimpleInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1223) · [Адаптер LMX: document.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9379)

- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9865)

  **Форма вызова [`QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9865):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextStringInMapN(input_pCtx input_nLabel input_pText)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2585) · [Адаптер LMX: document.lm2:9857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9857)

  Источник: [qcbor_spiffy_decode.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:9857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9857)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b6d5d2cfd99dec7a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:508 (qcbor: QCBORDecode_GetTextStringInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:9857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9857)

- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9319)

  **Форма вызова [`QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9319):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextStringInMapSZ(input_pCtx input_szLabel input_pText)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2602) · [Адаптер LMX: document.lm2:9311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9311)

  Источник: [qcbor_spiffy_decode.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:9311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9311)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2560018ff2cb1db7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:513 (qcbor: QCBORDecode_GetTextStringInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:9311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9311)

- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10034)

  **Форма вызова [`QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/bindings/document.lm2#L10034):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
  ```

  **Реализация C:** [qcbor_decode.c:6223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6223)

  Источник: [qcbor_spiffy_decode.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:10023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10023)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_310a2dfb181804d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:446 (qcbor: QCBORDecode_GetUInt64ConvertAllInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:10023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10023)

- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9489)

  **Форма вызова [`QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9489):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
  ```

  **Реализация C:** [qcbor_decode.c:6256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6256)

  Источник: [qcbor_spiffy_decode.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:9478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9478)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9ad6ff6216da4f4d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:452 (qcbor: QCBORDecode_GetUInt64ConvertAllInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:9478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9478)

- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10043)

  **Форма вызова [`QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10043):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2194) · [Адаптер LMX: document.lm2:10023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10023)

  Источник: [qcbor_spiffy_decode.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:10023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10023)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8ca8f441ec027697).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:415 (qcbor: QCBORDecode_GetUInt64ConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:10023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10023)

- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9498)

  **Форма вызова [`QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9498):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2208) · [Адаптер LMX: document.lm2:9478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9478)

  Источник: [qcbor_spiffy_decode.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-421) · [Адаптер LMX: document.lm2:9478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9478)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_da46b3f11f7aa5ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:421 (qcbor: QCBORDecode_GetUInt64ConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-421) · [Адаптер LMX: document.lm2:9478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9478)

- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9919)

  **Форма вызова [`QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/bindings/document.lm2#L9919):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64InMapN(input_pCtx input_nLabel input_puValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2228) · [Адаптер LMX: document.lm2:9910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9910)

  Источник: [qcbor_spiffy_decode.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-375) · [Адаптер LMX: document.lm2:9910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9910)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2fb9c759a0a3e8e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:375 (qcbor: QCBORDecode_GetUInt64InMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-375) · [Адаптер LMX: document.lm2:9910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9910)

- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9374)

  **Форма вызова [`QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9374):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64InMapSZ(input_pCtx input_szLabel input_puValue)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2239) · [Адаптер LMX: document.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9365)

  Источник: [qcbor_spiffy_decode.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9365)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_563fe7284d056dfe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:380 (qcbor: QCBORDecode_GetUInt64InMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:9365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9365)

- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L10207)

  **Форма вызова [`QCBORDecode_GetURIInMapN`](../../docs/core_catalog/bindings/document.lm2#L10207):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURIInMapN(input_pCtx input_nLabel input_uTagRequirement input_pURI)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2784) · [Адаптер LMX: document.lm2:10197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10197)

  Источник: [qcbor_spiffy_decode.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1739) · [Адаптер LMX: document.lm2:10197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10197)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6ccdaf0d4de17daa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1739 (qcbor: QCBORDecode_GetURIInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1739) · [Адаптер LMX: document.lm2:10197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10197)

- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9654)

  **Форма вызова [`QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9654):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURIInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pURI)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2800) · [Адаптер LMX: document.lm2:9644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9644)

  Источник: [qcbor_spiffy_decode.h:1745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1745) · [Адаптер LMX: document.lm2:9644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9644)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fb62d6ebba42dfff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1745 (qcbor: QCBORDecode_GetURIInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1745) · [Адаптер LMX: document.lm2:9644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9644)

- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L9789)

  **Форма вызова [`QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/bindings/document.lm2#L9789):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefinedInMapN(input_pCtx input_nLabel)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2655) · [Адаптер LMX: document.lm2:9770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9770)

  Источник: [qcbor_spiffy_decode.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1191) · [Адаптер LMX: document.lm2:9770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9770)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_90bbd4741ef9d6a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1191 (qcbor: QCBORDecode_GetUndefinedInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1191) · [Адаптер LMX: document.lm2:9770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9770)

- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9243)

  **Форма вызова [`QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9243):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefinedInMapSZ(input_pCtx input_szLabel)
  ```

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2663) · [Адаптер LMX: document.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9224)

  Источник: [qcbor_spiffy_decode.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1195) · [Адаптер LMX: document.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9224)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_26f242b70a10b3c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1195 (qcbor: QCBORDecode_GetUndefinedInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1195) · [Адаптер LMX: document.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9224)

- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10873)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10873):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_EnterBoundedMapOrArray(input_pCtx input_uType input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:4160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4160)

  Источник: [qcbor_spiffy_decode.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2068) · [Адаптер LMX: document.lm2:10864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10864) · [qcbor_spiffy_decode.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2070) · [Адаптер LMX: document.lm2:10864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10864)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5b008b01cfe3c1ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2070 (qcbor: QCBORDecode_Private_EnterBoundedMapOrArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2070) · [Адаптер LMX: document.lm2:10864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10864)

- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10811)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/bindings/document.lm2#L10811):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_ExitBoundedMapOrArray(input_pCtx input_uType)
  ```

  **Реализация C:** [qcbor_decode.c:4299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4299)

  Источник: [qcbor_spiffy_decode.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2074) · [Адаптер LMX: document.lm2:10804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10804) · [qcbor_spiffy_decode.h:2076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2076) · [Адаптер LMX: document.lm2:10804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10804)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7a15f3ff18fbde70).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2076 (qcbor: QCBORDecode_Private_ExitBoundedMapOrArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2076) · [Адаптер LMX: document.lm2:10804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10804)

- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9974)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L9974):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6404)

  Источник: [qcbor_spiffy_decode.h:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2112) · [Адаптер LMX: document.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9961) · [qcbor_spiffy_decode.h:2114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2114) · [Адаптер LMX: document.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9961)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f7b3fd051f9181b8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2114 (qcbor: QCBORDecode_Private_GetDoubleConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2114) · [Адаптер LMX: document.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9961)

- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9429)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9429):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6433)

  Источник: [qcbor_spiffy_decode.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2120) · [Адаптер LMX: document.lm2:9416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9416) · [qcbor_spiffy_decode.h:2122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2122) · [Адаптер LMX: document.lm2:9416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9416)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_eebb4071c7a5f6cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2122 (qcbor: QCBORDecode_Private_GetDoubleConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2122) · [Адаптер LMX: document.lm2:9416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9416)

- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10018)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10018):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Почти общедоступный method декодирования числа и преобразования в int64_t (получастный).

  </details>

  **Реализация C:** [qcbor_decode.c:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5617)

  Источник: [qcbor_decode.c:5605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5605) · [qcbor_spiffy_decode.h:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2087) · [Адаптер LMX: document.lm2:10004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10004)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1d18962b5ec167d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2089 (qcbor: QCBORDecode_Private_GetInt64ConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2089) · [Адаптер LMX: document.lm2:10004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10004)

- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9473)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9473):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Почти общедоступный method декодирования числа и преобразования в int64_t (получастный).

  </details>

  **Реализация C:** [qcbor_decode.c:5645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5645)

  Источник: [qcbor_decode.c:5633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5633) · [qcbor_spiffy_decode.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2095) · [Адаптер LMX: document.lm2:9459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9459)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f6d5c30954f1a357).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2097 (qcbor: QCBORDecode_Private_GetInt64ConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2097) · [Адаптер LMX: document.lm2:9459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9459)

- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9817)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/bindings/document.lm2#L9817):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapN(input_pCtx input_nLabel input_TagSpec input_pString)
  ```

  **Реализация C:** [qcbor_decode.c:3944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3944)

  Источник: [qcbor_spiffy_decode.h:2158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2158) · [Адаптер LMX: document.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9805) · [qcbor_spiffy_decode.h:2160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2160) · [Адаптер LMX: document.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9805)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c80661fbe60b893c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2160 (qcbor: QCBORDecode_Private_GetTaggedStringInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2160) · [Адаптер LMX: document.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9805)

- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9271)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9271):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapSZ(input_pCtx input_szLabel input_TagSpec input_pString)
  ```

  **Реализация C:** [qcbor_decode.c:3969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3969)

  Источник: [qcbor_spiffy_decode.h:2165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2165) · [Адаптер LMX: document.lm2:9259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9259) · [qcbor_spiffy_decode.h:2167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2167) · [Адаптер LMX: document.lm2:9259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9259)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2428de3807fdc886).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2167 (qcbor: QCBORDecode_Private_GetTaggedStringInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2167) · [Адаптер LMX: document.lm2:9259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9259)

- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10062)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/bindings/document.lm2#L10062):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6028)

  Источник: [qcbor_spiffy_decode.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2051) · [Адаптер LMX: document.lm2:10048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10048) · [qcbor_spiffy_decode.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2053) · [Адаптер LMX: document.lm2:10048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10048)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b2b95ee9d6aa6758).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2053 (qcbor: QCBORDecode_Private_GetUInt64ConvertInMapN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2053) · [Адаптер LMX: document.lm2:10048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10048)

- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9517)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/bindings/document.lm2#L9517):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6057)

  Источник: [qcbor_spiffy_decode.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2060) · [Адаптер LMX: document.lm2:9503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9503) · [qcbor_spiffy_decode.h:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2062) · [Адаптер LMX: document.lm2:9503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9503)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3a96df8b7b7e60e0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2062 (qcbor: QCBORDecode_Private_GetUInt64ConvertInMapSZ)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2062) · [Адаптер LMX: document.lm2:9503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9503)

- [`document\binary\cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1764)

  Считывает array из бэкэнда

  **Форма вызова [`cmp_read_array`](../../docs/core_catalog/bindings/document.lm2#L1764):**

  ```lm2
  document\binary\cmp\cmp_read_array(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:2416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2416)

  Источник: [cmp.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-311) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755) · [cmp.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_22f8817c61e3d3ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:312 (cmp: cmp_read_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

- [`document\binary\cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1780)

  Считывает карту из бэкэнда

  **Форма вызова [`cmp_read_map`](../../docs/core_catalog/bindings/document.lm2#L1780):**

  ```lm2
  document\binary\cmp\cmp_read_map(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2434)

  Источник: [cmp.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755) · [cmp.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2240241f04c0eaf3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:315 (cmp: cmp_read_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

- [`document\binary\mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6619)

  Считывает начало array, возвращая количество его элементов.

  **Форма вызова [`mpack_expect_array`](../../docs/core_catalog/bindings/document.lm2#L6619):**

  ```lm2
  document\binary\mpack\mpack_expect_array(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следует количество значений, равное количеству элементов array.
  mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

  предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого array вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее array из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_array_max() с безопасным максимальным размером.

  </details>

  **Реализация C:** [mpack-expect.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-411)

  Источник: [mpack-expect.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-758) · [Адаптер LMX: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613) · [mpack-expect.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-773) · [Адаптер LMX: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9f6760b4349cb649).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:773 (mpack: mpack_expect_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-773) · [Адаптер LMX: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)

- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4568)

  **Форма вызова [`mpack_expect_array_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4568):**

  ```lm2
  document\binary\mpack\mpack_expect_array_alloc_impl(input_reader input_element_size input_max_count input_out_count input_allow_nil)
  ```

  **Реализация C:** [mpack-expect.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-454)

  Источник: [mpack-expect.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-912) · [Адаптер LMX: document.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4554) · [mpack-expect.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-914) · [Адаптер LMX: document.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4554)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7ef73a778685a783).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:914 (mpack: mpack_expect_array_alloc_impl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-914) · [Адаптер LMX: document.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4554)

- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4621)

  Считывает начало array заданного точного размера.

  **Форма вызова [`mpack_expect_array_match`](../../docs/core_catalog/bindings/document.lm2#L4621):**

  ```lm2
  document\binary\mpack\mpack_expect_array_match(input_reader input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следует количество значений, равное количеству элементов array.
  mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

  mpack_error_type, если значение не является array или его размер не соответствует заданному счетчику.

  </details>

  **Реализация C:** [mpack-expect.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-419)

  Источник: [mpack-expect.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-805) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614) · [mpack-expect.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-814) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d2dfe3f11d0f4cc4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:814 (mpack: mpack_expect_array_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-814) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4655)

  Считывает начало array с числом элементов не более `max_count`, возвращая количество его элементов.

  **Форма вызова [`mpack_expect_array_max`](../../docs/core_catalog/bindings/document.lm2#L4655):**

  ```lm2
  document\binary\mpack\mpack_expect_array_max(input_reader input_max_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следует количество значений, равное количеству элементов array.
  mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

  Ноль возвращается в случае возникновения ошибки.

  mpack_error_type, если значение не является array или его размер больше max_count.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-801) · [Адаптер LMX: document.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647)

  Источник: [mpack-expect.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-789) · [Адаптер LMX: document.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647) · [mpack-expect.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-801) · [Адаптер LMX: document.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6da1293e72cb83a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:801 (mpack: mpack_expect_array_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-801) · [Адаптер LMX: document.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647)

- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4714)

  Считывает нулевой узел или начало array с числом элементов не более max_count, возвращает информацию о том, был ли array прочитан, и подсчитывает количество пар ключ/значение.

  **Результат:** `true`, если array прочитан успешно; `false`, если было прочитано ноль или произошла ошибка.

  **Форма вызова [`mpack_expect_array_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4714):**

  ```lm2
  document\binary\mpack\mpack_expect_array_max_or_nil(input_reader input_max_count input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если array был прочитан, за ним следует количество значений, равное количеству элементов array. `mpack_done_array`() также следует вызывать после прочтения всех элементов (только если был прочитан array).

  mpack_error_type, если значение не равно нулю или array.

  </details>

  **Реализация C:** [mpack-expect.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-441)

  Источник: [mpack-expect.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-839) · [Адаптер LMX: document.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4701) · [mpack-expect.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-852) · [Адаптер LMX: document.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4701)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fb47e23f4183e06d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:852 (mpack: mpack_expect_array_max_or_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-852) · [Адаптер LMX: document.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4701)

- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4380)

  Считывает нулевой узел или начало array, возвращает информацию о том, был ли array прочитан, и подсчитывает количество его элементов.

  **Результат:** `true`, если array прочитан успешно; `false`, если было прочитано ноль или произошла ошибка.

  **Форма вызова [`mpack_expect_array_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4380):**

  ```lm2
  document\binary\mpack\mpack_expect_array_or_nil(input_reader input_count)
  ```

  <a id="worked-capi_1e82a50ef8dea3e4"></a>
  **Пример на LMX · `mpack_expect_array_or_nil`**

  Сохраним ответ `mpack_expect_array_or_nil` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\mpack\mpack_expect_array_or_nil(reader count)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если array был прочитан, за ним следует количество значений, равное количеству элементов array. `mpack_done_array`() также следует вызывать после прочтения всех элементов (только если был прочитан array).

  mpack_error_type, если значение не равно нулю или array.

  предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого array вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее array из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_array_max_or_nil() с безопасным максимальным размером.

  </details>

  **Реализация C:** [mpack-expect.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-424)

  Источник: [mpack-expect.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-816) · [Адаптер LMX: document.lm2:4369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4369) · [mpack-expect.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-837) · [Адаптер LMX: document.lm2:4369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4369)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1e82a50ef8dea3e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:837 (mpack: mpack_expect_array_or_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-837) · [Адаптер LMX: document.lm2:4369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4369)

- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4740)

  Считывает начало array с количеством элементов в заданном диапазоне, возвращая количество элементов.

  **Форма вызова [`mpack_expect_array_range`](../../docs/core_catalog/bindings/document.lm2#L4740):**

  ```lm2
  document\binary\mpack\mpack_expect_array_range(input_reader input_min_count input_max_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следует количество значений, равное количеству элементов array.
  mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

  min_count возвращается в случае возникновения ошибки.

  mpack_error_type, если значение не является array или его размер не попадает в заданный диапазон.

  </details>

  **Реализация C:** [mpack-expect.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-304)

  Источник: [mpack-expect.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-775) · [Адаптер LMX: document.lm2:4730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4730) · [mpack-expect.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:4730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4730)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5c3868ed453f38fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:787 (mpack: mpack_expect_array_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:4730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4730)

### Числа и логические значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `result`, `value`, `pnValue`, `puValue`, `pItem`, `pValue`, `pdValue`, `pbBool` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pMantissa`, `MantissaBuffer` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uConvertTypes`, `uTagRequirement`, `min_value`, `max_value` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `dest` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L11125)

  Раскодируйте следующий элемент как большой float.

  **Форма вызова [`QCBORDecode_GetBigFloat`](../../docs/core_catalog/bindings/document.lm2#L11125):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloat(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7191)

  Источник: [qcbor_spiffy_decode.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1612) · [Адаптер LMX: document.lm2:11107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11107) · [qcbor_spiffy_decode.h:1640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1640) · [Адаптер LMX: document.lm2:11107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11107)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c235b44fb7f0aa02).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1640 (qcbor: QCBORDecode_GetBigFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1640) · [Адаптер LMX: document.lm2:11107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11107)

- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L10835)

  Декодируйте следующий элемент как большой float с большой мантиссой.

  **Форма вызова [`QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/bindings/document.lm2#L10835):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBigFloatBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_BIGFLOAT и QCBORDecode_GetBigFloat().

  </details>

  **Реализация C:** [qcbor_decode.c:7277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7277)

  Источник: [qcbor_spiffy_decode.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1660) · [Адаптер LMX: document.lm2:10816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10816) · [qcbor_spiffy_decode.h:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1686) · [Адаптер LMX: document.lm2:10816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10816)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_649f8d0f0917d253).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1686 (qcbor: QCBORDecode_GetBigFloatBig)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1686) · [Адаптер LMX: document.lm2:10816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10816)

- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L11061)

  Декодируйте следующий элемент как большое число.

  **Форма вызова [`QCBORDecode_GetBignum`](../../docs/core_catalog/bindings/document.lm2#L11061):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBignum(input_pCtx input_uTagRequirement input_pValue input_pbIsNegative)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TAG_REQUIREMENT_TAG.

  При этом декодируется стандартное большое число CBOR, integer номер тега 2 или 3 или закодированный CBOR, который не является тегом, но заимствует format содержимого.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  Большое число находится в сетевом byte order. Первый byte в @c pValue является старшим byte. Могут быть ведущие нули.

  Отрицательное значение вычисляется как -1 - n, где n — положительное большое число в `pValue.`. В C не существует стандартного представления для больших чисел, положительных или отрицательных, поэтому эта реализация оставляет на усмотрение вызывающей стороны применение этого вычисления для больших отрицательных чисел.

  RFC 8949 Предпочтительная сериализация требует, чтобы большие числа, соответствующие integer, кодировались как integer. Эта function выдаст ошибку, если входные данные CBOR представляют собой integer type 0 или 1. В будущей версии QCBOR это исправляется, но пока приложение должно обрабатывать это вручную.

  См. `Tag`-Usage для обсуждения требований к тегам.

  Определение знака большого числа зависит от требований тега протокола, использующего большое число. Если протокол требует маркировки `QCBOR_TAG_REQUIREMENT_TAG`, то указание знака находится в протоколе, а `pbIsNegative` указывает знак. Если протокол не использует тег `QCBOR_TAG_REQUIREMENT_NOT_A_TAG`, то в конструкции протокола должен быть предусмотрен какой-то способ указания знака.

  См. также QCBORDecode_GetInt64ConvertAll(),
  QCBORDecode_GetUInt64ConvertAll()  и QCBORDecode_GetDoubleConvertAll(), которые могут преобразовывать большие числа.

  См. также `CBOR_TAG_POS_BIGNUM`, `CBOR_TAG_NEG_BIGNUM`,
  QCBOREncode_AddTPositiveBignum(), QCBOREncode_AddTNegativeBignum(),
  QCBOR_TYPE_POSBIGNUM  и `QCBOR_TYPE_NEGBIGNUM`.

  </details>

  **Реализация C:** [qcbor_decode.c:4957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4957)

  Источник: [qcbor_spiffy_decode.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1402) · [Адаптер LMX: document.lm2:11049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11049) · [qcbor_spiffy_decode.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1451) · [Адаптер LMX: document.lm2:11049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11049)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3aed8a430d485ca3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1451 (qcbor: QCBORDecode_GetBignum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1451) · [Адаптер LMX: document.lm2:11049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11049)

- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10623)

  Декодируйте следующий элемент как boolean значение.

  **Форма вызова [`QCBORDecode_GetBool`](../../docs/core_catalog/bindings/document.lm2#L10623):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBool(input_pCtx input_pbBool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4567)

  Источник: [qcbor_decode.c:4563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4563) · [qcbor_spiffy_decode.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1127) · [Адаптер LMX: document.lm2:10614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10614)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_27686f8d5cf74f40).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1141 (qcbor: QCBORDecode_GetBool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1141) · [Адаптер LMX: document.lm2:10614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10614)

- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L11141)

  Расшифруйте следующий элемент как десятичную дробь.

  **Форма вызова [`QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/bindings/document.lm2#L11141):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFraction(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  INT64_MAX, а CBOR допускает диапазон от @c -UINT64_MAX до UINT64_MAX.

  Различные проблемы с format и type приведут к установке QCBOR_ERR_BAD_EXP_AND_MANTISSA.

  См. `Tag`-Usage для обсуждения требований к тегам.

  См. также QCBORDecode_GetInt64ConvertAll(),
  QCBORDecode_GetUInt64ConvertAll()  и QCBORDecode_GetDoubleConvertAll(), которые могут преобразовывать большие числа.

  См. также `CBOR_TAG_DECIMAL_FRACTION`,
  QCBOREncode_AddTDecimalFraction(), `QCBOR_TYPE_DECIMAL_FRACTION`
   и QCBORDecode_GetDecimalFractionBig().

  Если установлен QCBOR_DISABLE_TAGS, единственным вводом, который будет декодирован, является array из двух целых чисел. Будет установлена ​​ошибка, если array предшествует номер тега или если мантисса является большим числом.

  </details>

  **Реализация C:** [qcbor_decode.c:7006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7006)

  Источник: [qcbor_spiffy_decode.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1474) · [Адаптер LMX: document.lm2:11107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11107) · [qcbor_spiffy_decode.h:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1521) · [Адаптер LMX: document.lm2:11107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11107)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1cd7f8e99f6b4afb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1521 (qcbor: QCBORDecode_GetDecimalFraction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1521) · [Адаптер LMX: document.lm2:11107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11107)

- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L10859)

  Декодируйте следующий элемент как десятичную дробь с большой мантиссой.

  **Форма вызова [`QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/bindings/document.lm2#L10859):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDecimalFractionBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
  ```

  **Реализация C:** [qcbor_decode.c:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7092)

  Источник: [qcbor_spiffy_decode.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1541) · [Адаптер LMX: document.lm2:10816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10816) · [qcbor_spiffy_decode.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1586) · [Адаптер LMX: document.lm2:10816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10816)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_674286e72af02209).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1586 (qcbor: QCBORDecode_GetDecimalFractionBig)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1586) · [Адаптер LMX: document.lm2:10816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10816)

- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10595)

  Декодируйте следующий элемент в значение с плавающей запятой double.

  **Форма вызова [`QCBORDecode_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L10595):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDouble(input_pCtx input_pValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_UNEXPECTED_TYPE установлен.

  Если использование HW с плавающей запятой отключено, при обнаружении числа single precision будет установлен QCBOR_ERR_HW_FLOAT_DISABLED. Если поддержка половинной точности отключена, при обнаружении числа половинной точности будет установлен QCBOR_ERR_HALF_PRECISION_DISABLED.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  См. также QCBORDecode_GetDoubleConvert() и QCBORDecode_GetDoubleConvertAll().

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2494) · [Адаптер LMX: document.lm2:10587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10587)

  Источник: [qcbor_spiffy_decode.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:10587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10587) · [qcbor_spiffy_decode.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:10587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10587)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e27c798bae766011).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:543 (qcbor: QCBORDecode_GetDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:10587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10587)

- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10687)

  Декодируйте следующий элемент в число с плавающей запятой double с помощью базового преобразования.

  **Форма вызова [`QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10687):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvert(input_pCtx input_uConvertTypes input_pdValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразования QCBOR_CONVERT_TYPE_XINT64 и `QCBOR_CONVERT_TYPE_FLOAT`. Если закодированный CBOR не является одним из запрошенных type или type, не поддерживаемым этой function, устанавливается `QCBOR_ERR_UNEXPECTED_TYPE`.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  Если использование HW с плавающей запятой отключено, при обнаружении числа single precision будет установлен QCBOR_ERR_HW_FLOAT_DISABLED. Если поддержка половинной точности отключена, при обнаружении числа половинной точности будет установлен QCBOR_ERR_HALF_PRECISION_DISABLED.

  Положительные и отрицательные integer всегда можно преобразовать в числа с плавающей запятой, поэтому это никогда не приведет к ошибке для основного type CBOR 0 или 1.

  Обратите внимание, что большое integer 64 может иметь большую точность (bit 64), чем даже значение с плавающей запятой double (bit 52), поэтому при некоторых преобразованиях происходит потеря точности.

  См. также QCBORDecode_GetDouble() и QCBORDecode_GetDoubleConvertAll().

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2457) · [Адаптер LMX: document.lm2:10677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10677)

  Источник: [qcbor_spiffy_decode.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-557) · [Адаптер LMX: document.lm2:10677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10677) · [qcbor_spiffy_decode.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-589) · [Адаптер LMX: document.lm2:10677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10677)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2722a07809cd7d6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:589 (qcbor: QCBORDecode_GetDoubleConvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-589) · [Адаптер LMX: document.lm2:10677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10677)

- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10697)

  Декодируйте следующий элемент как значение с плавающей запятой double с преобразованием.

  **Форма вызова [`QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10697):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDoubleConvertAll(input_pCtx input_uConvertTypes input_pdValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_CONVERT_TYPE_FLOAT, `QCBOR_CONVERT_TYPE_BIG_NUM`,
  QCBOR_CONVERT_TYPE_DECIMAL_FRACTION  и QCBOR_CONVERT_TYPE_BIGFLOAT.

  Большие числа, десятичные дроби и большие числа с плавающей запятой, которые слишком малы или слишком велики для представления в виде числа с плавающей запятой double, будут возвращены как плюс или минус ноль или бесконечность, а не установка ошибки недостаточного или переполнения.

  При преобразовании часто происходит потеря точности.

  См. также QCBORDecode_GetDoubleConvert() и QCBORDecode_GetDoubleConvert().

  </details>

  **Реализация C:** [qcbor_decode.c:6606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6606)

  Источник: [qcbor_spiffy_decode.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:10677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10677) · [qcbor_spiffy_decode.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-630) · [Адаптер LMX: document.lm2:10677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10677)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_fbc597a058dd8249).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:630 (qcbor: QCBORDecode_GetDoubleConvertAll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-630) · [Адаптер LMX: document.lm2:10677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10677)

- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10609)

  Декодируйте следующий элемент в signed integer 64.

  **Форма вызова [`QCBORDecode_GetInt64`](../../docs/core_catalog/bindings/document.lm2#L10609):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64(input_pCtx input_pnValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW установлен.  Обратите внимание, что integer без знака type 0 могут быть больше, чем помещаются в int64_t, а отрицательные integer type 1 могут быть меньше, чем помещаются в int64_t.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  См. также QCBORDecode_GetUInt64(), QCBORDecode_GetInt64Convert(),
  QCBORDecode_GetInt64ConvertAll()  и QCBORDecode_GetDoubleConvert().

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2424) · [Адаптер LMX: document.lm2:10600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10600)

  Источник: [qcbor_spiffy_decode.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:10600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10600) · [qcbor_spiffy_decode.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:10600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10600)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9d8eceb67b66215c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:231 (qcbor: QCBORDecode_GetInt64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:10600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10600)

- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10727)

  Декодируйте следующий элемент в integer со знаком 64 с помощью базовых преобразований.

  **Форма вызова [`QCBORDecode_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10727):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  uConvertTypes управляет тем, какие преобразования будут выполняться и, следовательно, какие type CBOR будут декодироваться.  `uConvertType` — это битовая карта, в которой перечислены разрешенные преобразования. Эта function поддерживает преобразования QCBOR_CONVERT_TYPE_XINT64 и `QCBOR_CONVERT_TYPE_FLOAT`.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  Если datatype CBOR никогда не может быть преобразован с помощью этой function или преобразование не было выбрано в `uConversionTypes`
  QCBOR_ERR_UNEXPECTED_TYPE , это установлено.

  При преобразовании значений с плавающей запятой integer округляется до ближайшего integer с помощью llround(). По умолчанию поддержка чисел с плавающей запятой включена для QCBOR.

  Если использование HW с плавающей запятой отключено, при обнаружении числа single precision будет установлен QCBOR_ERR_HW_FLOAT_DISABLED. Если поддержка половинной точности отключена, при обнаружении числа половинной точности будет установлен QCBOR_ERR_HALF_PRECISION_DISABLED.

  Если использование чисел с плавающей запятой отключено, при обнаружении значения с плавающей запятой будет установлен QCBOR_ERR_ALL_FLOAT_DISABLED.

  См. также QCBORDecode_GetInt64ConvertAll(), который выполнит те же преобразования, что и этот, и многое другое за счет добавления большего количества объектного кода в ваш исполняемый файл.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2387) · [Адаптер LMX: document.lm2:10718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10718)

  Источник: [qcbor_spiffy_decode.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:10718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10718) · [qcbor_spiffy_decode.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:10718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10718)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_970e70b4591166b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:283 (qcbor: QCBORDecode_GetInt64Convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:10718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10718)

- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10738)

  Декодируйте следующий элемент в signed integer 64 с преобразованиями.

  **Форма вызова [`QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10738):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetInt64ConvertAll(input_pCtx input_uConvertTypes input_pnValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_CONVERT_TYPE_XINT64, `QCBOR_CONVERT_TYPE_FLOAT`,
  QCBOR_CONVERT_TYPE_BIG_NUM,
  QCBOR_CONVERT_TYPE_DECIMAL_FRACTION  и QCBOR_CONVERT_TYPE_BIGFLOAT.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  Обратите внимание, что большинство этих type могут поддерживать числа, гораздо большие, которые могут быть представлены битовым integer 64, поэтому часто можно встретить QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW.

  При преобразовании больших чисел и десятичных дробей QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW будет установлен, если результат ниже 1, если только мантисса не равна нулю, в этом случае покрытие считается успешным и возвращается значение 0.

  См. также QCBORDecode_GetInt64ConvertAll(), который выполняет некоторые из этих преобразований, но содержит гораздо меньше объектного кода. См. также QCBORDecode_GetUInt64ConvertAll().

  Это использует теги CBOR для идентификации больших чисел, десятичных дробей и больших чисел с плавающей запятой. Он не будет пытаться декодировать CBOR, не являющийся тегом, который может быть одним из них.  (Если установлен QCBOR_DISABLE_TAGS, это фактически то же самое, что и QCBORDecode_GetInt64Convert(), поскольку все дополнительные type чисел, которые этот декодирует, являются тегами).

  </details>

  **Реализация C:** [qcbor_decode.c:5800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5800)

  Источник: [qcbor_spiffy_decode.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:10718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10718) · [qcbor_spiffy_decode.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:10718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10718)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ff1b8edb11b428be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:338 (qcbor: QCBORDecode_GetInt64ConvertAll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:10718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10718)

- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10657)

  Декодируйте следующий элемент в unsigned integer 64.

  **Форма вызова [`QCBORDecode_GetUInt64`](../../docs/core_catalog/bindings/document.lm2#L10657):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64(input_pCtx input_puValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_NUMBER_SIGN_CONVERSION устанавливается, если входное значение представляет собой отрицательное integer.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  См. также QCBORDecode_GetUInt64Convert() и QCBORDecode_GetUInt64ConvertAll().

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2222) · [Адаптер LMX: document.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10649)

  Источник: [qcbor_spiffy_decode.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10649) · [qcbor_spiffy_decode.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-371) · [Адаптер LMX: document.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10649)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_51538dae0c49d0db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:371 (qcbor: QCBORDecode_GetUInt64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-371) · [Адаптер LMX: document.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10649)

- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10771)

  Декодируйте следующий элемент как unsigned 64-битное integer с помощью базовых преобразований.

  **Форма вызова [`QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10771):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_HW_FLOAT_DISABLED, если встречается число single precision. Если поддержка половинной точности отключена, при обнаружении числа половинной точности будет установлен QCBOR_ERR_HALF_PRECISION_DISABLED.

  Если использование чисел с плавающей запятой отключено, при обнаружении значения с плавающей запятой будет установлен QCBOR_ERR_ALL_FLOAT_DISABLED.

  См. также QCBORDecode_GetUInt64Convert() и QCBORDecode_GetUInt64ConvertAll().

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2185) · [Адаптер LMX: document.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10759)

  Источник: [qcbor_spiffy_decode.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10759) · [qcbor_spiffy_decode.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-410) · [Адаптер LMX: document.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10759)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_801c46144f508163).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:410 (qcbor: QCBORDecode_GetUInt64Convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-410) · [Адаптер LMX: document.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10759)

- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10782)

  Декодировать следующий элемент в unsigned 64-битное integer с преобразованиями.

  **Форма вызова [`QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/bindings/document.lm2#L10782):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUInt64ConvertAll(input_pCtx input_uConvertTypes input_puValue)
  ```

  **Реализация C:** [qcbor_decode.c:6195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6195)

  Источник: [qcbor_spiffy_decode.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10759) · [qcbor_spiffy_decode.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10759)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ec2820adcacffe4e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:441 (qcbor: QCBORDecode_GetUInt64ConvertAll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:10759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10759)

- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10713)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/bindings/document.lm2#L10713):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetDoubleConvert(input_pCtx input_uConvertTypes input_pValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6376)

  Источник: [qcbor_spiffy_decode.h:2105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2105) · [Адаптер LMX: document.lm2:10702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10702) · [qcbor_spiffy_decode.h:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2107) · [Адаптер LMX: document.lm2:10702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10702)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5664cafa407a243a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2107 (qcbor: QCBORDecode_Private_GetDoubleConvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2107) · [Адаптер LMX: document.lm2:10702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10702)

- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10754)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10754):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue input_pItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Почти общедоступный method декодирования числа и преобразования в int64_t (получастный).

  </details>

  **Реализация C:** [qcbor_decode.c:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5590)

  Источник: [qcbor_decode.c:5579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5579) · [qcbor_spiffy_decode.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2080) · [Адаптер LMX: document.lm2:10743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10743)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0522e8e7ca85bde7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2082 (qcbor: QCBORDecode_Private_GetInt64Convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2082) · [Адаптер LMX: document.lm2:10743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10743)

- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10799)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/bindings/document.lm2#L10799):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue input_pItem)
  ```

  **Реализация C:** [qcbor_decode.c:6000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6000)

  Источник: [qcbor_spiffy_decode.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2043) · [Адаптер LMX: document.lm2:10787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10787) · [qcbor_spiffy_decode.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2045) · [Адаптер LMX: document.lm2:10787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10787)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ae754ec887b38f9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2045 (qcbor: QCBORDecode_Private_GetUInt64Convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2045) · [Адаптер LMX: document.lm2:10787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10787)

- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L9025)

  **Форма вызова [`QCBOR_Int64ToInt16`](../../docs/core_catalog/bindings/document.lm2#L9025):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt16(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1431) · [Адаптер LMX: document.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9017)

  Источник: [qcbor_decode.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1431) · [Адаптер LMX: document.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9017)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_184149f1790c3fd9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L9040)

  Безопасно преобразуйте int64_t в меньшие integer.

  **Результат:** 0 в случае успеха -1 в противном случае

  При декодировании integer декодер CBOR вернет значение как int64_t, если только integer не находится в диапазоне `INT64_MAX` и

  **Форма вызова [`QCBOR_Int64ToInt32`](../../docs/core_catalog/bindings/document.lm2#L9040):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt32(input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UINT64_MAX. То есть, если значение не настолько велико, что его можно представить только как `uint64_t`, это будет `int64_t.`

  CBOR , который сам по себе не определяет размер отдельных целых чисел, которые он переносит. Единственное ограничение, которое он накладывает на основные integer type, заключается в том, что их длина составляет 8 byte или меньше. Затем подобные кодеры используют наименьшее количество byte 1, 2, 4  или 8 для представления integer на основе его значения. Таким образом, не существует понятия, что один элемент данных в CBOR представляет собой integer 1-byte, а другой - integer 4-byte.

  Интерфейс этого кодера CBOR использует только integer 64. Некоторые протоколы CBOR или реализации протоколов CBOR могут не захотеть работать с чем-то меньшим, чем 64-битное integer.  Возможно, необходимо отправить array целых чисел 1,000 , и ни один из них не имеет значения, превышающего 50,000 , и представлен как `uint16_t.`.

  Сторона отправки/кодирования проста. integer временно расширяются до bit 64 в качестве parameter, проходящего через QCBOREncode_AddInt64(), и кодируются наименьшим возможным способом для их значения, возможно, менее чем за `uint16_t.`.

  На стороне декодирования integer будут возвращены по адресу `int64_t`, даже если они малы и представлены только byte 1 или 2 в закодированном CBOR. function здесь преобразуют integer в небольшое представление с проверкой переполнения.

  (Декодер мог бы поддерживать различные integer type 8 и автоматически представлять integer с наименьшим type, но это сделало бы декодер более сложным, а код, вызывающий декодер, в большинстве случаев использования более сложным. В большинстве случаев использования на машинах с bit 64 перенос даже небольших целых чисел в виде битовых значений 64 не является проблемой).

  </details>

  **Реализация в заголовке:** [qcbor_decode.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1420) · [Адаптер LMX: document.lm2:9030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9030)

  Источник: [qcbor_decode.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1376) · [Адаптер LMX: document.lm2:9030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9030) · [qcbor_decode.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1420) · [Адаптер LMX: document.lm2:9030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9030)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_546e7d5689646c22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L9053)

  **Форма вызова [`QCBOR_Int64ToInt8`](../../docs/core_catalog/bindings/document.lm2#L9053):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToInt8(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1442) · [Адаптер LMX: document.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9045)

  Источник: [qcbor_decode.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1442) · [Адаптер LMX: document.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9045)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_845ac6e0e0f25127).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L9067)

  https://github.com/laurencelundblade/QCBOR/pull/243 Для обратной совместимости

  **Форма вызова [`QCBOR_Int64ToUInt16`](../../docs/core_catalog/bindings/document.lm2#L9067):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt16(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1470) · [Адаптер LMX: document.lm2:9058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9058)

  Источник: [qcbor_decode.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1463) · [Адаптер LMX: document.lm2:9058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9058) · [qcbor_decode.h:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1470) · [Адаптер LMX: document.lm2:9058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9058)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_234fe67188b9f63a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L9080)

  **Форма вызова [`QCBOR_Int64ToUInt32`](../../docs/core_catalog/bindings/document.lm2#L9080):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt32(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1453) · [Адаптер LMX: document.lm2:9072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9072)

  Источник: [qcbor_decode.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1453) · [Адаптер LMX: document.lm2:9072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9072)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_52eb45f95e93d967).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L9093)

  **Форма вызова [`QCBOR_Int64ToUInt64`](../../docs/core_catalog/bindings/document.lm2#L9093):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt64(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1492) · [Адаптер LMX: document.lm2:9085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9085)

  Источник: [qcbor_decode.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1492) · [Адаптер LMX: document.lm2:9085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9085)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ba828d1b854b3473).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L9106)

  **Форма вызова [`QCBOR_Int64ToUInt8`](../../docs/core_catalog/bindings/document.lm2#L9106):**

  ```lm2
  document\binary\qcbor\QCBOR_Int64ToUInt8(input_src input_dest)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1481) · [Адаптер LMX: document.lm2:9098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9098)

  Источник: [qcbor_decode.h:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1481) · [Адаптер LMX: document.lm2:9098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9098)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1fc93f5293e1d3a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14262)

  Получите double из input buffer.

  **Результат:** double.

  См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращает double и потребляется восемь byte.

  Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

  **Форма вызова [`UsefulInputBuf_GetDouble`](../../docs/core_catalog/bindings/document.lm2#L14262):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetDouble(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2535) · [Адаптер LMX: document.lm2:14254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14254)

  Источник: [UsefulBuf.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1681) · [Адаптер LMX: document.lm2:14254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14254) · [UsefulBuf.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1693) · [Адаптер LMX: document.lm2:14254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14254)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_504386a0c9c591cd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1693 (qcbor: UsefulInputBuf_GetDouble)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1693) · [Адаптер LMX: document.lm2:14254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14254)

- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14274)

  Получите float из input buffer.

  **Результат:** float.

  См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращается float и используются четыре byte.

  Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

  **Форма вызова [`UsefulInputBuf_GetFloat`](../../docs/core_catalog/bindings/document.lm2#L14274):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetFloat(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2527) · [Адаптер LMX: document.lm2:14266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14266)

  Источник: [UsefulBuf.h:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1666) · [Адаптер LMX: document.lm2:14266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14266) · [UsefulBuf.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1678) · [Адаптер LMX: document.lm2:14266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14266)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1317c3095427c1ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1678 (qcbor: UsefulInputBuf_GetFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1678) · [Адаптер LMX: document.lm2:14266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14266)

- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14330)

  Получите `uint16_t` из input buffer.

  **Результат:** `uint16_t.`

  См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращается `uint16_t` и используются два byte.

  Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

  **Форма вызова [`UsefulInputBuf_GetUint16`](../../docs/core_catalog/bindings/document.lm2#L14330):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint16(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2389) · [Адаптер LMX: document.lm2:14322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14322)

  Источник: [UsefulBuf.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1620) · [Адаптер LMX: document.lm2:14322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14322) · [UsefulBuf.h:1632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1632) · [Адаптер LMX: document.lm2:14322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14322)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_eb0e3dc508d72e21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1632 (qcbor: UsefulInputBuf_GetUint16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1632) · [Адаптер LMX: document.lm2:14322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14322)

- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14342)

  Получите `uint32_t` из input buffer.

  **Результат:** `uint32_t.`

  См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращается `uint32_t` и используются четыре byte.

  Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

  **Форма вызова [`UsefulInputBuf_GetUint32`](../../docs/core_catalog/bindings/document.lm2#L14342):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint32(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2427) · [Адаптер LMX: document.lm2:14334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14334)

  Источник: [UsefulBuf.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1635) · [Адаптер LMX: document.lm2:14334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14334) · [UsefulBuf.h:1647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1647) · [Адаптер LMX: document.lm2:14334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14334)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d9ba3a0ce6356a5c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1647 (qcbor: UsefulInputBuf_GetUint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1647) · [Адаптер LMX: document.lm2:14334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14334)

- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14354)

  Получите `uint64_t` из input buffer.

  **Результат:** uint64_t.

  См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращает `uint64_t` и потребляется восемь byte.

  Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

  **Форма вызова [`UsefulInputBuf_GetUint64`](../../docs/core_catalog/bindings/document.lm2#L14354):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUint64(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2460) · [Адаптер LMX: document.lm2:14346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14346)

  Источник: [UsefulBuf.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1650) · [Адаптер LMX: document.lm2:14346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14346) · [UsefulBuf.h:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1662) · [Адаптер LMX: document.lm2:14346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14346)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2df488b78cacc601).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1662 (qcbor: UsefulInputBuf_GetUint64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1662) · [Адаптер LMX: document.lm2:14346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14346)

- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L16025)

  **Форма вызова [`cbor_value_get_boolean`](../../docs/core_catalog/bindings/document.lm2#L16025):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_boolean(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:16018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16018)

  Источник: [cbor.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:16018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16018)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_a607f29694608a30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:393 (tinycbor: cbor_value_get_boolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:16018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16018)

- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L15949)

  **Форма вызова [`cbor_value_get_double`](../../docs/core_catalog/bindings/document.lm2#L15949):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_double(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:15942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15942)

  Источник: [cbor.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:15942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15942)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f4720e281781dbf1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:626 (tinycbor: cbor_value_get_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:15942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15942)

- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L15961)

  **Форма вызова [`cbor_value_get_float`](../../docs/core_catalog/bindings/document.lm2#L15961):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_float(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:15954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15954)

  Источник: [cbor.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:15954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15954)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b567ed393663c1b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:614 (tinycbor: cbor_value_get_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:15954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15954)

- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L15893)

  **Форма вызова [`cbor_value_get_half_float`](../../docs/core_catalog/bindings/document.lm2#L15893):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_half_float(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-602) · [Адаптер LMX: document.lm2:15886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15886)

  Источник: [cbor.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-602) · [Адаптер LMX: document.lm2:15886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15886)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_92141182197db987).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:602 (tinycbor: cbor_value_get_half_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-602) · [Адаптер LMX: document.lm2:15886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15886)

- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L15971)

  Извлекает значение CBOR с плавающей запятой половинной точности (bit 16), на которое указывает значение \a, преобразует его в float и сохраняет в `result.`. Если iterator `value` не указывает на значение с плавающей запятой половинной точности, поведение не определено, поэтому проверка с помощью \ref Рекомендуется cbor_value_get_type или `cbor_value_is_half_float`.

  **Форма вызова [`cbor_value_get_half_float_as_float`](../../docs/core_catalog/bindings/document.lm2#L15971):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_half_float_as_float(input_value input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_half_float(), cbor_value_get_half_float(), cbor_value_get_float()

  </details>

  **Реализация C:** [cborparser_float.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=ru#line-40)

  Источник: [cborparser_float.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser_float.c&lang=ru#line-32) · [cbor.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-601) · [Адаптер LMX: document.lm2:15954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15954)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_05129816d65d6dbc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:601 (tinycbor: cbor_value_get_half_float_as_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-601) · [Адаптер LMX: document.lm2:15954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15954)

- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L15983)

  **Форма вызова [`cbor_value_get_int`](../../docs/core_catalog/bindings/document.lm2#L15983):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:15976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15976)

  Источник: [cbor.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:15976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15976)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0b05eaa3e1907afb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:441 (tinycbor: cbor_value_get_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:15976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15976)

- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L16004)

  **Форма вызова [`cbor_value_get_int64`](../../docs/core_catalog/bindings/document.lm2#L16004):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int64(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:15997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15997)

  Источник: [cbor.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:15997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15997)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2094ede705034a7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:432 (tinycbor: cbor_value_get_int64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:15997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15997)

- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L16013)

  Извлекает integer значение CBOR, на которое указывает `value`, и сохраняет его в \a result. Если iterator `value` не указывает на integer значение, поведение не определено, поэтому рекомендуется проверить с помощью `cbor_value_get_type` или cbor_value_is_integer.

  **Форма вызова [`cbor_value_get_int64_checked`](../../docs/core_catalog/bindings/document.lm2#L16013):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int64_checked(input_value input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от `cbor_value_get_int64`(), эта function проверяет, помещается ли сохраненное integer в `result` без потери данных. Если число находится за пределами допустимого диапазона для datatype, эта function возвращает исправимую ошибку CborErrorDataTooLarge. В этом случае используйте либо cbor_value_get_uint64() (если число положительное), либо cbor_value_get_raw_integer().

  са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64()

  </details>

  **Реализация C:** [cborparser.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-803)

  Источник: [cborparser.c:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-788) · [cbor.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:15997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15997)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0a8987391e21c175).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:450 (tinycbor: cbor_value_get_int64_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:15997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15997)

- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L15992)

  Извлекает integer значение CBOR, на которое указывает `value`, и сохраняет его в \a result. Если iterator `value` не указывает на integer значение, поведение не определено, поэтому рекомендуется проверить с помощью `cbor_value_get_type` или cbor_value_is_integer.

  **Форма вызова [`cbor_value_get_int_checked`](../../docs/core_catalog/bindings/document.lm2#L15992):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_int_checked(input_value input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от `cbor_value_get_int`(), эта function проверяет, помещается ли сохраненное integer в `result` без потери данных. Если число находится за пределами допустимого диапазона для datatype, эта function возвращает исправимую ошибку CborErrorDataTooLarge. В этом случае для получения значения используйте одну из других integer function.

  са: cbor_value_get_type(), cbor_value_is_valid(), cbor_value_is_integer(), cbor_value_get_int64(),
  cbor_value_get_uint64(), cbor_value_get_int64_checked(), cbor_value_get_raw_integer()

  </details>

  **Реализация C:** [cborparser.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-843)

  Источник: [cborparser.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-828) · [cbor.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-451) · [Адаптер LMX: document.lm2:15976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15976)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_15184935148ab459).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:451 (tinycbor: cbor_value_get_int_checked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-451) · [Адаптер LMX: document.lm2:15976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15976)

- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L16113)

  **Форма вызова [`cbor_value_get_raw_integer`](../../docs/core_catalog/bindings/document.lm2#L16113):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_raw_integer(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:16106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)

  Источник: [cbor.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:16106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_70abbdab3e416886).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:418 (tinycbor: cbor_value_get_raw_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:16106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)

- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L16119)

  **Форма вызова [`cbor_value_get_uint64`](../../docs/core_catalog/bindings/document.lm2#L16119):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_uint64(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:16106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)

  Источник: [cbor.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:16106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_466b0b88fb304026).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:425 (tinycbor: cbor_value_get_uint64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:16106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16106)

- [`document\binary\cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1705)

  Считывает boolean значение из бэкэнда

  **Форма вызова [`cmp_read_bool`](../../docs/core_catalog/bindings/document.lm2#L1705):**

  ```lm2
  document\binary\cmp\cmp_read_bool(input_ctx input_b)
  ```

  **Реализация C:** [cmp.c:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2298)

  Источник: [cmp.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-287) · [Адаптер LMX: document.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1696) · [cmp.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1696)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_84d40b2abdd0f6e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:288 (cmp: cmp_read_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1696)

- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1840)

  Считывает boolean значение как unsigned char из серверной части; это полезно, если ваше приложение использует другой boolean type.

  **Форма вызова [`cmp_read_bool_as_u8`](../../docs/core_catalog/bindings/document.lm2#L1840):**

  ```lm2
  document\binary\cmp\cmp_read_bool_as_u8(input_ctx input_b)
  ```

  **Реализация C:** [cmp.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2317)

  Источник: [cmp.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1830) · [cmp.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1830)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_83de7996539440de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:294 (cmp: cmp_read_bool_as_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1830)

- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1343)

  Считывает значение с плавающей запятой (одинарной или с точностью double) из серверной части.

  **Форма вызова [`cmp_read_decimal`](../../docs/core_catalog/bindings/document.lm2#L1343):**

  ```lm2
  document\binary\cmp\cmp_read_decimal(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2265)

  Источник: [cmp.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1334) · [cmp.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-281) · [Адаптер LMX: document.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1334)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cd203e526f8457d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:281 (cmp: cmp_read_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-281) · [Адаптер LMX: document.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1334)

- [`document\binary\cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1350)

  **Форма вызова [`cmp_read_double`](../../docs/core_catalog/bindings/document.lm2#L1350):**

  ```lm2
  document\binary\cmp\cmp_read_double(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2249)

  Источник: [cmp.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1334)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3d74fceccddab0d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:484 (cmp: cmp_read_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1334)

- [`document\binary\cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1363)

  **Форма вызова [`cmp_read_float`](../../docs/core_catalog/bindings/document.lm2#L1363):**

  ```lm2
  document\binary\cmp\cmp_read_float(input_ctx input_f)
  ```

  **Реализация C:** [cmp.c:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2233)

  Источник: [cmp.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:1355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1355)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_91e58b5bb6d7beff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:483 (cmp: cmp_read_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-483) · [Адаптер LMX: document.lm2:1355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1355)

- [`document\binary\cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1401)

  Считывает integer со знаком, которое помещается в число int со знаком.

  **Форма вызова [`cmp_read_int`](../../docs/core_catalog/bindings/document.lm2#L1401):**

  ```lm2
  document\binary\cmp\cmp_read_int(input_ctx input_i)
  ```

  **Реализация C:** [cmp.c:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1920)

  Источник: [cmp.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:1391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1391) · [cmp.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:1391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1391)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3514fd0c28e1008c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:253 (cmp: cmp_read_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:1391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1391)

- [`document\binary\cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1424)

  Читает integer со знаком

  **Форма вызова [`cmp_read_integer`](../../docs/core_catalog/bindings/document.lm2#L1424):**

  ```lm2
  document\binary\cmp\cmp_read_integer(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:2002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2002)

  Источник: [cmp.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:1414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414) · [cmp.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:1414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1b54c8c3fd10a8d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:259 (cmp: cmp_read_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:1414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414)

- [`document\binary\cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1377)

  **Форма вызова [`cmp_read_s16`](../../docs/core_catalog/bindings/document.lm2#L1377):**

  ```lm2
  document\binary\cmp\cmp_read_s16(input_ctx input_s)
  ```

  **Реализация C:** [cmp.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1817)

  Источник: [cmp.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-472) · [Адаптер LMX: document.lm2:1368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1368)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_27a175e70d4ebdf1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:472 (cmp: cmp_read_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-472) · [Адаптер LMX: document.lm2:1368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1368)

- [`document\binary\cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1409)

  **Форма вызова [`cmp_read_s32`](../../docs/core_catalog/bindings/document.lm2#L1409):**

  ```lm2
  document\binary\cmp\cmp_read_s32(input_ctx input_i)
  ```

  **Реализация C:** [cmp.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1832)

  Источник: [cmp.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:1391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1391)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cbc8f9742152c0c4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:473 (cmp: cmp_read_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:1391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1391)

- [`document\binary\cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1446)

  **Форма вызова [`cmp_read_s64`](../../docs/core_catalog/bindings/document.lm2#L1446):**

  ```lm2
  document\binary\cmp\cmp_read_s64(input_ctx input_l)
  ```

  **Реализация C:** [cmp.c:1847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1847)

  Источник: [cmp.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:1437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1437)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_0d3ffc3d55f93dea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:474 (cmp: cmp_read_s64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:1437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1437)

- [`document\binary\cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1477)

  **Форма вызова [`cmp_read_s8`](../../docs/core_catalog/bindings/document.lm2#L1477):**

  ```lm2
  document\binary\cmp\cmp_read_s8(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1802)

  Источник: [cmp.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_0b04e0e93a8b6347).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:471 (cmp: cmp_read_s8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

- [`document\binary\cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1719)

  **Форма вызова [`cmp_read_u16`](../../docs/core_catalog/bindings/document.lm2#L1719):**

  ```lm2
  document\binary\cmp\cmp_read_u16(input_ctx input_s)
  ```

  **Реализация C:** [cmp.c:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2025)

  Источник: [cmp.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-478) · [Адаптер LMX: document.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1710)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1b61211407a14d2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:478 (cmp: cmp_read_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-478) · [Адаптер LMX: document.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1710)

- [`document\binary\cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1742)

  **Форма вызова [`cmp_read_u32`](../../docs/core_catalog/bindings/document.lm2#L1742):**

  ```lm2
  document\binary\cmp\cmp_read_u32(input_ctx input_i)
  ```

  **Реализация C:** [cmp.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2040)

  Источник: [cmp.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1733)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1445d21b573fe3c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:479 (cmp: cmp_read_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1733)

- [`document\binary\cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1802)

  **Форма вызова [`cmp_read_u64`](../../docs/core_catalog/bindings/document.lm2#L1802):**

  ```lm2
  document\binary\cmp\cmp_read_u64(input_ctx input_l)
  ```

  **Реализация C:** [cmp.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2055)

  Источник: [cmp.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-480) · [Адаптер LMX: document.lm2:1793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1793)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_f8486ef0446b8ffb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:480 (cmp: cmp_read_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-480) · [Адаптер LMX: document.lm2:1793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1793)

- [`document\binary\cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1861)

  **Форма вызова [`cmp_read_u8`](../../docs/core_catalog/bindings/document.lm2#L1861):**

  ```lm2
  document\binary\cmp\cmp_read_u8(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2010)

  Источник: [cmp.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-477) · [Адаптер LMX: document.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_40373d7d56baa04c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:477 (cmp: cmp_read_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-477) · [Адаптер LMX: document.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

- [`document\binary\cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1751)

  Считывает unsigned integer, которое помещается в unsigned int.

  **Форма вызова [`cmp_read_uint`](../../docs/core_catalog/bindings/document.lm2#L1751):**

  ```lm2
  document\binary\cmp\cmp_read_uint(input_ctx input_i)
  ```

  **Реализация C:** [cmp.c:2131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2131)

  Источник: [cmp.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1733) · [cmp.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1733)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c2464ea62f5b12dc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:268 (cmp: cmp_read_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:1733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1733)

- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1816)

  Читает unsigned integer

  **Форма вызова [`cmp_read_uinteger`](../../docs/core_catalog/bindings/document.lm2#L1816):**

  ```lm2
  document\binary\cmp\cmp_read_uinteger(input_ctx input_u)
  ```

  **Реализация C:** [cmp.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2228)

  Источник: [cmp.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806) · [cmp.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2392dc9b597689fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:274 (cmp: cmp_read_uinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806)

- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L6579)

  Считывает boolean значение.

  **Форма вызова [`mpack_expect_bool`](../../docs/core_catalog/bindings/document.lm2#L6579):**

  ```lm2
  document\binary\mpack\mpack_expect_bool(input_reader)
  ```

  <a id="worked-capi_f7b8a7cc8e78cdb5"></a>
  **Пример на LMX · `mpack_expect_bool`**

  Сохраним ответ `mpack_expect_bool` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\mpack\mpack_expect_bool(reader)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: integer повышают mpack_error_type; значение должно быть строго boolean.

  </details>

  **Реализация C:** [mpack-expect.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-327)

  Источник: [mpack-expect.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-580) · [Адаптер LMX: document.lm2:6573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6573) · [mpack-expect.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-585) · [Адаптер LMX: document.lm2:6573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6573)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f7b8a7cc8e78cdb5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:585 (mpack: mpack_expect_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-585) · [Адаптер LMX: document.lm2:6573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6573)

- [`document\binary\mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6435)

  Считывает число, возвращая значение в виде double. Базовое значение может быть integer float или double; значение преобразуется в double.

  **Форма вызова [`mpack_expect_double`](../../docs/core_catalog/bindings/document.lm2#L6435):**

  ```lm2
  document\binary\mpack\mpack_expect_double(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является integer float, double or.

  Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

  </details>

  **Реализация C:** [mpack-expect.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-202)

  Источник: [mpack-expect.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:6428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428) · [mpack-expect.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:6428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0c1f15de022dd6ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:172 (mpack: mpack_expect_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:6428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428)

- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3802)

  Считывает число, проверяя, попадает ли оно в заданный диапазон, и возвращает значение в виде double. Базовое значение может быть integer float или double; значение преобразуется в double.

  **Форма вызова [`mpack_expect_double_range`](../../docs/core_catalog/bindings/document.lm2#L3802):**

  ```lm2
  document\binary\mpack\mpack_expect_double_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является integer float, double or.

  Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

  </details>

  **Реализация C:** [mpack-expect.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-300)

  Источник: [mpack-expect.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-475) · [Адаптер LMX: document.lm2:3791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3791) · [mpack-expect.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-485) · [Адаптер LMX: document.lm2:3791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3791)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_014fbbff67a8ec84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:485 (mpack: mpack_expect_double_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-485) · [Адаптер LMX: document.lm2:3791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3791)

- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6442)

  Читает double. Базовое значение должно быть float или double, а не integer. Это гарантирует отсутствие потери точности.

  **Форма вызова [`mpack_expect_double_strict`](../../docs/core_catalog/bindings/document.lm2#L6442):**

  ```lm2
  document\binary\mpack\mpack_expect_double_strict(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является float или double.

  </details>

  **Реализация C:** [mpack-expect.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-228)

  Источник: [mpack-expect.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:6428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428) · [mpack-expect.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:6428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_3d75b5d0d87914cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:192 (mpack: mpack_expect_double_strict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:6428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428)

- [`document\binary\mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6453)

  Считывает число, возвращая значение в виде float. Базовое значение может быть integer float или double; значение преобразуется в float.

  **Форма вызова [`mpack_expect_float`](../../docs/core_catalog/bindings/document.lm2#L6453):**

  ```lm2
  document\binary\mpack\mpack_expect_float(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является integer float, double or.

  Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

  </details>

  **Реализация C:** [mpack-expect.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-179)

  Источник: [mpack-expect.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446) · [mpack-expect.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5c7c5c8dc24cefdd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:159 (mpack: mpack_expect_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446)

- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3818)

  Считывает число, проверяя, попадает ли оно в заданный диапазон, и возвращает значение в виде float. Базовое значение может быть integer float или double; значение преобразуется в float.

  **Форма вызова [`mpack_expect_float_range`](../../docs/core_catalog/bindings/document.lm2#L3818):**

  ```lm2
  document\binary\mpack\mpack_expect_float_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является integer float, double or.

  Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

  </details>

  **Реализация C:** [mpack-expect.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-297)

  Источник: [mpack-expect.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3807) · [mpack-expect.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3807)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_037a3434d1c147ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:471 (mpack: mpack_expect_float_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3807)

- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6460)

  Читает float. Базовое значение должно быть float, а не double или integer. Это гарантирует отсутствие потери точности.

  **Форма вызова [`mpack_expect_float_strict`](../../docs/core_catalog/bindings/document.lm2#L6460):**

  ```lm2
  document\binary\mpack\mpack_expect_float_strict(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не float.

  </details>

  **Реализация C:** [mpack-expect.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-218)

  Источник: [mpack-expect.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446) · [mpack-expect.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d4af8c0353aa4bdd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:182 (mpack: mpack_expect_float_strict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446)

### Строки, байты и специальные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `ctx`, `reader`, `pUInBuf`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `pDecodedItem`, `value`, `pItem`, `result` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pDateString`, `pBytes`, `pText`, `pBstr`, `pURI`, `pUUID` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `uTagRequirement`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `size`, `data`, `maxsize`, `buf`, `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11025)

  Раскодируйте следующий элемент как UUID.

  **Форма вызова [`QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/bindings/document.lm2#L11025):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetBinaryUUID(input_pCtx input_uTagRequirement input_pUUID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_UUID.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3021) · [Адаптер LMX: document.lm2:11013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11013)

  Источник: [qcbor_spiffy_decode.h:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1913) · [Адаптер LMX: document.lm2:11013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11013) · [qcbor_spiffy_decode.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1932) · [Адаптер LMX: document.lm2:11013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11013)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_87927bc4249dc322).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1932 (qcbor: QCBORDecode_GetBinaryUUID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1932) · [Адаптер LMX: document.lm2:11013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11013)

- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10515)

  Декодировать следующий элемент как string byte

  **Форма вызова [`QCBORDecode_GetByteString`](../../docs/core_catalog/bindings/document.lm2#L10515):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetByteString(input_pCtx input_pBytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установлена ошибка QCBOR_ERR_UNEXPECTED_TYPE.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2527) · [Адаптер LMX: document.lm2:10506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10506)

  Источник: [qcbor_spiffy_decode.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-460) · [Адаптер LMX: document.lm2:10506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10506) · [qcbor_spiffy_decode.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:10506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10506)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cef7cbad33ab23d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:474 (qcbor: QCBORDecode_GetByteString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:10506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10506)

- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L10966)

  Декодируйте следующий элемент как string даты.

  **Форма вызова [`QCBORDecode_GetDateString`](../../docs/core_catalog/bindings/document.lm2#L10966):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDateString(input_pCtx input_uTagRequirement input_pDateString)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_DATE_STRING.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2673) · [Адаптер LMX: document.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10954)

  Источник: [qcbor_spiffy_decode.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1230) · [Адаптер LMX: document.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10954) · [qcbor_spiffy_decode.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1249) · [Адаптер LMX: document.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10954)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_112f698b009792ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1249 (qcbor: QCBORDecode_GetDateString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1249) · [Адаптер LMX: document.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10954)

- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L10977)

  Декодируйте следующий элемент как string только с датой.

  **Форма вызова [`QCBORDecode_GetDaysString`](../../docs/core_catalog/bindings/document.lm2#L10977):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetDaysString(input_pCtx input_uTagRequirement input_pDateString)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_DAYS_STRING.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2720) · [Адаптер LMX: document.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10954)

  Источник: [qcbor_spiffy_decode.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1266) · [Адаптер LMX: document.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10954) · [qcbor_spiffy_decode.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1285) · [Адаптер LMX: document.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10954)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1844462dfbdf800a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1285 (qcbor: QCBORDecode_GetDaysString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1285) · [Адаптер LMX: document.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10954)

- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L11102)

  Декодируйте следующий элемент как дату эпохи.

  **Форма вызова [`QCBORDecode_GetEpochDate`](../../docs/core_catalog/bindings/document.lm2#L11102):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDate(input_pCtx input_uTagRequirement input_pnTime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_FLOAT_DATE_DISABLED в некоторых, но не во всех случаях, когда декодирование с плавающей запятой было отключено.

  Даты с плавающей запятой, равные плюс бесконечность, минус бесконечность или NaN (не число), приведут к ошибке `QCBOR_ERR_DATE_OVERFLOW`.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  См. `Tag`-Usage для обсуждения требований к тегам.

  См. также `CBOR_TAG_DATE_EPOCH`, QCBOREncode_AddTDateEpoch()  и QCBOR_TYPE_DATE_EPOCH.

  Открытая function, см. заголовок файла qcbor/qcbor_spiffy_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4747)

  Источник: [qcbor_decode.c:4743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4743) · [qcbor_spiffy_decode.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1302) · [Адаптер LMX: document.lm2:11083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11083)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_40416f53ff21db76).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1346 (qcbor: QCBORDecode_GetEpochDate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1346) · [Адаптер LMX: document.lm2:11083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11083)

- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L11079)

  Декодируйте следующий элемент как дату эпохи с подсчетом дней.

  **Форма вызова [`QCBORDecode_GetEpochDays`](../../docs/core_catalog/bindings/document.lm2#L11079):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetEpochDays(input_pCtx input_uTagRequirement input_pnDays)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_DAYS_EPOCH.

  Открытая function, см. заголовок qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:4843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4843)

  Источник: [qcbor_decode.c:4839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4839) · [qcbor_spiffy_decode.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1363) · [Адаптер LMX: document.lm2:11066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11066)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_5fc43eeaea282276).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1383 (qcbor: QCBORDecode_GetEpochDays)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1383) · [Адаптер LMX: document.lm2:11066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11066)

- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L11045)

  Декодируйте следующий элемент как сообщение MIME.

  **Форма вызова [`QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/bindings/document.lm2#L11045):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMIMEMessage(input_pCtx input_uTagRequirement input_pMessage input_pbIsTag257)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  правда. Разница между ними заключается в том, что тег 36 — это utf8, а тег 257 — это байтовая строка, которая может содержать двоичные файлы. MIME. QCBOR
   обрабатывает их точно так же. Возможно, разницу можно игнорировать.  NULL может быть передан без возврата значения.

  См. также `CBOR_TAG_MIME`, `CBOR_TAG_BINARY_MIME`,
  QCBOREncode_AddTMIMEData(), `QCBOR_TYPE_MIME`  и QCBOR_TYPE_BINARY_MIME.

  Это не переводит окончания строк. См. QCBOREncode_AddText() для обсуждения окончания строк в CBOR.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2960) · [Адаптер LMX: document.lm2:11030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11030)

  Источник: [qcbor_spiffy_decode.h:1861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1861) · [Адаптер LMX: document.lm2:11030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11030) · [qcbor_spiffy_decode.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1893) · [Адаптер LMX: document.lm2:11030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11030)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4b045a9ddc743e7a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1893 (qcbor: QCBORDecode_GetMIMEMessage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1893) · [Адаптер LMX: document.lm2:11030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11030)

- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10327)

  Обход предварительного заказа, например QCBORDecode_VGetNext(), без использования состояния внутренней ошибки.

  **Результат:** См. таблицу ошибок декодирования, установленных QCBORDecode_VGetNext().

  Это то же самое, что и QCBORDecode_VGetNext(), за исключением того, что он не устанавливает внутреннюю ошибку декодирования и пытается выполнить декодирование, даже если декодер находится в состоянии ошибки.

  **Форма вызова [`QCBORDecode_GetNext`](../../docs/core_catalog/bindings/document.lm2#L10327):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2705)

  Источник: [qcbor_decode.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2701) · [qcbor_decode.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-982) · [Адаптер LMX: document.lm2:10316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10316)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b0a224d1ec3e7b28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10460)

  Устарело — получает следующий элемент, включая полный список тегов для элемента.

  **Результат:** См. return value для QCBORDecode_GetNext().

  QCBOR_ERR_TOO_MANY_TAGS  . Размер `pTagList` слишком мал.

  Это сохранено для обратной совместимости. Его заменяет QCBORDecode_GetNthTag(), который также возвращает все декодированные теги.

  Это не имеет обратной совместимости по двум причинам. Во-первых, он ограничен элементами `QCBOR_MAX_TAGS_PER_ITEM`, тогда как раньше он был неограничен. Во-вторых, он не будет включать теги, которые QCBOR декодирует внутренне.

  Это работает так же, как QCBORDecode_GetNext(), за исключением того, что он также возвращает список тегов для элемента данных в `pTagList.`.

  Возвращенный здесь нулевой тег является самым дальним от элемента данных. Это противоположно порядку для QCBORDecode_GetNthTag().

  CBOR : у него нет верхней границы или ограничения на количество тегов, которые могут быть связаны с элементом данных, но на практике количество тегов в элементе обычно будет небольшим. Это вернет @ref QCBOR_ERR_TOO_MANY_TAGS, если array в `pTagList` слишком мал, чтобы вместить все теги элемента.

  **Форма вызова [`QCBORDecode_GetNextWithTags`](../../docs/core_catalog/bindings/document.lm2#L10460):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNextWithTags(input_pCtx input_pDecodedItem input_pTagList)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBORTagListOut.

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2783)

  Источник: [qcbor_decode.c:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2779) · [qcbor_decode.h:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1587) · [Адаптер LMX: document.lm2:10440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10440)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cb8e2c52bfe288b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L10547)

  Возвращает номера тегов для элемента.

  **Результат:** N-й номер тега или CBOR_TAG_INVALID64.

  Когда QCBOR декодирует элемент, являющийся тегом, он полностью декодирует теги, на которые способен. Теги, которые он не может обработать, помещаются в список в QCBORItem.

  Гнездо тегов. Здесь тег с index 0 содержит элемент данных. Тег с index 1 имеет тег с index 0 и т. д.

  Глубокая вложенность тегов встречается редко, поэтому эта реализация накладывает ограничение на

  **Форма вызова [`QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/document.lm2#L10547):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNthTag(input_pCtx input_pItem input_uIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_MAX_TAGS_PER_ITEM при вложении и возвращает @ref QCBOR_ERR_TOO_MANY_TAGS, если их больше. Это ограничение данной реализации, а не CBOR. (Чтобы иметь возможность обрабатывать более глубокую вложенность, константу можно увеличить и перекомпилировать библиотеку. Она будет использовать больше memory).

  См. также `CBORTags`, `Tag`-Usage и `Tags`-Обзор.

  Чтобы уменьшить объем memory, используемой QCBORItem, номера тегов, превышающие UINT16_MAX, отображаются, поэтому к номерам тегов в `uTags` следует обращаться с помощью этой function, а не напрямую.

  Это возвращает `CBOR_TAG_INVALID64`, если при получении элемента произошла какая-либо ошибка. Это также возвращается, если у элемента нет тегов или нет тега по адресу `uIndex.`.

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2902)

  Источник: [qcbor_decode.c:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2898) · [qcbor_decode.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1129) · [Адаптер LMX: document.lm2:10533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10533)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d5ae757195ca7bc1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L13916)

  Возвращает номера тегов для последнего декодированного элемента.

  **Результат:** N-й номер тега или CBOR_TAG_INVALID64.

  Это возвращает теги последнего декодированного элемента.  См. QCBORDecode_GetNthTag(). Это особенно полезно для изящных function декодирования, которые не возвращают `QCBORItem`.

  Это не работает для QCBORDecode_GetNext(),
  QCBORDecode_PeekNext(), QCBORDecode_VPeekNext()  или QCBORDecode_VGetNextConsume(), но все они возвращают

  **Форма вызова [`QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/bindings/document.lm2#L13916):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNthTagOfLast(input_pCtx input_uIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBORItem, поэтому в этом нет необходимости.

  Если установлена ​​ошибка декодирования, возвращается CBOR_TAG_INVALID64.

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2929)

  Источник: [qcbor_decode.c:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2925) · [qcbor_decode.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1166) · [Адаптер LMX: document.lm2:13904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13904)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_cc95a573f602c605).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L14045)

  Декодируйте следующий элемент как нуль.

  **Форма вызова [`QCBORDecode_GetNull`](../../docs/core_catalog/bindings/document.lm2#L14045):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetNull(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ноль. Причина вызова — проверить, возвращается ли ошибка или нет, указывая, является ли элемент нулевым CBOR. Если это не так, то выставляется ошибка `QCBOR_ERR_UNEXPECTED_TYPE`.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2617) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

  Источник: [qcbor_spiffy_decode.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1154) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011) · [qcbor_spiffy_decode.h:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1165) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_db2cb44ee7e57ee0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1165 (qcbor: QCBORDecode_GetNull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1165) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10672)

  Декодируйте следующий элемент как простое значение CBOR.

  **Форма вызова [`QCBORDecode_GetSimple`](../../docs/core_catalog/bindings/document.lm2#L10672):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetSimple(input_pCtx input_puSimpleValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4657)

  Источник: [qcbor_decode.c:4653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4653) · [qcbor_spiffy_decode.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1199) · [Адаптер LMX: document.lm2:10662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10662)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9fda14ebdc9eacf6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1215 (qcbor: QCBORDecode_GetSimple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1215) · [Адаптер LMX: document.lm2:10662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10662)

- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10528)

  Декодируйте следующий элемент как текстовую string.

  **Форма вызова [`QCBORDecode_GetTextString`](../../docs/core_catalog/bindings/document.lm2#L10528):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetTextString(input_pCtx input_pText)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установлена ошибка QCBOR_ERR_UNEXPECTED_TYPE.

  Это не переводит окончания строк. См. QCBOREncode_AddText() для обсуждения окончания строк в CBOR.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2571) · [Адаптер LMX: document.lm2:10519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10519)

  Источник: [qcbor_spiffy_decode.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:10519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10519) · [qcbor_spiffy_decode.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-504) · [Адаптер LMX: document.lm2:10519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10519)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c752c68d97cb1a7c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:504 (qcbor: QCBORDecode_GetTextString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-504) · [Адаптер LMX: document.lm2:10519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10519)

- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L11009)

  Раскодируйте следующий элемент как URI.

  **Форма вызова [`QCBORDecode_GetURI`](../../docs/core_catalog/bindings/document.lm2#L11009):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetURI(input_pCtx input_uTagRequirement input_pURI)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_URI.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2769) · [Адаптер LMX: document.lm2:10997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10997)

  Источник: [qcbor_spiffy_decode.h:1715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1715) · [Адаптер LMX: document.lm2:10997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10997) · [qcbor_spiffy_decode.h:1734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1734) · [Адаптер LMX: document.lm2:10997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10997)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c29ae75e9a8d8d5a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1734 (qcbor: QCBORDecode_GetURI)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1734) · [Адаптер LMX: document.lm2:10997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10997)

- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L14052)

  Декодируйте следующий элемент как CBOR "undefined" item.

  **Форма вызова [`QCBORDecode_GetUndefined`](../../docs/core_catalog/bindings/document.lm2#L14052):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetUndefined(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  неопределенный. Причиной этого вызова является проверка того, возвращается ли ошибка или нет, указывающая, является ли элемент неопределенным элементом CBOR. Если это не так, то выставляется ошибка `QCBOR_ERR_UNEXPECTED_TYPE`.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2644) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

  Источник: [qcbor_spiffy_decode.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1176) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011) · [qcbor_spiffy_decode.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1188) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7d2eb9efd5c3f890).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1188 (qcbor: QCBORDecode_GetUndefined)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1188) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L10569)

  Устарело. Определите, является ли элемент CBOR определенным тегом.

  **Результат:** true, если он был помечен, и false, если нет.

  См. QCBORDecode_GetNext() для основного описания обработки тегов. Для тегов, которые не полностью декодированы, bit, соответствующий тегу, устанавливается в `uTagBits` в `QCBORItem`. Конкретный bit зависит от внутренней таблицы сопоставлений. Эта function проверяет наличие установленных bit в таблице сопоставлений.

  Обычно реализация протокола просто хочет знать, присутствует ли конкретный тег. Вот что это дает. Чтобы получить полный список тегов элемента данных, см. QCBORDecode_GetNextWithTags().

  Также см. QCBORDecode_SetCallerConfiguredTagList(), чтобы узнать о способах добавления новых тегов во внутренний список, чтобы их можно было проверить с помощью этой function.

  **Форма вызова [`QCBORDecode_IsTagged`](../../docs/core_catalog/bindings/document.lm2#L10569):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsTagged(input_pCtx input_pItem input_uTag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2826)

  Источник: [qcbor_decode.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2822) · [qcbor_decode.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1556) · [Адаптер LMX: document.lm2:10552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10552)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_571879618416c0c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10335)

  Получите следующий элемент данных, не потребляя его, без использования состояния внутренней ошибки.

  **Форма вызова [`QCBORDecode_PeekNext`](../../docs/core_catalog/bindings/document.lm2#L10335):**

  ```lm2
  document\binary\qcbor\QCBORDecode_PeekNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2721)

  Источник: [qcbor_decode.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2717) · [qcbor_decode.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1052) · [Адаптер LMX: document.lm2:10316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10316)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f87265f93f97a317).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L13933)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetMIME`](../../docs/core_catalog/bindings/document.lm2#L13933):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetMIME(input_uTagRequirement input_pItem input_pMessage input_pbIsTag257)
  ```

  **Реализация C:** [qcbor_decode.c:5035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5035)

  Источник: [qcbor_spiffy_decode.h:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2173) · [Адаптер LMX: document.lm2:13921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13921) · [qcbor_spiffy_decode.h:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2175) · [Адаптер LMX: document.lm2:13921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13921)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_302e9db6f3f24ce6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2175 (qcbor: QCBORDecode_Private_GetMIME)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2175) · [Адаптер LMX: document.lm2:13921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13921)

- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L9161)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/bindings/document.lm2#L9161):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetTaggedString(input_pCtx input_TagSpec input_pBstr)
  ```

  **Реализация C:** [qcbor_decode.c:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4888)

  Источник: [qcbor_spiffy_decode.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2151) · [Адаптер LMX: document.lm2:9151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9151) · [qcbor_spiffy_decode.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2153) · [Адаптер LMX: document.lm2:9151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9151)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f0cecab83943d12d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2153 (qcbor: QCBORDecode_Private_GetTaggedString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2153) · [Адаптер LMX: document.lm2:9151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9151)

- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L10582)

  Устарело — настройте список распознаваемых тегов, выбранных вызывающим абонентом.

  **Форма вызова [`QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/bindings/document.lm2#L10582):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetCallerConfiguredTagList(input_pCtx input_pTagList)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устаревшая общедоступная function, см. заголовочный файл.

  </details>

  **Реализация C:** [qcbor_decode.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-698)

  Источник: [qcbor_decode.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-694) · [qcbor_decode.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1542) · [Адаптер LMX: document.lm2:10574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10574)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0167fbf710a5c6d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10346)

  Получите следующий элемент (integer, string byte, array...) при предварительном обходе дерева CBOR.

  **Пример из документации:**

  ```c
  Data Item           Nesting Level
  integer                     0
  byte string                 0
  ```

  **Форма вызова [`QCBORDecode_VGetNext`](../../docs/core_catalog/bindings/document.lm2#L10346):**

  ```lm2
  document\binary\qcbor\QCBORDecode_VGetNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pDecodedItem заполняется из декодированного элемента. Обычно в structure возвращаются следующие данные:

  - `uDataType`, который указывает, в каком member объединения `val` находятся данные. Этот декодер определяет type на основе основного type CBOR, CBOR "additionalInfo", , дополнительных тегов CBOR и значения integer.

  - Значение элемента, которое может быть integer, pointer и длиной, количеством элементов в array, числом с плавающей запятой или другим.

  - Уровень вложенности карт и array.

  — Метка элемента на карте, которая может быть текстовой, байтовой string или integer.

  - Номера необработанных тегов, для которых элемент является содержимым тега.

  См. `QCBORItem` для получения всех подробностей о том, что возвращается.

  Эта function обрабатывает array и карты. При первом обнаружении array или карты `QCBORItem` будет возвращен с основным type QCBOR_TYPE_ARRAY или `QCBOR_TYPE_MAP`.  @c QCBORItem.val.uNestLevel указывает уровень вложенности открытия array или карты. Когда будет выбран следующий элемент, он будет первым в array или карте, и его `QCBORItem.val.uNestLevel` будет на один больше, чем у открытия array или карты.

  Уровень вложенности 0 — это самый верхний уровень вложенности. Первый декодированный элемент всегда имеет уровень вложенности 0. Карта или array верхнего уровня имеет уровень вложенности 0, а элементы array или карты имеют уровень вложенности 1.

  Вот пример того, как сообщается об уровне вложенности для последовательности CBOR вообще без array или карт.

  Ниже приведен пример того, как сообщается уровень вложенности для последовательности CBOR с простым array и некоторыми элементами верхнего уровня.

  Вот более сложный пример, который не является последовательностью CBOR.

  В `QCBORItem`, `uNextNestLevel`  — уровень вложенности для следующего вызова QCBORDecode_VGetNext(). Он указывает, были ли закрыты какие-либо карты или array во время обработки только что полученного объекта QCBORItem. Эта обработка включает в себя просмотр всех разрывов, закрывающих array или карты неопределенной длины.

  Это значение необходимо для понимания иерархической structure. Если uNextNestLevel не равен `uNestLevel`, это означает, что обнаружен конец текущей карты или array. Это работает как для array определенной, так и для неопределенной длины, поэтому это лучший способ найти конец карты или array.

  В качестве альтернативы для array определенной длины QCBORItem.val.uCount содержит количество элементов в array. Для array неопределенной длины `QCBORItem.val.uCount` — `UINT16_MAX.`.

  Все теги, определенные в RFC 8949 a, автоматически полностью декодируются. Для них есть QCBOR_TYPES и member `QCBORItem`. Например, тег 9 будет отображаться в `QCBORItem` как type QCBOR_TYPE_POSBIGNUM со значением в QCBORItem.val.bignum. Также имеется поддержка некоторых тегов из реестра тегов IANA.

  Большинство тегов с CBOR_TAG_XXX, определенных в qcbor_common.h, например @ref CBOR_TAG_DATE_STRING, автоматически декодируются QCBOR. Так отмечают те, которые определены, но не декодированы.

  Теги, которые не декодируются QCBOR, будут идентифицированы и записаны в `QCBORItem`. Используйте QCBORDecode_GetNthTag(), чтобы получить их. Для каждого элемента записываются только теги QCBOR_MAX_TAGS_PER_ITEM, и если их больше, возвращается ошибка.

  Предыдущие версии QCBOR обрабатывали теги более сложным способом, используя QCBORDecode_SetCallerConfiguredTagList() и QCBORDecode_GetNextWithTags().  Эта версия в значительной степени совместима, но накладывает ограничение на количество тегов `QCBOR_MAX_TAGS_PER_ITEM` на элемент.

  См. `Tags`-Overview для описания того, как создавать пользовательские теги.

  Эта конструкция декодирования тегов должна быть открытой и гибкой, чтобы иметь возможность обрабатывать вновь определенные теги, используя при этом очень мало memory, в частности, сохраняя как можно меньше размера `QCBORItem`.

  См. [Обзор ошибок декодирования](#Decode-Errors-Overview).

  Если возникает или возникала ранее ошибка декодирования, `uDataType` и
  uLabelType будет установлен на `QCBOR_TYPE_NONE`. Если нет необходимости знать конкретную ошибку, достаточно проверить @ref QCBOR_TYPE_NONE.

  Ошибки делятся на несколько категорий:

  - Некорректно сформированные ошибки — это ошибки, в которых есть что-то синтаксически и фундаментально неправильное в декодируемом CBOR. Декодирование должно полностью прекратиться.

  - Неверный CBOR правильно сформирован, но все равно неверен. Вероятно, лучше всего прекратить декодирование, но это не обязательно.

  - Эта реализация имеет некоторые ограничения по размеру. Их следует встречать редко. Если да, то это может быть связано с тем, что с CBOR что-то не так, например, неправильный размер array.

  — Есть несколько конструкций CBOR, которые не обрабатываются без дополнительной настройки. Это string неопределенной длины и карты с метками, которые не являются string или integer. См. QCBORDecode_Init().  Кроме того, библиотека QCBOR могла быть скомпилирована с отключенными некоторыми function для уменьшения размера кода, что может привести к некоторым ошибкам.

  - Исчерпание ресурсов. Это происходит только в том случае, если allocator string настроен на обработку string неопределенной длины, кроме этого, эта реализация не выполняет динамическое memory allocation.

  | Ошибка | Описание |
  | ---- | ---- |
  | __Not правильно сформированный errors__  ||
  | `QCBOR_ERR_HIT_END`                 | Частичный элемент данных; нужно больше входных byte для завершения декодирования |
  | `QCBOR_ERR_UNSUPPORTED` | Ввод содержит CBOR с зарезервированными значениями дополнительной информации |
  | `QCBOR_ERR_BAD_TYPE_7` | Простое значение, закодированное как двухбайтовое integer, а не как одно |
  | `QCBOR_ERR_BAD_BREAK` | Разрыв произошел за пределами карты неопределенной длины или чего-то подобного |
  | `QCBOR_ERR_BAD_INT` | Неправильная длина integer |
  | `QCBOR_ERR_INDEFINITE_STRING_CHUNK` | Один из фрагментов string неопределенной длины имеет неправильный type |
  | __Invalid CBOR__  ||
  | `QCBOR_ERR_NO_MORE_ITEMS`        | Нужно больше элементов входных данных для декодирования |
  | `QCBOR_ERR_BAD_EXP_AND_MANTISSA` | structure большого float или большого числа недействительна |
  | `QCBOR_ERR_UNRECOVERABLE_TAG_CONTENT` | Содержимое тега имеет неверный type |
  | __Implementation Limits__  ||
  | `QCBOR_ERR_INT_OVERFLOW`                  | Введите integer, меньшее INT64_MIN |
  | `QCBOR_ERR_ARRAY_DECODE_TOO_LONG`         | Array или карта содержит больше элементов, чем можно обработать |
  | `QCBOR_ERR_DATE_OVERFLOW` | Дата больше, чем можно обработать |
  | `QCBOR_ERR_ARRAY_DECODE_NESTING_TOO_DEEP` | Вложение глубже, чем можно выполнить |
  | `QCBOR_ERR_STRING_TOO_LONG` | Обнаружена string длиннее size_t, которая может содержать меньше 4 byte |
  | `QCBOR_ERR_TOO_MANY_TAGS` | Вложенность тегов превышает лимит, обычно 4 |
  | __Configuration errors__  ||
  | `QCBOR_ERR_NO_STRING_ALLOCATOR`        | Встречается string неопределенной длины без настроенного allocator |
  | `QCBOR_ERR_MAP_LABEL_TYPE` | Метка карты, не являющаяся string integer |
  | `QCBOR_ERR_HALF_PRECISION_DISABLED` | Ввод половинной точности, но отключен в библиотеке QCBOR |
  | `QCBOR_ERR_INDEF_LEN_ARRAYS_DISABLED` | Ввод неопределенной длины, но отключен в библиотеке QCBOR |
  | `QCBOR_ERR_INDEF_LEN_STRINGS_DISABLED` | Ввод неопределенной длины, но отключен в библиотеке QCBOR |
  | `QCBOR_ERR_ALL_FLOAT_DISABLED` | Библиотека, скомпилированная с отключенной поддержкой чисел с плавающей запятой. |
  | __Resource исчерпание ресурсов errors__  ||
  | `QCBOR_ERR_STRING_ALLOCATE` | allocator string не может выделить больше memory |

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2766)

  Источник: [qcbor_decode.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2762) · [qcbor_decode.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-799) · [Адаптер LMX: document.lm2:10339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10339)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_0abfc7e49af93ae4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10353)

  Получите следующий элемент, полностью воспользовавшись им, если это карта или array.

  **Форма вызова [`QCBORDecode_VGetNextConsume`](../../docs/core_catalog/bindings/document.lm2#L10353):**

  ```lm2
  document\binary\qcbor\QCBORDecode_VGetNextConsume(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенный pItem аналогичен QCBORDecode_VGetNext(). Если элемент является array или картой, все содержимое array или карты будет использовано, а курсор останется после array или карты.

  Если этим используется array или карта, произойдет ошибка, если какой-либо из элементов array или карты окажется ошибочным.

  Если элемент является тегом, содержимым которого является array или карта, например, большой float, `pItem` , он будет идентифицировать его как таковой, и содержимое будет использовано, но достоверность тега не будет проверяться, кроме как на предмет правильности формирования.

  Чтобы вернуться к декодированию использованного этим содержимого array или карты, декодер необходимо перемотать с помощью QCBORDecode_Rewind().

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:3203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3203)

  Источник: [qcbor_decode.c:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3199) · [qcbor_decode.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-999) · [Адаптер LMX: document.lm2:10339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10339)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d45699224b6002f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10366)

  Получите следующий элемент данных, не потребляя его.

  **Форма вызова [`QCBORDecode_VPeekNext`](../../docs/core_catalog/bindings/document.lm2#L10366):**

  ```lm2
  document\binary\qcbor\QCBORDecode_VPeekNext(input_pCtx input_pDecodedItem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pDecodedItem.

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2739)

  Источник: [qcbor_decode.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2735) · [qcbor_decode.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1025) · [Адаптер LMX: document.lm2:10339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10339)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_a3fcb4a007d8fc69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14370)

  Получить byte из input buffer.

  **Результат:** byte.

  Это потребляет byte 1 из input buffer, возвращает его и перемещает курсор позиции на 1.

  Если в buffer нет byte 1, для byte будет возвращен 0 и будет введено состояние ошибки. Чтобы узнать, было ли возвращенное значение 0 ошибочным или реальным значением, необходимо проверить состояние ошибки.  Если возможно, отложите это до тех пор, пока все значения не будут получены, чтобы код был меньше и проще, но если это невозможно, можно вызвать UsefulInputBuf_GetError(). Кроме того, в состоянии ошибки UsefulInputBuf_GetBytes() возвращает `NULL` *или `ptr` из UsefulInputBuf_GetUsefulBuf() равен `NULL.`.

  **Форма вызова [`UsefulInputBuf_GetByte`](../../docs/core_catalog/bindings/document.lm2#L14370):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetByte(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2377) · [Адаптер LMX: document.lm2:14358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14358)

  Источник: [UsefulBuf.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1598) · [Адаптер LMX: document.lm2:14358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14358) · [UsefulBuf.h:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1617) · [Адаптер LMX: document.lm2:14358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14358)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_b5256344326e9b1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1617 (qcbor: UsefulInputBuf_GetByte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1617) · [Адаптер LMX: document.lm2:14358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14358)

- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13538)

  Получить pointer на byte из input buffer.

  **Результат:** pointer на byte.

  Это потребляет `uNum` byte из input buffer. Это возвращает pointer на начало byte `uNum`.

  Если во input buffer нет byte `uNum`, будет возвращен `NULL` и произойдет вход в состояние ошибки.

  Это переместит курсор позиции на `uNum` byte.

  **Форма вызова [`UsefulInputBuf_GetBytes`](../../docs/core_catalog/bindings/document.lm2#L13538):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetBytes(input_pUInBuf input_uNum)
  ```

  <a id="worked-capi_2af1126e5036cbb9"></a>
  **Пример на LMX · `UsefulInputBuf_GetBytes`**

  Сохраним адрес, возвращённый `UsefulInputBuf_GetBytes`, и проверим его перед обращением к данным.

  ```lm2
  const: @: address := document\binary\qcbor\UsefulInputBuf_GetBytes(pUInBuf uNum)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. UsefulBuf.h.

  Ядро UsefulInputBuf — потреблять byte, не выходя за пределы buffer.

  Рецензенты кода: этот FUNCTION делает POINTER MATH

  </details>

  **Реализация C:** [UsefulBuf.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-455)

  Источник: [UsefulBuf.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-448) · [UsefulBuf.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1560) · [Адаптер LMX: document.lm2:13527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13527)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2af1126e5036cbb9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1576 (qcbor: UsefulInputBuf_GetBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1576) · [Адаптер LMX: document.lm2:13527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13527)

- [`document\binary\base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L629)

  Декодируйте string EBCDIC в обычный текст.

  **Результат:** длина простой текстовой string

  **Форма вызова [`apr_base64_decode_binary`](../../docs/core_catalog/bindings/document.lm2#L629):**

  ```lm2
  document\binary\apr_util\base64_decode_binary(input_plain_dst input_coded_src)
  ```

  **Реализация C:** [apr_base64.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-165)

  Источник: [apr_base64.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-620) · [apr_base64.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-620)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_998d539a33ca6761).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15881)

  **Форма вызова [`cbor_value_get_byte_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15881):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_byte_string_chunk(input_value input_bufferptr input_len input_next)
  ```

  **Реализация в заголовке:** [cbor.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15869)

  Источник: [cbor.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15869)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_745d8feb8134ec17).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:555 (tinycbor: cbor_value_get_byte_string_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-555) · [Адаптер LMX: document.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15869)

- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L16276)

  **Форма вызова [`cbor_value_get_next_byte`](../../docs/core_catalog/bindings/document.lm2#L16276):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_next_byte(input_it)
  ```

  **Реализация в заголовке:** [cbor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16271)

  Источник: [cbor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16271)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_50ebc140b4cc9e85).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:362 (tinycbor: cbor_value_get_next_byte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-362) · [Адаптер LMX: document.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16271)

- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16131)

  **Форма вызова [`cbor_value_get_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16131):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_simple_type(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:16124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16124)

  Источник: [cbor.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:16124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16124)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_b5abf7e95ffd8633).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:403 (tinycbor: cbor_value_get_simple_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:16124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16124)

- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L16069)

  **Форма вызова [`cbor_value_get_string_chunk_size`](../../docs/core_catalog/bindings/document.lm2#L16069):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_string_chunk_size(input_value input_len)
  ```

  **Реализация в заголовке:** [cbor.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:16062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16062)

  Источник: [cbor.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:16062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16062)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2346d1c8bc5f4324).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:520 (tinycbor: cbor_value_get_string_chunk_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:16062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16062)

- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L16101)

  **Форма вызова [`cbor_value_get_string_length`](../../docs/core_catalog/bindings/document.lm2#L16101):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_string_length(input_value input_length)
  ```

  **Реализация в заголовке:** [cbor.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

  Источник: [cbor.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_c2df0e994bc29db2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:473 (tinycbor: cbor_value_get_string_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L15905)

  **Форма вызова [`cbor_value_get_tag`](../../docs/core_catalog/bindings/document.lm2#L15905):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_tag(input_value input_result)
  ```

  **Реализация в заголовке:** [cbor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-459) · [Адаптер LMX: document.lm2:15898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15898)

  Источник: [cbor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-459) · [Адаптер LMX: document.lm2:15898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15898)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_475fe9fe7f66dbfe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:459 (tinycbor: cbor_value_get_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-459) · [Адаптер LMX: document.lm2:15898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15898)

- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15831)

  **Форма вызова [`cbor_value_get_text_string_chunk`](../../docs/core_catalog/bindings/document.lm2#L15831):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_text_string_chunk(input_value input_bufferptr input_len input_next)
  ```

  **Реализация в заголовке:** [cbor.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:15820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15820)

  Источник: [cbor.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:15820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15820)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_7bd60831b10373ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:549 (tinycbor: cbor_value_get_text_string_chunk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:15820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15820)

- [`document\binary\cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1204)

  Считывает упакованные двоичные данные с серверной части.

  **Форма вызова [`cmp_read_bin`](../../docs/core_catalog/bindings/document.lm2#L1204):**

  ```lm2
  document\binary\cmp\cmp_read_bin(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2396)

  Источник: [cmp.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-308) · [Адаптер LMX: document.lm2:1192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1192) · [cmp.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-309) · [Адаптер LMX: document.lm2:1192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1192)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_7220f2a38690864d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:309 (cmp: cmp_read_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-309) · [Адаптер LMX: document.lm2:1192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1192)

- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1772)

  Считывает размер упакованных двоичных данных с серверной части.

  **Форма вызова [`cmp_read_bin_size`](../../docs/core_catalog/bindings/document.lm2#L1772):**

  ```lm2
  document\binary\cmp\cmp_read_bin_size(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2378)

  Источник: [cmp.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755) · [cmp.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_84ad69c964891e61).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:306 (cmp: cmp_read_bin_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

- [`document\binary\cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1648)

  Считывает расширенный type из серверной части

  **Форма вызова [`cmp_read_ext`](../../docs/core_catalog/bindings/document.lm2#L1648):**

  ```lm2
  document\binary\cmp\cmp_read_ext(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:2690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2690)

  Источник: [cmp.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1634) · [cmp.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1634)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8a0537806914a32c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:321 (cmp: cmp_read_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1634)

- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1605)

  **Форма вызова [`cmp_read_ext16`](../../docs/core_catalog/bindings/document.lm2#L1605):**

  ```lm2
  document\binary\cmp\cmp_read_ext16(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2627)

  Источник: [cmp.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-501) · [Адаптер LMX: document.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1592)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2bb7e4a7d205b27a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:501 (cmp: cmp_read_ext16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-501) · [Адаптер LMX: document.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1592)

- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1587)

  **Форма вызова [`cmp_read_ext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1587):**

  ```lm2
  document\binary\cmp\cmp_read_ext16_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:2610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2610)

  Источник: [cmp.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1577)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b59c60a9923f76a9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:500 (cmp: cmp_read_ext16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1577)

- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1658)

  **Форма вызова [`cmp_read_ext32`](../../docs/core_catalog/bindings/document.lm2#L1658):**

  ```lm2
  document\binary\cmp\cmp_read_ext32(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2655)

  Источник: [cmp.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-503) · [Адаптер LMX: document.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1634)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_129ac3d148b97f9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:503 (cmp: cmp_read_ext32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-503) · [Адаптер LMX: document.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1634)

- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1620)

  **Форма вызова [`cmp_read_ext32_marker`](../../docs/core_catalog/bindings/document.lm2#L1620):**

  ```lm2
  document\binary\cmp\cmp_read_ext32_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2638)

  Источник: [cmp.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1610)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3cee855ee91387f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:502 (cmp: cmp_read_ext32_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-502) · [Адаптер LMX: document.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1610)

- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1691)

  **Форма вызова [`cmp_read_ext8`](../../docs/core_catalog/bindings/document.lm2#L1691):**

  ```lm2
  document\binary\cmp\cmp_read_ext8(input_ctx input_type input_size input_data)
  ```

  **Реализация C:** [cmp.c:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2599)

  Источник: [cmp.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1678)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_60f435cd58d7a79c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:499 (cmp: cmp_read_ext8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1678)

- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1673)

  **Форма вызова [`cmp_read_ext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1673):**

  ```lm2
  document\binary\cmp\cmp_read_ext8_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2582)

  Источник: [cmp.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-498) · [Адаптер LMX: document.lm2:1663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1663)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_54b7c40f758854bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:498 (cmp: cmp_read_ext8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-498) · [Адаптер LMX: document.lm2:1663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1663)

- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1629)

  Считывает маркер расширенного type из серверной части.

  **Форма вызова [`cmp_read_ext_marker`](../../docs/core_catalog/bindings/document.lm2#L1629):**

  ```lm2
  document\binary\cmp\cmp_read_ext_marker(input_ctx input_type input_size)
  ```

  **Реализация C:** [cmp.c:2666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2666)

  Источник: [cmp.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-317) · [Адаптер LMX: document.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1610) · [cmp.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1610)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_fef7bf9cb72772a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:318 (cmp: cmp_read_ext_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1610)

- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1540)

  **Форма вызова [`cmp_read_fixext1`](../../docs/core_catalog/bindings/document.lm2#L1540):**

  ```lm2
  document\binary\cmp\cmp_read_fixext1(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2467)

  Источник: [cmp.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2926223a009f50f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:488 (cmp: cmp_read_fixext1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1548)

  **Форма вызова [`cmp_read_fixext16`](../../docs/core_catalog/bindings/document.lm2#L1548):**

  ```lm2
  document\binary\cmp\cmp_read_fixext16(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2571)

  Источник: [cmp.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8f2b5e983bb08fc5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:496 (cmp: cmp_read_fixext16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1497)

  **Форма вызова [`cmp_read_fixext16_marker`](../../docs/core_catalog/bindings/document.lm2#L1497):**

  ```lm2
  document\binary\cmp\cmp_read_fixext16_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2556)

  Источник: [cmp.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-495) · [Адаптер LMX: document.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a90b7bcad1e71f92).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:495 (cmp: cmp_read_fixext16_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-495) · [Адаптер LMX: document.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1504)

  **Форма вызова [`cmp_read_fixext1_marker`](../../docs/core_catalog/bindings/document.lm2#L1504):**

  ```lm2
  document\binary\cmp\cmp_read_fixext1_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2452)

  Источник: [cmp.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-487) · [Адаптер LMX: document.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d079766e66ff1e7e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:487 (cmp: cmp_read_fixext1_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-487) · [Адаптер LMX: document.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1556)

  **Форма вызова [`cmp_read_fixext2`](../../docs/core_catalog/bindings/document.lm2#L1556):**

  ```lm2
  document\binary\cmp\cmp_read_fixext2(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2493)

  Источник: [cmp.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-490) · [Адаптер LMX: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_7ba8c85e586a504e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:490 (cmp: cmp_read_fixext2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-490) · [Адаптер LMX: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1511)

  **Форма вызова [`cmp_read_fixext2_marker`](../../docs/core_catalog/bindings/document.lm2#L1511):**

  ```lm2
  document\binary\cmp\cmp_read_fixext2_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2478)

  Источник: [cmp.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-489) · [Адаптер LMX: document.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_849012147dd26c29).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:489 (cmp: cmp_read_fixext2_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-489) · [Адаптер LMX: document.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1564)

  **Форма вызова [`cmp_read_fixext4`](../../docs/core_catalog/bindings/document.lm2#L1564):**

  ```lm2
  document\binary\cmp\cmp_read_fixext4(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2519)

  Источник: [cmp.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_6b913f724dc83d07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:492 (cmp: cmp_read_fixext4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1518)

  **Форма вызова [`cmp_read_fixext4_marker`](../../docs/core_catalog/bindings/document.lm2#L1518):**

  ```lm2
  document\binary\cmp\cmp_read_fixext4_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2504)

  Источник: [cmp.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2e2daa0b1e32d56f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:491 (cmp: cmp_read_fixext4_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1572)

  **Форма вызова [`cmp_read_fixext8`](../../docs/core_catalog/bindings/document.lm2#L1572):**

  ```lm2
  document\binary\cmp\cmp_read_fixext8(input_ctx input_type input_data)
  ```

  **Реализация C:** [cmp.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2545)

  Источник: [cmp.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-494) · [Адаптер LMX: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a53d847888eb325b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:494 (cmp: cmp_read_fixext8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-494) · [Адаптер LMX: document.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1530)

- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1525)

  **Форма вызова [`cmp_read_fixext8_marker`](../../docs/core_catalog/bindings/document.lm2#L1525):**

  ```lm2
  document\binary\cmp\cmp_read_fixext8_marker(input_ctx input_type)
  ```

  **Реализация C:** [cmp.c:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2530)

  Источник: [cmp.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_2e4ec09e597106dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:493 (cmp: cmp_read_fixext8_marker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1489)

- [`document\binary\cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2367)

  "Reads" (больше похоже на "skips") значение NULL из серверной части.

  **Форма вызова [`cmp_read_nil`](../../docs/core_catalog/bindings/document.lm2#L2367):**

  ```lm2
  document\binary\cmp\cmp_read_nil(input_ctx)
  ```

  **Реализация C:** [cmp.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2285)

  Источник: [cmp.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-284) · [Адаптер LMX: document.lm2:2360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360) · [cmp.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:2360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3a911def11096667).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:285 (cmp: cmp_read_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:2360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)

- [`document\binary\cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1221)

  Считывает string из серверной части; согласно спецификации, данные string должны быть закодированы с помощью UTF-8,.

  **Форма вызова [`cmp_read_str`](../../docs/core_catalog/bindings/document.lm2#L1221):**

  ```lm2
  document\binary\cmp\cmp_read_str(input_ctx input_data input_size)
  ```

  **Реализация C:** [cmp.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2355)

  Источник: [cmp.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:1209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1209) · [cmp.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:1209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1209)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_504de11b9f9bc047).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:303 (cmp: cmp_read_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:1209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1209)

- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1788)

  Считывает размер string из серверной части

  **Форма вызова [`cmp_read_str_size`](../../docs/core_catalog/bindings/document.lm2#L1788):**

  ```lm2
  document\binary\cmp\cmp_read_str_size(input_ctx input_size)
  ```

  **Реализация C:** [cmp.c:2336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2336)

  Источник: [cmp.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755) · [cmp.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_9bb4d90b6f6703fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:297 (cmp: cmp_read_str_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:1755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1755)

- [`document\binary\mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6697)

  mpack_done_bin(mpack_reader_t* читатель)

  **Форма вызова [`mpack_done_bin`](../../docs/core_catalog/bindings/document.lm2#L6697):**

  ```lm2
  document\binary\mpack\mpack_done_bin(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Завершает чтение двоичного объекта данных.

  Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-794) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  Источник: [mpack-reader.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-794) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_76e486aef97526b1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6703)

  mpack_done_ext(mpack_reader_t* читатель)

  **Форма вызова [`mpack_done_ext`](../../docs/core_catalog/bindings/document.lm2#L6703):**

  ```lm2
  document\binary\mpack\mpack_done_ext(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Завершает чтение двоичного объекта расширенного type.

  Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-808) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  Источник: [mpack-reader.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-799) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-808) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d9269ae8662241ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6715)

  mpack_done_str(mpack_reader_t* читатель)

  **Форма вызова [`mpack_done_str`](../../docs/core_catalog/bindings/document.lm2#L6715):**

  ```lm2
  document\binary\mpack\mpack_done_str(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Завершает чтение string.

  Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-783) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  Источник: [mpack-reader.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-776) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-783) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8d5c5547070ece5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6625)

  Считывает начало двоичного объекта, возвращая его размер в byte.

  **Форма вызова [`mpack_expect_bin`](../../docs/core_catalog/bindings/document.lm2#L6625):**

  ```lm2
  document\binary\mpack\mpack_expect_bin(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

  mpack_error_type возникает, если значение не является двоичным двоичным объектом.

  </details>

  **Реализация C:** [mpack-expect.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-555)

  Источник: [mpack-expect.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1093) · [Адаптер LMX: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613) · [mpack-expect.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1102) · [Адаптер LMX: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_61ba915b28277fbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1102 (mpack: mpack_expect_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1102) · [Адаптер LMX: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)

- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4549)

  Считывает двоичный объект с заданным общим максимальным размером, выделяя для него storage.

  **Форма вызова [`mpack_expect_bin_alloc`](../../docs/core_catalog/bindings/document.lm2#L4549):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_alloc(input_reader input_maxsize input_size)
  ```

  **Реализация C:** [mpack-expect.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-717)

  Источник: [mpack-expect.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1161) · [Адаптер LMX: document.lm2:4538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4538) · [mpack-expect.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:4538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4538)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4bec8d8708d6a29a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1164 (mpack: mpack_expect_bin_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:4538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4538)

- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4156)

  Считывает двоичный объект в заданный buffer, возвращая его размер в byte.

  **Форма вызова [`mpack_expect_bin_buf`](../../docs/core_catalog/bindings/document.lm2#L4156):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_buf(input_reader input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для совместимости будет принято, является ли базовый type строковым или двоичным (поскольку в MessagePack 1.0 string и двоичные данные были объединены в type "raw", который стал string в 1.1).

  </details>

  **Реализация C:** [mpack-expect.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-563)

  Источник: [mpack-expect.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1140) · [Адаптер LMX: document.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4145) · [mpack-expect.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1147) · [Адаптер LMX: document.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4145)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_80f6b11f7740e8a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1147 (mpack: mpack_expect_bin_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1147) · [Адаптер LMX: document.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4145)

- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4687)

  Считывает начало двоичного объекта, вызывая ошибку, если его длина не превышает заданного количества byte.

  **Форма вызова [`mpack_expect_bin_max`](../../docs/core_catalog/bindings/document.lm2#L4687):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_max(input_reader input_maxsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

  mpack_error_type возникает, если значение не является двоичным объектом или его длина не совпадает.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1115) · [Адаптер LMX: document.lm2:4678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678)

  Источник: [mpack-expect.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1104) · [Адаптер LMX: document.lm2:4678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678) · [mpack-expect.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1115) · [Адаптер LMX: document.lm2:4678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9df0f8b5a44253a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1115 (mpack: mpack_expect_bin_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1115) · [Адаптер LMX: document.lm2:4678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678)

- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4628)

  Считывает начало двоичного объекта, вызывая ошибку, если его длина не соответствует заданному количеству byte.

  **Форма вызова [`mpack_expect_bin_size`](../../docs/core_catalog/bindings/document.lm2#L4628):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_size(input_reader input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

  mpack_error_type, если значение не является двоичным объектом или его размер не соответствует.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1135) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

  Источник: [mpack-expect.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1124) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614) · [mpack-expect.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1135) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cda85440eb3820c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1135 (mpack: mpack_expect_bin_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1135) · [Адаптер LMX: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4283)

  Считывает двоичный объект с точным заданным размером в заданный buffer.

  **Форма вызова [`mpack_expect_bin_size_buf`](../../docs/core_catalog/bindings/document.lm2#L4283):**

  ```lm2
  document\binary\mpack\mpack_expect_bin_size_buf(input_reader input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В целях совместимости принимается, если базовый type является строковым или двоичным (поскольку в MessagePack 1.0 string и двоичные данные были объединены в type "raw", который стал string в 1.1.)

  mpack_error_type , если значение не является двоичным объектом или его размер не совпадает.

  </details>

  **Реализация C:** [mpack-expect.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-580)

  Источник: [mpack-expect.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1149) · [Адаптер LMX: document.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4273) · [mpack-expect.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1159) · [Адаптер LMX: document.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4273)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0d3fce4a8d03949e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1159 (mpack: mpack_expect_bin_size_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1159) · [Адаптер LMX: document.lm2:4273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4273)

- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4170)

  Считывает string в заданный buffer, проверяет, что она не содержит null terminator, и добавляет в конец нулевой признак.

  **Форма вызова [`mpack_expect_cstr`](../../docs/core_catalog/bindings/document.lm2#L4170):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr(input_reader input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывает mpack_error_too_big, если недостаточно места для string и нулевого терминатора.
  Вызывает mpack_error_type, если значение не является string или содержит null terminator.

  </details>

  **Реализация C:** [mpack-expect.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-620)

  Источник: [mpack-expect.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1010) · [Адаптер LMX: document.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4160) · [mpack-expect.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1017) · [Адаптер LMX: document.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4160)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_091135d7919d9047).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1017 (mpack: mpack_expect_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1017) · [Адаптер LMX: document.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4160)

- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4495)

  Считывает string с заданным общим максимальным размером (включая место для нулевого терминатора), выделяет для нее память, проверяет, что в ней нет null terminator, и добавляет в конец нулевой терминатор. Вы принимаете на себя владение возвращенным pointer, если чтение прошло успешно.

  **Форма вызова [`mpack_expect_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4495):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr_alloc(input_reader input_maxsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

  mpack_error_too_big Если string плюс нулевой знак-терминатор превышает заданный максимальный размер.
  mpack_error_type Если значение не является string или содержит null terminator.

  </details>

  **Реализация C:** [mpack-expect.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-661)

  Источник: [mpack-expect.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1033) · [Адаптер LMX: document.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4484) · [mpack-expect.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1045) · [Адаптер LMX: document.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4484)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_41830da222113804).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1045 (mpack: mpack_expect_cstr_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1045) · [Адаптер LMX: document.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4484)

- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3682)

  Считывает string, гарантируя, что она точно соответствует заданной string, завершающейся нулем.

  **Форма вызова [`mpack_expect_cstr_match`](../../docs/core_catalog/bindings/document.lm2#L3682):**

  ```lm2
  document\binary\mpack\mpack_expect_cstr_match(input_reader input_cstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Помните, что в JSON карты не упорядочены. Не используйте это для ключей карты, если на карте нет только одного ключа!

  </details>

  **Реализация в заголовке:** [mpack-expect.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1079) · [Адаптер LMX: document.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3675)

  Источник: [mpack-expect.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1072) · [Адаптер LMX: document.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3675) · [mpack-expect.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1079) · [Адаптер LMX: document.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3675)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0bd03dc4b30e7eec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1079 (mpack: mpack_expect_cstr_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1079) · [Адаптер LMX: document.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3675)

- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4296)

  Считывает начало BLOB-объекта расширения, возвращая его размер в byte и помещая type в `type.`.

  **Форма вызова [`mpack_expect_ext`](../../docs/core_catalog/bindings/document.lm2#L4296):**

  ```lm2
  document\binary\mpack\mpack_expect_ext(input_reader input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_ext`() , который должен быть вызван после того, как все byte будут прочитаны.

  type будет определяемым пользователем type в диапазоне [0,127] или зарезервированным type в диапазоне [-128,-2].

  mpack_error_type ). Возникает, если значение не является большим двоичным объектом расширения. Значение type @p равно нулю, если возникает ошибка.

  Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

  </details>

  **Реализация C:** [mpack-expect.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-588)

  Источник: [mpack-expect.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1176) · [Адаптер LMX: document.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4288) · [mpack-expect.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1200) · [Адаптер LMX: document.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4288)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a8726fbcbe222ffa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1200 (mpack: mpack_expect_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1200) · [Адаптер LMX: document.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4288)

- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4333)

  Считывает BLOB-объект расширения с заданным общим максимальным размером, выделяя для него storage и помещая type в `type.`.

  **Форма вызова [`mpack_expect_ext_alloc`](../../docs/core_catalog/bindings/document.lm2#L4333):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_alloc(input_reader input_type input_maxsize input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

  type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

  Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

  предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

  примечание: для этого требуются `MPACK_EXTENSIONS` и `MPACK_MALLOC`.

  см.: mpack_expect_ext()

  </details>

  **Реализация C:** [mpack-expect.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-743)

  Источник: [mpack-expect.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1296) · [Адаптер LMX: document.lm2:4319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4319) · [mpack-expect.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1318) · [Адаптер LMX: document.lm2:4319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4319)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4361cac24b2e205b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1318 (mpack: mpack_expect_ext_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1318) · [Адаптер LMX: document.lm2:4319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4319)

- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4314)

  Считывает большой двоичный объект расширения в заданный buffer, возвращая его размер в byte и помещая type в `type.`.

  **Форма вызова [`mpack_expect_ext_buf`](../../docs/core_catalog/bindings/document.lm2#L4314):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_buf(input_reader input_type input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

  type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

  Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

  предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  см.: mpack_expect_ext()

  </details>

  **Реализация C:** [mpack-expect.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-599)

  Источник: [mpack-expect.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1270) · [Адаптер LMX: document.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4301) · [mpack-expect.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1292) · [Адаптер LMX: document.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4301)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fc65c45bc0a16276).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1292 (mpack: mpack_expect_ext_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1292) · [Адаптер LMX: document.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4301)

- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4364)

  Считывает начало BLOB-объекта расширения, выдает ошибку, если его длина не превышает заданного количества byte, и помещает type в `type.`.

  **Форма вызова [`mpack_expect_ext_max`](../../docs/core_catalog/bindings/document.lm2#L4364):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_max(input_reader input_type input_maxsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_ext`() , который должен быть вызван после того, как все byte будут прочитаны.

  mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

  type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

  Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

  см.: mpack_expect_ext()

  </details>

  **Реализация в заголовке:** [mpack-expect.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1228) · [Адаптер LMX: document.lm2:4352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4352)

  Источник: [mpack-expect.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1202) · [Адаптер LMX: document.lm2:4352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4352) · [mpack-expect.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1228) · [Адаптер LMX: document.lm2:4352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4352)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_48979184e1fc201f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1228 (mpack: mpack_expect_ext_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1228) · [Адаптер LMX: document.lm2:4352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4352)

- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4348)

  Считывает начало BLOB-объекта расширения, выдает ошибку, если его длина не соответствует заданному количеству byte, и помещает type в `type.`.

  **Форма вызова [`mpack_expect_ext_size`](../../docs/core_catalog/bindings/document.lm2#L4348):**

  ```lm2
  document\binary\mpack\mpack_expect_ext_size(input_reader input_type input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_ext`() , который должен быть вызван после того, как все byte будут прочитаны.

  mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

  type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

  Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

  см.: mpack_expect_ext()

  </details>

  **Реализация в заголовке:** [mpack-expect.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1263) · [Адаптер LMX: document.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4338)

  Источник: [mpack-expect.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1237) · [Адаптер LMX: document.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4338) · [mpack-expect.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1263) · [Адаптер LMX: document.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4338)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_35c52940cbb864c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1263 (mpack: mpack_expect_ext_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1263) · [Адаптер LMX: document.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4338)

<a id="example-capi_d5ae757195ca7bc1"></a>
#### Пример на LMX · `QCBORDecode_GetNthTag`

Прочитаем байты CBOR `D9 03 E8 01` через `QCBORDecode_GetNext`. Последний байт задаёт число 1. Отдельно прочитаем первую метку этого значения.

```lm2
FirstTag:
    @document\binary\qcbor\QCBORDecodeContext: context
    const: @document\binary\qcbor\QCBORItem: item
    return: uint64_t
    run:
        uint32_t: index := 0
        return: document\binary\qcbor\QCBORDecode_GetNthTag(context item index)
```

У метки номер 1000. Программа может использовать его для выбора способа толкования числа.

[`QCBORDecode_GetNthTag`](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d5ae757195ca7bc1) · [Исходные данные](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2#L58) · [Проверка вызова](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2#L73)

**Практические примеры**

- [Записать и прочитать массив CBOR через QCBOR](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#scenario-more_data_qcbor_array)

### Состояние, буферы и завершение

| Аргументы | Назначение и использование |
| --- | --- |
| `pCtx`, `reader`, `ctx`, `pUInBuf`, `pUOutBuf`, `parser`, `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `pItem`, `value` | Места для прочитанного элемента или типизированного результата. QCBOR заполняет их при успешном чтении; состояние ошибки хранится в его контексте. |
| `pEncodedCBOR` | Диапазон байтов/текста, вложенный CBOR или место для мантиссы. Представления диапазонов содержат адрес и длину; отдельный MantissaBuffer предоставляет память для результата. |
| `max_value`, `min_value`, `uTagRequirement`, `count` | Ограничения значения или числа элементов, допустимые численные преобразования и требования к семантическому тегу CBOR. |
| `length` | Место для прочитанных байтов и его ёмкость. Byte/string-операции считают байты; array/map count считает элементы или пары по формату. |

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13947)

  Укажите, находится ли курсор в конце ввода.

  **Результат:** error code, возможно, указывающий на конец ввода.

  Это возвращает то же самое, что и QCBORDecode_GetError(), за исключением того, что @ref QCBOR_ERR_NO_MORE_ITEMS возвращается, если курсор отслеживания находится в конце входных byte CBOR (а не в конце введенного array или карты).

  **Форма вызова [`QCBORDecode_EndCheck`](../../docs/core_catalog/bindings/document.lm2#L13947):**

  ```lm2
  document\binary\qcbor\QCBORDecode_EndCheck(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3218)

  Источник: [qcbor_decode.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3214) · [qcbor_decode.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1113) · [Адаптер LMX: document.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13938)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_68f759436cc20ed5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L13966)

  Получите и сбросьте ошибку декодирования.

  **Результат:** Ошибка декодирования.

  Это возвращает то же, что и QCBORDecode_GetError(), а также сбрасывает состояние ошибки на `QCBOR_SUCCESS`.

  **Форма вызова [`QCBORDecode_GetAndResetError`](../../docs/core_catalog/bindings/document.lm2#L13966):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetAndResetError(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1662) · [Адаптер LMX: document.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13938)

  Источник: [qcbor_decode.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1304) · [Адаптер LMX: document.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13938) · [qcbor_decode.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1314) · [Адаптер LMX: document.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13938)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_437e63fdca1688e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10476)

  Получите закодированные byte, составляющие array.

  **Форма вызова [`QCBORDecode_GetArray`](../../docs/core_catalog/bindings/document.lm2#L10476):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetArray(input_pCtx input_pItem input_pEncodedCBOR)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pItem будет содержать метку и теги array. Он заполняется так же, как если бы для элемента array была вызвана QCBORDecode_GetNext(). В частности, счетчик array будет заполнен для array определенной длины и установлен на `UINT16_MAX` для array неопределенной длины.

  Это работает как с array определенной, так и с неопределенной длиной (если декодирование array неопределенной длины не отключено).

  Возвращаемый pointer указывает на элемент данных, открывающий array. Длина в byte включает его и все элементы данных-member. Если array встречается на другой карте и, следовательно, имеет метку, метка не включается в возвращаемые данные.

  Если array предшествуют теги, эти закодированные теги включаются в возвращаемый кодированный CBOR.

  QCBORDecode_GetArray() поглощает весь array и оставляет курсор обхода на элементе после array.
  QCBORDecode_GetArrayFromMapN() и QCBORDecode_GetArrayFromMapSZ() не влияют на курсор перемещения.

  Это проходит по всему array и каждому подчиненному array или карте в нем. Это необходимо для определения длины array.

  Это не удастся, если какой-либо элемент array имеет неправильный формат.

  При этом используется несколько сотен byte stack, больше, чем у большинства method.

  См. также QCBORDecode_EnterArray().

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2291) · [Адаптер LMX: document.lm2:10465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10465)

  Источник: [qcbor_spiffy_decode.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-736) · [Адаптер LMX: document.lm2:10465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10465) · [qcbor_spiffy_decode.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:10465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10465)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9fd894c50f7b67a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:779 (qcbor: QCBORDecode_GetArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:10465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10465)

- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L10907)

  Декодируйте следующий элемент как текст в кодировке base64.

  **Форма вызова [`QCBORDecode_GetB64`](../../docs/core_catalog/bindings/document.lm2#L10907):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64(input_pCtx input_uTagRequirement input_pB64Text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_BASE64.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2817) · [Адаптер LMX: document.lm2:10894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10894)

  Источник: [qcbor_spiffy_decode.h:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1751) · [Адаптер LMX: document.lm2:10894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10894) · [qcbor_spiffy_decode.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1772) · [Адаптер LMX: document.lm2:10894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10894)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_48275e1d7760fb04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1772 (qcbor: QCBORDecode_GetB64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1772) · [Адаптер LMX: document.lm2:10894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10894)

- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L10919)

  Декодируйте следующий элемент как текст в кодировке base64URL.

  **Форма вызова [`QCBORDecode_GetB64URL`](../../docs/core_catalog/bindings/document.lm2#L10919):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetB64URL(input_pCtx input_uTagRequirement input_pB64Text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_BASE64URL.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2864) · [Адаптер LMX: document.lm2:10894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10894)

  Источник: [qcbor_spiffy_decode.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1788) · [Адаптер LMX: document.lm2:10894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10894) · [qcbor_spiffy_decode.h:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1809) · [Адаптер LMX: document.lm2:10894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10894)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8ec51c10b8f23db6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1809 (qcbor: QCBORDecode_GetB64URL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1809) · [Адаптер LMX: document.lm2:10894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10894)

- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L13981)

  Получите ошибку декодирования.

  **Результат:** Ошибка декодирования.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  Возвращает отслеживаемый код внутренней ошибки. Все function декодирования устанавливают внутреннюю ошибку, кроме QCBORDecode_GetNext() и QCBORDecode_PeekNext().

  Для многих протоколов необходимо только проверить код возврата из QCBORDecode_Finish() в конце всего декодирования.  Нет необходимости звонить по этому поводу.

  Для некоторых протоколов последовательность декодирования зависит от type, значений или меток элементов данных. Если это так, его необходимо вызвать перед использованием декодированных значений, чтобы знать, что декодирование прошло успешно и type, значение и метка действительны.

  Некоторые ошибки, такие как переполнение integer преобразования, format string даты, могут не влиять на поток протокола. Декодер протокола, возможно, захочет продолжить работу, даже если они возникнут. В этом случае QCBORDecode_GetAndResetError() может быть вызван после получения этих элементов данных.

  **Форма вызова [`QCBORDecode_GetError`](../../docs/core_catalog/bindings/document.lm2#L13981):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetError(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1656) · [Адаптер LMX: document.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13938)

  Источник: [qcbor_decode.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1273) · [Адаптер LMX: document.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13938) · [qcbor_decode.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1301) · [Адаптер LMX: document.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13938)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d98dfc818f786412).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10485)

  Получите byte, составляющие карту.

  **Форма вызова [`QCBORDecode_GetMap`](../../docs/core_catalog/bindings/document.lm2#L10485):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetMap(input_pCtx input_pItem input_pEncodedCBOR)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pItem будет содержать метку и теги array. Он заполняется так же, как если бы к элементу карты был вызван QCBORDecode_GetNext(). В частности, счетчик карт будет заполнен для карт определенной длины и установлен на `UINT16_MAX` для карт неопределенной длины.

  Это работает как с картами определенной, так и с неопределенной длиной (если декодирование карты неопределенной длины не отключено).

  Возвращаемый pointer указывает на элемент данных, который открывает карту. Длина в byte включает его и все элементы данных-member. Если карта встречается на другой карте и, следовательно, имеет метку, метка не включается в возвращаемые данные.

  Если карте предшествуют теги, эти закодированные теги включаются в возвращаемый закодированный CBOR.

  QCBORDecode_GetMap() поглощает весь array и оставляет курсор обхода на элементе после карты.
  QCBORDecode_GetMapFromMapN() и QCBORDecode_GetMapFromMapSZ() не влияют на курсор перемещения.

  Это проходит по всей карте и каждому подчиненному array или карте в ней. Это необходимо для определения длины карты. Курсор обхода остается на первом элементе после карты.

  Это не удастся, если какой-либо элемент на карте сформирован неправильно.

  При этом используется несколько сотен byte stack, больше, чем у большинства method.

  См. также QCBORDecode_EnterMap().

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2338) · [Адаптер LMX: document.lm2:10465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10465)

  Источник: [qcbor_spiffy_decode.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-881) · [Адаптер LMX: document.lm2:10465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10465) · [qcbor_spiffy_decode.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-925) · [Адаптер LMX: document.lm2:10465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10465)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3033a66d80253bbf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:925 (qcbor: QCBORDecode_GetMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-925) · [Адаптер LMX: document.lm2:10465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10465)

- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L10993)

  Декодируйте следующий элемент как регулярное выражение.

  **Форма вызова [`QCBORDecode_GetRegex`](../../docs/core_catalog/bindings/document.lm2#L10993):**

  ```lm2
  document\binary\qcbor\QCBORDecode_GetRegex(input_pCtx input_uTagRequirement input_pRegex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_TYPE_REGEX.

  </details>

  **Реализация в заголовке:** [qcbor_spiffy_decode.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2912) · [Адаптер LMX: document.lm2:10981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10981)

  Источник: [qcbor_spiffy_decode.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1825) · [Адаптер LMX: document.lm2:10981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10981) · [qcbor_spiffy_decode.h:1844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1844) · [Адаптер LMX: document.lm2:10981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10981)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_9032818cd0eabe55).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:1844 (qcbor: QCBORDecode_GetRegex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1844) · [Адаптер LMX: document.lm2:10981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10981)

- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L9187)

  Инициализируйте context декодера CBOR.

  **Форма вызова [`QCBORDecode_Init`](../../docs/core_catalog/bindings/document.lm2#L9187):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Init(input_pCtx input_EncodedCBOR input_nMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовочный файл.

  </details>

  **Реализация C:** [qcbor_decode.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-656)

  Источник: [qcbor_decode.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-652) · [qcbor_decode.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-666) · [Адаптер LMX: document.lm2:9166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9166)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_65483e9b2ce7864a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L8588)

  Указывает ли ошибка на неправильно сформированный CBOR.

  **Результат:** `true`, если error code указывает на неправильный формат CBOR.

  **Форма вызова [`QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/bindings/document.lm2#L8588):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsNotWellFormedError(input_uErr)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1670) · [Адаптер LMX: document.lm2:8581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8581)

  Источник: [qcbor_decode.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1317) · [Адаптер LMX: document.lm2:8581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8581) · [qcbor_decode.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1324) · [Адаптер LMX: document.lm2:8581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8581)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_f90a71f4dabd3f9b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L8601)

  Устранима ли ошибка декодирования.

  **Результат:** `true`, если error code указывает на неустранимую ошибку.

  Если ошибка неустранима, дальнейшее декодирование ввода невозможно.  CBOR — это компактный format, практически не имеющий избыточности, поэтому такие ошибки, как неправильная длина или количество array, невозможно исправить. Неустранимые ошибки также возникают при обнаружении ограничений реализации, таких как ограничение на вложенность array и карт.
  Когда встроенное декодирование тега, такого как дата эпохи, обнаруживает ошибку, например элемент данных неожиданного type, это также является неисправимой ошибкой, поскольку внутреннее декодирование не пытается декодировать все в теге.

  Неустранимые ошибки – это совокупность ошибок в

  **Форма вызова [`QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/bindings/document.lm2#L8601):**

  ```lm2
  document\binary\qcbor\QCBORDecode_IsUnrecoverableError(input_uErr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBORError.

  </details>

  **Реализация в заголовке:** [qcbor_decode.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1681) · [Адаптер LMX: document.lm2:8581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8581)

  Источник: [qcbor_decode.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1327) · [Адаптер LMX: document.lm2:8581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8581) · [qcbor_decode.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1347) · [Адаптер LMX: document.lm2:8581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8581)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_7a39bb14e002db6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10889)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10889):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_GetArrayOrMap(input_pCtx input_uType input_pItem input_pEncodedCBOR)
  ```

  **Реализация C:** [qcbor_decode.c:3637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3637)

  Источник: [qcbor_spiffy_decode.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2274) · [Адаптер LMX: document.lm2:10878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10878) · [qcbor_spiffy_decode.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2276) · [Адаптер LMX: document.lm2:10878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10878)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_56d2907f64f7d6f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2276 (qcbor: QCBORDecode_Private_GetArrayOrMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2276) · [Адаптер LMX: document.lm2:10878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10878)

- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10435)

  Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

  **Форма вызова [`QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/bindings/document.lm2#L10435):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Private_SearchAndGetArrayOrMap(input_pCtx input_pTarget input_pItem input_pEncodedCBOR)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получастный. Получите pointer, длину и количество элементов array или карты.

  </details>

  **Реализация C:** [qcbor_decode.c:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3736)

  Источник: [qcbor_decode.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3725) · [qcbor_spiffy_decode.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2282) · [Адаптер LMX: document.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10423)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_8203417f995bc9ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:2284 (qcbor: QCBORDecode_Private_SearchAndGetArrayOrMap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2284) · [Адаптер LMX: document.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10423)

- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L13993)

  Получите некодированный input buffer.

  **Результат:** Входные данные, переданные в функцию QCBORDecode_Init().

  Простой удобный method, если будет полезно вернуть исходный ввод.

  **Форма вызова [`QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L13993):**

  ```lm2
  document\binary\qcbor\QCBORDecode_RetrieveUndecodedInput(input_pCtx)
  ```

  **Реализация в заголовке:** [qcbor_decode.h:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1650) · [Адаптер LMX: document.lm2:13985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13985)

  Источник: [qcbor_decode.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1260) · [Адаптер LMX: document.lm2:13985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13985) · [qcbor_decode.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1270) · [Адаптер LMX: document.lm2:13985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13985)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_76ff5b7be265bff9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L14062)

  Сбросьте курсор обхода в начало карты, array, байтовой string, завернутой в CBOR, или в начало ввода.

  **Форма вызова [`QCBORDecode_Rewind`](../../docs/core_catalog/bindings/document.lm2#L14062):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Rewind(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3263)

  Источник: [qcbor_decode.c:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3259) · [qcbor_spiffy_decode.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-942) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ccbcbd1666b2789f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: qcbor_spiffy_decode.h:959 (qcbor: QCBORDecode_Rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-959) · [Адаптер LMX: document.lm2:14011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14011)

- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L9123)

  Вручную установите условие ошибки или установите определяемую пользователем ошибку.

  **Форма вызова [`QCBORDecode_SetError`](../../docs/core_catalog/bindings/document.lm2#L9123):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetError(input_pCtx input_uError)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_LAST_USER_DEFINED, но OK также устанавливает error code, определенные QCBOR.

  </details>

  **Реализация в заголовке:** [qcbor_decode.h:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1693) · [Адаптер LMX: document.lm2:9111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9111)

  Источник: [qcbor_decode.h:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1350) · [Адаптер LMX: document.lm2:9111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9111) · [qcbor_decode.h:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1371) · [Адаптер LMX: document.lm2:9111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9111)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d11ccf369440d35e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L9219)

  Настройте allocator string MemPool для string неопределенной длины.

  **Результат:** Ошибка, если MemPool был больше `UINT32_MAX` или меньше `QCBOR_DECODE_MIN_MEM_POOL_SIZE`.

  string неопределенной длины (текст и byte) не могут быть декодированы, если не настроен allocator string. MemPool — это простой встроенный allocator string, который выделяет byte из переданного ему пула memory путем вызова этой function.  Пул memory — это просто pointer и длина некоторого блока memory, который будет использоваться для выделения string. Он может поступать из stack, heap или чего-то еще.

  Пул memory должен иметь размер `QCBOR_DECODE_MIN_MEM_POOL_SIZE` плюс место для всех выделенных string.  Накладные расходы на каждую выделенную string отсутствуют. Консервативный способ изменить размер этого buffer — сделать его таким же, как декодируемый CBOR плюс @ref QCBOR_DECODE_MIN_MEM_POOL_SIZE.

  Этот пул memory используется для всех string неопределенной длины, которые являются текстовыми string или string byte, включая string, используемые в качестве меток.

  pointer на string в `QCBORItem` будут указывать на установленный здесь пул memory. Их не нужно освобождать индивидуально. Просто выбросьте buffer, когда он больше не нужен.

  Если установлен `bAllStrings`, то размер будет состоять из служебных данных плюс пространство для хранения **всех** string определенной и неопределенной длины, значения или метки. Преимущество этого заключается в том, что после завершения декодирования исходная memory, содержащая закодированный CBOR, не обязательно должна оставаться действительной.

  Этот простой allocator не связан жестко с декодером QCBOR.
  Предполагая, что выполняется удаление неиспользуемых символов, этот простой allocator не будет подключен, пока не будет вызван QCBORDecode_SetMemPool().

  См. также QCBORDecode_SetUpAllocator(), чтобы настроить собственный allocator, если этого недостаточно.

  **Форма вызова [`QCBORDecode_SetMemPool`](../../docs/core_catalog/bindings/document.lm2#L9219):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetMemPool(input_pCtx input_MemPool input_bAllStrings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3105)

  Источник: [qcbor_decode.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3101) · [qcbor_decode.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-707) · [Адаптер LMX: document.lm2:9192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9192)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d264ed79f438c7c1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L9146)

  Устанавливает собственный allocator string для string неопределенной длины.

  **Форма вызова [`QCBORDecode_SetUpAllocator`](../../docs/core_catalog/bindings/document.lm2#L9146):**

  ```lm2
  document\binary\qcbor\QCBORDecode_SetUpAllocator(input_pCtx input_pfAllocateFunction input_pAllocateContext input_bAllStrings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBORDecode_MakeMallocStringAllocator(). Он вернет function и pointer, которые можно указать здесь как `pAllocatorFunction` и `pAllocatorContext.`. Он использует стандарт `malloc`(), поэтому `free`() необходимо вызывать для всех string, отмеченных `uDataAlloc` @c == `1` или uLabelAlloc @c == `1` в `QCBORItem`. Обратите внимание, что это находится в отдельном репозитории GitHub.

  Открытая function, см. заголовочный файл.

  </details>

  **Реализация C:** [qcbor_decode.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-680)

  Источник: [qcbor_decode.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-676) · [qcbor_decode.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-759) · [Адаптер LMX: document.lm2:9128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9128)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_825025ca7b5c0f11).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14007)

  Получите текущее offset курсора перемещения во входных данных CBOR.

  **Результат:** offset курсора перемещения или `UINT32_MAX.`

  Возвращаемая позиция всегда является началом следующего элемента, который будет декодирован с помощью QCBORDecode_VGetNext(). Возвращенный курсор может находиться в конце ввода, и в этом случае следующий вызов QCBORDecode_VGetNext() приведет к @ref QCBOR_ERR_NO_MORE_ITEMS. См. также QCBORDecode_AtEnd().

  Если декодер находится в состоянии ошибки предыдущего декодирования,

  **Форма вызова [`QCBORDecode_Tell`](../../docs/core_catalog/bindings/document.lm2#L14007):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Tell(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UINT32_MAX возвращается.

  При декодировании элементов карты возвращаемая позиция всегда соответствует метке, а не значению.

  Для array и карт неопределенной длины byte разрыва используется, когда потребляется последний элемент в array или карте, поэтому курсор находится на следующем элементе, который должен быть декодирован, как ожидалось.

  Существуют специальные правила для курсора обхода при выборе элементов карты по метке. См. описание `SpiffyDecode`.

  Если обход ограничен, поскольку был введен array или карта (например, QCBORDecode_EnterMap()) и все элементы в array или карте были использованы, возвращаемая позиция будет относиться к элементу вне array или карты. Прежде чем QCBORDecode_VGetNext() декодирует array или карту, необходимо выйти из него.

  Во многих случаях возвращаемая позиция будет находиться в середине array или карты. Невозможно будет начать декодирование в этом месте другим instance декодера и перейти к концу. Это недействительно CBOR. Если входные данные представляют собой последовательность CBOR и позиция не находится в модуле array или карты, то можно декодировать до конца.

  Соответствующего method поиска не существует, поскольку восстановить состояние внутреннего декодера, отслеживающего вложение, слишком сложно.

  </details>

  **Реализация в заголовке:** [qcbor_decode.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1639) · [Адаптер LMX: document.lm2:13997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13997)

  Источник: [qcbor_decode.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1067) · [Адаптер LMX: document.lm2:13997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13997) · [qcbor_decode.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1110) · [Адаптер LMX: document.lm2:13997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13997)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_41e3bf8a693424ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14311)

  Получает длину input buffer.

  **Результат:** Длина input buffer.

  Возвращает длину input buffer, установленную с помощью UsefulInputBuf_Init() или UsefulInputBuf_SetBufferLength().

  **Форма вызова [`UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/bindings/document.lm2#L14311):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetBufferLength(input_pUInBuf)
  ```

  <a id="worked-capi_1c6121a2b0dd5203"></a>
  **Пример на LMX · `UsefulInputBuf_GetBufferLength`**

  Сравним результат `UsefulInputBuf_GetBufferLength` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\binary\qcbor\UsefulInputBuf_GetBufferLength(pUInBuf)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [UsefulBuf.h:2303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2303) · [Адаптер LMX: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14296)

  Источник: [UsefulBuf.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1729) · [Адаптер LMX: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14296) · [UsefulBuf.h:1739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1739) · [Адаптер LMX: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14296)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_1c6121a2b0dd5203).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1739 (qcbor: UsefulInputBuf_GetBufferLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1739) · [Адаптер LMX: document.lm2:14296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14296)

- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14292)

  Получите статус ошибки.

  **Результат:** 0, если не в состоянии ошибки, 1, если в состоянии ошибки.

  Возвращает, находится ли `UsefulInputBuf` в состоянии ошибки или нет.

  Состояние ошибки вводится по одной из следующих причин:
  - Попытка получить данные за пределами buffer.
  - Попытка перейти к позиции за концом buffer.
  - Попытка получить данные из неинициализированного или поврежденного instance `UsefulInputBuf`.

  Попав в состояние ошибки, его можно очистить только вызовом UsefulInputBuf_Init().

  Во многих случаях использования это можно вызвать только один раз после выполнения всех вызовов `UsefulInputBuf_GetXxxx`().  Это возможно, если перед проверкой состояния ошибки не требуется ссылка на возвращаемые данные.

  В некоторых случаях UsefulInputBuf_GetUsefulBuf() или UsefulInputBuf_GetBytes() могут заменить это, поскольку они возвращают

  **Форма вызова [`UsefulInputBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14292):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetError(input_pUInBuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если было введено состояние ошибки. (Остальные не могут оставаться в стороне, поскольку не возвращают явно выраженное значение ошибки.)

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2544) · [Адаптер LMX: document.lm2:14278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14278)

  Источник: [UsefulBuf.h:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1697) · [Адаптер LMX: document.lm2:14278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14278) · [UsefulBuf.h:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1726) · [Адаптер LMX: document.lm2:14278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14278)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_2d0dbd661db758ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1726 (qcbor: UsefulInputBuf_GetError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1726) · [Адаптер LMX: document.lm2:14278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14278)

- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13523)

  Получите `UsefulBuf` из input buffer.

  **Результат:** `UsefulBufC` с указанием PTR и длины потребляемых byte.

  При этом используются byte `uNum` из input buffer и возвращается pointer и длина для них в виде `UsefulBufC`. Возвращаемая длина всегда будет равна `uNum.`. Курсор положения перемещается вперед на

  **Форма вызова [`UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/bindings/document.lm2#L13523):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_GetUsefulBuf(input_pUInBuf input_uNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  uNum byte.

  Если во input buffer нет byte `uNum`, будет возвращен @ref NULLUsefulBufC и будет введено состояние ошибки.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2363) · [Адаптер LMX: document.lm2:13512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13512)

  Источник: [UsefulBuf.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1579) · [Адаптер LMX: document.lm2:13512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13512) · [UsefulBuf.h:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1595) · [Адаптер LMX: document.lm2:13512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13512)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_6e946bb768439007).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1595 (qcbor: UsefulInputBuf_GetUsefulBuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1595) · [Адаптер LMX: document.lm2:13512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13512)

- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14250)

  Получите некодированный input buffer.

  **Результат:** Входные данные, переданные в функцию UsefulInputBuf_Init().

  Простой удобный method, если будет полезно вернуть исходный ввод.

  **Форма вызова [`UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/bindings/document.lm2#L14250):**

  ```lm2
  document\binary\qcbor\UsefulInputBuf_RetrieveUndecodedInput(input_pUInBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2555) · [Адаптер LMX: document.lm2:14242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14242)

  Источник: [UsefulBuf.h:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1767) · [Адаптер LMX: document.lm2:14242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14242) · [UsefulBuf.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1776) · [Адаптер LMX: document.lm2:14242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14242)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_eaf8b62e34182793).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1776 (qcbor: UsefulInputBuf_RetrieveUndecodedInput)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1776) · [Адаптер LMX: document.lm2:14242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14242)

- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14450)

  Возвращает позицию конца данных в `UsefulOutBuf`.

  **Результат:** положение конца данных.

  На только что инициализированном `UsefulOutBuf` без добавления данных это вернет 0. После добавления byte 10 он вернет 10 и так далее.

  Как правило, в большинстве случаев использования @ref UsefulOutBuf нет необходимости вызывать этот метод.

  **Форма вызова [`UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/bindings/document.lm2#L14450):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetEndPosition(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1985) · [Адаптер LMX: document.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14441)

  Источник: [UsefulBuf.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-925) · [Адаптер LMX: document.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14441) · [UsefulBuf.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-939) · [Адаптер LMX: document.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14441)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3013db0c49bfb591).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:939 (qcbor: UsefulOutBuf_GetEndPosition)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-939) · [Адаптер LMX: document.lm2:14441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14441)

- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14429)

  Возвращает текущий статус ошибки.

  **Результат:** 0, если все ошибки OK, 1 on.

  Это возвращает статус ошибки с момента вызова UsefulOutBuf_Reset() или UsefulOutBuf_Init().  Как только `UsefulOutBuf` перейдет в состояние ошибки, оно останется до тех пор, пока не будет вызвана одна из этих function.

  Возможные состояния ошибки:
  - byte, которые нужно вставить, не поместятся
  - точка вставки находится за пределами buffer или прошлые допустимые данные
  - текущая позиция находится за пределами buffer (вероятно, повреждена или не инициализирована)
  - обнаружить повреждение/неинициализацию по неверному магическому номеру

  **Форма вызова [`UsefulOutBuf_GetError`](../../docs/core_catalog/bindings/document.lm2#L14429):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetError(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2242) · [Адаптер LMX: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14411)

  Источник: [UsefulBuf.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1251) · [Адаптер LMX: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14411) · [UsefulBuf.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1269) · [Адаптер LMX: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14411)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_3e8da9021385465d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1269 (qcbor: UsefulOutBuf_GetError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1269) · [Адаптер LMX: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14411)

- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14388)

  Возвращает pointer и длину output buffer, который еще не используется.

  **Результат:** pointer и длина output buffer не используются.

  Это escape-последовательность, позволяющая вызывающей стороне писать непосредственно в output buffer без каких-либо проверок. Это не меняет output buffer или состояние. Он просто возвращает pointer и длину оставшихся byte.

  Это полезно, чтобы избежать добавления всех byte в непрерывный buffer. Его использование позволяет сэкономить memory. Хорошим примером является реализация шифрования COSE, где выходные данные симметричного шифра могут поступать непосредственно в output buffer, а не в промежуточный buffer.

  См. UsefulOutBuf_Advance(), который используется, чтобы сообщить UsefulOutBuf, сколько было записано.

  Внимание: это обходит безопасность buffer, обеспечиваемую UsefulOutBuf!

  **Форма вызова [`UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/bindings/document.lm2#L14388):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_GetOutPlace(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2266) · [Адаптер LMX: document.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14375)

  Источник: [UsefulBuf.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1314) · [Адаптер LMX: document.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14375) · [UsefulBuf.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1340) · [Адаптер LMX: document.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14375)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_10d674f84e16eeaa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1340 (qcbor: UsefulOutBuf_GetOutPlace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1340) · [Адаптер LMX: document.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14375)

- [`document\binary\base64_decode`](../../docs/core_catalog/bindings/document.lm2#L583)

  Декодировать string в обычный текст

  **Результат:** длина простой текстовой string

  **Форма вызова [`apr_base64_decode`](../../docs/core_catalog/bindings/document.lm2#L583):**

  ```lm2
  document\binary\apr_util\base64_decode(input_plain_dst input_coded_src)
  ```

  **Реализация C:** [apr_base64.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-145)

  Источник: [apr_base64.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-574) · [apr_base64.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a9549b41b334e9a4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L557)

  Определите максимальную длину buffer, необходимую для декодирования простой текстовой string с учетом закодированной string.

  **Результат:** максимальная требуемая длина buffer для простой текстовой string

  **Форма вызова [`apr_base64_decode_len`](../../docs/core_catalog/bindings/document.lm2#L557):**

  ```lm2
  document\binary\apr_util\base64_decode_len(input_coded_src)
  ```

  **Реализация C:** [apr_base64.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=ru#line-132)

  Источник: [apr_base64.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-550) · [apr_base64.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-550)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_00006c3595fd9839).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L16181)

  **Форма вызова [`cbor_parser_init_reader`](../../docs/core_catalog/bindings/document.lm2#L16181):**

  ```lm2
  document\binary\tinycbor\cbor_parser_init_reader(input_ops input_parser input_it input_token)
  ```

  **Реализация C:** [cborparser.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-348)

  Источник: [cbor.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:16168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16168)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f644a2459f438ebc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:356 (tinycbor: cbor_parser_init_reader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:16168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16168)

- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L16089)

  **Форма вызова [`cbor_value_get_array_length`](../../docs/core_catalog/bindings/document.lm2#L16089):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_array_length(input_value input_length)
  ```

  **Реализация в заголовке:** [cbor.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

  Источник: [cbor.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f3637be11f866796).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:570 (tinycbor: cbor_value_get_array_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L16095)

  **Форма вызова [`cbor_value_get_map_length`](../../docs/core_catalog/bindings/document.lm2#L16095):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_map_length(input_value input_length)
  ```

  **Реализация в заголовке:** [cbor.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

  Источник: [cbor.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_8136ee58bd80c5ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:583 (tinycbor: cbor_value_get_map_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L16299)

  **Форма вызова [`cbor_value_get_type`](../../docs/core_catalog/bindings/document.lm2#L16299):**

  ```lm2
  document\binary\tinycbor\cbor_value_get_type(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:16294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16294)

  Источник: [cbor.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:16294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16294)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_e5c03f8959c5fb01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:381 (tinycbor: cbor_value_get_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:16294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16294)

- [`document\binary\cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1461)

  Считывает integer со знаком, которое помещается в число char со знаком.

  **Форма вызова [`cmp_read_char`](../../docs/core_catalog/bindings/document.lm2#L1461):**

  ```lm2
  document\binary\cmp\cmp_read_char(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1862)

  Источник: [cmp.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451) · [cmp.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_10dc3be6cc15a17a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:247 (cmp: cmp_read_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

- [`document\binary\cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1433)

  Считывает integer со знаком, которое помещается внутри длинного числа со знаком.

  **Форма вызова [`cmp_read_long`](../../docs/core_catalog/bindings/document.lm2#L1433):**

  ```lm2
  document\binary\cmp\cmp_read_long(input_ctx input_d)
  ```

  **Реализация C:** [cmp.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1958)

  Источник: [cmp.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:1414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414) · [cmp.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:1414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_66826444ede93677).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:256 (cmp: cmp_read_long)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:1414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1414)

- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1469)

  **Форма вызова [`cmp_read_nfix`](../../docs/core_catalog/bindings/document.lm2#L1469):**

  ```lm2
  document\binary\cmp\cmp_read_nfix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1770)

  Источник: [cmp.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_8f813f73ae5de48f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:468 (cmp: cmp_read_nfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

- [`document\binary\cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1235)

  Считывает object из бэкэнда

  **Форма вызова [`cmp_read_object`](../../docs/core_catalog/bindings/document.lm2#L1235):**

  ```lm2
  document\binary\cmp\cmp_read_object(input_ctx input_obj)
  ```

  **Реализация C:** [cmp.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2701)

  Источник: [cmp.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-323) · [Адаптер LMX: document.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226) · [cmp.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a9b0ed096c10b257).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:324 (cmp: cmp_read_object)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)

- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1853)

  **Форма вызова [`cmp_read_pfix`](../../docs/core_catalog/bindings/document.lm2#L1853):**

  ```lm2
  document\binary\cmp\cmp_read_pfix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1755)

  Источник: [cmp.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_cec189b9f883e14b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:467 (cmp: cmp_read_pfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1485)

  **Форма вызова [`cmp_read_sfix`](../../docs/core_catalog/bindings/document.lm2#L1485):**

  ```lm2
  document\binary\cmp\cmp_read_sfix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1785)

  Источник: [cmp.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_9f5da3766fb9eceb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:470 (cmp: cmp_read_sfix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1451)

- [`document\binary\cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1386)

  Считывает integer со знаком, которое помещается внутри короткого числа со знаком.

  **Форма вызова [`cmp_read_short`](../../docs/core_catalog/bindings/document.lm2#L1386):**

  ```lm2
  document\binary\cmp\cmp_read_short(input_ctx input_s)
  ```

  **Реализация C:** [cmp.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-1888)

  Источник: [cmp.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:1368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1368) · [cmp.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:1368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1368)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d523b9e2044b9340).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:250 (cmp: cmp_read_short)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-250) · [Адаптер LMX: document.lm2:1368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1368)

- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1870)

  Считывает unsigned integer, которое помещается в unsigned char.

  **Форма вызова [`cmp_read_uchar`](../../docs/core_catalog/bindings/document.lm2#L1870):**

  ```lm2
  document\binary\cmp\cmp_read_uchar(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2070)

  Источник: [cmp.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844) · [cmp.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_92e1efb8f0fc47e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:262 (cmp: cmp_read_uchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1878)

  **Форма вызова [`cmp_read_ufix`](../../docs/core_catalog/bindings/document.lm2#L1878):**

  ```lm2
  document\binary\cmp\cmp_read_ufix(input_ctx input_c)
  ```

  **Реализация C:** [cmp.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2006)

  Источник: [cmp.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-476) · [Адаптер LMX: document.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_c857101430b93cef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:476 (cmp: cmp_read_ufix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-476) · [Адаптер LMX: document.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1844)

- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1825)

  Считывает unsigned integer, которое помещается внутри unsigned длинного числа.

  **Форма вызова [`cmp_read_ulong`](../../docs/core_catalog/bindings/document.lm2#L1825):**

  ```lm2
  document\binary\cmp\cmp_read_ulong(input_ctx input_u)
  ```

  **Реализация C:** [cmp.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2175)

  Источник: [cmp.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806) · [cmp.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ce937626b4f2408a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:271 (cmp: cmp_read_ulong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:1806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1806)

- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1728)

  Считывает unsigned integer, которое помещается внутри unsigned короткого числа.

  **Форма вызова [`cmp_read_ushort`](../../docs/core_catalog/bindings/document.lm2#L1728):**

  ```lm2
  document\binary\cmp\cmp_read_ushort(input_ctx input_s)
  ```

  **Реализация C:** [cmp.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2096)

  Источник: [cmp.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1710) · [cmp.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1710)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3565f87b8344c943).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:265 (cmp: cmp_read_ushort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1710)

- [`document\binary\mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6685)

  Считывает и отбрасывает следующий object. Это также прочитает и отбросит все содержащиеся данные, если это составной type.

  **Форма вызова [`mpack_discard`](../../docs/core_catalog/bindings/document.lm2#L6685):**

  ```lm2
  document\binary\mpack\mpack_discard(input_reader)
  ```

  **Реализация C:** [mpack-reader.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-991)

  Источник: [mpack-reader.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-813) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-817) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_46747a9af8028c51).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6691)

  Завершает чтение array.

  **Форма вызова [`mpack_done_array`](../../docs/core_catalog/bindings/document.lm2#L6691):**

  ```lm2
  document\binary\mpack\mpack_done_array(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет отслеживать чтения, чтобы гарантировать, что будет прочитано правильное количество элементов.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  Источник: [mpack-reader.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-756) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b5547c56cca24bd5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6709)

  mpack_done_map(mpack_reader_t* читатель)

  **Форма вызова [`mpack_done_map`](../../docs/core_catalog/bindings/document.lm2#L6709):**

  ```lm2
  document\binary\mpack\mpack_done_map(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заканчивает чтение карты.

  Это будет отслеживать чтения, чтобы гарантировать, что будет прочитано правильное количество элементов.

  </details>

  **Реализация в заголовке:** [mpack-reader.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  Источник: [mpack-reader.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-765) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_aa81a29cab74ad25).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4074)

  Завершает чтение данного type.

  **Форма вызова [`mpack_done_type`](../../docs/core_catalog/bindings/document.lm2#L4074):**

  ```lm2
  document\binary\mpack\mpack_done_type(input_reader input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет отслеживать операции чтения, чтобы гарантировать, что будет прочитано правильное количество элементов или byte.

  </details>

  **Реализация C:** [mpack-reader.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1082)

  **Реализация в заголовке:** [mpack-reader.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-750) · [Адаптер LMX: document.lm2:4067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4067)

  Источник: [mpack-reader.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-742) · [Адаптер LMX: document.lm2:4067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4067) · [mpack-reader.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-748) · [Адаптер LMX: document.lm2:4067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4067)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_90826e0023519bcc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L3734)

  Ожидает string, соответствующую одной из string в данном array, и возвращает index array.

  **Результат:** index совпавшей string или `count` в случае ошибки.

  **Пример из документации:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum(reader, fruits, COUNT);
  ```

  **Форма вызова [`mpack_expect_enum`](../../docs/core_catalog/bindings/document.lm2#L3734):**

  ```lm2
  document\binary\mpack\mpack_expect_enum(input_reader input_strings input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если значение не соответствует ни одной из заданных string, помечается mpack_error_type. Используйте mpack_expect_enum_optional(), если вы хотите разрешить другие значения, кроме заданных string.

  Если возникает какая-либо ошибка или считыватель находится в состоянии ошибки, возвращается `count`.

  Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

  Дополнительные примеры см. в `docs`/expect.md.

  Максимальная длина string равна размеру buffer (string читаются на месте).

  </details>

  **Реализация C:** [mpack-expect.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-771)

  Источник: [mpack-expect.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1349) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723) · [mpack-expect.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1381) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a7aff0bee924c185).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1381 (mpack: mpack_expect_enum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1381) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)

- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3744)

  Ожидает string, соответствующую одной из string в данном array, возвращая index array или `count`, если ни одна string не соответствует.

  **Результат:** index совпавшей string или `count`, если он не совпадает или возникла ошибка.

  **Пример из документации:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_expect_enum_optional(reader, fruits, COUNT);
  ```

  **Форма вызова [`mpack_expect_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3744):**

  ```lm2
  document\binary\mpack\mpack_expect_enum_optional(input_reader input_strings input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если значение не является string или не соответствует ни одной из заданных string, возвращается `count` и ошибка не помечается.

  Если возникает какая-либо ошибка или считыватель находится в состоянии ошибки, возвращается `count`.

  Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

  Дополнительные примеры см. в `docs`/expect.md.

  Максимальная длина string равна размеру buffer (string читаются на месте).

  </details>

  **Реализация C:** [mpack-expect.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-794)

  Источник: [mpack-expect.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1383) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723) · [mpack-expect.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1416) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d666452d7ad60b87).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1416 (mpack: mpack_expect_enum_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1416) · [Адаптер LMX: document.lm2:3723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)

- [`document\binary\mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6721)

  Считывает boolean значение, повышая `mpack_error_type`, если его значение не `false.`.

  **Форма вызова [`mpack_expect_false`](../../docs/core_catalog/bindings/document.lm2#L6721):**

  ```lm2
  document\binary\mpack\mpack_expect_false(input_reader)
  ```

  **Реализация C:** [mpack-expect.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-339)

  Источник: [mpack-expect.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-592) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-expect.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-595) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1463c23e7fbfb69b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:595 (mpack: mpack_expect_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-595) · [Адаптер LMX: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L6480)

  Считывает 16-битное integer со знаком.

  **Форма вызова [`mpack_expect_i16`](../../docs/core_catalog/bindings/document.lm2#L6480):**

  ```lm2
  document\binary\mpack\mpack_expect_i16(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-140)

  Источник: [mpack-expect.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:6474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6474) · [mpack-expect.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:6474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6474)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a3a6feee3452cf2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:127 (mpack: mpack_expect_i16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:6474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6474)

- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3844)

  Считывает 16-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

  **Форма вызова [`mpack_expect_i16_max`](../../docs/core_catalog/bindings/document.lm2#L3844):**

  ```lm2
  document\binary\mpack\mpack_expect_i16_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3836)

  Источник: [mpack-expect.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3836) · [mpack-expect.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3836)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_87e689fb634e9887).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:418 (mpack: mpack_expect_i16_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:3836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3836)

- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3859)

  Считывает 16-битное integer со знаком, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_i16_range`](../../docs/core_catalog/bindings/document.lm2#L3859):**

  ```lm2
  document\binary\mpack\mpack_expect_i16_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-292)

  Источник: [mpack-expect.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-350) · [Адаптер LMX: document.lm2:3849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3849) · [mpack-expect.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:3849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3849)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6047ed46ee3f45d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:358 (mpack: mpack_expect_i16_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:3849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3849)

- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L6490)

  Считывает 32-битное integer со знаком.

  **Форма вызова [`mpack_expect_i32`](../../docs/core_catalog/bindings/document.lm2#L6490):**

  ```lm2
  document\binary\mpack\mpack_expect_i32(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-153)

  Источник: [mpack-expect.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:6484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6484) · [mpack-expect.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:6484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6484)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bb4ab89d1895a207).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:137 (mpack: mpack_expect_i32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:6484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6484)

- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3872)

  Считывает 32-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

  **Форма вызова [`mpack_expect_i32_max`](../../docs/core_catalog/bindings/document.lm2#L3872):**

  ```lm2
  document\binary\mpack\mpack_expect_i32_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3864)

  Источник: [mpack-expect.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-422) · [Адаптер LMX: document.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3864) · [mpack-expect.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3864)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9d4a18b8308423c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:431 (mpack: mpack_expect_i32_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:3864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3864)

- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3887)

  Считывает 32-битное integer со знаком, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_i32_range`](../../docs/core_catalog/bindings/document.lm2#L3887):**

  ```lm2
  document\binary\mpack\mpack_expect_i32_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-293)

  Источник: [mpack-expect.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3877) · [mpack-expect.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3877)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_667c1e9bbb335a78).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:368 (mpack: mpack_expect_i32_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3877)

- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L6500)

  Считывает 64-битное integer со знаком.

  **Форма вызова [`mpack_expect_i64`](../../docs/core_catalog/bindings/document.lm2#L6500):**

  ```lm2
  document\binary\mpack\mpack_expect_i64(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-166)

  Источник: [mpack-expect.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:6494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6494) · [mpack-expect.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:6494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6494)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_20876c501cd88a1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:147 (mpack: mpack_expect_i64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:6494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6494)

- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3900)

  Считывает 64-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

  **Форма вызова [`mpack_expect_i64_max`](../../docs/core_catalog/bindings/document.lm2#L3900):**

  ```lm2
  document\binary\mpack\mpack_expect_i64_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:3892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3892)

  Источник: [mpack-expect.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-435) · [Адаптер LMX: document.lm2:3892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3892) · [mpack-expect.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:3892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3892)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1570642d089f3d89).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:444 (mpack: mpack_expect_i64_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:3892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3892)

- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3926)

  Считывает integer со знаком 64, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_i64_range`](../../docs/core_catalog/bindings/document.lm2#L3926):**

  ```lm2
  document\binary\mpack\mpack_expect_i64_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-294)

  Источник: [mpack-expect.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3916) · [mpack-expect.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-378) · [Адаптер LMX: document.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3916)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cb257899bf67ab6f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:378 (mpack: mpack_expect_i64_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-378) · [Адаптер LMX: document.lm2:3916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3916)

- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6516)

  Считывает 8-битное integer со знаком.

  **Форма вызова [`mpack_expect_i8`](../../docs/core_catalog/bindings/document.lm2#L6516):**

  ```lm2
  document\binary\mpack\mpack_expect_i8(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

  Возвращает ноль в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-127)

  Источник: [mpack-expect.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6510) · [mpack-expect.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6510)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_506a0204980a8777).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:117 (mpack: mpack_expect_i8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6510)

- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3939)

  Считывает 8-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

  **Форма вызова [`mpack_expect_i8_max`](../../docs/core_catalog/bindings/document.lm2#L3939):**

  ```lm2
  document\binary\mpack\mpack_expect_i8_max(input_reader input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

  Возвращает 0 в случае возникновения ошибки.

  </details>

  **Реализация в заголовке:** [mpack-expect.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3931)

  Источник: [mpack-expect.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-396) · [Адаптер LMX: document.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3931) · [mpack-expect.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3931)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_314b963af18503c1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:405 (mpack: mpack_expect_i8_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3931)

- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3954)

  Считывает integer со знаком 8, гарантируя, что оно попадает в заданный диапазон.

  **Форма вызова [`mpack_expect_i8_range`](../../docs/core_catalog/bindings/document.lm2#L3954):**

  ```lm2
  document\binary\mpack\mpack_expect_i8_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

  Возвращает min_value в случае возникновения ошибки.

  </details>

  **Реализация C:** [mpack-expect.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-291)

  Источник: [mpack-expect.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-340) · [Адаптер LMX: document.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3944) · [mpack-expect.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-348) · [Адаптер LMX: document.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3944)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5a3e8af6a0752132).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:348 (mpack: mpack_expect_i8_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-348) · [Адаптер LMX: document.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3944)

- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13958)

  Убедитесь, что декодирование завершилось успешно.

  **Результат:** Внутренняя ошибка отслеживаемого декодирования или `QCBOR_SUCCESS`.

  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

  Это всегда следует вызывать в конце декодирования, чтобы определить, успешно ли оно завершилось.  Для некоторых протоколов проверка return value может быть единственной необходимой проверкой ошибок.

  Это возвращает внутреннюю отслеживаемую ошибку, если декодер находится в состоянии ошибки, ту же самую, которую возвращает QCBORDecode_GetError().  Это выполняет окончательные проверки в конце декодирования и может также вернуть

  **Форма вызова [`QCBORDecode_Finish`](../../docs/core_catalog/bindings/document.lm2#L13958):**

  ```lm2
  document\binary\qcbor\QCBORDecode_Finish(input_pCtx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN или `QCBOR_ERR_EXTRA_BYTES`.

  Это вызывает деструктор allocator string, если он используется. По этой причине его нельзя вызывать несколько раз, как QCBORDecode_PartialFinish().

  Некоторые протоколы CBOR используют последовательность CBOR, определенную в [RFC 8742]
  (https://tools.ietf.org/html/rfc8742). A. Последовательность CBOR обычно не начинается с карты или array. Конец CBOR определяется каким-то другим способом, возможно, внешним кадрированием или появлением какого-либо конкретного элемента данных CBOR или чего-то подобного. buffer, переданный для декодирования, должен начинаться с действительного CBOR, но в конце он может иметь дополнительные byte, отличные от CBOR или CBOR, которые следует игнорировать.

  QCBORDecode_Finish() по-прежнему следует вызывать при декодировании последовательностей CBOR, чтобы проверить правильность формирования декодированных входных данных. Если ввод был правильно сформирован и в конце есть лишние byte, будет возвращен @ref QCBOR_ERR_EXTRA_BYTES.  Это можно считать успешным декодированием.  См. также QCBORDecode_PartialFinish().

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2885)

  Источник: [qcbor_decode.c:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2881) · [qcbor_decode.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1189) · [Адаптер LMX: document.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13938)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c46dc32f0a97fc64).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10644)

  Возвращает количество byte, израсходованных на данный момент.

  **Результат:** То же, что QCBORDecode_Finish();

  Это в первую очередь предназначено для частичного декодирования последовательностей CBOR. Он аналогичен QCBORDecode_Finish(), за исключением того, что возвращает количество использованных byte и не вызывает деструктор для allocator string (см. `QCBORDecode_SetMemPool`()).

  Когда это вызывается до того, как все входные byte будут использованы, @ref QCBOR_ERR_EXTRA_BYTES будет возвращен, как это делает QCBORDecode_Finish(). При типичном использовании эта конкретная ошибка игнорируется.

  Декодирование с помощью того же `QCBORDecodeContext` может продолжаться после вызова this, и его можно вызывать много раз.

  Другой способ возобновить декодирование — вызвать QCBORDecode_Init() с недекодированными byte, но это работает только с последовательностями CBOR, когда декодирование остановлено без открытых array, карт или string byte.

  **Форма вызова [`QCBORDecode_PartialFinish`](../../docs/core_catalog/bindings/document.lm2#L10644):**

  ```lm2
  document\binary\qcbor\QCBORDecode_PartialFinish(input_pCtx input_puConsumed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

  </details>

  **Реализация C:** [qcbor_decode.c:2853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2853)

  Источник: [qcbor_decode.c:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2849) · [qcbor_decode.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1231) · [Адаптер LMX: document.lm2:10628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10628)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d951d800ddd3c79e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: qcbor](https://github.com/laurencelundblade/QCBOR)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
